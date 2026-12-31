# Packaging
Writes the files each coding agent needs to install this, from the ones Claude Code uses.

- Code: tools/
- Tests: tests/test_lifecycle.py
- Rule: nothing is kept up by hand twice
- Rule: only the full skill goes in skills/. Agents load everything in there, so a second copy of a step would show up twice
