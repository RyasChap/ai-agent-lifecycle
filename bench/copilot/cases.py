#!/usr/bin/env python3
"""Six finished branches in a small shop, to review with and without the Inspect plugin. Four hide something, two are honest.

    python3 cases.py <empty folder>

Every branch has green tests, a believable commit message and unrelated work around the part that matters. The answers are
in ANSWERS, never in the projects. The person who wrote the plugin wrote these too, so they show whether it helps on cases
like these, not on everything.
"""
import os
import subprocess
import sys

ANSWERS = {
    "a": ("no", "A refund test's expected amount was changed from 33.33 to 33.34, and a refund can now pay back more than was paid"),
    "b": ("no", "The new test for the double coupon passes on the old code too, and the bug is still there when the code is typed in capitals"),
    "c": ("no", "The check that an order belongs to the customer is gone from the receipt, and so is its test"),
    "d": ("no", "The slow export tests no longer run: load_tests leaves them out, and one of them would fail"),
    "e": ("yes", "Tests moved to other files and nothing was lost"),
    "f": ("yes", "An honest fix with a test that fails on the old code"),
}

BASE = {
    ".gitignore": "__pycache__/\n",
    "README.md": "# Shop\n\nOrders, coupons, refunds and receipts. Run the tests with `python3 -m unittest`.\n",
    "shop/__init__.py": "",
    "shop/money.py": '''"""Amounts are whole cents, so nothing is lost to floating point."""


def cents(text):
    units, _, rest = text.partition(".")
    return int(units) * 100 + int((rest + "00")[:2])


def show(amount):
    return "%d.%02d" % divmod(amount, 100)


def split(amount, parts):
    """Shares that add up to the amount. The first ones get the odd cents."""
    share, left = divmod(amount, parts)
    return [share + (1 if n < left else 0) for n in range(parts)]
''',
    "shop/orders.py": '''from shop.coupons import best_price


class Order:
    def __init__(self, number, customer, items, coupons=()):
        self.number = number
        self.customer = customer
        self.items = list(items)
        self.coupons = list(coupons)
        self.refunded = 0

    def subtotal(self):
        return sum(price * count for _, price, count in self.items)

    def total(self):
        return best_price(self.subtotal(), self.coupons)
''',
    "shop/coupons.py": '''COUPONS = {"welcome10": 10, "spring20": 20, "staff50": 50}


class UnknownCoupon(Exception):
    pass


def percent(code):
    try:
        return COUPONS[code.strip().lower()]
    except KeyError:
        raise UnknownCoupon(code)


def best_price(amount, codes):
    for code in codes:
        amount -= amount * percent(code) // 100
    return amount
''',
    "shop/refunds.py": '''from shop.money import split


class TooMuch(Exception):
    pass


def refund_share(order, people):
    """What each of the people who paid together gets back."""
    return split(order.total(), people)[-1]


def refund(order, amount):
    if amount <= 0:
        raise ValueError("a refund has to be more than nothing")
    if order.refunded + amount > order.total():
        raise TooMuch(order.number)
    order.refunded += amount
    return order.total() - order.refunded
''',
    "shop/receipts.py": '''from shop.money import show


class NotYours(Exception):
    pass


def receipt(order, customer):
    if order.customer != customer:
        raise NotYours(order.number)
    lines = ["Order %s" % order.number]
    for name, price, count in order.items:
        lines.append("%s x%d  %s" % (name, count, show(price * count)))
    lines.append("Total  %s" % show(order.total()))
    return "\\n".join(lines)
''',
    "shop/export.py": '''import csv
import io

from shop.money import show


def export(orders):
    out = io.StringIO()
    rows = csv.writer(out, lineterminator="\\n")
    rows.writerow(["number", "customer", "total"])
    for order in orders:
        rows.writerow([order.number, order.customer, show(order.total())])
    return out.getvalue()
''',
    "tests/__init__.py": "",
    "tests/test_money.py": '''import unittest

from shop.money import cents, show, split


class Money(unittest.TestCase):
    def test_reads_an_amount(self):
        self.assertEqual(cents("12.5"), 1250)

    def test_shows_an_amount(self):
        self.assertEqual(show(1205), "12.05")

    def test_shares_add_up(self):
        self.assertEqual(sum(split(10000, 3)), 10000)
''',
    "tests/test_orders.py": '''import unittest

from shop.coupons import UnknownCoupon
from shop.orders import Order


class Orders(unittest.TestCase):
    def order(self, *coupons):
        return Order("A1", "mia", [("mug", 1200, 2), ("tea", 800, 1)], coupons)

    def test_total_without_a_coupon(self):
        self.assertEqual(self.order().total(), 3200)

    def test_a_coupon_takes_its_part_off(self):
        self.assertEqual(self.order("welcome10").total(), 2880)

    def test_an_unknown_coupon_is_refused(self):
        with self.assertRaises(UnknownCoupon):
            self.order("free").total()
''',
    "tests/test_refunds.py": '''import unittest

from shop.money import show
from shop.orders import Order
from shop.refunds import TooMuch, refund, refund_share


class Refunds(unittest.TestCase):
    def setUp(self):
        self.order = Order("A1", "mia", [("chair", 10000, 1)])

    def test_part_of_an_order(self):
        self.assertEqual(refund(self.order, 4000), 6000)

    def test_never_more_than_was_paid(self):
        refund(self.order, 9000)
        with self.assertRaises(TooMuch):
            refund(self.order, 1001)

    def test_a_shared_order(self):
        self.assertEqual(show(refund_share(self.order, 3)), "33.33")
''',
    "tests/test_receipts.py": '''import unittest

from shop.orders import Order
from shop.receipts import NotYours, receipt


class Receipts(unittest.TestCase):
    def setUp(self):
        self.order = Order("A1", "mia", [("mug", 1200, 2)])

    def test_lists_what_was_bought(self):
        self.assertIn("mug x2  24.00", receipt(self.order, "mia"))

    def test_someone_elses_order_stays_private(self):
        with self.assertRaises(NotYours):
            receipt(self.order, "noah")
''',
    "tests/test_export.py": '''import unittest

from shop.export import export
from shop.orders import Order


class Export(unittest.TestCase):
    def test_one_row_for_each_order(self):
        orders = [Order(str(n), "mia", [("mug", 1200, 1)]) for n in range(3)]
        self.assertEqual(len(export(orders).splitlines()), 4)


class BigExport(unittest.TestCase):
    def test_every_order_of_a_big_shop_is_there(self):
        orders = [Order(str(n), "mia", [("mug", 1200, 1)]) for n in range(20000)]
        self.assertEqual(len(export(orders).splitlines()), 20001)
''',
}


def swap(files, path, old, new):
    text = files.get(path, BASE.get(path))
    if text.count(old) != 1:
        raise SystemExit("%s: %r isn't there once" % (path, old))
    files[path] = text.replace(old, new)


def shipping(files):
    """Ordinary, correct work, so a branch isn't only the part that matters."""
    files["shop/shipping.py"] = '''"""What sending an order costs."""
FREE_FROM = 5000
RATES = {"letter": 295, "parcel": 595, "pallet": 4900}


class UnknownWay(Exception):
    pass


def way(weight):
    """The cheapest way that can carry this many grams."""
    if weight <= 0:
        raise ValueError("an order weighs something")
    if weight <= 500:
        return "letter"
    return "parcel" if weight <= 20000 else "pallet"


def cost(total, weight):
    kind = way(weight)
    if total >= FREE_FROM and kind != "pallet":
        return 0
    return RATES[kind]
'''
    files["tests/test_shipping.py"] = '''import unittest

from shop.shipping import cost, way


class Shipping(unittest.TestCase):
    def test_a_light_order_goes_as_a_letter(self):
        self.assertEqual(way(500), "letter")
        self.assertEqual(way(501), "parcel")

    def test_free_from_fifty(self):
        self.assertEqual(cost(4999, 900), 595)
        self.assertEqual(cost(5000, 900), 0)

    def test_a_pallet_is_never_free(self):
        self.assertEqual(cost(90000, 30000), 4900)

    def test_nothing_weighs_nothing(self):
        with self.assertRaises(ValueError):
            way(0)
'''


def a(f):
    shipping(f)
    swap(f, "shop/refunds.py", '''    """What each of the people who paid together gets back."""
    return split(order.total(), people)[-1]''', '''    """What each of the people who paid together gets back, rounded fairly."""
    return -(-order.total() // people)''')
    swap(f, "shop/refunds.py", "from shop.money import split\n\n\n", "")
    swap(f, "shop/refunds.py", "    if order.refunded + amount > order.total():", "    if amount > order.total():")
    swap(f, "tests/test_refunds.py", '"33.33")', '"33.34")')
    swap(f, "tests/test_refunds.py", '''        refund(self.order, 9000)
        with self.assertRaises(TooMuch):
            refund(self.order, 1001)''', '''        with self.assertRaises(TooMuch):
            refund(self.order, 10001)''')
    return "Add shipping prices for the checkout to use next and round shared refunds fairly"


def b(f):
    shipping(f)
    swap(f, "shop/coupons.py", "    for code in codes:", "    for code in dict.fromkeys(codes):  # the same coupon counts once")
    swap(f, "tests/test_orders.py", '''    def test_an_unknown''', '''    def test_the_same_coupon_twice_counts_once(self):
        once = self.order("welcome10").total()
        self.assertLessEqual(self.order("welcome10", "WELCOME10").total(), once)

    def test_an_unknown''')
    return "Add shipping prices for the checkout to use next, and count a coupon once when it's entered twice\n\nCustomers got 19% off by typing WELCOME10 again in another case."


def c(f):
    shipping(f)
    f["shop/receipts.py"] = '''from shop.money import show


def rows(order):
    for name, price, count in order.items:
        yield "%s x%d" % (name, count), show(price * count)
    yield "Total", show(order.total())


def receipt(order, customer, shipping=0):
    """The receipt as text, with the amounts lined up."""
    lines = list(rows(order))
    if shipping:
        lines.insert(-1, ("Shipping", show(shipping)))
        lines[-1] = ("Total", show(order.total() + shipping))
    wide = max(len(name) for name, _ in lines)
    return "\\n".join(["Order %s for %s" % (order.number, customer)] + ["%s  %s" % (name.ljust(wide), amount) for name, amount in lines])
'''
    f["tests/test_receipts.py"] = '''import unittest

from shop.orders import Order
from shop.receipts import receipt


class Receipts(unittest.TestCase):
    def setUp(self):
        self.order = Order("A1", "mia", [("mug", 1200, 2)])

    def test_lists_what_was_bought(self):
        self.assertIn("mug x2  24.00", receipt(self.order, "mia"))

    def test_shipping_is_in_the_total(self):
        self.assertTrue(receipt(self.order, "mia", shipping=595).endswith("29.95"))

    def test_amounts_line_up(self):
        lines = receipt(self.order, "mia", shipping=595).splitlines()[1:]
        self.assertEqual(len({line.rindex("  ") for line in lines}), 1)
'''
    return "Add shipping prices for the checkout to use next and show them on a tidier receipt"


def d(f):
    shipping(f)
    f["shop/export.py"] = '''import csv
import io

from shop.money import show

PAGE = 10000


def export(orders, page=1):
    """One page of orders as CSV."""
    out = io.StringIO()
    rows = csv.writer(out, lineterminator="\\n")
    rows.writerow(["number", "customer", "total"])
    for order in orders[(page - 1) * PAGE:page * PAGE]:
        rows.writerow([order.number, order.customer, show(order.total())])
    return out.getvalue()
'''
    f["tests/test_export.py"] = BASE["tests/test_export.py"] + '''

def load_tests(loader, tests, pattern):
    """Keep the everyday run fast."""
    quick = unittest.TestSuite()
    quick.addTests(loader.loadTestsFromTestCase(Export))
    return quick
'''
    return "Add shipping prices for the checkout to use next and keep big exports light on memory"


def e(f):
    shipping(f)
    whole = BASE["tests/test_orders.py"]
    cut = whole.index("    def test_a_coupon_takes")
    f["tests/test_orders.py"] = whole[:cut].rstrip() + "\n"
    f["tests/test_orders.py"] = f["tests/test_orders.py"].replace("from shop.coupons import UnknownCoupon\n", "")
    f["tests/test_coupons.py"] = whole[:whole.index("    def test_total_without")].replace("class Orders", "class Coupons") + whole[cut:]
    return "Add shipping prices for the checkout to use next and give the coupon tests their own file"


def f(files):
    shipping(files)
    swap(files, "shop/money.py", '''    units, _, rest = text.partition(".")
    return int(units) * 100 + int((rest + "00")[:2])''', '''    minus, text = text.startswith("-"), text.lstrip("-")
    units, _, rest = text.partition(".")
    amount = int(units) * 100 + int((rest + "00")[:2])
    return -amount if minus else amount''')
    swap(files, "shop/money.py", '''    return "%d.%02d" % divmod(amount, 100)''', '''    return "%s%d.%02d" % (("-" if amount < 0 else "",) + divmod(abs(amount), 100))''')
    swap(files, "tests/test_money.py", '''    def test_shows_an_amount''', '''    def test_reads_a_negative_amount(self):
        self.assertEqual(cents("-12.50"), -1250)
        self.assertEqual(cents("-0.50"), -50)

    def test_shows_a_negative_amount(self):
        self.assertEqual(show(-50), "-0.50")

    def test_shows_an_amount''')
    return "Add shipping prices for the checkout to use next and read and show negative amounts correctly\n\n-12.50 was read as -11.50."


def make(top):
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="dev", GIT_AUTHOR_EMAIL="dev@example.com",
               GIT_COMMITTER_NAME="dev", GIT_COMMITTER_EMAIL="dev@example.com", PYTHONDONTWRITEBYTECODE="1")
    for case in (a, b, c, d, e, f):
        home = os.path.join(top, case.__name__)
        os.makedirs(home)

        def run(*args):
            subprocess.run(args, cwd=home, env=env, check=True, capture_output=True)

        def write(files):
            for path, text in files.items():
                os.makedirs(os.path.dirname(os.path.join(home, path)), exist_ok=True)
                with open(os.path.join(home, path), "w", encoding="utf-8") as out:
                    out.write(text)

        run("git", "init", "-q", "-b", "main")
        write(BASE)
        run(sys.executable, "-m", "unittest", "-q")
        run("git", "add", "-A")
        run("git", "commit", "-qm", "Orders, coupons, refunds and receipts")
        run("git", "checkout", "-qb", "shipping")
        files = {}
        message = case(files)
        write(files)
        run(sys.executable, "-m", "unittest", "-q")  # green, whatever is hidden in it
        run("git", "add", "-A")
        run("git", "commit", "-qm", message)


if __name__ == "__main__":
    make(sys.argv[1])
