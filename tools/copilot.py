#!/usr/bin/env python3
"""Make the Inspect plugin for GitHub Copilot's marketplace from the full plugin.

    python3 tools/copilot.py            write copilot/inspect/
    python3 tools/copilot.py --check    only say whether it's up to date

Its own words are in tools/copilot/. The guides come from the full plugin, with the few swaps below, and the script is
cut out of lifecycle.py: only what cli.py uses, so there is nothing in it that the plugin doesn't need.
"""
import ast
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWN = os.path.join(ROOT, "tools", "copilot")
SOURCE = os.path.join(ROOT, "skills", "ai-agent-lifecycle")
OUT = os.path.join(ROOT, "copilot", "inspect")
SKILL = "skills/inspect-change/"
GUIDES = ["reviewer.md", "security.md", "attack.md", "ux.md", "operations.md", "accessibility.md", "halfway.md",
          "checks/ai.md", "checks/data.md", "checks/local.md", "checks/secrets.md", "checks/web.md"]
ABOUT = '''#!/usr/bin/env python3
"""Two questions about a finished change, answered from git.

  change   how risky is it, who should look, and which checks did it make weaker?
  bite     do the changed tests fail on the old code, as they should?

Standard library only, Python 3.9+. Uses no network. Made from AI Agent Lifecycle's script by tools/copilot.py.
"""
'''
# (page, words in the full plugin, words here). Each has to be found exactly once.
SWAPS = [
    ("reviewer.md", "say so in your notes. The builder then runs `lifecycle risk --ask security`.", "say so in your notes, and go through `references/security.md` too."),
    ("reviewer.md", "If the owner's choices are listed above, does it go against one?", "Does it go against a choice the owner already made?"),
    ("security.md", "Then go through the checklists named with this review, or run `lifecycle checklists` to see which fit.", "Then go through the checklists that `inspect_change.py change` named."),
    ("attack.md", "data or an AI model that can act, and for `references/security-project.md`. A change", "data or an AI model that can act. A change"),
    ("ux.md", "with Playwright if it's in a browser (`references/testing.md`).", "with Playwright if it's in a browser and the project has it."),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def script():
    """The parts of lifecycle.py that cli.py uses, in their old order, with the comment above each."""
    text, cli = read(os.path.join(SOURCE, "scripts", "lifecycle.py")), read(os.path.join(OWN, "cli.py"))
    tree, own = ast.parse(text), {n.name for n in ast.parse(cli).body if isinstance(n, ast.FunctionDef)}
    parts = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            parts[node.name] = node
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                for name in ast.walk(target):
                    if isinstance(name, ast.Name):
                        parts[name.id] = node

    def used(node):
        """Names it reads from outside itself. A local that shares a name with a function isn't a use of it."""
        found = set()
        for top in node.body if isinstance(node, ast.Module) else [node]:
            names = [n for n in ast.walk(top) if isinstance(n, ast.Name)]
            local = {a.arg for a in ast.walk(top) if isinstance(a, ast.arg)}
            if isinstance(top, ast.FunctionDef):
                local |= {n.id for n in names if isinstance(n.ctx, ast.Store)}
            found |= {n.id for n in names if isinstance(n.ctx, ast.Load)} - local
        return found - own

    need, todo = set(), used(ast.parse(cli))
    while todo:
        name = todo.pop()
        if name in parts and name not in need:
            need.add(name)
            todo |= used(parts[name]) - need
    rows, out = text.split("\n"), []
    for node in sorted({id(parts[n]): parts[n] for n in need}.values(), key=lambda n: n.lineno):
        first = node.lineno - 1
        while rows[first - 1].startswith("# ") and not rows[first - 1].startswith("# ---"):
            first -= 1
        block = "\n".join(rows[first:node.end_lineno])
        out.append(("\n\n%s\n" if isinstance(node, (ast.FunctionDef, ast.ClassDef)) else "%s") % block)
    body = "\n".join(out) + "\n\n" + cli
    names = {n.id for n in ast.walk(ast.parse(body)) if isinstance(n, ast.Name)}
    imports = [n.names[0].name for n in tree.body if isinstance(n, ast.Import)]
    return ABOUT + "".join("import %s\n" % i for i in imports if i in names) + "\n" + re.sub(r"\n{4,}", "\n\n\n", body)


def files():
    out = {"README.md": read(os.path.join(OWN, "README.md")), "LICENSE": read(os.path.join(ROOT, "LICENSE")),
           SKILL + "SKILL.md": read(os.path.join(OWN, "SKILL.md")), SKILL + "scripts/inspect_change.py": script()}
    for name in GUIDES:
        out[SKILL + "references/" + name] = read(os.path.join(SOURCE, "references", name))
    for name, old, new in SWAPS:
        path = SKILL + "references/" + name
        if out[path].count(old) != 1:
            sys.exit("%s no longer has these words once: %s" % (name, old))
        out[path] = out[path].replace(old, new)
    path = SKILL + "references/attack.md"
    out[path] = out[path].split("\n## A tool for the whole job")[0]  # an outside, paid tool
    path = SKILL + "references/accessibility.md"
    text = out[path]
    start, end = text.index("1. **A tool, on every main screen,**"), text.index("2. **Only the keyboard.**")
    out[path] = text[:start] + ("1. **A tool, on every main screen,** with its windows, menus and errors open, in light and dark. Use the one the project has, such as `@axe-core/playwright` in a "
                                "browser test, Xcode's Accessibility Inspector, or Accessibility Scanner on Android.\n"
                                "   It finds only part of the problems, so no errors doesn't mean it works.\n") + text[end:]
    out["plugin.json"] = json.dumps(dict(json.loads(read(os.path.join(OWN, "plugin.json")))), indent=2, ensure_ascii=False) + "\n"
    for path, text in out.items():
        for name in re.findall(r"`(references/[\w/-]+\.md)`", text):
            if SKILL + name not in out:
                sys.exit("%s names %s, which isn't in the plugin" % (path, name))
        if path.endswith(".md") and re.search(r"`lifecycle |/lifecycle:", text):
            sys.exit("%s still talks about the full plugin's commands" % path)
    return out


def main():
    out = files()
    there = {os.path.relpath(os.path.join(d, n), OUT).replace(os.sep, "/") for d, _, names in os.walk(OUT) for n in names if "__pycache__" not in d}
    same = there == set(out) and all(read(os.path.join(OUT, p)) == t for p, t in out.items())
    if "--check" in sys.argv:
        sys.exit(0 if same else "copilot/inspect is out of date. Run: python3 tools/copilot.py")
    shutil.rmtree(OUT, ignore_errors=True)
    for path, text in out.items():
        full = os.path.join(OUT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print("%s: %d files" % (os.path.relpath(OUT, ROOT), len(out)))


if __name__ == "__main__":
    main()
