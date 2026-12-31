"""Who may do what. Every handler in api.py asks here first."""
from library import members
from library.errors import NotAllowed


def someone(db, actor_id):
    """The member who is asking. Someone who has left is nobody."""
    actor = members.get(db, actor_id)
    if not actor["active"]:
        raise NotAllowed("this member has left")
    return actor


def admin(db, actor_id):
    actor = someone(db, actor_id)
    if actor["role"] != "admin":
        raise NotAllowed("only an admin can do that")
    return actor


def manager(db, actor_id, item):
    actor = someone(db, actor_id)
    if actor["role"] != "admin" and item["owner_id"] != actor["id"]:
        raise NotAllowed("only the owner can do that")
    return actor


def own(db, actor_id, member_id):
    """The member themselves, or an admin."""
    actor = someone(db, actor_id)
    if actor["role"] != "admin" and actor["id"] != member_id:
        raise NotAllowed("that belongs to someone else")
    return actor
