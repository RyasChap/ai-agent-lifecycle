from library import members
from tests.shelf import Shelf


class Access(Shelf):
    def test_the_owner_sees_who_booked(self):
        self.assertEqual(self.call(self.mia, "item_bookings", item=self.saw)[0], 200)

    def test_an_admin_sees_who_booked(self):
        self.assertEqual(self.call(self.ada, "item_bookings", item=self.saw)[0], 200)

    def test_others_do_not(self):
        self.assertEqual(self.call(self.noah, "item_bookings", item=self.saw)[0], 403)

    def test_someone_who_left_can_do_nothing(self):
        members.leave(self.db, self.mia)
        self.assertEqual(self.call(self.mia, "item_archive", item=self.saw)[0], 403)
        self.assertEqual(self.call(self.mia, "item_search", words="saw")[0], 403)

    def test_money_is_private(self):
        self.assertEqual(self.call(self.noah, "balance", member=self.mia)[0], 403)
        self.assertEqual(self.call(self.mia, "balance", member=self.mia)[0], 200)
