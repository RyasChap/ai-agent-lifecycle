#!/usr/bin/env python3
"""Makes steps/, the eight steps as skills people can install one at a time, from the full skill. Nothing in there is kept up by hand.

    python3 tools/steps.py          write them
    python3 tools/steps.py --check  fail if they're out of date, or one leans on something it doesn't have

They're in steps/ and not in skills/, because Claude Code, Codex, Copilot and Gemini load everything in skills/: people with the full plugin
would get every step twice. skills.sh.json tells `npx skills` to look here too. They're marked internal, so the plain `npx skills add RyasChap/ai-agent-lifecycle`
finds only the full skill, and a step installs when it's asked for by name.
"""
import os
import re
import shutil
import sys

import directory
from directory import GAP, ROOT, SKILL, read

sys.path.insert(0, os.path.join(ROOT, "tools", "steps"))
from pages import ALONE, INSPECT, INSPECT_END, OWN, STEPS  # noqa: E402

OUT = os.path.join(ROOT, "steps")
USED = set()  # the wording of our own that found its place
ROLES = ("security.md", "ux.md", "operations.md", "support.md")  # lifecycle.py hands these to a reviewer by role
# How a guide names each program. A skill without that program gets the by-hand wording the directory version already has.
NAMES = {
    "lifecycle.py": r"(?m)(^\s*|`)lifecycle (?!of\b)[a-z]+|\.ai-agent-lifecycle/config\.json|lifecycle\.py|`--owner`",
    "reviews.py": r"(?m)(^\s*|`)reviews (?!of\b)[a-z]+|reviews\.py",
    "speed.mjs": r"speed\.mjs",
    "looks.mjs": r"looks\.mjs",
    "accessibility.mjs": r"accessibility\.mjs",
}


def missing(scripts):
    return re.compile("|".join(p.replace("(?m)", "") for s, p in NAMES.items() if s not in scripts), re.M)


def by_hand(guide, text, scripts):
    """Swap in the by-hand wording, only where the words lean on a program this skill doesn't have."""
    gone = missing(scripts)
    for old, new in directory.SWAPS.get(SKILL + "references/%s.md" % guide, []):
        first, _, last = old.partition(GAP)
        start = text.find(first)
        end = text.find(last, start + len(first)) + len(last) if last else start + len(first)
        if start >= 0 and end > start and gone.search(text[start:end]):
            text = text[:start] + new + text[end:]
    for old, new in OWN.get(guide, []):
        if old in text:
            text = text.replace(old, new)
            USED.add(old)
    return text


def point(text, has, main):
    """A guide that isn't in this skill is named as one of the full skill's, so nobody looks for a file that isn't there."""
    def name(m):
        guide = m.group(1)
        if guide in has:
            return m.group(0)
        if guide == main:
            return "`SKILL.md`"
        before = text[:m.start()].rstrip(" ")
        return "%s full skill's `%s` guide" % ("The" if re.search(r"[.?!]\)?$|\n\s*$", before) and not re.search(r"[\w,:]\n\s*$", before) else "the", guide)
    return re.sub(r"`references/([\w/-]+)\.md`", name, text)


def inspect():
    """Step 6 of the full skill, as a page of its own."""
    m = re.search(r"^6\. \*\*Inspect\.\*\* (.+?)\n(   - .+?)\n\n## ", read(os.path.join(ROOT, SKILL, "SKILL.md")), re.M | re.S)
    if not m:
        sys.exit("Step 6 isn't where it was in SKILL.md")
    return INSPECT + m.group(1) + "\n\n" + re.sub(r"(?m)^   ", "", m.group(2)) + "\n" + INSPECT_END


def files():
    out = {}
    for name, s in STEPS.items():
        scripts, guides = s.get("scripts", "").split(), s["guides"].split()
        has = set(guides)
        for g in guides:
            own = "tools/directory/" if g == "tracking" else SKILL
            out["%s/references/%s.md" % (name, g)] = point(by_hand(g, read(os.path.join(ROOT, own, "references/%s.md" % g)), scripts), has, s["guide"])
        if s["guide"]:
            body = by_hand(s["guide"], read(os.path.join(ROOT, SKILL, "references/%s.md" % s["guide"])), scripts)
            title, rest = body.split("\n", 1)
            if s["start"]:
                rest = "\n" + s["start"] + "\n" + rest
            if "reviews.py" in scripts:
                rest = "\n`reviews` below means `python3 <this skill's folder>/scripts/reviews.py`. It needs Python 3.9 or later. Without it, count by hand and say so.\n" + rest
            body = title + "\n" + rest
        else:
            body = inspect()
        step = name.split("-")[0].capitalize()
        about = s["about"] + " Not needed if the ai-agent-lifecycle skill is installed: it has this step."
        if len(about) > 1024 or "'" in about and "\n" in about:
            sys.exit(name + ": the description is too long")
        names = "\n- `<this skill>` in a command means the folder this file is in." if any("<this skill>" in t for p, t in out.items() if p.startswith(name + "/")) else ""
        out[name + "/SKILL.md"] = "---\nname: %s\ndescription: >\n  %s\nlicense: MIT\nmetadata:\n  internal: true\n---\n\n%s\n%s" % (
            name, about, point(body, has, None).strip(), ALONE % {"step": step, "names": names})
        out[name + "/LICENSE"] = read(os.path.join(ROOT, "LICENSE"))
        for f in scripts:
            out["%s/scripts/%s" % (name, f)] = read(os.path.join(ROOT, SKILL, "scripts", f))
    return out


def problems(out):
    bad = []
    for path, text in sorted(out.items()):
        name = path.split("/")[0]
        if not path.endswith(".md"):
            continue
        for m in missing(STEPS[name].get("scripts", "").split()).finditer(text):
            bad.append("%s:%d leans on a program it doesn't have: %s" % (path, text.count("\n", 0, m.start()) + 1, m.group(0).strip()))
        if "full skill's `tracking`" in text or path.endswith("/SKILL.md") and "`SKILL.md`" in text:
            bad.append("%s points at a page that isn't there" % path)
        for m in re.finditer(r"/lifecycle:[a-z]+", text):
            bad.append("%s names a slash command it doesn't have: %s" % (path, m.group(0)))
        named = "".join(t for p, t in out.items() if p.startswith(name + "/") and p != path)
        if "/references/" in path and path.split("/", 1)[1] not in named and "/checks/" not in path and not (name == "inspect-changes" and path.endswith(ROLES)):
            bad.append("%s is never mentioned, so leave it out" % path)
    bad += ["This has no place any more, so look at tools/steps/pages.py: " + old for pairs in OWN.values() for old, _ in pairs if old not in USED]
    return bad


def main():
    out = files()
    bad = problems(out)
    if bad:
        sys.exit("\n".join(bad))
    there = {os.path.relpath(os.path.join(d, f), OUT).replace(os.sep, "/") for d, _, names in os.walk(OUT) for f in names if f != ".DS_Store" and "__pycache__" not in d}
    stale = sorted(p for p in set(out) | there if p not in out or p not in there or read(os.path.join(OUT, p)) != out[p])
    if "--check" in sys.argv:
        if stale:
            sys.exit("Out of date, run python3 tools/steps.py: " + ", ".join(stale))
        print("Up to date")
        return
    for path in stale:
        full = os.path.join(OUT, path)
        if path not in out:
            os.remove(full)
            continue
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(out[path])
    for name in os.listdir(OUT) if os.path.isdir(OUT) else []:  # a step that was renamed
        if name not in STEPS and os.path.isdir(os.path.join(OUT, name)):
            shutil.rmtree(os.path.join(OUT, name))
    print("%d written" % len(stale))


if __name__ == "__main__":
    main()
