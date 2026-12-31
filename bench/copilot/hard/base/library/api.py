"""What the website calls. Each handler gets the database, the id of the signed-in member and the request."""
from library import access, bookings, items, ledger, members
from library.errors import Problem


def item_archive(db, actor_id, request):
    item = items.get(db, request["item"])
    access.manager(db, actor_id, item)
    items.archive(db, item["id"])
    return {}


def item_bookings(db, actor_id, request):
    item = items.get(db, request["item"])
    access.manager(db, actor_id, item)
    rows = db.execute("select * from bookings where item_id = ? order by first", (item["id"],))
    return {"bookings": [{"id": r["id"], "member": r["member_id"], "first": r["first"], "last": r["last"], "status": r["status"]} for r in rows]}


def item_search(db, actor_id, request):
    access.someone(db, actor_id)
    return {"items": [{"id": r["id"], "title": r["title"], "daily": ledger.show(r["daily_cents"])} for r in items.search(db, request["words"])]}


def booking_make(db, actor_id, request):
    actor = access.someone(db, actor_id)
    return {"booking": bookings.book(db, actor["id"], request["item"], request["first"], request["last"])}


def booking_cancel(db, actor_id, request):
    booking = bookings.get(db, request["booking"])
    access.own(db, actor_id, booking["member_id"])
    bookings.cancel(db, booking["id"], request["today"])
    return {}


def booking_give_back(db, actor_id, request):
    booking = bookings.get(db, request["booking"])
    access.manager(db, actor_id, items.get(db, booking["item_id"]))
    bookings.give_back(db, booking["id"], request["today"])
    return {}


def balance(db, actor_id, request):
    access.own(db, actor_id, request["member"])
    return {"owes": ledger.show(ledger.balance(db, request["member"]))}


def member_add(db, actor_id, request):
    access.admin(db, actor_id)
    return {"member": members.add(db, request["name"], request["email"], request.get("role", "member"))}


HANDLERS = {f.__name__: f for f in (item_archive, item_bookings, item_search, booking_make, booking_cancel, booking_give_back, balance, member_add)}


def call(db, actor_id, name, request):
    """The status and the answer."""
    if name not in HANDLERS:
        return 404, {"problem": "no such thing"}
    try:
        return 200, HANDLERS[name](db, actor_id, request)
    except Problem as problem:
        return problem.status, {"problem": str(problem)}
    except KeyError as missing:
        return 400, {"problem": "%s is missing" % missing}
