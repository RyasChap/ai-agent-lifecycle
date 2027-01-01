#!/usr/bin/env python3
"""What each command makes an agent read before it starts, and what a lead pays to keep an eye on its builders.

    python3 bench/cost.py                  every command, as it is now
    python3 bench/cost.py --ref <commit>   the same, next to an older version
    python3 bench/cost.py --wait           what waiting costs: looking every few minutes, or being woken

Tokens are estimated as characters / 4. It counts the command, the page it opens with and every guide it names, apart from what those guides name in turn. A step's command
counts that step's guide even where an older version only named it in SKILL.md. Of the guides for Jira, Linear, Asana and ClickUp, only the longest counts, because nobody needs two.
"""
import argparse
import os
import re
import subprocess

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SKILL = "skills/ai-agent-lifecycle/"
# Anthropic's prices next to plain input, read on December 31, 2026: platform.claude.com/docs/en/build-with-claude/prompt-caching
BOARDS = ("jira.md", "linear.md", "asana.md", "clickup.md")
WRITE = 1.25  # into the cache for 5 minutes. For an hour it's 2
READ = {"Opus 5.6, Sonnet 5.6": 0.05, "Fable 5.2": 0.025, "older models": 0.1}


def read(path, ref=None):
    if not ref:
        with open(os.path.join(ROOT, path), encoding="utf-8") as f:
            return f.read()
    p = subprocess.run(["git", "show", "%s:%s" % (ref, path)], cwd=ROOT, capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else None


def loads(name, ref=None):
    """Every file the command sends an agent to."""
    text = read("commands/%s.md" % name, ref)
    if text is None:
        return None
    paths = {"commands/%s.md" % name}
    first = re.search(r"skills/ai-agent-lifecycle/([\w/-]+\.md)", text)
    paths.add(SKILL + first.group(1))
    paths |= {SKILL + x for x in re.findall(r"`(references/[\w/-]+\.md)`", text)}
    step = re.search(r"Do the \*\*(\w+)\*\* step", text)
    if step and read(SKILL + "references/%s.md" % step.group(1).lower(), ref):
        paths.add(SKILL + "references/%s.md" % step.group(1).lower())
    boards = sorted((p for p in paths if p.rsplit("/", 1)[1] in BOARDS), key=lambda p: len(read(p, ref)))
    return paths - set(boards[:-1])


def tokens(paths, ref=None):
    """Without a command's own settings at the top: the agent doesn't get those."""
    return sum(len(re.sub(r"\A---\n.*?\n---\n", "", read(p, ref) or "", flags=re.S) if p.startswith("commands/") else read(p, ref) or "") for p in paths) // 4


def table(ref):
    names = sorted(f[:-3] for f in os.listdir(os.path.join(ROOT, "commands")) if f.endswith(".md"))
    print("| Command | %sNow |\n|---|%s---|" % ("Before | " if ref else "", "---|" if ref else ""))
    was = now = 0
    for name in names:
        n, old = tokens(loads(name)), loads(name, ref) if ref else None
        o = tokens(old, ref) if old else n
        was, now = was + o, now + n
        print("| %s | %s%s |" % (name, "%s | " % format(o, ",") if ref else "", format(n, ",")))
    print("| **All %d, once each** | %s%s |" % (len(names), "%s | " % format(was, ",") if ref else "", format(now, ",")))


def waiting(context=80000, small=15000, hours=2, wakes=6):
    """What the lead's own reading costs while builders work, in plain input tokens. Every look or wake reads everything said so far again."""
    print("A lead with %s tokens behind it, %d hours, %d moments that needed it:\n" % (format(context, ","), hours, wakes))
    print("| | %s |\n|---|%s" % (" | ".join(READ), "---|" * len(READ)))
    for label, count in (
            ("Looks every 5 minutes, cache lasts an hour", lambda r: hours * 12 * context * r),
            ("Woken by `lifecycle team --watch`, cache lasts an hour", lambda r: wakes * context * r),
            ("Looks every 4 minutes, cache lasts 5 minutes", lambda r: hours * 15 * context * r),
            ("Woken, cache lasts 5 minutes", lambda r: wakes * context * WRITE),
            ("Woken, cache lasts 5 minutes, lead kept to %s tokens" % format(small, ","), lambda r: wakes * small * WRITE)):
        print("| %s | %s |" % (label, " | ".join(format(int(count(r)), ",") for r in READ.values())))
    print("\nWorked out from the price list, not measured. The first reading and the lead's own answers come on top, and are about the same each way.")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ref")
    p.add_argument("--wait", action="store_true")
    a = p.parse_args()
    waiting() if a.wait else table(a.ref)


if __name__ == "__main__":
    main()
