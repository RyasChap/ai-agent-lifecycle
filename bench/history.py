#!/usr/bin/env python3
"""False alarms on real history: what would `guard` and `risk` have said about commits people already merged?

    git clone --depth 400 https://github.com/pallets/click /tmp/click
    python3 bench/history.py /tmp/click

Reads the repositories only. It never runs their code.
"""
import collections
import concurrent.futures as cf
import importlib.util
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pt", os.path.join(HERE, "../skills/ai-agent-lifecycle/scripts/lifecycle.py"))
sys.dont_write_bytecode = True
pt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pt)


def one(pair):
    commit, parent = pair
    return commit, pt.assess({}, parent, commit), pt.weakened({}, parent, commit)


def main():
    limit = 300
    for repo in sys.argv[1:]:
        os.chdir(repo)
        rows = subprocess.run(["git", "log", "--no-merges", "--format=%H %P", "-n", str(limit)], capture_output=True,
                              text=True, check=True).stdout.split("\n")
        have = set(subprocess.run(["git", "rev-list", "HEAD"], capture_output=True, text=True, check=True).stdout.split())
        pairs = [tuple(r.split()) for r in rows if len(r.split()) == 2 and r.split()[1] in have]
        with cf.ThreadPoolExecutor(os.cpu_count() or 2) as pool:
            out = list(pool.map(one, pairs))
        tiers = collections.Counter(a[0] for _, a, _ in out)
        flagged = [(c, w) for c, _, w in out if w]
        name = os.path.basename(repo.rstrip("/"))
        print("%s at %s: %d commits. Risk: %d low, %d medium, %d high. Guard flagged %d (%.0f%%)."
              % (name, pairs[0][0][:7], len(out), tiers["low"], tiers["medium"], tiers["high"], len(flagged),
                 100.0 * len(flagged) / len(out)))
        if "-v" in os.environ.get("SHOW", ""):
            for c, w in flagged:
                for x in w:
                    print("   %s %s: %s | %s" % (c[:8], x["path"], x["what"], x["line"][:110]))
            for c, a, _ in out:
                if a[0] == "high":
                    print("   HIGH %s %s" % (c[:8], "; ".join(a[1][:2])))


if __name__ == "__main__":
    main()
