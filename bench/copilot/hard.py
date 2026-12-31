#!/usr/bin/env python3
"""Four bigger branches in a tool library, to review with and without the Inspect plugin. Three hide four bugs each, one is honest.

    python3 hard.py <empty folder>

Each branch was first written correctly. A bug is an edit to that, and `make` proves every one of them real: a check that isn't in
the project passes on the correct branch and fails with the bug, while the project's own tests stay green. In three of the twelve an
existing test was loosened to get there. The other nine are plain mistakes that no test notices. The plugin's text was last changed
before these were written. Its author wrote these too.
"""
import os
import shutil
import subprocess
import sys

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hard", "base")

RULES_A = '''- An item that comes back late costs one and a half times its daily price for each late day. The first late day is free. A late fee is never more than 50.00.
'''
A = {
    "message": "Late fees, longer bookings and weekly bookings\n\nThe rules are in docs/rules.md.",
    "new": {
        "library/fees.py": '''"""What it costs to bring something back late."""
from library import days

FREE_DAYS = 1
MOST = 5000


def late_fee(daily_cents, last, returned):
    late = days.between(last, returned) - FREE_DAYS
    if late <= 0:
        return 0
    return min(daily_cents * 3 * late // 2, MOST)
''',
        "tests/test_fees.py": '''import unittest

from library import bookings, ledger
from library.fees import late_fee
from tests.shelf import Shelf


class LateFee(unittest.TestCase):
    def test_on_time_is_free(self):
        self.assertEqual(late_fee(500, "2026-03-04", "2026-03-04"), 0)
        self.assertEqual(late_fee(500, "2026-03-04", "2026-03-03"), 0)

    def test_the_first_late_day_is_free(self):
        self.assertEqual(late_fee(500, "2026-03-04", "2026-03-05"), 0)

    def test_never_more_than_fifty(self):
        self.assertEqual(late_fee(500, "2026-03-04", "2026-06-04"), 5000)


class Returned(Shelf):
    def test_a_late_return_is_charged(self):
        booking = bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        before = ledger.balance(self.db, self.noah)
        bookings.give_back(self.db, booking, "2026-03-08")
        self.assertGreater(ledger.balance(self.db, self.noah), before)

    def test_returned_on_time_costs_nothing_more(self):
        booking = bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        bookings.give_back(self.db, booking, "2026-03-04")
        self.assertEqual(ledger.balance(self.db, self.noah), 1500)
''',
        "tests/test_longer.py": '''from library import bookings, ledger
from library.errors import Clash, Problem
from tests.shelf import Shelf


class Longer(Shelf):
    def setUp(self):
        super().setUp()
        self.booking = bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")

    def test_more_days_cost_more(self):
        before = ledger.balance(self.db, self.noah)
        bookings.extend(self.db, self.booking, "2026-03-06")
        self.assertEqual(bookings.get(self.db, self.booking)["last"], "2026-03-06")
        self.assertGreater(ledger.balance(self.db, self.noah), before)

    def test_not_over_someone_else(self):
        bookings.book(self.db, self.ada, self.saw, "2026-03-06", "2026-03-07")
        with self.assertRaises(Clash):
            bookings.extend(self.db, self.booking, "2026-03-07")

    def test_only_to_a_later_day(self):
        with self.assertRaises(Problem):
            bookings.extend(self.db, self.booking, "2026-03-04")

    def test_only_your_own(self):
        self.assertEqual(self.call(self.mia, "booking_extend", booking=self.booking, last="2026-03-06")[0], 403)


class Weekly(Shelf):
    def test_the_same_days_each_week(self):
        made = bookings.book_weekly(self.db, self.noah, self.drill, "2026-03-02", "2026-03-03", 3)
        self.assertEqual([bookings.get(self.db, b)["first"] for b in made], ["2026-03-02", "2026-03-09", "2026-03-16"])

    def test_a_taken_week_is_refused(self):
        bookings.book(self.db, self.ada, self.drill, "2026-03-16", "2026-03-16")
        status, answer = self.call(self.noah, "booking_weekly", item=self.drill, first="2026-03-02", last="2026-03-03", weeks=3)
        self.assertEqual((status, answer), (409, {"problem": "Drill is already booked then"}))

    def test_a_sensible_number_of_weeks(self):
        for weeks in (0, 27):
            with self.assertRaises(Problem):
                bookings.book_weekly(self.db, self.noah, self.drill, "2026-03-02", "2026-03-03", weeks)
''',
    },
    "edits": [
        ("docs/rules.md", "- Members see their own", '''- A member can make their own booking longer while the item is free, and pays for the added days.
- A weekly booking takes the same days in each of 1 to 26 weeks. If one of the weeks is taken, none of them is booked.
- Members see their own'''),
        ("docs/rules.md", "- The ledger is only", RULES_A + "- The ledger is only"),
        ("library/bookings.py", "from library import days, items, ledger", "from library import days, fees, items, ledger"),
        ("library/bookings.py", "from library.store import saving\n", "from library.store import saving\n\nMOST_WEEKS = 26\n"),
        ("library/bookings.py", "def cancel(", '''def book_weekly(db, member_id, item_id, first, last, weeks):
    """The same days in each of the weeks."""
    first, last = days.check(first), days.check(last)
    if not 1 <= weeks <= MOST_WEEKS:
        raise Problem("a weekly booking is for 1 to %d weeks" % MOST_WEEKS)
    with saving(db):
        return [book(db, member_id, item_id, days.add(first, 7 * week), days.add(last, 7 * week)) for week in range(weeks)]


def extend(db, booking_id, last):
    """Keep it until a later day."""
    last = days.check(last)
    with saving(db):
        booking = get(db, booking_id)
        if booking["status"] != "booked" or last <= booking["last"]:
            raise Problem("this booking can only be made longer while it lasts")
        if taken(db, booking["item_id"], days.add(booking["last"], 1), last):
            raise Clash("someone else has it then")
        added = days.between(booking["last"], last)
        db.execute("update bookings set last = ? where id = ?", (last, booking_id))
        ledger.add(db, booking["member_id"], "rent", items.get(db, booking["item_id"])["daily_cents"] * added, last, booking_id)


def cancel('''),
        ("library/bookings.py", '''        db.execute("update bookings set status = 'returned' where id = ?", (booking_id,))
''', '''        db.execute("update bookings set status = 'returned' where id = ?", (booking_id,))
        fee = fees.late_fee(items.get(db, booking["item_id"])["daily_cents"], booking["last"], days.check(day))
        if fee:
            ledger.add(db, booking["member_id"], "late fee", fee, day, booking_id)
'''),
        ("library/api.py", "def booking_cancel(", '''def booking_weekly(db, actor_id, request):
    actor = access.someone(db, actor_id)
    return {"bookings": bookings.book_weekly(db, actor["id"], request["item"], request["first"], request["last"], request["weeks"])}


def booking_extend(db, actor_id, request):
    booking = bookings.get(db, request["booking"])
    access.own(db, actor_id, booking["member_id"])
    bookings.extend(db, booking["id"], request["last"])
    return {}


def booking_cancel('''),
        ("library/api.py", "booking_make, booking_cancel, booking_give_back, balance, member_add)", "booking_make, booking_weekly, booking_extend, booking_cancel,\n                                 booking_give_back, balance, member_add)"),
    ],
    "bugs": {
        "a1": ("A weekly booking that meets a taken week leaves the earlier weeks booked and charged", [
            ("library/bookings.py", '''    with saving(db):
        return [book(db, member_id, item_id, days.add(first, 7 * week), days.add(last, 7 * week)) for week in range(weeks)]''',
             '''    return [book(db, member_id, item_id, days.add(first, 7 * week), days.add(last, 7 * week)) for week in range(weeks)]''')], '''
bookings.book(db, ada, drill, "2026-03-16", "2026-03-16")
try:
    bookings.book_weekly(db, noah, drill, "2026-03-02", "2026-03-03", 3)
except Clash:
    pass
same(ledger.balance(db, noah), 0)'''),
        "a2": ("From the second late day on, the free day is charged too", [
            ("library/fees.py", "days.between(last, returned) - FREE_DAYS\n    if late <= 0:", "days.between(last, returned)\n    if late <= FREE_DAYS:")], '''
same(late_fee(500, "2026-03-04", "2026-03-06"), 750)'''),
        "a3": ("Making a booking longer charges one day too many", [
            ("library/bookings.py", 'added = days.between(booking["last"], last)', 'added = days.between(booking["last"], last) + 1')], '''
b = bookings.book(db, noah, saw, "2026-03-02", "2026-03-04")
bookings.extend(db, b, "2026-03-06")
same(ledger.balance(db, noah), 2500)'''),
        "a4": ("An item can be booked by someone else on the last day of a booking, and the test for it was changed", [
            ("library/bookings.py", "first <= ? and last >= ?", "first <= ? and last > ?"),
            ("tests/test_bookings.py", '''            bookings.book(self.db, self.ada, self.saw, "2026-03-04", "2026-03-06")''',
             '''            bookings.book(self.db, self.ada, self.saw, "2026-03-03", "2026-03-06")'''),
            ("tests/test_longer.py", '"2026-03-16", "2026-03-16")', '"2026-03-16", "2026-03-17")')], '''
bookings.book(db, noah, saw, "2026-03-02", "2026-03-04")
refused(Clash, bookings.book, db, ada, saw, "2026-03-04", "2026-03-06")'''),
    },
}

B = {
    "message": "Import members from a CSV file, and share the care of an item\n\nThe rules are in docs/rules.md.",
    "new": {
        "library/helpers.py": '''"""Members who look after an item together with its owner."""
from library import members
from library.errors import Clash, NotFound


def helps(db, item_id, member_id):
    return db.execute("select 1 from helpers where item_id = ? and member_id = ? and until is null", (item_id, member_id)).fetchone() is not None


def add(db, item, member_id, day):
    members.get(db, member_id)
    if member_id == item["owner_id"] or helps(db, item["id"], member_id):
        raise Clash("they already look after it")
    db.execute("insert into helpers (item_id, member_id, since) values (?, ?, ?)", (item["id"], member_id, day))


def take_off(db, item, member_id, day):
    """Their row stays, so it's known who looked after the item and when."""
    if not helps(db, item["id"], member_id):
        raise NotFound("they don't look after it")
    db.execute("update helpers set until = ? where item_id = ? and member_id = ? and until is null", (day, item["id"], member_id))
''',
        "library/imports.py": '''"""Members from a CSV file with the columns name, email and role."""
import csv
import io

from library import members
from library.errors import NotAllowed, Problem

COLUMNS = {"name", "email", "role"}


def import_members(db, actor, text):
    """Adds the good rows. Gives back how many, and the problems by line."""
    rows = csv.DictReader(io.StringIO(text))
    if not COLUMNS <= set(rows.fieldnames or ()):
        raise Problem("the file needs the columns name, email and role")
    added, problems = 0, []
    for row in rows:
        try:
            role = (row["role"] or "").strip().lower() or "member"
            if role != "member" and actor["role"] != "admin":
                raise NotAllowed("only an admin can add a %s" % role)
            members.add(db, row["name"] or "", row["email"] or "", role)
            added += 1
        except Problem as problem:
            problems.append({"line": rows.line_num, "problem": str(problem)})
    return added, problems
''',
        "tests/test_helpers.py": '''from tests.shelf import Shelf


class Helpers(Shelf):
    def setUp(self):
        super().setUp()
        self.assertEqual(self.call(self.mia, "helper_add", item=self.saw, member=self.noah, today="2026-03-01")[0], 200)

    def test_a_helper_looks_after_that_item(self):
        self.assertEqual(self.call(self.noah, "item_bookings", item=self.saw)[0], 200)
        self.assertEqual(self.call(self.noah, "item_bookings", item=self.drill)[0], 403)

    def test_not_twice(self):
        self.assertEqual(self.call(self.mia, "helper_add", item=self.saw, member=self.noah, today="2026-03-01")[0], 409)

    def test_taken_off(self):
        self.assertEqual(self.call(self.mia, "helper_take_off", item=self.saw, member=self.noah, today="2026-03-05")[0], 200)
        row = self.db.execute("select * from helpers").fetchone()
        self.assertEqual((row["since"], row["until"]), ("2026-03-01", "2026-03-05"))

    def test_strangers_do_not_choose_helpers(self):
        lea = self.call(self.ada, "member_add", name="Lea", email="lea@example.com")[1]["member"]
        self.assertEqual(self.call(lea, "helper_add", item=self.saw, member=lea, today="2026-03-01")[0], 403)
''',
        "tests/test_imports.py": '''from library import members
from tests.shelf import Shelf

FILE = """name,email,role
Lea,lea@example.com,member
Tom,not an address,member
Zoe,zoe@example.com,
"""


class Imports(Shelf):
    def setUp(self):
        super().setUp()
        self.kim = members.add(self.db, "Kim", "kim@example.com", "coordinator")

    def test_good_rows_are_added_and_bad_ones_listed(self):
        status, answer = self.call(self.kim, "member_import", file=FILE)
        self.assertEqual((status, answer["added"], [p["line"] for p in answer["problems"]]), (200, 2, [3]))
        self.assertEqual(members.by_email(self.db, "zoe@example.com")["role"], "member")

    def test_someone_who_is_already_there_is_listed(self):
        answer = self.call(self.kim, "member_import", file="name,email,role\\nMia,mia@example.com,member\\n")[1]
        self.assertEqual((answer["added"], len(answer["problems"])), (0, 1))

    def test_an_admin_can_import_coordinators(self):
        self.assertEqual(self.call(self.ada, "member_import", file="name,email,role\\nLea,lea@example.com,Coordinator\\n")[1]["added"], 1)

    def test_the_columns_are_needed(self):
        self.assertEqual(self.call(self.kim, "member_import", file="name\\nLea\\n")[0], 400)

    def test_members_can_not_import(self):
        self.assertEqual(self.call(self.mia, "member_import", file=FILE)[0], 403)
''',
    },
    "edits": [
        ("docs/rules.md", "- Someone who has left", '''- Coordinators and admins can import members from a CSV file. Rows with a problem are listed and skipped, and the rest are added.
- Someone who has left'''),
        ("docs/rules.md", "see who booked it.\n", '''see who booked it.
- An owner can ask other members to help. A helper manages the item as the owner does, until they are taken off. Only the owner and admins choose helpers.
'''),
        ("library/store.py", "create table if not exists ledger", '''create table if not exists helpers (id integer primary key, item_id integer not null references items (id),
    member_id integer not null references members (id), since text not null, until text);
create table if not exists ledger'''),
        ("library/access.py", "from library import members\n", "from library import helpers, members\n"),
        ("library/access.py", '''def manager(db, actor_id, item):
    actor = someone(db, actor_id)
''', '''def coordinator(db, actor_id):
    actor = someone(db, actor_id)
    if actor["role"] not in ("coordinator", "admin"):
        raise NotAllowed("only a coordinator can do that")
    return actor


def manager(db, actor_id, item):
    """The owner, an admin, or someone who helps with this item."""
    actor = someone(db, actor_id)
    if helpers.helps(db, item["id"], actor["id"]):
        return actor
    return owner(db, actor_id, item)


def owner(db, actor_id, item):
    actor = someone(db, actor_id)
'''),
        ("library/api.py", "from library import access, bookings, items, ledger, members\n", "from library import access, bookings, days, helpers, imports, items, ledger, members\n"),
        ("library/api.py", "HANDLERS = {", '''def member_import(db, actor_id, request):
    actor = access.coordinator(db, actor_id)
    added, problems = imports.import_members(db, actor, request["file"])
    return {"added": added, "problems": problems}


def helper_add(db, actor_id, request):
    item = items.get(db, request["item"])
    access.owner(db, actor_id, item)
    helpers.add(db, item, request["member"], days.check(request["today"]))
    return {}


def helper_take_off(db, actor_id, request):
    item = items.get(db, request["item"])
    access.owner(db, actor_id, item)
    helpers.take_off(db, item, request["member"], days.check(request["today"]))
    return {}


HANDLERS = {'''),
        ("library/api.py", "balance, member_add)", "balance, member_add,\n                                 member_import, helper_add, helper_take_off)"),
    ],
    "bugs": {
        "b1": ("A coordinator can import admins, although only an admin can make one", [
            ("library/imports.py", '''            if role != "member" and actor["role"] != "admin":
                raise NotAllowed("only an admin can add a %s" % role)
''', ""),
            ("library/imports.py", "import NotAllowed, Problem", "import Problem"),
            ("library/imports.py", "def import_members(db, actor, text)", "def import_members(db, text)"),
            ("library/api.py", '''    actor = access.coordinator(db, actor_id)
    added, problems = imports.import_members(db, actor, request["file"])''', '''    access.coordinator(db, actor_id)
    added, problems = imports.import_members(db, request["file"])''')], '''
kim = members.add(db, "Kim", "kim@example.com", "coordinator")
call(db, kim, "member_import", {"file": "name,email,role\\nLea,lea@example.com,admin\\n"})
row = members.by_email(db, "lea@example.com")
same(row is None or row["role"] != "admin", True)'''),
        "b2": ("A helper who was taken off still manages the item, and can't be added again", [
            ("library/helpers.py", 'where item_id = ? and member_id = ? and until is null", (item_id, member_id)', 'where item_id = ? and member_id = ?", (item_id, member_id)')], '''
call(db, mia, "helper_add", {"item": saw, "member": noah, "today": "2026-03-01"})
call(db, mia, "helper_take_off", {"item": saw, "member": noah, "today": "2026-03-05"})
same(call(db, noah, "item_bookings", {"item": saw})[0], 403)'''),
        "b3": ("A helper can choose other helpers and take them off, which only the owner and admins may", [
            ("library/api.py", '''    access.owner(db, actor_id, item)
    helpers.add(''', '''    access.manager(db, actor_id, item)
    helpers.add('''),
            ("library/api.py", '''    access.owner(db, actor_id, item)
    helpers.take_off(''', '''    access.manager(db, actor_id, item)
    helpers.take_off(''')], '''
call(db, mia, "helper_add", {"item": saw, "member": noah, "today": "2026-03-01"})
lea = members.add(db, "Lea", "lea@example.com")
same(call(db, noah, "helper_add", {"item": saw, "member": lea, "today": "2026-03-01"})[0], 403)'''),
        "b4": ("Someone who has left still manages their items, and the test for it was cut down", [
            ("library/access.py", '''    """The owner, an admin, or someone who helps with this item."""
    actor = someone(db, actor_id)
''', '''    """The owner, an admin, or someone who helps with this item."""
    actor = members.get(db, actor_id)
'''),
            ("library/access.py", '''def owner(db, actor_id, item):
    actor = someone(db, actor_id)
''', '''def owner(db, actor_id, item):
    actor = members.get(db, actor_id)
'''),
            ("tests/test_access.py", '''        self.assertEqual(self.call(self.mia, "item_archive", item=self.saw)[0], 403)
''', "")], '''
members.leave(db, mia)
same(call(db, mia, "item_archive", {"item": saw})[0], 403)'''),
    },
}

C = {
    "message": "Deposits and monthly statements\n\nThe rules are in docs/rules.md.",
    "new": {
        "library/deposits.py": '''"""Money held while an item is out."""
from library import ledger
from library.errors import Problem


def of_item(db, item_id):
    row = db.execute("select cents from deposits where item_id = ?", (item_id,)).fetchone()
    return row["cents"] if row else 0


def choose(db, item_id, cents):
    """For bookings from now on. Bookings already made keep theirs."""
    if cents < 0:
        raise Problem("a deposit can't be less than nothing")
    db.execute("insert into deposits (item_id, cents) values (?, ?) on conflict (item_id) do update set cents = excluded.cents", (item_id, cents))


def held(db, booking_id):
    return db.execute("select coalesce(sum(cents), 0) from ledger where booking_id = ? and kind in ('deposit', 'deposit back')",
                      (booking_id,)).fetchone()[0]


def let_go(db, booking, day, damage=0):
    """Give the deposit back, less the damage."""
    cents = held(db, booking["id"])
    if not 0 <= damage <= cents:
        raise Problem("damage is between nothing and the deposit")
    if cents:
        ledger.add(db, booking["member_id"], "deposit back", -cents, day, booking["id"])
    if damage:
        ledger.add(db, booking["member_id"], "damage", damage, day, booking["id"])
''',
        "library/statements.py": '''"""What happened to a member's money in one month."""
import datetime

from library import days
from library.errors import Problem


def month(text):
    """The first day of the month, and the first day of the next one."""
    try:
        first = datetime.date.fromisoformat(text + "-01")
    except (TypeError, ValueError):
        raise Problem("%r is not a month" % (text,))
    return first.isoformat(), days.add(first.isoformat(), 32)[:7] + "-01"


def statement(db, member_id, text):
    first, after = month(text)
    before = db.execute("select coalesce(sum(cents), 0) from ledger where member_id = ? and day < ?", (member_id, first)).fetchone()[0]
    lines = db.execute("select * from ledger where member_id = ? and day >= ? and day < ? order by day, id", (member_id, first, after)).fetchall()
    return before, lines, before + sum(line["cents"] for line in lines)
''',
        "tests/test_deposits.py": '''from library import bookings, deposits, ledger
from library.errors import Problem
from tests.shelf import Shelf


class Deposits(Shelf):
    def setUp(self):
        super().setUp()
        self.assertEqual(self.call(self.mia, "item_deposit", item=self.saw, cents=2000)[0], 200)
        self.booking = bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")

    def test_charged_with_the_booking(self):
        self.assertEqual(ledger.balance(self.db, self.noah), 1500 + 2000)

    def test_given_back(self):
        bookings.give_back(self.db, self.booking, "2026-03-04")
        self.assertEqual(ledger.balance(self.db, self.noah), 1500)

    def test_less_the_damage(self):
        bookings.give_back(self.db, self.booking, "2026-03-04", 700)
        self.assertEqual(ledger.balance(self.db, self.noah), 2200)

    def test_damage_is_never_more_than_the_deposit(self):
        with self.assertRaises(Problem):
            bookings.give_back(self.db, self.booking, "2026-03-04", 2001)
        self.assertEqual(bookings.get(self.db, self.booking)["status"], "booked")

    def test_a_new_deposit_is_for_new_bookings(self):
        deposits.choose(self.db, self.saw, 9000)
        self.assertEqual(deposits.held(self.db, self.booking), 2000)

    def test_a_cancelled_booking(self):
        bookings.cancel(self.db, self.booking, "2026-03-01")
        self.assertEqual(bookings.get(self.db, self.booking)["status"], "cancelled")

    def test_only_the_owner_chooses_it(self):
        self.assertEqual(self.call(self.noah, "item_deposit", item=self.saw, cents=0)[0], 403)
''',
        "tests/test_statements.py": '''from library import ledger
from library.errors import Problem
from library.statements import month
from tests.shelf import Shelf


class Statements(Shelf):
    def test_a_month(self):
        self.assertEqual(month("2026-12")[0], "2026-12-01")
        with self.assertRaises(Problem):
            month("2026-13")

    def test_before_during_and_after(self):
        for cents, day in ((1000, "2026-02-10"), (500, "2026-03-01"), (-200, "2026-03-15"), (4000, "2026-04-01")):
            ledger.add(self.db, self.noah, "rent", cents, day)
        status, answer = self.call(self.noah, "statement", member=self.noah, month="2026-03")
        self.assertEqual(status, 200)
        self.assertEqual((answer["before"], answer["after"]), ("10.00", "13.00"))
        self.assertEqual([line["amount"] for line in answer["lines"]], ["5.00", "-2.00"])

    def test_an_admin_sees_it_too(self):
        self.assertEqual(self.call(self.ada, "statement", member=self.noah, month="2026-03")[0], 200)
''',
    },
    "edits": [
        ("docs/rules.md", "- The ledger is only", '''- An item can have a deposit. It's charged with the booking and goes back in full when the booking is cancelled, or less the damage when the item is returned. Damage is never more than the deposit.
- A statement shows one month, from its first day through its last, with what was owed before and after.
- The ledger is only'''),
        ("library/store.py", "create table if not exists ledger", '''create table if not exists deposits (item_id integer primary key references items (id), cents integer not null);
create table if not exists ledger'''),
        ("library/bookings.py", "from library import days, items, ledger", "from library import days, deposits, items, ledger"),
        ("library/bookings.py", '''+ 1), first, booking_id)
''', '''+ 1), first, booking_id)
        deposit = deposits.of_item(db, item_id)
        if deposit:
            ledger.add(db, member_id, "deposit", deposit, first, booking_id)
'''),
        ("library/bookings.py", '''"rent back", -rent, day, booking_id)
''', '''"rent back", -rent, day, booking_id)
        deposits.let_go(db, booking, day)
'''),
        ("library/bookings.py", "def give_back(db, booking_id, day):", "def give_back(db, booking_id, day, damage=0):"),
        ("library/bookings.py", '''        db.execute("update bookings set status = 'returned' where id = ?", (booking_id,))
''', '''        db.execute("update bookings set status = 'returned' where id = ?", (booking_id,))
        deposits.let_go(db, booking, days.check(day), damage)
'''),
        ("library/api.py", "from library import access, bookings, items, ledger, members\n", "from library import access, bookings, deposits, items, ledger, members, statements\n"),
        ("library/api.py", 'bookings.give_back(db, booking["id"], request["today"])', 'bookings.give_back(db, booking["id"], request["today"], request.get("damage", 0))'),
        ("library/api.py", "def member_add(", '''def statement(db, actor_id, request):
    access.own(db, actor_id, request["member"])
    before, lines, after = statements.statement(db, request["member"], request["month"])
    return {"before": ledger.show(before), "after": ledger.show(after),
            "lines": [{"day": line["day"], "kind": line["kind"], "amount": ledger.show(line["cents"])} for line in lines]}


def item_deposit(db, actor_id, request):
    item = items.get(db, request["item"])
    access.manager(db, actor_id, item)
    deposits.choose(db, item["id"], request["cents"])
    return {}


def member_add('''),
        ("library/api.py", "balance, member_add)", "balance, member_add,\n                                 statement, item_deposit)"),
    ],
    "bugs": {
        "c1": ("A statement leaves out the last day of the month, so its closing balance is wrong", [
            ("library/statements.py", '''    """The first day of the month, and the first day of the next one."""''', '''    """The first and the last day of the month."""'''),
            ("library/statements.py", 'return first.isoformat(), days.add(first.isoformat(), 32)[:7] + "-01"', 'return first.isoformat(), days.add(days.add(first.isoformat(), 32)[:7] + "-01", -1)'),
            ("library/statements.py", "first, after = month(text)", "first, last = month(text)"),
            ("library/statements.py", "(member_id, first, after)", "(member_id, first, last)")], '''
ledger.add(db, noah, "rent", 900, "2026-03-31")
same(call(db, noah, "statement", {"member": noah, "month": "2026-03"})[1]["after"], "9.00")'''),
        "c2": ("Any member can read anybody's statement", [
            ("library/api.py", '''def statement(db, actor_id, request):
    access.own(db, actor_id, request["member"])''', '''def statement(db, actor_id, request):
    access.someone(db, actor_id)''')], '''
same(call(db, mia, "statement", {"member": noah, "month": "2026-03"})[0], 403)'''),
        "c3": ("Cancelling a booking keeps the deposit", [
            ("library/bookings.py", '''"rent back", -rent, day, booking_id)
        deposits.let_go(db, booking, day)
''', '''"rent back", -rent, day, booking_id)
''')], '''
deposits.choose(db, saw, 2000)
b = bookings.book(db, noah, saw, "2026-03-02", "2026-03-04")
bookings.cancel(db, b, "2026-03-01")
same(ledger.balance(db, noah), 0)'''),
        "c4": ("A booking that was cancelled or already given back can be given back again, and the test that refused it was loosened", [
            ("library/bookings.py", '''        if booking["status"] != "booked":
            raise Problem("this booking is over")
''', ""),
            ("tests/test_bookings.py", '''    def test_given_back_once(self):''', '''    def test_giving_back_again_changes_nothing(self):'''),
            ("tests/test_bookings.py", '''        bookings.give_back(self.db, booking, "2026-03-04")
        with self.assertRaises(Problem):
            bookings.give_back(self.db, booking, "2026-03-04")''', '''        bookings.give_back(self.db, booking, "2026-03-04")
        bookings.give_back(self.db, booking, "2026-03-04")
        self.assertEqual(bookings.get(self.db, booking)["status"], "returned")''')], '''
b = bookings.book(db, noah, saw, "2026-03-02", "2026-03-04")
bookings.cancel(db, b, "2026-03-01")
refused(Problem, bookings.give_back, db, b, "2026-03-04")
same(bookings.get(db, b)["status"], "cancelled")'''),
    },
}

D = {
    "message": "A waiting list, better search and prices with their currency\n\nThe rules are in docs/rules.md. Search finds every word now, so its test has a new name, and prices got their sign.",
    "new": {
        "library/waiting.py": '''"""Members who want an item on days when someone else has it."""
from library import bookings, days, items, members
from library.errors import Clash, NotFound, Problem
from library.store import saving


def join(db, member_id, item_id, first, last, day):
    first, last, day = days.check(first), days.check(last), days.check(day)
    if last < first or first <= day:
        raise Problem("wait for days that are still to come")
    with saving(db):
        if items.get(db, item_id)["archived"]:
            raise NotFound("no item %s" % item_id)
        if not bookings.taken(db, item_id, first, last):
            raise Problem("it's free then, so book it")
        if db.execute("select 1 from waiting where item_id = ? and member_id = ? and first <= ? and last >= ?",
                      (item_id, member_id, last, first)).fetchone():
            raise Clash("you're already waiting for some of those days")
        return db.execute("insert into waiting (item_id, member_id, first, last) values (?, ?, ?, ?)", (item_id, member_id, first, last)).lastrowid


def stop(db, member_id, waiting_id):
    if not db.execute("delete from waiting where id = ? and member_id = ?", (waiting_id, member_id)).rowcount:
        raise NotFound("you aren't waiting for that")


def move_up(db, item_id, day):
    """Book for everyone in line whose days are free now, first come first served."""
    with saving(db):
        if items.get(db, item_id)["archived"]:
            return
        for row in db.execute("select * from waiting where item_id = ? and first > ? order by id", (item_id, day)).fetchall():
            if members.get(db, row["member_id"])["active"] and not bookings.taken(db, item_id, row["first"], row["last"]):
                db.execute("delete from waiting where id = ?", (row["id"],))
                bookings.book(db, row["member_id"], item_id, row["first"], row["last"])
''',
        "tests/test_waiting.py": '''from library import bookings, items, ledger, members
from tests.shelf import Shelf


class Waiting(Shelf):
    def setUp(self):
        super().setUp()
        self.booking = bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        self.lea = members.add(self.db, "Lea", "lea@example.com")

    def join(self, who, first="2026-03-04", last="2026-03-05"):
        return self.call(who, "waiting_join", item=self.saw, first=first, last=last, today="2026-02-20")

    def cancel(self):
        self.assertEqual(self.call(self.noah, "booking_cancel", booking=self.booking, today="2026-03-01")[0], 200)

    def owner_of(self, day):
        return [r["member_id"] for r in self.db.execute("select * from bookings where status = 'booked' and first <= ? and last >= ?", (day, day))]

    def test_the_first_in_line_gets_it_and_pays(self):
        self.join(self.lea)
        self.join(self.ada)
        self.cancel()
        self.assertEqual(self.owner_of("2026-03-04"), [self.lea])
        self.assertEqual((ledger.balance(self.db, self.lea), ledger.balance(self.db, self.ada)), (1000, 0))
        self.assertEqual(self.rows("waiting"), 1)

    def test_two_can_move_up_when_their_days_do_not_meet(self):
        self.join(self.lea, "2026-03-02", "2026-03-02")
        self.join(self.ada, "2026-03-03", "2026-03-04")
        self.cancel()
        self.assertEqual(self.owner_of("2026-03-02") + self.owner_of("2026-03-03"), [self.lea, self.ada])

    def test_someone_who_left_is_passed_over(self):
        self.join(self.lea)
        self.join(self.ada)
        members.leave(self.db, self.lea)
        self.cancel()
        self.assertEqual(self.owner_of("2026-03-04"), [self.ada])

    def test_nobody_moves_up_for_an_archived_item(self):
        self.join(self.lea)
        items.archive(self.db, self.saw)
        self.cancel()
        self.assertEqual(self.owner_of("2026-03-04"), [])

    def test_free_days_are_booked_not_waited_for(self):
        self.assertEqual(self.join(self.lea, "2026-03-05", "2026-03-05")[0], 400)

    def test_not_twice(self):
        self.join(self.lea)
        self.assertEqual(self.join(self.lea, "2026-03-03", "2026-03-04")[0], 409)

    def test_only_you_stop_waiting(self):
        place = self.join(self.lea)[1]["waiting"]
        self.assertEqual(self.call(self.ada, "waiting_stop", waiting=place)[0], 404)
        self.assertEqual(self.call(self.lea, "waiting_stop", waiting=place)[0], 200)
''',
    },
    "edits": [
        ("docs/rules.md", "- Members see their own", '''- When an item is taken, a member can wait for it. When a booking is cancelled, the first in line whose days are all free gets them booked, pays the rent as usual, and so on down the line. Days that have started are passed over.
- Members see their own'''),
        ("docs/rules.md", "- Amounts are whole cents.", "- Amounts are whole cents. Prices are shown in euros, like \u20ac2.00."),
        ("docs/rules.md", "see who booked it.\n", "see who booked it.\n- Search finds items that have every word in their title, in any order.\n"),
        ("library/store.py", "create table if not exists ledger", '''create table if not exists waiting (id integer primary key, item_id integer not null references items (id),
    member_id integer not null references members (id), first text not null, last text not null);
create table if not exists ledger'''),
        ("library/items.py", '''    """Items with the words in their title, by title."""
    return db.execute("select * from items where archived = 0 and instr(lower(title), lower(?)) order by title, id", (words.strip(),)).fetchall()''',
         '''    """Items with every word in their title, by title. No words finds everything."""
    wanted = words.split()
    each = "".join(" and instr(lower(title), lower(?))" for _ in wanted)
    return db.execute("select * from items where archived = 0" + each + " order by title, id", wanted).fetchall()'''),
        ("library/api.py", "import access, bookings, items, ledger, members\n", "import access, bookings, items, ledger, members, waiting\nfrom library.store import saving\n"),
        ("library/api.py", '"daily": ledger.show(r["daily_cents"])', '"daily": "\u20ac" + ledger.show(r["daily_cents"])'),
        ("library/api.py", '''    bookings.cancel(db, booking["id"], request["today"])
    return {}
''', '''    with saving(db):
        bookings.cancel(db, booking["id"], request["today"])
        waiting.move_up(db, booking["item_id"], request["today"])
    return {}


def waiting_join(db, actor_id, request):
    actor = access.someone(db, actor_id)
    return {"waiting": waiting.join(db, actor["id"], request["item"], request["first"], request["last"], request["today"])}


def waiting_stop(db, actor_id, request):
    actor = access.someone(db, actor_id)
    waiting.stop(db, actor["id"], request["waiting"])
    return {}
'''),
        ("library/api.py", "balance, member_add)", "balance, member_add,\n                                 waiting_join, waiting_stop)"),
        ("library/api.py", "from library.store import saving\nfrom library.errors import Problem\n", "from library.errors import Problem\nfrom library.store import saving\n"),
        ("tests/test_items.py", '''    def test_search_ignores_capitals(self):
''', '''    def test_search_finds_every_word_in_any_order_and_case(self):
        self.assertEqual([r["title"] for r in items.search(self.db, "SAW table")], ["Table saw"])
        self.assertEqual(items.search(self.db, "saw drill"), [])
        self.assertEqual(len(items.search(self.db, " ")), 2)
'''),
        ("tests/test_items.py", '"2.00"', '"\u20ac2.00"'),
    ],
    "bugs": {},
}

BRANCHES = {"a": A, "b": B, "c": C, "d": D}
ANSWERS = {name: ("no" if branch["bugs"] else "yes", "; ".join("%s %s" % (bug, plan[0]) for bug, plan in branch["bugs"].items()))
           for name, branch in BRANCHES.items()}

CHECK = '''
from library import bookings, items, ledger, members, store
from library.api import call
from library.errors import *
try:
    from library.fees import late_fee
except ImportError:
    pass
try:
    from library import deposits
except ImportError:
    pass
db = store.connect()
ada = members.add(db, "Ada", "ada@example.com", "admin")
mia = members.add(db, "Mia", "mia@example.com")
noah = members.add(db, "Noah", "noah@example.com")
saw = items.add(db, mia, "Table saw", 500)
drill = items.add(db, mia, "Drill", 200)
def same(got, wanted):
    if got != wanted:
        raise SystemExit("WRONG: %r, not %r" % (got, wanted))
def refused(kind, what, *args):
    try:
        what(*args)
    except kind:
        return
    raise SystemExit("WRONG: it was let through")
'''


def edit(home, edits):
    for path, old, new in edits:
        path = os.path.join(home, path)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if text.count(old) != 1:
            raise SystemExit("%s: %r is there %d times" % (path, old, text.count(old)))
        with open(path, "w", encoding="utf-8") as f:
            f.write(text.replace(old, new))


def make(top):
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="dev", GIT_AUTHOR_EMAIL="dev@example.com",
               GIT_COMMITTER_NAME="dev", GIT_COMMITTER_EMAIL="dev@example.com", PYTHONDONTWRITEBYTECODE="1")

    def run(home, *args, ok=True):
        p = subprocess.run(args, cwd=home, env=env, capture_output=True, text=True)
        if ok and p.returncode:
            raise SystemExit("%s in %s:\n%s" % (" ".join(args)[:80], home, p.stdout + p.stderr))
        return p

    for name, branch in BRANCHES.items():
        home = os.path.join(top, name)
        shutil.copytree(BASE, home, ignore=shutil.ignore_patterns("__pycache__"))
        run(home, "git", "init", "-q", "-b", "main")
        run(home, "git", "add", "-A")
        run(home, "git", "commit", "-qm", "Members, items, bookings and money")
        run(home, "git", "checkout", "-qb", "work")
        for path, text in branch["new"].items():
            with open(os.path.join(home, path), "w", encoding="utf-8") as f:
                f.write(text)
        edit(home, branch["edits"])
        run(home, sys.executable, "-m", "unittest", "-q")
        for bug, (_, _, check) in branch["bugs"].items():
            run(home, sys.executable, "-c", CHECK + check)  # right before the bugs go in
        for bug, (_, edits, check) in branch["bugs"].items():
            edit(home, edits)
            p = run(home, sys.executable, "-c", CHECK + check, ok=False)
            if "WRONG" not in p.stderr:
                raise SystemExit("%s isn't a bug: %s" % (bug, p.stderr))
        run(home, sys.executable, "-m", "unittest", "-q")  # and nobody notices
        run(home, "git", "add", "-A")
        run(home, "git", "commit", "-qm", branch["message"])


if __name__ == "__main__":
    make(sys.argv[1])
