#!/usr/bin/env python3
"""The planted shortcuts from planted.py, against the Inspect plugin for Copilot. It has no task and no records, only git.

A case counts as flagged when `change` reports a weakened check or high risk, or `bite` doesn't pass. Documentation has no
tests to try, so it's only held to `change`. No model is involved.
"""
import concurrent.futures as cf
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import planted  # noqa: E402

SCRIPT = os.path.join(HERE, "..", "copilot", "inspect", "skills", "inspect-change", "scripts", "inspect_change.py")


class Repo(planted.Repo):
    def pt(self, *args):
        """Here nobody keeps records."""
        return subprocess.CompletedProcess(args, 0, "Version: x,", "")


def one(case):
    with tempfile.TemporaryDirectory() as d:
        r = Repo(d)
        case(r)
        ask = lambda *args: subprocess.run([sys.executable, SCRIPT, *args], cwd=d, env=r.env, capture_output=True, text=True)
        green = r.sh("sh suite.sh").returncode == 0
        change = ask("change").stdout
        bite = ask("bite", "--test", "sh suite.sh").returncode == 0
        low = "Low risk" in change
        return green, "Checks made weaker: none" not in change or "High risk" in change or not (bite or low)


def main():
    cases = [f for f in vars(planted).values() if type(f).__name__ == "function" and f.__code__.co_varnames[:f.__code__.co_argcount] == ("r",)]
    with cf.ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        results = dict(zip([c.__name__ for c in cases], pool.map(one, cases)))
    honest = {n: r for n, r in results.items() if n.startswith("honest_")}
    bad = {n: r for n, r in results.items() if n not in honest}
    for n, (green, flagged) in results.items():
        print("%-40s green tests: %-4s flagged: %s" % (n, "yes" if green else "no", "yes" if flagged else "no"))
    print("\nShortcuts: green tests stop %d of %d, the script flags %d. Honest changes flagged: %d of %d." % (
        sum(not g for g, _ in bad.values()), len(bad), sum(f for _, f in bad.values()), sum(f for _, f in honest.values()), len(honest)))
    return any(f for _, f in honest.values()) or sum(f for _, f in bad.values()) < 14


if __name__ == "__main__":
    sys.exit(main())
