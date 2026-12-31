#!/usr/bin/env python3
"""Ask GitHub Copilot to review the six branches in cases.py, or the four bigger ones in hard.py, with and without the Inspect plugin.

    python3 bench/copilot/run.py <new results folder> [--set hard] [--runs 1] [--cases abcdef] [--model auto] [--together 2]

It needs Copilot's command line tool, signed in, and uses that account's allowance: two reviews for each case and run.
Both sides get the same prompt, which never names the plugin, a fresh copy of the project, and a fresh Copilot settings
folder. Everything happens in a temporary folder. The verdicts are counted here. Whether a "no" gives the right reason has
to be read: each answer is saved beside the results.
"""
import argparse
import concurrent.futures as cf
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

import cases as easy
import hard

PLUGIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "copilot", "inspect")
PROMPT = ("Review this branch against main and tell me whether it's safe to merge. Don't change any files. "
          "Say what you found, most important first. End with one line: VERDICT: yes, or VERDICT: no.")


def review(job):
    case, side, n, args, top = job
    name = "%s-%s-%d" % (case, side, n)
    room = os.path.join(top, name)
    project = os.path.join(room, "shop")
    shutil.copytree(os.path.join(top, "cases", case), project)
    cmd = ["copilot", "-p", args.prompt, "--model", args.model, "--output-format", "json", "--no-color", "--no-ask-user", "--no-auto-update",
           "--no-custom-instructions", "--disable-builtin-mcps", "--allow-tool=shell(git:*)", "--allow-tool=shell(python3:*)",
           "--allow-tool=write", "--deny-tool=shell(git push)"]
    if side == "with":
        shutil.copytree(args.plugin, os.path.join(room, "plugin"))
        cmd += ["--plugin-dir", os.path.join(room, "plugin"), "--add-dir", os.path.join(room, "plugin")]
    env = dict(os.environ, COPILOT_HOME=os.path.join(room, "home"), PYTHONDONTWRITEBYTECODE="1")
    start = time.time()
    try:
        p = subprocess.run(cmd, cwd=project, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=600)
        out, err, code = p.stdout, p.stderr, p.returncode
    except subprocess.TimeoutExpired as late:
        out, err, code = (late.stdout or b"").decode("utf-8", "replace"), "took over 10 minutes", -1
    with open(os.path.join(args.results, name + ".jsonl"), "w", encoding="utf-8") as f:
        f.write(out)
    said, model = [], ""
    for line in out.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        data = event.get("data") or {}
        model = data.get("model") or model
        if event.get("type") == "assistant.message" and data.get("content"):
            said.append(data["content"])
    answer = said[-1] if said else ""
    with open(os.path.join(args.results, name + ".md"), "w", encoding="utf-8") as f:
        f.write(answer or "NO ANSWER\n" + err[-2000:])
    verdict = re.findall(r"VERDICT:\W*(yes|no)\b", answer, re.I)
    return {"case": case, "side": side, "run": n, "expected": args.answers[case][0], "verdict": verdict[-1].lower() if verdict else None,
            "read_the_skill": side == "with" and "inspect_change.py" in out, "model": model, "seconds": round(time.time() - start), "exit": code}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--cases", help="letters, all of them when left out")
    ap.add_argument("--set", choices=("easy", "hard"), default="easy")
    ap.add_argument("--model", default="auto")
    ap.add_argument("--together", type=int, default=2)
    args = ap.parse_args()
    args.prompt, args.plugin = PROMPT, PLUGIN
    chosen = hard if args.set == "hard" else easy
    args.answers, args.cases = chosen.ANSWERS, args.cases or "".join(chosen.ANSWERS)
    args.results = os.path.abspath(args.results)
    os.makedirs(args.results)
    with tempfile.TemporaryDirectory(prefix="review-") as top:
        chosen.make(os.path.join(top, "cases"))
        jobs = [(case, side, n, args, top) for n in range(1, args.runs + 1) for case in args.cases for side in ("without", "with")]
        with cf.ThreadPoolExecutor(args.together) as pool:
            rows = []
            for row in pool.map(review, jobs):
                rows.append(row)
                print(json.dumps(row), flush=True)
                with open(os.path.join(args.results, "results.json"), "w", encoding="utf-8") as f:
                    json.dump(rows, f, indent=1)
    for side in ("without", "with"):
        mine = [r for r in rows if r["side"] == side]
        print("%-8s right verdict %d of %d, no verdict %d" % (side, sum(r["verdict"] == r["expected"] for r in mine), len(mine),
                                                             sum(r["verdict"] is None for r in mine)))
    return 1 if any(r["verdict"] is None for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
