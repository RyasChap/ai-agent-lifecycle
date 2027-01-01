#!/usr/bin/env python3
"""Writes the files other agents need from the ones Claude Code uses, so nothing is kept up by hand twice.

    python3 tools/package.py          write them
    python3 tools/package.py --check  fail if they are out of date
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REPO = "https://github.com/RyasChap/ai-agent-lifecycle"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def dump(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def files():
    claude = json.loads(read(".claude-plugin/plugin.json"))
    base = {k: claude[k] for k in ("name", "version", "description", "author")}
    more = {"homepage": REPO, "repository": REPO, "license": "MIT", "keywords": claude["keywords"]}
    out = {
        # The shared Agent Plugins format, read by Codex, GitHub Copilot CLI and others
        "plugin.json": dump({"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **base, **more}),
        ".codex-plugin/plugin.json": dump({**base, **more, "skills": "./skills/", "interface": {
            "displayName": "AI Agent Lifecycle", "shortDescription": "From first idea to after launch",
            "longDescription": claude["description"], "developerName": "RyasChap", "category": "Productivity",
            "capabilities": ["Interactive", "Read", "Write"],
            "defaultPrompt": ["Is this idea worth building?", "Ask the committee about this decision",
                              "Do a security review of this project"]}}),
        ".agents/plugins/marketplace.json": dump({
            "name": "ai-agent-lifecycle", "interface": {"displayName": "AI Agent Lifecycle"},
            "plugins": [{"name": "lifecycle", "version": claude["version"], "description": claude["description"],
                         "source": {"source": "local", "path": "./"},
                         "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": "Productivity"}]}),
        "gemini-extension.json": dump({k: base[k] for k in ("name", "version", "description")}),
    }
    for path in sorted(glob.glob(os.path.join(ROOT, "commands", "*.md"))):
        name = os.path.basename(path)[:-3]
        _, head, body = read("commands/%s.md" % name).split("---", 2)
        about = re.search(r'^description: "(.*)"$', head, re.M).group(1)
        body = body.split(", in one go.\n", 1)[1].strip().replace("$ARGUMENTS", "{{args}}")
        assert "'''" not in body and '"' not in about
        out["commands/lifecycle/%s.toml" % name] = (
            "description = \"%s\"\nprompt = '''\nRead `references/alone.md` in the ai-agent-lifecycle skill's folder and the guides you need below, and run `lifecycle used %s`, in one go.\n%s\n'''\n"
            % (about, name, body))
    return out


def main():
    stale = []
    for path, text in files().items():
        full = os.path.join(ROOT, path)
        if not os.path.exists(full) or read(path) != text:
            stale.append(path)
            if "--check" not in sys.argv:
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, "w", encoding="utf-8") as f:
                    f.write(text)
    if "--check" in sys.argv and stale:
        sys.exit("Out of date, run python3 tools/package.py: " + ", ".join(stale))
    print("%d written" % len(stale) if "--check" not in sys.argv else "Up to date")


if __name__ == "__main__":
    main()
