"""Money. More than zero is owed by the member, less than zero is owed to them."""


def add(db, member_id, kind, cents, day, booking_id=None):
    return db.execute("insert into ledger (member_id, booking_id, kind, cents, day) values (?, ?, ?, ?, ?)",
                      (member_id, booking_id, kind, cents, day)).lastrowid


def balance(db, member_id):
    return db.execute("select coalesce(sum(cents), 0) from ledger where member_id = ?", (member_id,)).fetchone()[0]


def show(cents):
    return "%s%d.%02d" % (("-" if cents < 0 else "",) + divmod(abs(cents), 100))
