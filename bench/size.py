#!/usr/bin/env python3
"""How much instruction text an agent reads to take one ordinary change from request to pull request.

    git clone https://github.com/addyosmani/agent-skills /tmp/agent-skills
    python3 bench/size.py /tmp/agent-skills

Counts what each project's own commands tell the agent to load, and nothing they only mention in passing.
Tokens are estimated as characters / 4. Less text is cheaper. It is not proof of better work.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OURS = os.path.join(HERE, "..", "skills", "ai-agent-lifecycle")
# command -> the skills and reviewers its text says to invoke
THEIRS = {
    "spec": ["skills/spec-driven-development/SKILL.md"],
    "plan": ["skills/planning-and-task-breakdown/SKILL.md"],
    "build": ["skills/incremental-implementation/SKILL.md", "skills/test-driven-development/SKILL.md"],
    "review": ["skills/code-review-and-quality/SKILL.md"],
    "ship": ["skills/shipping-and-launch/SKILL.md", "agents/code-reviewer.md", "agents/security-auditor.md",
             "agents/test-engineer.md"],
}

OUR_COMMANDS = ("scope", "design", "architect", "code", "inspect", "release")
OUR_GUIDES = ("scope.md", "design.md", "architect.md", "code.md", "testing.md", "reviewer.md", "release.md")


def size(path):
    with open(path, encoding="utf-8") as f:
        return len(f.read())


def always(paths):
    """Name and description, which sit in every session whether the skill is used or not."""
    n = 0
    for p in paths:
        with open(p, encoding="utf-8") as f:
            head = f.read().split("---")[1]
        n += len(re.sub(r"\s+", " ", head))
    return n


def main():
    root = sys.argv[1]
    skills = [os.path.join(root, "skills", d, "SKILL.md") for d in sorted(os.listdir(os.path.join(root, "skills")))]
    skills = [s for s in skills if os.path.exists(s)]
    theirs = sum(size(os.path.join(root, ".claude/commands", c + ".md")) + sum(size(os.path.join(root, f)) for f in files)
                 for c, files in THEIRS.items())
    skill, ref = os.path.join(OURS, "SKILL.md"), os.path.join(OURS, "references")
    commands = sum(size(os.path.join(HERE, "..", "commands", c + ".md")) for c in OUR_COMMANDS)
    medium = size(skill) + commands + sum(size(os.path.join(ref, f)) for f in OUR_GUIDES)
    everything = size(skill) + commands + sum(size(os.path.join(d, f)) for d, _, names in os.walk(ref) for f in names)
    print("| Instruction text | agent-skills | AI Agent Lifecycle |\n|---|---|---|")
    for label, a, b in (
            ("In every session, used or not", always(skills), always([skill])),
            ("One ordinary change, from scoping it to releasing it", theirs, medium),
            ("Same, with every AI Agent Lifecycle guide loaded", theirs, everything)):
        print("| %s | %s characters, about %s tokens | %s characters, about %s tokens |"
              % (label, format(a, ","), format(a // 4, ","), format(b, ","), format(b // 4, ",")))


if __name__ == "__main__":
    main()
