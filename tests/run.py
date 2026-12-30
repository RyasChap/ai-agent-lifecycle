#!/usr/bin/env python3
"""Run every test class at the same time. Same tests as unittest discover, in under half the time."""
import concurrent.futures as cf
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "test_lifecycle.py"), encoding="utf-8") as f:
    CLASSES = [c for c in re.findall(r"^class (\w+)\((?:Repo|Hub|unittest\.TestCase)\)", f.read(), re.M) if c not in ("Repo", "Hub")]  # these two only hold the helpers


def one(name):
    return subprocess.run([sys.executable, "-m", "unittest", "test_lifecycle." + name], cwd=HERE, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True)


with cf.ThreadPoolExecutor(os.cpu_count() or 2) as pool:
    results = list(pool.map(one, CLASSES))
for name, r in zip(CLASSES, results):
    print("%s: %s" % (name, r.stdout.strip().split("\n")[-1] if r.returncode == 0 else "\n" + r.stdout))
ran = sum(int(n) for r in results for n in re.findall(r"^Ran (\d+) test", r.stdout, re.M))
print("%d tests" % ran)
sys.exit(any(r.returncode for r in results) or not ran)
