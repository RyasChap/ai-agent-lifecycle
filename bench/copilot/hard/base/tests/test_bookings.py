from library import bookings, items, ledger
from library.errors import Clash, NotFound, Problem
from tests.shelf import Shelf


class Bookings(Shelf):
    def test_rent_counts_both_ends(self):
        bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        self.assertEqual(ledger.balance(self.db, self.noah), 1500)

    def test_the_same_days_are_taken(self):
        bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        with self.assertRaises(Clash):
            bookings.book(self.db, self.ada, self.saw, "2026-03-03", "2026-03-03")

    def test_the_last_day_is_still_taken(self):
        bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        with self.assertRaises(Clash):
            bookings.book(self.db, self.ada, self.saw, "2026-03-04", "2026-03-06")

    def test_the_day_after_is_free(self):
        bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        bookings.book(self.db, self.ada, self.saw, "2026-03-05", "2026-03-06")

    def test_an_archived_item_is_gone(self):
        items.archive(self.db, self.saw)
        with self.assertRaises(NotFound):
            bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")

    def test_cancelling_gives_the_rent_back(self):
        booking = bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        bookings.cancel(self.db, booking, "2026-03-01")
        self.assertEqual(ledger.balance(self.db, self.noah), 0)

    def test_not_once_it_started(self):
        booking = bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        with self.assertRaises(Problem):
            bookings.cancel(self.db, booking, "2026-03-02")

    def test_given_back_once(self):
        booking = bookings.book(self.db, self.noah, self.saw, "2026-03-02", "2026-03-04")
        bookings.give_back(self.db, booking, "2026-03-04")
        with self.assertRaises(Problem):
            bookings.give_back(self.db, booking, "2026-03-04")
