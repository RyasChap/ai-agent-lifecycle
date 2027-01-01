#!/usr/bin/env python3
"""Makes claude-directory/, the guides-only version for Claude's plugin directory, from the full plugin.

The directory takes no hooks and no scripts from an organization that isn't Verified, so every step that leans on lifecycle.py is
reworded here to be done by hand. Everything else is copied, so a change to a guide reaches both versions.

    python3 tools/directory.py          write it
    python3 tools/directory.py --seen   the same, after you changed the wording for lines that are different in the full plugin
    python3 tools/directory.py --check  fail if it's out of date, or holds something the directory refuses
"""
import hashlib
import json
import os
import re
import sys

ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "claude-directory")
OWN = os.path.join(ROOT, "tools", "directory")  # whole pages written for this version
SEEN = os.path.join(OWN, "seen.json")  # what the replaced lines said when their new wording was written
# Text only. The portal can't look inside an image or a font, so while there is one, it refuses every update that changes a text. The icon too.
KINDS = (".md", ".json", "LICENSE")
SKILL = "skills/ai-agent-lifecycle/"
GAP = "[...]"  # in a swap: anything between the two ends
sys.path.insert(0, OWN)
from swaps import EVERYWHERE, SWAPS  # noqa: E402

# Full pages of our own. The first group replaces a page of the full plugin, so a change there has to be looked at.
REPLACED = {SKILL + "references/board.md", SKILL + "references/team.md", SKILL + "references/loop.md", SKILL + "references/sharing.md", SKILL + "references/patterns.md"}
# Pages the directory's checks would refuse: one sends code to another company, the other is mostly code for secrets, private addresses and deleting files.
# Listening is about the script too, and about a program to install.
# The guides for Jira, Linear, Asana and ClickUp are all about the script, which isn't in that version.
# alone.md is the short opening for commands that do one job, and nearly all of it is about the script. guardrails.md is mostly code and settings.
LEFT_OUT = {SKILL + "references/second-opinion.md", SKILL + "references/security-fixes.md", SKILL + "references/alone.md", SKILL + "references/guardrails.md", SKILL + "references/asking.md",
            SKILL + "references/jira.md", SKILL + "references/linear.md", SKILL + "references/asana.md",
            SKILL + "references/clickup.md", SKILL + "references/listening.md"}
ADDED = {SKILL + "references/tracking.md": "references/tracking.md", "README.md": "README.md"}

# People who installed it only get an update when this number goes up, and a new number on the main branch is sent to them. So it's this
# version's own: raise it when claude-directory/ changes, not when the full plugin does.
OWN_VERSION = "0.43.1"

# While the portal is deciding, claude-directory/ stays exactly as it was sent, and the full plugin goes on. This is the folder's fingerprint.
# To go on with it: set this to None, run this file, and write swaps for the lines it says are gone.
HELD = "ba422a551a43d528"

# Nothing may lean on a program that isn't here, install one, or look like code the directory refuses.
# A word check reads every file, so these go even where they're harmless. Commands need two variables of Claude Code's own.
REFUSED = [
    ("a script that isn't in this version", r"lifecycle\.py|reviews\.py|\b(accessibility|looks)\.mjs|`scripts/|<this skill>"),
    ("a command of the script", r"(?m)(^\s*|`)(lifecycle|reviews) (?!of\b)[a-z]+"),
    ("words about a script that isn't here", r"(?i)\b(the|this) script\b(?! files| in the pull request)"),
    ("a settings file only the script reads", r"config\.json|standards\.json|board\.json|themes\.json"),
    ("something that downloads and runs code", r"\b(npx (?!skills)|npx [@\w.-]+@|uvx |pipx run|bunx |brew install|(npm|pnpm|yarn|pip3?|uv tool|cargo|go|gem) (install|add) |curl [^\n]*\|)"),
    ("a program that reads past chats, which the directory's policy rules out", r"(?i)\bfunes\b"),
    ("a program this version leaves out", r"(?i)\bgraphify\b|\brtk\b"),
    ("a key taken from the user's machine", r"\$\{?[A-Z_]*(KEY|TOKEN|SECRET)\b"),
    ("words the portal reads as downloading and running code", r"`eval`"),
    ("a shell line that runs by itself", r"!`"),
    # The policy check refused 0.41.0 for these.
    ("a tool server to set up", r"(?i)\bMCP server(?!s, hooks)|\bmcp add\b|MCP\*\*|playwright-mcp|devtools-mcp|XcodeBuildMCP"),
    ("another plugin or a little-known tool to install", r"(?i)AI Toolkit|\bREA\b|\bstrix\b|hyperframes|prompt-motion|toolfolio|21st\.dev|the full version"),
    ("a way to send code or notes to someone else", r"(?i)model from another company|another company's model|second-opinion|\bgh (project|auth|issue create|pr comment)\b"),
    ("something that keeps running", r"(?<![\w/])/(loop|schedule)\b|\bcrontab\b|\blaunchctl\b"),
    ("the name of a settings, credentials or agent file", r"(CLAUDE|AGENTS|GEMINI|REVIEW)\.md|\.mcp\.json|settings\.json|\.env\b|\.npmrc|\.gitignore|\.github/|(?i:\bhooks?\b|\bcredentials?\b|\bkeychain\b|\blockfile\b)"),
    ("a package manager or a tool to run", r"\b(npm|npx|pnpm|yarn|pip3?|pipx|uvx|brew|cargo|curl|wget|gitleaks|trufflehog|semgrep|pytest|jest)\b|-audit\b|osv-scanner"),
    ("a shell command", r"`(git|gh|sf|kill|py-spy) [^`]*`|(?m:^\s*git (tag|push|worktree|log)\b)|(?<![\w-])--[a-z][\w-]*"),
    ("a variable", r"\$(?!\{CLAUDE_PLUGIN_ROOT\}|ARGUMENTS\b)[A-Za-z{(]|&#?\w+;"),
    ("an option of Claude Code", r"(?<![\w/])/goal\b|\ballowedTools\b|\bSessionStart\b"),
]
# An update to a live plugin can be refused for these, in any page but the README. The second line knows only the endings our code has used.
REFUSED_IN_GUIDES = [
    ("a web address", r"https?:/?/?[\w/]|(?<!\w)www\.|(?i:\b[a-z][\w-]*\.(com|org|net|io|dev|app|ai|co|sh|design)\b)"),
    ("code that looks like a web address", r"\b\w+\??\.(now|id|map|at|target|style|open|top|name|link|data|page|click|date|zone|host|space|link|info|to|is|in)\b"),
    ("a code block", r"(?m)^ *(```|~~~)"),
    ("code that's indented like a block", r"(?m)\n\n {4,}(?![-*\d>|])\S"),
    ("a word about installing or downloading", r"(?i)\w*(install|download)\w*"),
    ("a package setting", r"(?i)\bregistry\b|\bpackage managers?\b|\blockfiles?\b"),
    ("a link", r"\]\("),
    ("an option filled in by Claude Code", r"user_config"),
    ("a step that starts another agent", r"(?i)\bfresh (agents?|ones?|reviewers?)\b|\bsub-?agents?\b|\b(other|another|several|separate|extra|more|new|no|one|two|three|four|own) agents?\b(?! (each|or projects))|\b(start|launch|spawn|run)\w* (a |an |the )?(team of )?agents?\b|\bagents to spare\b"),
    ("the name of a file whose links only pass if no other page names it", r"(?i)\breadme\b|\bchangelog\b|\blicen[sc]es?\b|\bhomepage\b"),
]


def fingerprint():
    whole = hashlib.sha256()
    for folder, dirs, names in os.walk(OUT):
        dirs.sort()
        for name in sorted(names):
            if name != ".DS_Store":
                path = os.path.join(folder, name)
                with open(path, "rb") as f:
                    whole.update(os.path.relpath(path, OUT).replace(os.sep, "/").encode() + b"\0" + f.read().replace(b"\r\n", b"\n") + b"\0")
    return whole.hexdigest()[:16]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def fence(text):
    """Indented code becomes a fenced block: the directory reads code outside a fence as a script."""
    out, lines, base, i, inside = [], text.split("\n"), 0, 0, False
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            inside = not inside
        if not inside and line.strip():
            indent = len(line) - len(line.lstrip())
            after_blank = i == 0 or not lines[i - 1].strip()
            if after_blank and indent >= base + 4:
                end = i
                while end < len(lines) and (not lines[end].strip() or len(lines[end]) - len(lines[end].lstrip()) >= base + 4):
                    end += 1
                while not lines[end - 1].strip():
                    end -= 1
                pad = " " * base
                out += [pad + "```text"] + [pad + x[base + 4:] if x.strip() else "" for x in lines[i:end]] + [pad + "```"]
                i = end
                continue
            item = re.match(r"( *)([-*]|\d+\.) +", line)
            if item and indent < base + 4:
                base = item.end()
            elif after_blank and indent < base:
                base = indent
        out.append(line)
        i += 1
    return "\n".join(out)


def plain(text):
    """A link becomes its words, and an example in a code block becomes a quote. Real code has to be said in words in swaps.py first."""
    text = re.sub(r"\[([^\]\n]+)\]\(https?://[^)\s]+\)", r"\1", text)
    for old, new in EVERYWHERE:
        text = re.sub(old, new, text)
    return re.sub(r"(?ms)^( *)```text\n(.*?)^ *```$", lambda m: "\n".join((m[1] + "> " + line[len(m[1]):]).rstrip() for line in m[2].rstrip("\n").split("\n")), fence(text))


def swap(path, text, seen):
    for old, new in SWAPS.get(path, []):
        first, _, last = old.partition(GAP)
        start = text.find(first)
        if start < 0 or text.count(first) != 1:
            sys.exit("%s: this has to be there once, so its wording for the directory needs another look:\n  %s" % (path, first[:120]))
        end = start + len(first)
        if last:
            end = text.find(last, end)
            if end < 0:
                sys.exit("%s: the end of a replaced part is gone:\n  %s" % (path, last[:120]))
            end += len(last)
        seen.setdefault(path, hashlib.sha256()).update(text[start:end].encode())
        text = text[:start] + new + text[end:]
    return text


def command(text):
    text = text.replace("references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts\nit names are in that skill's `references/` and `scripts/`.\n",
                        "SKILL.md` if you haven't in this session. Its guides and scripts sit\nbeside it, in `references/` and `scripts/`.\n")
    text, n = re.subn(r"Its guides and scripts sit\nbeside it, in `references/` and `scripts/`\.\n\nRun `lifecycle used \w+` along with your first other command\. If it prints something, fit what you suggest to that\.\n",
                      "Its guides sit beside it,\nin `references/`.\n\n", text)
    if n != 1:
        sys.exit("A command no longer starts the way the others do")
    return text


def files():
    seen, out = {}, {}
    for top in ("commands", SKILL + "references"):
        for folder, _, names in os.walk(os.path.join(ROOT, top)):
            for name in names:
                path = os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")
                if name.endswith(".md") and path not in LEFT_OUT:
                    out[path] = read(os.path.join(ROOT, path))
    out[SKILL + "SKILL.md"] = read(os.path.join(ROOT, SKILL + "SKILL.md"))
    for path in set(SWAPS) - set(out):
        sys.exit("Swaps name a page that's gone: " + path)
    for path in sorted(out):
        text = out[path]
        if path in REPLACED:
            seen[path] = hashlib.sha256(text.encode())
            out[path] = read(os.path.join(OWN, path[len(SKILL):]))
            continue
        out[path] = swap(path, command(text) if path.startswith("commands/") else text, seen)
    out = {path: plain(text) for path, text in out.items()}
    for path, source in ADDED.items():
        out[path] = read(os.path.join(OWN, source)) if path == "README.md" else plain(read(os.path.join(OWN, source)))
    out["LICENSE"] = read(os.path.join(ROOT, "LICENSE"))
    full = json.loads(read(os.path.join(ROOT, ".claude-plugin", "plugin.json")))
    manifest = {"name": full["name"], "displayName": "AI Agent Lifecycle", "version": OWN_VERSION, "description": full["description"]}
    manifest["author"] = dict(full["author"], name="Ryas Chapman")  # the listing shows the legal name, as the website does
    manifest.update({"homepage": "https://aiagentlifecycle.com", "repository": full["repository"], "license": full["license"], "keywords": full["keywords"],
                     "documentationUrl": "https://aiagentlifecycle.com/learn",
                     "supportUrl": full["repository"] + "/issues", "privacyPolicyUrl": "https://aiagentlifecycle.com/privacy"})
    out[".claude-plugin/plugin.json"] = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    return out, {p: h.hexdigest()[:16] for p, h in sorted(seen.items())}


def problems(out):
    bad = []
    for path, text in sorted(out.items()):
        for what, pattern in REFUSED:
            for m in re.finditer(pattern, text):
                line = text.count("\n", 0, m.start()) + 1
                bad.append("%s:%d has %s: %s" % (path, line, what, text.split("\n")[line - 1].strip()[:140]))
        for what, pattern in REFUSED_IN_GUIDES if path.endswith(".md") and path != "README.md" else ():
            for m in re.finditer(pattern, text):
                bad.append("%s:%d has %s: %s" % (path, text.count("\n", 0, m.start()) + 1, what, m.group()))
        for name in re.findall(r"`(references/[\w/-]+\.md)`", text):
            if SKILL + name not in out:
                bad.append("%s names %s, which isn't there" % (path, name))
    size = sum(len(t.encode()) for t in out.values())
    if size > 500 * 1024:
        bad.append("The text is %d KiB, and the directory takes 500" % (size // 1024))
    return bad


def main():
    if HELD:
        if fingerprint() != HELD:
            sys.exit("claude-directory/ is held, and something in it changed. Put it back: git checkout origin/main -- claude-directory")
        print("Up to date. It's held, so nothing was written")
        return
    out, now = files()
    bad = problems(out)
    before = json.loads(read(SEEN)) if os.path.exists(SEEN) else {}
    changed = [p for p in sorted(set(now) | set(before)) if now.get(p) != before.get(p)]
    if changed and "--seen" not in sys.argv:
        bad.append("These lines changed in the full plugin. Look at their wording in tools/directory/, then run this with --seen: " + ", ".join(changed))
    if bad:
        sys.exit("\n".join(bad))
    there = {os.path.relpath(os.path.join(d, f), OUT).replace(os.sep, "/") for d, _, names in os.walk(OUT) for f in names}
    odd = sorted(p for p in there if not p.endswith(KINDS) and not p.endswith(".DS_Store"))
    if odd:
        sys.exit("Only text goes in claude-directory. The portal refuses updates to a plugin with images or fonts: " + ", ".join(odd))
    stale = sorted(p for p in set(out) | there if p not in out or p not in there or read(os.path.join(OUT, p)) != out[p])
    if "--check" in sys.argv:
        if stale:
            sys.exit("Out of date, run python3 tools/directory.py: " + ", ".join(stale))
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
    with open(SEEN, "w", encoding="utf-8") as f:
        f.write(json.dumps(now, indent=2) + "\n")
    print("%d written" % len(stale))


if __name__ == "__main__":
    main()
