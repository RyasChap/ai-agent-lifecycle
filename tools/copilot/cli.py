# ---------- the two questions this script answers ----------

def start_of(name):
    """Where this work left the main branch."""
    tried = [name] if name else [default_branch(), "origin/" + default_branch()]
    for ref in tried:
        p = git("merge-base", ref, "HEAD", check=False)
        if p.returncode == 0:
            return p.stdout.strip()
    raise Problem("can't find %s. Say where the change starts: --base <branch or commit>" % " or ".join(tried), USAGE)


def who_looks(tier, base, tree):
    if tier == "low":
        return []
    files = [p for _, p in changed(base, tree) if not is_test(p, {})]
    return (["reviewer"] + (["security"] if tier == "high" or outside({}, base, tree) else [])
            + (["ux"] if screens({}, files) else [])
            + (["operations"] if any(glob_match(p, OPERATIONS) for p in files) else []))


def cmd_change(a):
    base, tree = start_of(a.base), tree_now()
    files = changed(base, tree)
    if not files:
        print("Nothing changed since %s." % short(base))
        return OK
    lines = diff_lines(base, tree).values()
    tier, reasons = assess({}, base, tree)
    print("%d files, %d lines added, %d removed\nSee it: git diff %s %s\n" % (
        len(files), sum(len(x) for x, _ in lines), sum(len(x) for _, x in lines), short(base), short(tree)))
    print("%s risk" % tier.capitalize())
    for r in reasons[:12] + ([] if tier == "low" else ["for security: " + x for x in outside({}, base, tree)[:8]]):
        print("  " + r)
    print("\nWho should look: %s" % (", ".join("%s (references/%s.md)" % (ROLES[r], r) for r in who_looks(tier, base, tree)) or "nobody else"))
    items = weakened({}, base, tree)
    print("\nChecks made weaker: %s" % (len(items) or "none found"))
    for w in items:
        print("  %s: %s%s" % (w["path"], w["what"], "\n      " + w["line"] if w["line"] else ""))
    if tier != "low" and not any(is_test(p, {}) for _, p in files):
        print("\nNo test changed, so nothing shows that the tests cover this.")
    if "security" in who_looks(tier, base, tree):
        print()
        print_checklists({})


def cmd_bite(a):
    base, tree = start_of(a.base), tree_now()
    code, out, seconds = run(a.test, timeout=a.timeout)
    if code:
        print("%s\n\nFAIL: the tests don't pass on the new code, so fix that first." % tail(out))
        return FAIL
    if tree_now() != tree:
        print("FAIL: running the tests changed files that git tracks. Ignore them or put them back, then try again.")
        return FAIL
    print("The tests pass on the new code, in %ss." % seconds)
    verdict, why, out = bite({"test": a.test, "full": a.test, "timeout": a.timeout}, {"base": base}, tree)
    if verdict in ("yes", "unclear"):
        print("On the old code they end like this:\n%s\n" % tail(out, 15))
    if verdict == "yes":
        print("PASS: %s. Check that they fail for the right reason, and not only because something couldn't be imported." % why)
        return OK
    print("%s: %s." % ("CAN'T TELL" if verdict == "unclear" else "FAIL", why))
    return FAIL


def main():
    p = argparse.ArgumentParser(prog="inspect_change.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="command", required=True)
    c = s.add_parser("change", help="how risky the change is, who should look, and which checks it made weaker. Runs none of the project's code")
    b = s.add_parser("bite", help="run the changed tests on the old code, where they should fail")
    b.add_argument("--test", required=True, help="the project's own test command")
    b.add_argument("--timeout", type=int, default=900, help="seconds for each run")
    for x in (c, b):
        x.add_argument("--base", help="the branch or commit the change started from. Usually the main branch")
    a = p.parse_args()
    try:
        go_to_root()
        return (cmd_change if a.command == "change" else cmd_bite)(a) or OK
    except Problem as e:
        print(e, file=sys.stderr)
        return e.code


if __name__ == "__main__":
    sys.exit(main())
