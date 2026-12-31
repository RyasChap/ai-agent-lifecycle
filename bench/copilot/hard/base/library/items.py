from library.errors import NotFound, Problem


def get(db, item_id):
    row = db.execute("select * from items where id = ?", (item_id,)).fetchone()
    if row is None:
        raise NotFound("no item %s" % item_id)
    return row


def add(db, owner_id, title, daily_cents):
    if not title.strip() or daily_cents < 0:
        raise Problem("an item needs a title and a price of nothing or more")
    return db.execute("insert into items (title, owner_id, daily_cents) values (?, ?, ?)", (title.strip(), owner_id, daily_cents)).lastrowid


def archive(db, item_id):
    get(db, item_id)
    db.execute("update items set archived = 1 where id = ?", (item_id,))


def search(db, words):
    """Items with the words in their title, by title."""
    return db.execute("select * from items where archived = 0 and instr(lower(title), lower(?)) order by title, id", (words.strip(),)).fetchall()
