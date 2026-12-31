#!/usr/bin/env python3
"""Builds the version for OpenAI's plugin directory (Codex) from the full plugin, as a ZIP to upload.

OpenAI takes scripts, but no hooks and no commands: each command becomes a skill of its own that runs only when someone asks for it by
name. Nothing built is kept in git, so a change to a guide needs no second step here. The tests build it and run the script inside it.

    python3 tools/openai.py <file.zip>
    python3 tools/openai.py --folder <new folder>   the same files, to look at or try
"""
import json
import os
import re
import sys
import zipfile

ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MAIN = "skills/ai-agent-lifecycle/"
R = MAIN + "references/"
SCRIPT = MAIN + "scripts/lifecycle.py"
SITE = "https://aiagentlifecycle.com"
GAP = "[...]"  # in a swap: anything between the two ends

# Sends the user's code to another company.
LEFT_OUT = {R + "second-opinion.md"}

# (what the full plugin says, what this version says)
SWAPS = {
    MAIN + "SKILL.md": [
        ("\n`lifecycle map --code` does the same for the code itself: what's in a file, and who calls what. Both: `references/map.md`.", " How: `references/map.md`."),
        ("| Ask another company's model | `references/second-opinion.md` |\n", ""),
        # The directory is shared with ChatGPT, where there may be no project and no terminal.
        ("\n**The map is this project's memory.", "\n**No project folder or no terminal here,** such as in a chat on a phone? Skip the `lifecycle` and `reviews` commands and the files they keep. Do the thinking in the chat:\n"
         "shape or check an idea, interview, scope, plan, price, review text they paste, ask the committee. Say once that building, testing and tracking need the project open.\n\n"
         "**The map is this project's memory."),
    ],
    SCRIPT: [
        ("# ---------- hook ----------\n[...]# ---------- entry ----------", "# ---------- entry ----------"),
        ('    add("hook", cmd_hook, "Claude Code hook (reads JSON on stdin)")\n', ""),
        ('("help", "hook", "used")', '("help", "used")'),
        ('CODE_MAP = "graphify-out"[...]# two y\'s\n\n\n', ""),
        ("def refresh_code_map():[...]def cmd_map(a):\n    if a.code:\n        return map_code()\n", "def cmd_map(a):\n"),
        ('        if not turned_down("code map"):\n            print("Then map the code itself: lifecycle map --code")\n', ""),
        ('    if os.path.isdir(CODE_MAP)[...]"The code map is up to date.")\n', ""),
        ('    c.add_argument("--code"[...]bring that map up to date")\n', ""),
        ('    if shutil.which("funes"):[...]Offer it once.")\n', ""),
    ],
    R + "attack.md": [("\n## A tool for the whole job\n\n[...]Install nothing without a yes.\n", "")],
    R + "board.md": [("**On a timer, in Claude Code,** for as long as the session is open:[...]An update reads and reports.", "Run it after each piece. An update reads and reports.")],
    R + "browser.md": [("    claude mcp add chrome-devtools[...]--no-performance-crux\n", "")],
    R + "committee.md": [("Offer a model from another company as an extra reader: `references/second-opinion.md`.", "Say so, and suggest the user asks someone they trust.")],
    R + "context.md": [
        ("`AGENTS.md` or `CLAUDE.md`", "`AGENTS.md`"),
        ("\n\nOne outside program can help.[...]Shorter output is one part of what a session costs.", ""),
    ],
    R + "docs.md": [("**`AGENTS.md` or `CLAUDE.md`.**", "**`AGENTS.md`.**")],
    R + "driving.md": [("`AGENTS.md` or `CLAUDE.md`", "`AGENTS.md`")],
    R + "loop.md": [
        ("- **Claude Code.** You can go on[...]- **Other agents.** Go on for", "Go on for"),
        ("Offer it, don't set it up unasked. In Claude Code:[...]runs it in the cloud. Reading", "Offer it, don't set it up unasked: read the new errors, issues and reviews, sort them, and propose\nadditions to the plan. Build nothing. Reading"),
    ],
    R + "map.md": [
        ("The map saves that. It has two layers:\n\n[...]\"The code itself\", below |\n", "The map saves that.\n"),
        ("## The code itself\n\n[...]You don't need it.\n\n", ""),
    ],
    R + "memory.md": [
        ("| **Code map** | What's in a file, and who calls it | Before you search the code |\n", ""),
        ("| **Old chats** | What was said, word for word. Needs Funes, below | The reason was only ever talked about |\n", ""),
        ("\n\n## Old chats: Funes[...]Say who will be able to read it first.", ""),
    ],
    R + "pipeline.md": [
        ("- **Claude's Code Review:**[...](https://code.claude.com/docs/en/code-review)\n", "- **A hosted reviewer:** the one your code host or your agent offers. The user turns it on.\n"),
        ("such as Claude Code's [GitHub Action](https://code.claude.com/docs/en/github-actions). It needs", "if it has one. It needs"),
        ("The first one and Claude Code's `/code-review` read the same `REVIEW.md` as this plugin. An automatic", "An automatic"),
    ],
    R + "platforms.md": [
        ("its own MCP server or plugin,", "its own MCP server,"),
        ("[Shopify AI Toolkit](https://shopify.dev/docs/apps/build/ai-toolkit), a plugin for Claude Code, Codex and Cursor", "[Shopify's page on building with AI](https://shopify.dev/docs/apps/build/ai-toolkit)"),
    ],
    R + "review.md": [("Offer a model from another company as an extra reader: `references/second-opinion.md`.", "Give it to a fresh agent that hasn't seen this conversation.")],
    R + "reverse.md": [
        ("[REA](https://github.com/morluto/rea) lets an agent[...]Compiled programs also need a tool such as Ghidra. Its result",
         "Use what's already on this computer, such as a browser's own tools for packed\n   JavaScript. Compiled programs need a tool such as Ghidra. Its result"),
    ],
    R + "standards.md": [("`AGENTS.md` or `CLAUDE.md`", "`AGENTS.md`")],
    R + "testing.md": [("    claude mcp add playwright -- npx[...]--isolated\n", "")],
    R + "tools.md": [("| Look inside a finished app | [REA][...]`references/reverse.md` |\n", "")],
    R + "understand.md": [("then `graphify outline` and `graphify callers` if there's a code map. They say", "if there's a map. It says")],
    "commands/map.md": [
        (" Then `lifecycle map --code` for the code itself.", ""),
        (", and a map of the code\"", "\""),
        ("features, their code, data and rules", "features, with their code, data and rules"),
    ],
    "commands/next.md": [("which `/lifecycle:` command comes next", "which `$lifecycle:` skill comes next")],
    "commands/recall.md": [(", and Funes if it's installed", ""), (", history and past chats\"", " and history\"")],
}

# None of this may be left anywhere in the package.
REFUSED = [
    ("wording for another agent", r"Claude Code|\bclaude (mcp|-p)\b|code\.claude\.com|CLAUDE_PLUGIN_ROOT|\$ARGUMENTS|/lifecycle:|(?<![\w/])/(loop|schedule|goal)\b"),
    ("a hook", r"cmd_hook|PreToolUse|hookSpecificOutput"),
    ("a program that reads past chats", r"(?i)\bfunes\b"),
    ("a program this version leaves out", r"(?i)graphify|\brtk (init|gain)\b|rea-agents|usestrix"),
    ("code sent to another company", r"second-opinion|another company's model"),
]


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def swap(path, text):
    for old, new in SWAPS.get(path, []):
        first, _, last = old.partition(GAP)
        if text.count(first) != 1:
            sys.exit("tools/openai.py: %s has to say this once, so look at its wording again:\n  %s" % (path, first[:120]))
        start = text.index(first)
        end = start + len(first)
        if last:
            if last not in text[end:]:
                sys.exit("tools/openai.py: %s lost the end of a replaced part:\n  %s" % (path, last[:120]))
            end = text.index(last, end) + len(last)
        text = text[:start] + new + text[end:]
    return re.sub(r"/lifecycle:(\w+)", r"$lifecycle:\1", text)


def command(name, text):
    """A command as a skill of its own."""
    _, head, body = text.split("---\n", 2)
    about = re.search(r'^description: "(.*)"$', head, re.M).group(1)
    body, n = re.subn(r"^\nRead `\$\{CLAUDE_PLUGIN_ROOT\}/skills/ai-agent-lifecycle/SKILL\.md` if you haven't in this session\. Its guides and scripts sit\n"
                      r"beside it, in `references/` and `scripts/`\.\n", "", body)
    if n != 1 or not body.endswith("\nThe user said: $ARGUMENTS\n"):
        sys.exit("tools/openai.py: commands/%s.md isn't laid out like the others" % name)
    body = body[:-len("The user said: $ARGUMENTS\n")].rstrip()
    skill = ("---\nname: %s\ndescription: %s\n---\n\n"
             "Read `../ai-agent-lifecycle/SKILL.md`, in the folder next to this one, if you haven't in this session. `references/` and `scripts/` below are\n"
             "in that folder too, and `lifecycle` is the script it describes.\n%s\n\n"
             "Work on what the user wrote along with this skill. They wrote nothing else? Use the work at hand, or ask.\n" % (name, json.dumps(about, ensure_ascii=False), body))
    # Only when asked for by name: the main skill covers the rest, and 43 descriptions would crowd every chat.
    return skill, "interface:\n  display_name: %s\n  short_description: %s\npolicy:\n  allow_implicit_invocation: false\n" % (
        json.dumps(name.capitalize()), json.dumps(about, ensure_ascii=False))


def manifest():
    full = json.loads(read(".claude-plugin/plugin.json"))
    return {
        "name": full["name"], "version": full["version"], "description": full["description"],
        "author": {"name": "Ryas Chapman", "url": full["author"]["url"]},
        "homepage": SITE, "repository": full["repository"], "license": full["license"],
        "keywords": [k for k in full["keywords"] if k != "claude-code"],
        "skills": "./skills/",
        "interface": {
            "displayName": "AI Agent Lifecycle",
            "shortDescription": "From idea to after launch",
            "longDescription": (
                "Takes a software project from first idea to after launch, one step at a time: validate the idea, scope, design, architect, code, inspect, release and monitor. "
                "For anyone building software with an agent, alone or in a team.\n\n"
                "Start with a plain question, such as \"Is this idea worth building?\", or run one of 43 skills by name for a single job: an interview, a plan, tests, a pull request "
                "review, a security review, speed, accessibility and more. For a hard choice, a committee of a product manager, a developer, a go-to-market lead and a support lead "
                "each give their view, then one recommendation.\n\n"
                "It keeps its plan, decisions and a map of your features as plain files in your project. You approve risky plans, and you merge and release.\n\n"
                "Good to know: tracking the work needs git and Python 3.9 or later. Some browser checks need Node.js and download Playwright when they run. The optional GitHub board "
                "needs GitHub's own command-line tool, signed in. It can't promise that your code is free of bugs."),
            "developerName": "Ryas Chapman",
            "category": "Developer Tools",
            "capabilities": ["Interactive", "Read", "Write"],
            "websiteURL": SITE,
            "supportURL": full["repository"] + "/issues",
            "privacyPolicyURL": SITE + "/privacy",
            "defaultPrompt": ["Is this idea worth building?", "Ask the committee about this decision", "Do a security review of this project"],
            "composerIcon": "./assets/icon.png",
            "logo": "./assets/icon.png",
        },
    }


def files():
    out = {}
    for folder, _, names in os.walk(os.path.join(ROOT, MAIN)):
        for name in names:
            path = os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")
            if path.endswith((".md", ".py", ".mjs", ".yml")) and path not in LEFT_OUT:
                out[path] = swap(path, read(path))
    for name in sorted(os.listdir(os.path.join(ROOT, "commands"))):
        if name.endswith(".md"):
            name = name[:-3]
            path = "commands/%s.md" % name
            out["skills/%s/SKILL.md" % name], out["skills/%s/agents/openai.yaml" % name] = command(name, swap(path, read(path)))
    gone = [p for p in SWAPS if not os.path.exists(os.path.join(ROOT, p))]
    if gone:
        sys.exit("tools/openai.py changes files that are gone: " + ", ".join(gone))
    out[".codex-plugin/plugin.json"] = json.dumps(manifest(), indent=2, ensure_ascii=False) + "\n"
    out["LICENSE"] = read("LICENSE")
    bad = ["%s:%d has %s: %s" % (path, text.count("\n", 0, m.start()) + 1, what, m.group())
           for path, text in sorted(out.items()) for what, pattern in REFUSED for m in re.finditer(pattern, text)]
    for path, text in sorted(out.items()):
        bad += ["%s names %s, which isn't there" % (path, n) for n in re.findall(r"`((?:references|scripts)/[\w/-]+\.\w+)`", text) if MAIN + n not in out]
    if bad:
        sys.exit("\n".join(bad))
    out = {p: t.encode() for p, t in out.items()}
    with open(os.path.join(ROOT, "claude-directory/.claude-plugin/icon.png"), "rb") as f:  # the picture both listings use
        out["assets/icon.png"] = f.read()
    return out


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--folder":
        if os.path.exists(args[1]):
            sys.exit("%s is already there" % args[1])
        for path, data in files().items():
            full = os.path.join(args[1], path)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "wb") as f:
                f.write(data)
    elif len(args) == 1 and args[0].endswith(".zip"):
        with zipfile.ZipFile(args[0], "w", zipfile.ZIP_DEFLATED) as z:
            for path, data in sorted(files().items()):
                z.writestr(zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)  # a fixed date: same files, same ZIP
    else:
        sys.exit(__doc__)
    print("Wrote " + args[-1])


if __name__ == "__main__":
    main()
