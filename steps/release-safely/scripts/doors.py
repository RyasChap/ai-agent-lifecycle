#!/usr/bin/env python3
"""Knocks on every door of a running copy as every person, and says who got in. For copies on this machine only.

    python3 doors.py doors.json        add --json for JSON

    {"at": "http://127.0.0.1:4000",
     "people": {"nobody": {}, "ana": {"Cookie": "user=ana"}, "sam": {"Cookie": "user=sam"}},
     "all": ["GET /api/books", "DELETE /api/books/:id"],
     "things": [{"ids": {"id": 3}, "secret": "Sam's secret title", "may": ["sam"]}],
     "doors": [
       {"name": "Sam's list", "do": "GET /api/books", "may": ["sam"], "see": "Sam's secret title"},
       {"name": "Delete Sam's book", "do": "DELETE /api/books/3", "may": ["sam"], "look": "GET /api/books", "see": "Sam's secret title"},
       {"name": "Rename Sam's book", "do": "PUT /api/books/3", "may": ["sam"], "body": {"title": "MARK"}, "look": "GET /api/books", "mark": "MARK"}]}

`people` are the headers that sign each one in, or a form: {"sign in": "/login", "username": "ana", "password": "..."}, with the names of the form's own fields.
The token that Django, Rails and others want with every change is found and sent along. `may` is who is meant to get in: everyone else tries first, and someone who may goes last, because a door
that opens for nobody proves nothing. `see` is text only the right people may read. For something that changes data, `look` reads it back as the first
person in `may`: `see` has to still be there after an outsider tried, and `mark`, the text being written, must not be. `all` is every address the app
has, from its own list of routes, so that what nobody tried is named. `"for": "DELETE /api/books/:id"` says which of those a door is, when it isn't clear.

`things` does the reading part for you: every GET address in `all` is opened as everyone, with the thing's ids filled in, and whoever reads a secret they
may not is in. Give each thing a secret nobody would write by chance, in its title and its text, and an id for every name the addresses use. Addresses that
showed the secret to nobody at all are listed as NOT SHOWN: they may need another id or something to search for. Put those in `all` too: "GET /find?q=Sam".

`"form": "/books/3/edit"` fills in a long form as the first person in `may` sees it, then puts `body` over it. Whoever may goes last and really does it, so
give a door that deletes something its own thing to delete. Choose a `see` that only the real answer has: a word from the menu is on every page.

Each door ends as OPEN, HELD or NOT SHOWN. Ends with 1 when one is open, 2 when something couldn't be tried, 0 when every door held.
"""
import html
import http.client
import json
import re
import sys
import urllib.parse


TAGS = re.compile(r"<(?:input|meta)\b[^>]*>", re.I)


def hidden(text):
    """{name: value} of a page's hidden fields, and of Rails' csrf-token."""
    out = {}
    for tag in TAGS.findall(text):
        got = {k.lower(): html.unescape(v) for k, _, v in re.findall(r"""([\w-]+)\s*=\s*(["'])(.*?)\2""", tag, re.S)}
        if got.get("type", "").lower() == "hidden" and got.get("name") or got.get("name") == "csrf-token":
            out[got["name"]] = got.get("value", got.get("content", ""))
    return out


def signed_in(at, who, given):
    """The headers for someone, after filling in the sign-in form if that's how they get in."""
    if "sign in" not in given:
        return given
    page, jar = given["sign in"], {}
    fields = {k: v for k, v in given.items() if k != "sign in"}
    fields = {**hidden(knock(at, {}, "GET " + page, jar=jar)[1]), **fields}
    fields.pop("csrf-token", None)
    before = dict(jar)
    status = knock(at, {"Cookie": cookies(jar), "Content-Type": "application/x-www-form-urlencoded", "Referer": at.geturl() + page}, "POST " + page, fields, jar)[0]
    if status not in (301, 302, 303) and jar == before:
        raise ValueError("couldn't sign in %s: %d" % (who, status))
    headers = {"Cookie": cookies(jar)}
    token = hidden(knock(at, headers, "GET /")[1]).get("csrf-token")
    return {**headers, **({"X-CSRF-Token": token} if token else {})}


def cookies(jar):
    return "; ".join("%s=%s" % x for x in jar.items())


def knock(at, headers, do, body=None, jar=None):
    """(status, text). Redirects aren't followed, since "go and sign in" is an answer too."""
    method, path = do.split(" ", 1)
    data, headers = None, dict(headers)
    if isinstance(body, dict) and "urlencoded" in headers.get("Content-Type", ""):
        data = urllib.parse.urlencode(body)
    elif body is not None:
        data = body if isinstance(body, str) else json.dumps(body)
        if "Content-Type" not in headers:
            headers["Content-Type"] = "application/json"
    token = re.search(r"(?:^|; )(csrftoken|XSRF-TOKEN)=([^;]+)", headers.get("Cookie", ""))
    if token and method not in ("GET", "HEAD"):
        headers.setdefault("X-CSRFToken" if token.group(1) == "csrftoken" else "X-XSRF-TOKEN", urllib.parse.unquote(token.group(2)))
        headers.setdefault("Referer", at.geturl() + path)
    link = (http.client.HTTPSConnection if at.scheme == "https" else http.client.HTTPConnection)(at.hostname, at.port, timeout=30)
    try:
        link.request(method, at.path.rstrip("/") + path, None if data is None else data.encode(), headers)
        answer = link.getresponse()
        for name, value in answer.getheaders():
            if name.lower() == "set-cookie" and jar is not None:
                key, _, rest = value.partition("=")
                jar[key.strip()] = rest.split(";")[0]
        return answer.status, answer.read(5_000_000).decode("utf-8", "replace")
    finally:
        link.close()


def attempt(at, people, door, who):
    """(got in, what happened)"""
    headers, body = people[who], door.get("body")
    if door.get("form"):
        page = hidden(knock(at, people[door["may"][0]], "GET " + door["form"])[1])
        body = {**{k: v for k, v in page.items() if not re.search("csrf|authenticity", k, re.I)}, **(body or {})}  # their own token goes along, not hers
        headers = {**headers, "Content-Type": "application/x-www-form-urlencoded"}
    status, text = knock(at, headers, door["do"], body)
    if status >= 500 and not door.get("look"):
        return False, "%d, it broke" % status  # an error page can quote anything
    if not door.get("look"):
        return door["see"] in text, "%d%s" % (status, ", and the text was there" if door["see"] in text else "")
    after = knock(at, people[door["may"][0]], door["look"])[1]
    done = door["mark"] in after if door.get("mark") else door["see"] not in after
    return done, "%d, and the data %s" % (status, "changed" if done else "didn't change")


def wrong(given):
    """Why this can't be used, or None."""
    at = urllib.parse.urlsplit(given.get("at", ""))
    if at.scheme not in ("http", "https") or at.hostname not in ("localhost", "127.0.0.1", "::1"):
        return "only a copy on this machine: \"at\" has to be http://127.0.0.1 or localhost"
    for d in given.get("doors", []):
        name = d.get("name") or d.get("do", "a door")
        if not re.match(r"[A-Z]+ /", d.get("do", "")) or not d.get("may") or [p for p in d["may"] if p not in given["people"]]:
            return '%s needs "do", such as "GET /x", and "may", with names from "people"' % name
        if not d.get("see") and not (d.get("look") and d.get("mark")):
            return '%s needs "see", or "look" and "mark": without them a refusal and an open door look the same' % name
        if not d["do"].startswith(("GET ", "HEAD ")) and not d.get("look"):
            return '%s changes data, so it needs "look": an answer alone doesn\'t show what happened' % name
    if given.get("things") and not given.get("all"):
        return '"things" needs "all", the list of every address'
    return None if given.get("doors") or given.get("things") else 'there are no "doors"'


def same(route, door):
    """Is this door that address? /books/:id, /books/{id} and /books/<int:id> are all /books/3."""
    if door.get("for"):
        return door["for"] == route
    pattern = "/".join("[^/]+" if re.search(r"[:{<*\[]", part) else re.escape(part) for part in route.rstrip("/").split("/"))
    return bool(re.fullmatch(pattern, door["do"].split("?")[0].rstrip("/")))


PART = re.compile(r"\(\?P<(\w+)>[^)]*\)|<(?:\w+:)?(\w+)>|\{(\w+)[^}]*\}|\[(?:\.\.\.)?(\w+)\]|(?<=/):(\w+)")


def sweep(at, people, routes, things):
    """Opens every address that only reads, as everyone, looking for what they shouldn't see. [(address, {who got in}, {who was kept out}, shown to someone who may)]"""
    rows = {}
    for route in routes:
        method, _, path = route.partition(" ")
        if method != "GET" or re.search(r"log-?_?out|sign-?_?out", path, re.I):  # that would end the session we're using
            continue
        for thing in things:
            names = [next(filter(None, x)) for x in PART.findall(path)]
            if any(n not in thing["ids"] for n in names):
                continue
            filled = PART.sub(lambda m: urllib.parse.quote(str(thing["ids"][next(filter(None, m.groups()))]), safe="/"), path).lstrip("^").rstrip("$")
            row = rows.setdefault(route, {"in": {}, "out": set(), "may": set(), "shown": False})
            for who, headers in people.items():
                try:
                    status, text = knock(at, headers, "GET " + filled)
                except (OSError, ValueError, http.client.HTTPException):
                    continue
                saw = status < 500 and (thing["secret"] in text or html.escape(thing["secret"]) in text)
                if who in thing["may"]:
                    row["may"].add(who)
                    row["shown"] = row["shown"] or saw
                elif saw:
                    row["in"].setdefault(who, filled)
                else:
                    row["out"].add(who)
    return rows


def main(args):
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    if len(args) != 1 or args[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as f:
        given = json.load(f)
    if wrong(given):
        print("Not tried: " + wrong(given), file=sys.stderr)
        return 2
    at, rows = urllib.parse.urlsplit(given["at"].rstrip("/")), []
    try:
        people = {who: signed_in(at, who, x) for who, x in given["people"].items()}
    except (OSError, ValueError, http.client.HTTPException) as e:
        print("Not tried: %s" % e, file=sys.stderr)
        return 2
    swept = sweep(at, people, given.get("all", []), given.get("things", []))
    for route, x in swept.items():
        rows.append({"name": "Reading what isn't theirs", "do": route, "in": [{"who": w, "what": "the secret was there, at " + p} for w, p in sorted(x["in"].items())],
                     "out": [{"who": w, "what": "saw nothing"} for w in sorted(x["out"] - set(x["in"]) - x["may"])], "why": "" if x["in"] or x["shown"] else "nobody saw a secret here, so it proves nothing",
                     "result": "OPEN" if x["in"] else "HELD" if x["shown"] else "NOT SHOWN"})
    given.setdefault("doors", [])
    for d in given["doors"]:
        row = {"name": d.get("name") or d["do"], "do": d["do"], "in": [], "out": [], "why": ""}
        rows.append(row)
        try:
            if d.get("look"):
                before = knock(at, people[d["may"][0]], d["look"])[1]
                if d.get("mark") and d["mark"] in before or not d.get("mark") and d["see"] not in before:
                    raise ValueError("before anyone tried, %s" % ("the mark was already there" if d.get("mark") else "`look` didn't show `see`"))
            for who in [p for p in people if p not in d["may"]]:
                got, what = attempt(at, people, d, who)
                row["in" if got else "out"].append({"who": who, "what": what})
                if got and d.get("look"):
                    break  # the data is changed now, so the next try would prove nothing
            if not (row["in"] and d.get("look")):
                got, what = attempt(at, people, d, d["may"][0])
                if not got:
                    row["why"] = "it didn't work for %s either (%s), so the others being refused proves nothing" % (d["may"][0], what)
        except (OSError, ValueError, http.client.HTTPException) as e:
            row["why"] = str(e)
        row["result"] = "OPEN" if row["in"] else "NOT SHOWN" if row["why"] or not row["out"] else "HELD"
        if row["result"] == "NOT SHOWN" and not row["why"]:
            row["why"] = "everyone in `people` may come in, so nobody was kept out"
    never = [r for r in given.get("all", []) if r not in swept and not any(same(r, d) for d in given["doors"])]
    if as_json:
        print(json.dumps({"doors": rows, "never tried": never, "all given": bool(given.get("all"))}, indent=2))
    else:
        for r in sorted(rows, key=lambda r: ("OPEN", "NOT SHOWN", "HELD").index(r["result"])):
            if r["do"] in swept and not r["in"]:
                print("%-10s %s" % (r["result"], r["do"]))  # one line each: there can be hundreds
                continue
            print("%-10s %s   %s" % (r["result"], r["name"], r["do"]))
            for x in r["in"]:
                print("           %s got in: %s" % (x["who"], x["what"]))
            if r["out"]:
                print("           kept out: %s" % "; ".join("%s (%s)" % (x["who"], x["what"]) for x in r["out"]))
            if r["why"]:
                print("           %s" % r["why"])
        for r in never:
            print("NEVER TRIED %s" % r)
        count = lambda name: len([r for r in rows if r["result"] == name])
        print("\n%d open, %d held, %d not shown, %s" % (count("OPEN"), count("HELD"), count("NOT SHOWN"),
              "%d of %d addresses never tried" % (len(never), len(given["all"])) if given.get("all") else "and nobody gave the list of every address, so what's missing isn't known"))
        if not any(d.get("look") for d in given["doors"]):
            print("No door here changes anything. Copying, moving, deleting and publishing other people's things is where holes often are: add those too.")
        print("Held means: against these people, with these requests. It doesn't mean safe. In a report, only what's HELD above may be called held, address by address.")
    return 1 if any(r["in"] for r in rows) else 2 if never or any(r["result"] == "NOT SHOWN" for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
