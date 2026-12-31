#!/usr/bin/env python3
"""Two questions about a finished change, answered from git.

  change   how risky is it, who should look, and which checks did it make weaker?
  bite     do the changed tests fail on the old code, as they should?

Standard library only, Python 3.9+. Uses no network. Made from AI Agent Lifecycle's script by tools/copilot.py.
"""
import argparse
import contextlib
import fnmatch
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

CONFIG = ".ai-agent-lifecycle/config.json"
DECISIONS = ".ai-agent-lifecycle/decisions.md"
PLAN = ".ai-agent-lifecycle/plan.md"
RELEASES = ".ai-agent-lifecycle/releases.md"
RESEARCH = ".ai-agent-lifecycle/research"
THREATS = ".ai-agent-lifecycle/threats.md"
SPEC = ".ai-agent-lifecycle/spec.md"
BOARD = ".ai-agent-lifecycle/board.json"
SPRINTS = ".ai-agent-lifecycle/sprints.json"
MAP = ".ai-agent-lifecycle/map"  # one file per feature, so two branches rarely edit the same one
LATER = ".ai-agent-lifecycle/later.md"
NOTES = (LATER, DECISIONS, PLAN, RELEASES, RESEARCH, THREATS, SPEC, MAP, BOARD, SPRINTS)  # writing these never makes a proof stale
SCREENS = [
    "*.tsx", "*.jsx", "*.vue", "*.svelte", "*.html", "*.css", "*.scss", "*.storyboard", "*.xib", "*.xaml", "*.qml",
    "*View.swift", "*Screen.swift", "*Window.swift", "*Screen.kt", "*/res/layout*/*.xml", "*.erb", "*.blade.php", "*.liquid", "*.cmp", "*.page",
]
ROLES = {"reviewer": "senior developer", "security": "senior security engineer", "ux": "senior product designer",
         "operations": "senior operations engineer", "support": "senior customer support lead"}
OPERATIONS = ["**/migrations/**", "migrations/**", "*.sql", ".github/workflows/**", "Dockerfile", "**/Dockerfile", "*.tf",
              "docker-compose*.yml", "**/k8s/**", "**/helm/**", "fly.toml", "vercel.json", "netlify.toml", "Procfile"]
OK, FAIL, USAGE, STOP = 0, 1, 2, 3
DEFAULT_TEST_PATHS = [
    "test/**", "tests/**", "**/test/**", "**/tests/**", "**/__tests__/**", "spec/**", "**/spec/**",
    "**/*Tests/**", "test_*.py", "**/test_*.py", "**/*_test.py", "**/*_test.go", "**/*.test.*",
    "**/*.spec.*", "*.test.*", "*.spec.*", "*_test.py", "*_test.go", "**/*_spec.rb", "**/*Test.java",
    "**/*Test.kt", "test.*", "**/test.*",
    "*Test.cls", "*Tests.cls", "*Test.cls-meta.xml", "*Tests.cls-meta.xml", "**/testSuites/**",  # Salesforce
]
DEFAULT_LOW = ["**/*.md", "*.md", "*.txt", "*.rst", "docs/**", "LICENSE*", "**/*.svg", "**/*.png", "**/*.jpg"]
DEFAULT_HIGH = [
    "**/migrations/**", "migrations/**", "*.sql", ".github/workflows/**", "Dockerfile", "**/Dockerfile",
    "*.entitlements", "*.tf", "requirements*.txt", "**/requirements*.txt", "Cargo.toml", "**/Cargo.toml", "go.mod", "**/go.mod",
    "Gemfile", "**/Gemfile", "Package.swift", "**/Package.swift",
    # Salesforce: who may see and do what, and what gets deleted
    "**/permissionsets/**", "**/permissionsetgroups/**", "**/profiles/**", "**/sharingRules/**", "**/roles/**", "**/connectedApps/**",
    "**/namedCredentials/**", "*destructiveChanges*.xml",
    # What an agent is allowed to run or connect to
    ".mcp.json", "**/.mcp.json", "**/mcp.json", "mcp.json", ".claude/settings*.json", "**/hooks/hooks.json", "hooks/hooks.json",
]
# Text that agents obey. It ends in .md, but it isn't documentation.
AGENT_TEXT = ["CLAUDE.md", "**/CLAUDE.md", "REVIEW.md", "**/REVIEW.md", "AGENTS.md", "**/AGENTS.md", "GEMINI.md", "**/GEMINI.md", "SKILL.md", "**/SKILL.md",
              ".claude/**", ".cursor/**", ".cursorrules", ".codex/**", ".gemini/**", ".github/copilot-instructions.md"]
LOCKFILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock", "Cargo.lock", "poetry.lock", "uv.lock", "Gemfile.lock",
             "go.sum", "Package.resolved", "composer.lock"}
# Added lines where outside data often does harm. They bring in the security engineer without needing the owner's yes.
# Lines that keep people out or keep bad input out. Losing one is as risky as adding a hole.
GUARDS = re.compile(
    r"(?i)(permission|unauthori[sz]ed|forbidden|\bis_?(admin|owner|staff|authenticated)\b|(login|auth|role|admin)_?required|require_?(login|auth|role|admin|user)"
    r"|\bauthori[sz]e|\bcan_?access|current_?user|csrf|sanitiz|\bescape(_?html)?\(|\bvalidat(e|or|ion)|rate_?limit|\bwith sharing\b|USER_MODE|stripInaccessible|verify_|\b40[13]\b|foreign_keys\s*=\s*on)")
OUTSIDE = [
    ("builds a query from text", r"""(?i)(["'`]\s*(select|insert|update|delete)\b[^"'`]*["'`]\s*(\+|%|\.format)|f["']+\s*(select|insert|update|delete)\b.*\{|`\s*(select|insert|update|delete)\b.*\$\{)"""),
    ("queries a NoSQL database", r"(\.(findOne\w*|find_one\w*|updateOne|update_one|updateMany|update_many|deleteOne|delete_one|deleteMany|delete_many|aggregate)\(|\.find\([^)]*(req(uest)?\.|\bbody\b|get_json)|\$where)"),
    ("builds a Salesforce query while it runs", r"(?i)\bDatabase\.(query|countQuery|getQueryLocator)\(\s*(?!\[)"),
    ("can be called from outside Salesforce or from a page", r"(?i)@(AuraEnabled|RestResource|InvocableMethod|RemoteAction)\b"),
    ("fetches an address that may come from outside", r"(\b(requests|httpx|axios)\.(get|post|put|request)\(\s*(?![\s\"'])|\burlopen\(\s*(?![\s\"']))"),
    ("is open or talkative in a way meant for testing", r"(\bdebug\s*=\s*True\b|['\"]0\.0\.0\.0['\"]|['\"]/tmp/)"),
    ("sends people to an address from outside", r"\bredirect\([^)'\"]*(req(uest)?\.|args|params|query|next)"),
    ("writes HTML in the page", r"(insertAdjacentHTML|document\.write\(|v-html|mark_safe|\|\s*safe\b|outerHTML\s*=)"),
    ("changes how records are linked", r"(?i)(foreign_keys|\bREFERENCES\s+\w+|ON\s+DELETE|DISABLE\s+ROW\s+LEVEL)"),
    ("hashes or makes up something that may protect an account", r"(hashlib\.(md5|sha1|sha256)\(|createHash\(|Insecure\.(MD5|SHA1)|localStorage\.setItem\([^)]*(?i:token|jwt|session))"),
    ("unpacks an archive", r"(extractall\(|\.extract\(|unpack_archive|\bunzip\b|ZipInputStream|unzipItem|decompress\()"),
    ("hands out people's data as a file", r"""(?i)(content-disposition|["']text/csv)"""),
    ("runs another program", r"(subprocess\.|\bexecFile\(|\bspawn\(|Runtime\.getRuntime|\bProcess\(\)|exec\.Command)"),
    ("takes input from a request", r"(\breq(uest)?\.(args|form|files|query|params|body|json|GET|POST|FILES)\b|@app\.(route|get|post|put|delete)|\b(app|router)\.(get|post|put|patch|delete)\()"),
    ("opens a door to other sites", r"(?i)(access-control-allow-origin|allow_origins|csrf_exempt|verify\s*=\s*False|rejectUnauthorized\s*:\s*false|NSAllowsArbitraryLoads)"),
]
# Files that should never be committed, whatever they hold. Examples such as .env.example are fine.
SECRET_FILES = re.compile(r"(^|/)(\.env(\.(?!example$|sample$|template$|dist$)[\w.-]+)?|id_(rsa|dsa|ecdsa|ed25519)|[^/]+\.(pem|p12|pfx|p8|jks|keystore)"
                          r"|\.netrc|\.pgpass|credentials\.json|service-account[^/]*\.json)$")
SECRET_TEXT = re.compile(r"(-----BEGIN [A-Z ]*PRIVATE KEY-----|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{36,}|\bsk_live_[A-Za-z0-9]{16,}"
                         r"|\bxox[abprs]-[A-Za-z0-9-]{20,}|\bAIza[0-9A-Za-z_-]{35}\b|\bsk-ant-[A-Za-z0-9_-]{20,})")
# Which security checklists fit. "secrets" always does. Matched against the project's own code, never its tests.
IMPORTS = r"^\s*(import\b|from\b|use\b|using\b|require\b|(const|let|var)\b.*require\(|export\b.*\bfrom\b|#include\b|(\w+\s+)?\"(?=[\w./-]+\"\s*$))"
NATIVE = (".swift", ".m", ".mm", ".kt")
WEB_IMPORTS = (IMPORTS + r".*\b(flask|django|fastapi|starlette|aiohttp|express|koa|fastify|hono|next|react-dom|vue|svelte|net/http|axum|actix_web|"
               r"springframework|sinatra|rails|http\.server)\b")
CHECKS = {
    "web": (WEB_IMPORTS +
            r"|^\s*(<!doctype html|<html|<\?php)|^class \w+ < Application(Controller|Record)|^\s*(const|let|var)?.*= http\.createServer\("),
    "data": (IMPORTS + r".*\b(sqlite3?|better-sqlite3|psycopg2?|asyncpg|sqlalchemy|django\.db|pymongo|motor|mongoose|mongodb|prisma|drizzle-orm|knex|sequelize|"
             r"typeorm|supabase(-js)?|firestore|firebase|GRDB|CoreData|SwiftData|database/sql|java\.sql|mysql2?|pg|redis|sqlx|diesel)\b"
             r"|^\s*CREATE\s+TABLE\b|^class \w+ < ApplicationRecord"),
    "local": (IMPORTS + r".*\b(AppKit|UIKit|SwiftUI|argparse|click|typer|commander|yargs|clap|cobra|electron|tauri|android\.app|flag)\b"
              r"|^#!|\b(sys\.argv|process\.argv|CommandLine\.arguments|os\.Args)\b"),
    "ai": IMPORTS + r".*\b(openai|anthropic|@anthropic-ai/sdk|langchain\w*|llama_index|litellm|google\.genai|@google/genai|FoundationModels)\b",
}
# Whole words in a path, so "auth/login.py" counts and "authors.py" doesn't.
HIGH_WORDS = set("""auth oauth authentication authorization login logout session sessions password passwords secret
secrets token tokens credential credentials crypto encryption payment payments billing checkout refund refunds invoice
permission permissions acl rbac""".split())
# Added lines that make a change high risk whatever the file is called.
RISKY_LINES = [
    ("deletes files", r"\b(shutil\.rmtree|os\.remove|os\.unlink|fs\.(rm|unlink)(Sync)?|removeItem\((at|atPath):|rimraf|rm -r)"),
    ("runs a shell or builds code from text", r"(\beval\(|(?<![\w.])exec\(|shell\s*=\s*True|child_process|os\.system\(|new Function\()"),
    ("changes or deletes stored data", r"\b(DROP\s+TABLE|TRUNCATE\s|DELETE\s+FROM|ALTER\s+TABLE)\b"),
    ("signs people in or handles their password", r"(\b(check_password|generate_password_hash|bcrypt|argon2|login_user)\b|\bjwt\.(sign|verify|encode|decode)\(|\b(def|function|func|fn) (login|log_in|logIn|sign_in|signIn|authenticate)\b)"),
    ("ignores the user's own access in Salesforce", r"(?i)(\bwithout\s+sharing\b|\bSYSTEM_MODE\b)"),
    ("loads untrusted data unsafely", r"(pickle\.loads?\(|yaml\.load\(|unserialize\(|dangerouslySetInnerHTML|innerHTML\s*=)"),
    ("handles secrets or signatures", r"(?i)\b(api[_-]?key|client[_-]?secret|private[_-]?key|hmac|verify_signature)\b"),
]
SKIP = re.compile(
    r"(@pytest\.mark\.(skip|xfail)|pytest\.skip\(|@unittest\.(skip|expectedFailure)|\bself\.skipTest\(|"
    r"\b(it|test|describe|context)\.(skip|only|todo|fixme|fail)\b|\bx(it|test|describe)\(|\bf(it|describe)\(|\bt\.Skip(Now|f)?\(|"
    r"#\[ignore|XCTSkip|\.disabled\(|@Disabled\b|@Ignore\b)")
SILENCE = re.compile(
    r"(eslint-disable|@ts-ignore|@ts-nocheck|#\s*type:\s*ignore|#\s*noqa|swiftlint:disable|#\[allow\(|nolint|\bNOPMD\b|@(?i:SuppressWarnings)|"
    r"#\s*pragma:\s*no cover|istanbul ignore)")
ASSERT = re.compile(r"(\bassert\w*\b|\bAssert\.\w+\(|\bexpect\(|\bshould\b|XCTAssert|#expect|\bt\.(Error|Fatal)f?\()")
IMPORT = re.compile(r"(^\s*(import|from|use|using|@testable)\b|\brequire\()")
TESTDEF = re.compile(
    r"^\s*((async\s+)?def\s+test_?\w*|(it|test)(\.each\([^)]*\))?\(|func\s+(Test|test)\w*|#\[test\]|@Test\b|@(?i:isTest)\b|.*\b(?i:testMethod)\b)")
SWALLOW = re.compile(r"(\|\|\s*(true|:|exit 0)\b|continue-on-error:\s*true|--passWithNoTests|--no-verify)")


class Problem(Exception):
    def __init__(self, message, code=FAIL):
        super().__init__(message)
        self.code = code


def git(*args, env=None, check=True, cwd=None):
    full = dict(os.environ, **(env or {}))
    p = subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True, text=True,
                       errors="replace", env=full, cwd=cwd)
    if check and p.returncode:
        raise Problem("git %s failed: %s" % (args[0], p.stderr.strip() or p.stdout.strip()))
    return p.stdout.strip("\n") if check else p


def go_to_root():
    p = git("rev-parse", "--show-toplevel", check=False)
    if p.returncode:
        raise Problem("not inside a git repository", USAGE)
    os.chdir(p.stdout.strip())


def state_dir():
    d = os.path.join(git("rev-parse", "--absolute-git-dir"), "ai-agent-lifecycle")
    os.makedirs(d, exist_ok=True)
    return d


def tree_now():
    """The git tree of everything on disk that git would track, committed or not.

    Built in a scratch index, so staging is untouched. Committing the same bytes gives the same
    tree, so a proof made before the commit still holds after it.
    """
    index = os.path.join(state_dir(), "index.%d" % os.getpid())
    env = {"GIT_INDEX_FILE": index}
    try:
        real = git("rev-parse", "--git-path", "index")
        if os.path.exists(real):
            shutil.copy2(real, index)
        git("add", "-A", ".", env=env)
        git("rm", "-r", "-q", "--cached", "--ignore-unmatch", "--", *NOTES, env=env)
        return git("write-tree", env=env)
    finally:
        for leftover in (index, index + ".lock"):
            with contextlib.suppress(FileNotFoundError):
                os.remove(leftover)


def default_branch():
    p = git("symbolic-ref", "--short", "refs/remotes/origin/HEAD", check=False)
    if p.returncode == 0:
        return p.stdout.strip().split("/", 1)[1]
    for name in ("main", "master"):
        if git("rev-parse", "-q", "--verify", name, check=False).returncode == 0:
            return name
    return "main"


def changed(base, tree):
    """[(status, path)] between two trees. Renames are split so a moved test still counts."""
    out = git("diff", "--no-renames", "--name-status", "-z", base, tree)
    parts = [p for p in out.split("\0") if p]
    return [(s, p) for s, p in zip(parts[::2], parts[1::2]) if p not in NOTES and not p.startswith((RESEARCH + "/", MAP + "/"))]


def diff_lines(base, tree):
    """{path: ([added], [removed])}"""
    out = git("diff", "--no-renames", "--no-color", "--no-ext-diff", "-U0", base, tree, "--", ".",
              *[":(exclude)" + n for n in NOTES])
    files, path, in_hunk = {}, None, False
    for line in out.split("\n"):
        if line.startswith("diff --git "):
            path, in_hunk = None, False
        elif not in_hunk and line.startswith(("--- ", "+++ ")):
            name = line[4:].rstrip("\t")
            if name != "/dev/null":
                path = name[2:]
                files.setdefault(path, ([], []))
        elif line.startswith("@@"):
            in_hunk = True
        elif in_hunk and path and line[:1] in "+-" and line:
            files[path][0 if line[0] == "+" else 1].append(line[1:])
    return files


def glob_match(path, patterns):
    for g in patterns:
        if fnmatch.fnmatch(path, g):
            return True
    return False


def is_test(path, cfg):
    return glob_match(path, cfg.get("test_paths", DEFAULT_TEST_PATHS))


def short(tree):
    return tree[:12]


def run(command, cwd=None, timeout=1800):
    started = time.time()
    p = subprocess.Popen(command, shell=True, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         stdin=subprocess.DEVNULL, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), start_new_session=(os.name == "posix"))
    try:
        out, _ = p.communicate(timeout=timeout)
        code = p.returncode
    except subprocess.TimeoutExpired:
        if os.name == "posix":
            os.killpg(p.pid, 9)
        else:
            p.kill()
        out, _ = p.communicate()
        out += b"\nai-agent-lifecycle: stopped after %d seconds" % timeout
        code = 124
    return code, out.decode("utf-8", "replace"), round(time.time() - started, 1)


def tail(output, lines=40):
    rows = output.rstrip().split("\n")
    cut = len(rows) - lines
    return ("(%d earlier lines are in the log)\n" % cut if cut > 0 else "") + "\n".join(rows[-lines:])


def words_in(path):
    return set(re.findall(r"[a-z0-9]+", re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", path).lower()))


def package_part(tree, path, key):
    p = git("show", "%s:%s" % (tree, path), check=False)
    try:
        return json.loads(p.stdout).get(key, {}) if p.returncode == 0 else {}
    except (ValueError, AttributeError):
        return {}


def dependencies(tree, path):
    if path.endswith(".json"):
        return [package_part(tree, path, k) for k in ("dependencies", "devDependencies")]
    p = git("show", "%s:%s" % (tree, path), check=False)
    if p.returncode:
        return [None] * 6  # no file is the same as no dependencies
    try:
        import tomllib  # Python 3.11+
        d = tomllib.loads(p.stdout)
    except (ImportError, ValueError):
        return p.stdout  # can't tell, so any edit counts
    project, poetry = d.get("project", {}), d.get("tool", {}).get("poetry", {})
    return [project.get("dependencies"), project.get("optional-dependencies"), d.get("dependency-groups"),
            d.get("build-system"), poetry.get("dependencies"), poetry.get("group")]


def assess(cfg, base, tree):
    """Risk is worked out from the diff, not from what the agent says about it."""
    status = {p: s for s, p in changed(base, tree)}
    files = list(status)
    rules = cfg.get("risk", {})
    high, low = rules.get("high", DEFAULT_HIGH), rules.get("low", DEFAULT_LOW)
    reasons = []
    for p in files:
        if p == CONFIG:
            # Setting up for the first time loosens nothing, as long as it only holds what `lifecycle init` writes
            if status[p] != "A" or set(cfg) - {"fast", "full", "test", "max_rounds", "ask_owner"}:
                reasons.append("%s: the checks themselves changed" % p)
        elif status[p] != "D" and SECRET_FILES.search(p):
            reasons.append("%s: this kind of file usually holds a secret and shouldn't be committed" % p)
        elif is_test(p, cfg):
            continue
        elif glob_match(p, high) or (words_in(p) & HIGH_WORDS and not glob_match(p, low)
                                          and not p.endswith((".css", ".scss", ".sass", ".less"))):  # styles/tokens.css holds colors
            reasons.append("%s: sensitive path" % p)
        elif os.path.basename(p) in ("package.json", "pyproject.toml") and dependencies(base, p) != dependencies(tree, p):
            reasons.append("%s: outside dependencies changed" % p)
    for path, (added, _) in diff_lines(base, tree).items():
        if any(SECRET_TEXT.search(line) for line in added):
            reasons.append("%s: this looks like a real key or token" % path)
        if is_test(path, cfg) or glob_match(path, low):
            continue
        for label, pattern in RISKY_LINES:
            if any(re.search(pattern, line) for line in added):
                reasons.append("%s: %s" % (path, label))
    if reasons:
        return "high", reasons
    if files and all(glob_match(p, low) and not glob_match(p, AGENT_TEXT) for p in files):
        return "low", ["only documentation or images changed"]
    return "medium", ["ordinary code change"]


def outside(cfg, base, tree):
    """Reasons for the security engineer to look at a change that isn't high risk as a whole."""
    found = []
    diffs = diff_lines(base, tree)
    kept = {" ".join(x.split()) for added, _ in diffs.values() for x in added}
    for path, (added, removed) in sorted(diffs.items()):
        if glob_match(path, AGENT_TEXT):
            found.append("%s: tells agents what to do" % path)
        elif os.path.basename(path) == ".gitignore" and removed:
            found.append("%s: something is no longer ignored" % path)
        elif os.path.basename(path) in LOCKFILES:
            found.append("%s: the exact packages installed changed" % path)
        elif not is_test(path, cfg) and not glob_match(path, DEFAULT_LOW):
            found += ["%s: %s" % (path, label) for label, pattern in OUTSIDE if any(re.search(pattern, x) for x in added)]
            if any(GUARDS.search(x) and " ".join(x.split()) not in kept for x in removed):
                found.append("%s: a line that checks access or input was removed or changed" % path)
    return found


def checklists(cfg):
    """[(name, a file that shows it fits)]. Looks at the project's code as it is on disk."""
    listed = git("ls-files", "-co", "--exclude-standard").split("\n")
    files = [p for p in listed if p and not is_test(p, cfg) and not glob_match(p, DEFAULT_LOW) and os.path.isfile(p)
             and os.path.getsize(p) < 500000 and os.path.basename(p) not in LOCKFILES and not glob_match(p, AGENT_TEXT)]
    found = {}
    for p in files[:5000]:
        with open(p, encoding="utf-8", errors="replace") as f:
            text = f.read()
        for name, pattern in CHECKS.items():
            if name == "web" and p.endswith(NATIVE):  # an app that writes HTML into a file isn't a website
                pattern = WEB_IMPORTS
            if name not in found and re.search(pattern, text, re.M | re.I):
                found[name] = p
        if len(found) == len(CHECKS):
            break
    return [("secrets", "")] + [(n, found[n]) for n in CHECKS if n in found]


def print_checklists(cfg):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "checks")
    fits = checklists(cfg)
    print("Read these checklists. They were picked from what's in the project:")
    for name, why in fits:
        print("  %s%s" % (os.path.normpath(os.path.join(here, name + ".md")), " (%s)" % why if why else " (always)"))
    rest = [n for n in CHECKS if n not in dict(fits)]
    if rest:
        print("Not picked: %s. If the project has one of these anyway, read that one too." % ", ".join(rest))


def weakened(cfg, base, tree):
    """Places where this change makes the checks easier to pass. Each needs a stated reason.

    A test or assertion that moved, even to another file, isn't lost: lines are looked up across every test
    file in the change. One item per file and kind, so a big refactor is a short list.
    """
    found = []
    status = {p: s for s, p in changed(base, tree)}
    diffs = diff_lines(base, tree)
    flat = lambda line: re.sub(r"\s+", " ", line.strip().rstrip(",;"))
    tests = [p for p in diffs if is_test(p, cfg)]
    now = {flat(x) for p in tests for x in diffs[p][0]}
    then = {flat(x) for p in tests for x in diffs[p][1]}

    def add(path, what, lines=()):
        lines = [x.strip() for x in lines]
        key = hashlib.sha256("|".join([path, what] + lines).encode()).hexdigest()[:6]
        found.append({"id": key, "path": path, "what": what,
                      "line": (lines[0][:140] if lines else "") + (" (and %d more)" % (len(lines) - 1) if len(lines) > 1 else "")})

    for path, (added, removed) in sorted(diffs.items()):
        if path == CONFIG:
            if status.get(path) != "A":
                add(path, "the checks were changed", added)
            continue
        if os.path.basename(path) == "package.json":
            old, new = package_part(base, path, "scripts"), package_part(tree, path, "scripts")
            for name in sorted(old):
                if new.get(name) != old[name] and re.search(r"test|lint|check|type|cover|build", name):
                    add(path, "the `%s` script changed" % name, [new.get(name, "(removed)")])
        if path in tests:
            gone = [x for x in removed if TESTDEF.search(x) and flat(x) not in now]
            if gone:
                add(path, "existing test removed or renamed", gone)
            lost = [x for x in removed if ASSERT.search(x) and not TESTDEF.search(x) and not IMPORT.search(x) and flat(x) not in now]
            if lost:
                add(path, "existing assertion changed or removed", lost)
            skips = [x for x in added if SKIP.search(x) and flat(x) not in then]
            if skips:
                add(path, "test skipped or narrowed", skips)
        elif not glob_match(path, DEFAULT_LOW):
            before = {flat(x) for x in removed}
            fresh = [x for x in added if flat(x) not in before]
            quiet = [x for x in fresh if SILENCE.search(x)]
            if quiet:
                add(path, "warning silenced", quiet)
            swallowed = [x for x in fresh if SWALLOW.search(x)]
            if swallowed:
                add(path, "failure ignored", swallowed)
    return found


def bite(cfg, t, tree):
    """Run the new tests against the old code. They must fail there, or they prove nothing."""
    command = cfg.get("test") or cfg["full"]
    names = [(s, p) for s, p in changed(t["base"], tree) if is_test(p, cfg)]
    if not names:
        return "none", "no test file changed", ""
    where = tempfile.mkdtemp(prefix="lifecycle-")
    old = os.path.join(where, "old")
    try:
        git("worktree", "add", "-q", "--detach", old, t["base"])
        for name in cfg.get("link", ["node_modules", ".venv", "venv"]):
            if os.path.exists(name) and not os.path.exists(os.path.join(old, name)):
                os.symlink(os.path.abspath(name), os.path.join(old, name))
        had_tests = any(is_test(p, cfg) for p in git("ls-tree", "-r", "--name-only", t["base"]).split("\n"))
        if had_tests and t.get("old_passed") != [t["base"], command]:  # the old code doesn't change, so once is enough
            code, out, _ = run(command, cwd=old, timeout=cfg.get("timeout", 1800))
            if code:
                return "unclear", "the old code fails its own tests here, so this can't be judged", out
            t["old_passed"] = [t["base"], command]
        for s, p in names:
            target = os.path.join(old, p)
            if s == "D":
                with contextlib.suppress(FileNotFoundError):
                    os.remove(target)
            else:
                os.makedirs(os.path.dirname(target), exist_ok=True)
                shutil.copy2(p, target)
        code, out, _ = run(command, cwd=old, timeout=cfg.get("timeout", 1800))
        if code == 124:
            return "unclear", "the new tests ran out of time on the old code, so this can't be judged", out
        if code:
            return "yes", "the new tests fail on the old code", out
        return "no", "the new tests also pass on the old code, so they don't test this change", out
    finally:
        git("worktree", "remove", "--force", old, check=False)
        shutil.rmtree(where, ignore_errors=True)
        git("worktree", "prune", check=False)


def screens(cfg, paths):
    """Files that put something on a screen. A project can list its own under "screens"."""
    patterns = cfg.get("screens", SCREENS)
    return [p for p in paths if glob_match(p, patterns) and not is_test(p, cfg) and not glob_match(p, DEFAULT_LOW)]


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
