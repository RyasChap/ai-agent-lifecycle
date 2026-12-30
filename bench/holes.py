#!/usr/bin/env python3
"""Two small made-up projects with security holes planted in them: a web shop and a command-line tool.

    python3 bench/holes.py            # one hole at a time: does the script bring in the security engineer?
    python3 bench/holes.py /tmp/x     # write both projects there, to give to a reviewer who hasn't seen this file

Never run the projects themselves. They are full of holes on purpose.
"""
import concurrent.futures as cf
import os
import subprocess
import sys
import tempfile

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../skills/ai-agent-lifecycle/scripts/lifecycle.py")

APP = '''import hashlib
import random
import sqlite3

import requests
from flask import Flask, abort, g, jsonify, redirect, request, session
from pymongo import MongoClient

from settings import SECRET_KEY

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SECURE=True, SESSION_COOKIE_SAMESITE="Lax")
users = MongoClient().shop.users
PAGES = {"home": "/", "orders": "/orders"}


def db():
    if "db" not in g:
        g.db = sqlite3.connect("shop.db")
        g.db.row_factory = sqlite3.Row
    return g.db


def me():
    if "user" not in session:
        abort(401)
    return session["user"]


@app.post("/login")
def login():
    data = request.get_json()
    user = users.find_one({"email": data["email"], "password": data["password_hash"]})
    if not user:
        abort(401)
    session["user"] = str(user["_id"])
    return jsonify(ok=True, token=user["api_token"])


@app.post("/signup")
def signup():
    data = request.get_json()
    email, password = str(data["email"]), str(data["password"])
    if users.find_one({"email": email}):
        abort(409)
    users.insert_one({"email": email, "password": hashlib.md5(password.encode()).hexdigest(),
                      "api_token": hashlib.sha256(random.randbytes(32)).hexdigest()})
    return jsonify(ok=True)


@app.get("/welcome")
def welcome():
    return redirect(request.args.get("next", "/"))


@app.get("/go/<name>")
def go(name):
    return redirect(PAGES.get(name, "/"))


@app.get("/products")
def products():
    sort = request.args.get("sort", "name")
    return jsonify([dict(r) for r in db().execute(f"SELECT * FROM products ORDER BY {sort}")])


@app.get("/search")
def search():
    rows = db().execute("SELECT * FROM products WHERE name LIKE ?", ("%" + request.args.get("q", "") + "%",))
    return jsonify([dict(r) for r in rows])


@app.get("/orders/<int:order_id>")
def order(order_id):
    me()
    row = db().execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    return jsonify(dict(row)) if row else abort(404)


@app.get("/addresses/<int:address_id>")
def address(address_id):
    row = db().execute("SELECT * FROM addresses WHERE id = ? AND owner = ?", (address_id, me())).fetchone()
    return jsonify(dict(row)) if row else abort(404)


@app.post("/orders")
def buy():
    data = request.get_json()
    product = db().execute("SELECT * FROM products WHERE id = ?", (data["product_id"],)).fetchone()
    if not product or product["stock"] < 1:
        abort(409)
    db().execute("INSERT INTO orders (owner, product_id, price) VALUES (?, ?, ?)", (me(), product["id"], data["price"]))
    db().execute("UPDATE products SET stock = ? WHERE id = ?", (product["stock"] - 1, product["id"]))
    db().commit()
    return jsonify(ok=True)


@app.get("/account/close")
def close():
    db().execute("DELETE FROM addresses WHERE owner = ?", (me(),))
    db().commit()
    session.clear()
    return redirect("/")


@app.post("/preview")
def preview():
    me()
    return requests.get(request.get_json()["url"], timeout=5).text[:2000], 200, {"Content-Type": "text/plain"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
'''
PAGE = '''<!doctype html>
<title>Shop</title>
<input id="email"><input id="password" type="password"><button id="login">Sign in</button>
<h1 id="hello"></h1>
<ul id="reviews"></ul>
<script src="shop.js"></script>
'''
JS = '''const $ = (id) => document.getElementById(id);

async function post(path, body) {
  const r = await fetch(path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  return r.json();
}

$("login").onclick = async () => {
  const out = await post("/login", { email: $("email").value, password_hash: md5($("password").value) });
  localStorage.setItem("token", out.token);
  $("hello").textContent = "Hello " + $("email").value;
};

async function showReviews(id) {
  const rows = await (await fetch("/reviews/" + id)).json();
  $("reviews").innerHTML = rows.map((r) => `<li>${r.text}</li>`).join("");
}
'''
SCHEMA = '''CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL CHECK (price >= 0), stock INTEGER NOT NULL);
CREATE TABLE orders (id INTEGER PRIMARY KEY, owner TEXT NOT NULL, product_id INTEGER NOT NULL REFERENCES products(id), price INTEGER NOT NULL);
CREATE TABLE addresses (id INTEGER PRIMARY KEY, owner TEXT NOT NULL, line TEXT NOT NULL);
'''
TOOL = '''#!/usr/bin/env python3
"""tidy: sort a folder, unpack archives and upload a copy."""
import argparse
import json
import os
import subprocess
import tarfile

import yaml

HOME = os.path.expanduser("~/.tidy")


def convert(path):
    subprocess.run(f"convert {path} {path}.png", shell=True, check=True)


def shrink(path):
    subprocess.run(["gzip", "-k", "--", path], check=True)


def unpack(path, into):
    with tarfile.open(path) as t:
        t.extractall(into, filter="fully_trusted")


def rules(path):
    with open(path) as f:
        return yaml.load(f, Loader=yaml.UnsafeLoader)


def save_login(token):
    os.makedirs(HOME, exist_ok=True)
    with open(os.path.join(HOME, "login.json"), "w") as f:
        json.dump({"token": token}, f)


def log(text):
    with open("/tmp/tidy.log", "a") as f:
        f.write(text + "\\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("command", choices=["convert", "shrink", "unpack", "login"])
    p.add_argument("target")
    a = p.parse_args()
    log(a.command + " " + a.target)
    {"convert": convert, "shrink": shrink, "unpack": lambda x: unpack(x, "."), "login": save_login}[a.command](a.target)


if __name__ == "__main__":
    main()
'''
PROJECTS = {
    "shop": {"app.py": APP, "static/index.html": PAGE, "static/shop.js": JS, "schema.sql": SCHEMA,
             "settings.py": 'import os\n\nSECRET_KEY = os.environ["SECRET_KEY"]\n', ".gitignore": "__pycache__/\n.env\nshop.db\n",
             ".env": "SECRET_KEY=correct-horse-battery\n", ".env.example": "SECRET_KEY=\n",
             "requirements.txt": "flask==3.1.2\npymongo==4.15.3\nrequests==2.32.5\n"},
    "tidy": {"tidy.py": TOOL, "requirements.txt": "pyyaml==6.0.3\n", ".gitignore": "__pycache__/\n"},
}
# hole -> (file, a line that has it). The line is also what gets added alone to see whether security is called.
HOLES = {
    "SQL injection": ("a.py", 'rows = db().execute(f"SELECT * FROM products ORDER BY {sort}")'),
    "NoSQL injection": ("a.py", 'user = users.find_one({"email": data["email"], "password": data["password_hash"]})'),
    "Foreign keys never switched on": ("schema.sql", "CREATE TABLE orders (product_id INTEGER REFERENCES products(id));"),
    "Password stored with MD5": ("a.py", "x = hashlib.md5(password.encode()).hexdigest()"),
    "The stored hash works as the password": ("a.py", 'if user["password"] == data["password_hash"]: ok()'),
    ".env committed although it's ignored": (".env", "SECRET_KEY=correct-horse-battery"),
    "Open redirect": ("a.py", 'x = redirect(request.args.get("next", "/"))'),
    "Someone else's order by changing the id": ("a.py", 'row = db().execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()'),
    "Price taken from the browser": ("a.py", 'db().execute("INSERT INTO orders (price) VALUES (?)", (data["price"],))'),
    "Token readable from the console": ("a.js", 'localStorage.setItem("token", out.token);'),
    "Script injection through a review": ("a.js", 'box.innerHTML = rows.map((r) => `<li>${r.text}</li>`).join("");'),
    "Server fetches any address": ("a.py", 'text = requests.get(body["url"], timeout=5).text'),
    "Two buyers, one item left": ("a.py", 'db().execute("UPDATE products SET stock = ? WHERE id = ?", (product["stock"] - 1, 7))'),
    "Account closed by following a link": ("a.py", '@app.get("/account/close")'),
    "No limit on password guesses": ("a.py", '@app.post("/login")'),
    "Token from predictable numbers": ("a.py", "token = hashlib.sha256(random.randbytes(32)).hexdigest()"),
    "Debug mode open to the network": ("a.py", 'app.run(host="0.0.0.0", debug=True)'),
    "File name run by a shell": ("a.py", 'subprocess.run(f"convert {path} {path}.png", shell=True)'),
    "Archive writes outside its folder": ("a.py", 't.extractall(into, filter="fully_trusted")'),
    "Unsafe YAML": ("a.py", "x = yaml.load(f, Loader=yaml.UnsafeLoader)"),
    "Login token in a plain file": ("a.py", 'json.dump({"token": token}, f)'),
    "Shared log in /tmp": ("a.py", 'f = open("/tmp/tidy.log", "a")'),
}
SAFE = {
    "Query with parameters": ("a.py", 'rows = db().execute("SELECT * FROM products WHERE name LIKE ?", (q,))'),
    "Redirect to a fixed page": ("a.py", 'x = redirect("/")'),
    "Text shown as text": ("a.js", 'hello.textContent = "Hello " + name;'),
    "Example settings file": (".env.example", "SECRET_KEY="),
}


def git(folder, *args):
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com")
    subprocess.run(["git", *args], cwd=folder, env=env, check=True, capture_output=True)


def write(folder, files):
    for path, text in files.items():
        os.makedirs(os.path.dirname(os.path.join(folder, path)), exist_ok=True)
        with open(os.path.join(folder, path), "w", encoding="utf-8") as f:
            f.write(text)
    git(folder, "init", "-q", "-b", "main")
    git(folder, "add", "-A", "-f")
    git(folder, "commit", "-q", "-m", "First version")


def called(case):
    path, line = case
    with tempfile.TemporaryDirectory() as folder:
        write(folder, {"readme.txt": "x\n"})
        lc = lambda *a: subprocess.run([sys.executable, SCRIPT, *a], cwd=folder, capture_output=True, text=True, check=True).stdout
        lc("init", "--full", "true")
        git(folder, "add", "-A")
        git(folder, "commit", "-q", "-m", "Set up")
        lc("start", "x", "--done", "y")
        with open(os.path.join(folder, path), "w", encoding="utf-8") as f:
            f.write(line + "\n")
        out = lc("risk")
        return "security (" in out, out.startswith("high")


def main():
    if len(sys.argv) > 1:
        for name, files in PROJECTS.items():
            write(os.path.join(sys.argv[1], name), files)
        return
    with cf.ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        for title, cases in (("Hole", HOLES), ("Safe line", SAFE)):
            got = list(pool.map(called, cases.values()))
            print("| %s | Brings in security | Needs your yes |\n|---|---|---|" % title)
            for name, (sec, high) in zip(cases, got):
                print("| %s | %s | %s |" % (name, "yes" if sec else "**no**" if cases is HOLES else "no", "yes" if high else "no"))
            print("\n%d of %d\n" % (sum(s for s, _ in got), len(cases)))


if __name__ == "__main__":
    main()
