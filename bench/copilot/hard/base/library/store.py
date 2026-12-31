"""One SQLite file. Everything that writes more than one row does it inside `saving`, so it is saved whole or not at all."""
import contextlib
import sqlite3

TABLES = """
create table if not exists members (id integer primary key, name text not null, email text not null, role text not null default 'member',
    active integer not null default 1);
create table if not exists items (id integer primary key, title text not null, owner_id integer not null references members (id),
    daily_cents integer not null, archived integer not null default 0);
create table if not exists bookings (id integer primary key, item_id integer not null references items (id),
    member_id integer not null references members (id), first text not null, last text not null, status text not null default 'booked');
create table if not exists ledger (id integer primary key, member_id integer not null references members (id), booking_id integer,
    kind text not null, cents integer not null, day text not null);
"""


def connect(path=":memory:"):
    db = sqlite3.connect(path, isolation_level=None)
    db.row_factory = sqlite3.Row
    db.executescript(TABLES)
    return db


@contextlib.contextmanager
def saving(db):
    """All of it or none of it. Can be used inside itself: the outermost one decides."""
    if db.in_transaction:
        yield
        return
    db.execute("begin immediate")
    try:
        yield
    except BaseException:
        db.execute("rollback")
        raise
    db.execute("commit")
