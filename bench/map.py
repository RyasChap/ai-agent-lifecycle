#!/usr/bin/env python3
"""Is a feature map worth keeping? Asked of real history, without a model.

    git clone https://gitlab.com/mailman/postorius.git /tmp/postorius
    python3 bench/map.py /tmp/postorius

The maps are in maps.json. Each was written against an older commit, then tried on the 200 commits that came after it:
how often would the map have needed an edit, and does it point from one changed file to the others?
Reads the repositories only. It never runs their code.
"""
import fnmatch
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("lc", os.path.join(HERE, "../skills/ai-agent-lifecycle/scripts/lifecycle.py"))
sys.dont_write_bytecode = True
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)


def compile_all(patterns):
    """The same meaning as lc.covers, fast enough for thousands of lookups."""
    parts = [r"%s(/.*)?\Z" % re.escape(g.rstrip("/")) for g in patterns] + [fnmatch.translate(g.replace("[", "[[]")) for g in patterns]
    return re.compile("|".join("(?:%s)" % p for p in parts)) if parts else re.compile(r"(?!)")


def main():
    with open(os.path.join(HERE, "maps.json"), encoding="utf-8") as f:
        maps = json.load(f)
    print("| Project | Features | Commits | Map needed an edit | Starts tried | Other files found by the map | by the same folder | Files the map points to | the folder |")
    print("|---|---|---|---|---|---|---|---|---|")
    for repo in sys.argv[1:]:
        name = os.path.basename(repo.rstrip("/"))
        os.chdir(repo)
        d = maps[name]
        m = {s: dict(f, slug=s, owns=[], uses=[]) for s, f in d["features"].items()}
        where = {s: compile_all(f["code"] + f["tests"]) for s, f in m.items()}
        code = {s: compile_all(f["code"]) for s, f in m.items()}
        near = {s: {s} | {o for o in m if o != s and m[o]["status"] != "shared" and m[s]["status"] != "shared" and lc.linked(m, m[s], m[o])}
                for s in m}
        files = set(lc.project_files(d["from"]))
        commits = lc.git("log", "--no-merges", "--reverse", "--format=%H", "%s..%s" % (d["from"], d["to"])).split("\n")
        edits = starts = 0
        score = {"map": [0, 0], "folder": [0, 0]}
        for c in commits:
            rows = [r.split("\t", 1) for r in lc.git("diff-tree", "-r", "--no-commit-id", "--no-renames", "--name-status", c).split("\n") if r]
            new = {p for s, p in rows if s == "A"}
            gone = {p for s, p in rows if s == "D"}
            after = (files | new) - gone
            loose = [p for p in new if lc.is_code(p, {}) and not any(x.match(p) for x in code.values())]
            dead = [g for f in m.values() for g in f["code"] + f["tests"]
                    if any(lc.covers([g], p) for p in gone) and not any(lc.covers([g], p) for p in after)]
            edits += bool(loose or dead)
            both = [p for _, p in rows if p in files and (lc.is_code(p, {}) or lc.is_test(p, {}))]
            if 1 < len(both) <= 30:
                for p in both:
                    rest = set(both) - {p}
                    hit = {n for s in m if where[s].match(p) for n in near[s]}
                    guess = {"map": {q for q in files if any(where[n].match(q) for n in hit)} - {p},
                             "folder": {q for q in files if os.path.dirname(q) == os.path.dirname(p)} - {p}}
                    starts += 1
                    for k, g in guess.items():
                        score[k][0] += len(rest & g) / len(rest)
                        score[k][1] += len(g) / len(files)
            files = after
        pc = lambda k, i: "%.0f%%" % (100 * score[k][i] / max(starts, 1))
        print("| %s | %d | %d | %d | %d | %s | %s | %s | %s |" % (name, len(m), len(commits), edits, starts, pc("map", 0), pc("folder", 0),
                                                                  pc("map", 1), pc("folder", 1)), flush=True)


if __name__ == "__main__":
    main()
