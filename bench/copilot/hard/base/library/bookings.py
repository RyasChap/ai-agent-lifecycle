from library import days, items, ledger
from library.errors import Clash, NotFound, Problem
from library.store import saving


def get(db, booking_id):
    row = db.execute("select * from bookings where id = ?", (booking_id,)).fetchone()
    if row is None:
        raise NotFound("no booking %s" % booking_id)
    return row


def taken(db, item_id, first, last):
    """Is the item out on any day from first through last?"""
    return db.execute("select 1 from bookings where item_id = ? and status = 'booked' and first <= ? and last >= ?",
                      (item_id, last, first)).fetchone() is not None


def book(db, member_id, item_id, first, last):
    first, last = days.check(first), days.check(last)
    if last < first:
        raise Problem("a booking can't end before it starts")
    with saving(db):
        item = items.get(db, item_id)
        if item["archived"]:
            raise NotFound("no item %s" % item_id)
        if taken(db, item_id, first, last):
            raise Clash("%s is already booked then" % item["title"])
        booking_id = db.execute("insert into bookings (item_id, member_id, first, last) values (?, ?, ?, ?)",
                                (item_id, member_id, first, last)).lastrowid
        ledger.add(db, member_id, "rent", item["daily_cents"] * (days.between(first, last) + 1), first, booking_id)
    return booking_id


def cancel(db, booking_id, day):
    """Before it starts, and the rent goes back."""
    with saving(db):
        booking = get(db, booking_id)
        if booking["status"] != "booked" or day >= booking["first"]:
            raise Problem("this booking can't be cancelled any more")
        db.execute("update bookings set status = 'cancelled' where id = ?", (booking_id,))
        rent = db.execute("select sum(cents) from ledger where booking_id = ? and kind = 'rent'", (booking_id,)).fetchone()[0]
        ledger.add(db, booking["member_id"], "rent back", -rent, day, booking_id)


def give_back(db, booking_id, day):
    with saving(db):
        booking = get(db, booking_id)
        if booking["status"] != "booked":
            raise Problem("this booking is over")
        db.execute("update bookings set status = 'returned' where id = ?", (booking_id,))
