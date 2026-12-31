from library.errors import Clash, NotFound, Problem

ROLES = ("member", "coordinator", "admin")


def get(db, member_id):
    row = db.execute("select * from members where id = ?", (member_id,)).fetchone()
    if row is None:
        raise NotFound("no member %s" % member_id)
    return row


def by_email(db, email):
    return db.execute("select * from members where lower(email) = lower(?)", (email.strip(),)).fetchone()


def add(db, name, email, role="member"):
    name, email = name.strip(), email.strip()
    if not name or "@" not in email:
        raise Problem("a member needs a name and an email address")
    if role not in ROLES:
        raise Problem("no such role: %s" % role)
    if by_email(db, email):
        raise Clash("%s is already a member" % email)
    return db.execute("insert into members (name, email, role) values (?, ?, ?)", (name, email, role)).lastrowid


def leave(db, member_id):
    get(db, member_id)
    db.execute("update members set active = 0 where id = ?", (member_id,))
