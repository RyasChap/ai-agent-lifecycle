#!/usr/bin/env python3
"""Does an agent open the right guide for what someone asks, and leave the skill alone when it isn't needed?

    python3 evals/picks.py                       check the list of asks itself. Free, and part of the tests
    python3 evals/picks.py --run --model <name>  ask Claude Code each one, with the plugin loaded next to whatever else it has. Uses your own account
    python3 evals/picks.py --sheet <folder>      write the same asks on two sheets for any other agent, without the answers
    python3 evals/picks.py --score <a.json> <b.json>   mark what it answered on the two sheets

--run stops each ask at the first guide the agent opens, so nothing gets built. Add --only <word> for the asks with that word in them, and --times 3 because
an agent doesn't always choose the same. The sheets are quicker and cheaper, but the agent knows it's choosing: a good sheet isn't proof that --run would do as well.
"""
import argparse
import concurrent.futures as cf
import json
import os
import random
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILL = os.path.join(ROOT, "skills", "ai-agent-lifecycle")
NAME = "ai-agent-lifecycle"


def read(*path):
    with open(os.path.join(*path), encoding="utf-8") as f:
        return f.read()


def load():
    data = json.loads(read(HERE, "picks.json"))
    return data["neighbours"], data["asks"]


def problems():
    """What's wrong with the list. Every guide that SKILL.md offers for a job of its own needs an ask, so a new one can't slip in untested."""
    neighbours, asks = load()
    skill, bad = read(SKILL, "SKILL.md"), []
    texts = [a["ask"] for a in asks]
    bad += ["Asked twice: " + t for t in set(texts) if texts.count(t) > 1]
    wanted = {g for a in asks for g in a["guide"]}
    for g in sorted(wanted):
        if not os.path.exists(os.path.join(SKILL, "references", g + ".md")):
            bad.append("There's no guide called " + g)
        elif "references/%s.md" % g not in skill and "`%s`" % g not in skill:
            bad.append("SKILL.md never names %s, so an agent can't choose it" % g)
    table = skill.split("## One job on its own", 1)[1].split("\n## ", 1)[0]
    for g in [x for x in re.findall(r"`([\w-]+)`", table) if os.path.exists(os.path.join(SKILL, "references", x + ".md"))]:
        if g not in wanted and g != "alone":
            bad.append("Nobody asks for " + g)
    if len(about()) > 1024:
        bad.append("The description is %d characters, and agents take 1024" % len(about()))
    if sum(not a["guide"] for a in asks) < 10:
        bad.append("Fewer than ten asks where the skill should stay out of it")
    return bad


def about():
    return re.sub(r"\s+", " ", re.search(r"^description: >\n(.*?)\nlicense:", read(SKILL, "SKILL.md"), re.M | re.S).group(1)).strip()


def shuffled(asks):
    """[(number on the sheet, ask)]. The same order each time, and never the order of the list, which gives answers away."""
    order = list(asks)
    random.Random(7).shuffle(order)
    return list(enumerate(order, 1))


def sheets(folder):
    neighbours, asks = load()
    skills = sorted([(NAME, about())] + list(neighbours.items()))
    lines = "\n".join("%d. %s" % (i, a["ask"]) for i, a in shuffled(asks))
    guides = "\n".join("%d. %s" % (i, a["ask"]) for i, a in shuffled(asks) if a["guide"])
    out = {"which-skill.md": "You're a coding agent working in somebody's project. These skills are installed. You see only their names and descriptions, and you load one only if it's made for what the user asks. "
                             "Small things you just do yourself.\n\n%s\n\nFor each message, which skill do you load first? Answer with JSON only, "
                             "{\"<number>\": \"<skill name, or none>\"}.\n\n%s\n" % ("\n".join("- **%s**: %s" % s for s in skills), lines),
           "which-guide.md": "You're a coding agent working in somebody's project, and you've loaded the skill below. For each message, which guide in `references/` do you open first? "
                             "Each message is a new conversation. Answer with JSON only, {\"<number>\": \"<guide name without folder or .md>\"}.\n\n# The messages\n\n%s\n\n# The skill\n\n%s"
                             % (guides, read(SKILL, "SKILL.md"))}
    os.makedirs(folder, exist_ok=True)
    for name, text in out.items():
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write(text)
        print(os.path.join(folder, name))


def answers(path):
    text = read(path)
    return {int(k): str(v).strip().lower() for k, v in json.loads(text[text.index("{"):text.rindex("}") + 1]).items()}


def score(skill_file, guide_file):
    _, asks = load()
    which, guide = answers(skill_file), answers(guide_file)
    used = quiet = right = 0
    for i, a in shuffled(asks):
        got = which.get(i, "no answer")
        ok = (got == NAME) if a["guide"] else (got not in (NAME, "no answer"))
        used, quiet = used + (ok and bool(a["guide"])), quiet + (ok and not a["guide"])
        if not ok:
            print("SKILL  %s\n       chose %s" % (a["ask"], got))
        if a["guide"]:
            g = re.sub(r"^references/|\.md$", "", guide.get(i, "no answer"))
            right += g in a["guide"]
            if g not in a["guide"]:
                print("GUIDE  %s\n       opened %s, and it should be %s" % (a["ask"], g, " or ".join(a["guide"])))
    yes = sum(bool(a["guide"]) for a in asks)
    print("Uses the skill when it should: %d of %d. Stays out of it when it should: %d of %d. Opens the right guide: %d of %d" % (used, yes, quiet, len(asks) - yes, right, yes))
    return used == yes and quiet == len(asks) - yes and right == yes


def ask_claude(ask, model, seconds=240):
    """What it opened first: (used the skill, guide, went wrong). Reading is all it may do."""
    cmd = ["claude", "-p", ask, "--plugin-dir", ROOT, "--output-format", "stream-json", "--verbose", "--max-turns", "12",
           "--allowedTools", "Skill", "Read", "Glob", "Grep", "--disallowedTools", "Bash", "Write", "Edit", "WebFetch", "WebSearch", "Agent"]
    used, end = False, None
    with tempfile.TemporaryDirectory() as empty, tempfile.TemporaryFile() as err:
        p = subprocess.Popen(cmd + (["--model", model] if model else []), cwd=empty, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=err, text=True, encoding="utf-8")
        with cf.ThreadPoolExecutor(1) as clock:
            late = clock.submit(lambda: _wait(p, seconds))
            try:
                for line in p.stdout:
                    try:
                        event = json.loads(line)
                    except ValueError:
                        continue
                    if event.get("type") == "result":
                        end = event
                    for part in (event.get("message") or {}).get("content") or [] if event.get("type") == "assistant" else []:
                        if not isinstance(part, dict) or part.get("type") != "tool_use":
                            continue
                        text = json.dumps(part.get("input", {})).replace("\\\\", "/")
                        used = used or NAME in text or "lifecycle:" in text
                        guide = re.search(r"%s/references/([\w/-]+)\.md" % NAME, text)
                        if guide:
                            return True, guide.group(1), None
            finally:
                p.kill()
                late.result()
    if end is None:
        return used, None, "it ended without an answer"
    return used, None, str(end.get("result"))[:200] if end.get("is_error") else None


def _wait(p, seconds):
    try:
        p.wait(seconds)
    except subprocess.TimeoutExpired:
        p.kill()


def run(model, only, times, at_once):
    _, asks = load()
    asks = [a for a in asks if not only or only.lower() in a["ask"].lower()] * times
    good = broken = 0
    with cf.ThreadPoolExecutor(at_once) as pool:
        for a, (used, guide, wrong) in zip(asks, pool.map(lambda a: ask_claude(a["ask"], model), asks)):
            ok = not wrong and ((guide in a["guide"]) if a["guide"] else not used)
            good, broken = good + ok, broken + bool(wrong)
            print("%s  %s\n         %s" % ("right " if ok else "BROKEN" if wrong else "WRONG ", a["ask"], wrong or guide or ("the skill, and no guide" if used else "didn't use the skill")), flush=True)
    print("\n%d of %d right%s. Model: %s" % (good, len(asks), ", and %d never finished" % broken if broken else "", model or "your default"))
    return bool(asks) and good == len(asks)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run", action="store_true")
    p.add_argument("--model")
    p.add_argument("--only")
    p.add_argument("--times", type=int, default=1)
    p.add_argument("--at-once", type=int, default=3)
    p.add_argument("--sheet", metavar="FOLDER")
    p.add_argument("--score", nargs=2, metavar="FILE")
    a = p.parse_args()
    bad = problems()
    if bad:
        sys.exit("\n".join(bad))
    if a.sheet:
        return sheets(a.sheet)
    if a.score:
        sys.exit(not score(*a.score))
    if a.run:
        sys.exit(not run(a.model, a.only, a.times, a.at_once))
    print("%d asks, and every job in SKILL.md has one" % len(load()[1]))


if __name__ == "__main__":
    main()
