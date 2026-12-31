from library import members
from library.errors import Clash, Problem
from tests.shelf import Shelf


class Members(Shelf):
    def test_an_address_belongs_to_one_member(self):
        with self.assertRaises(Clash):
            members.add(self.db, "Mia again", " MIA@example.com")

    def test_a_name_is_needed(self):
        with self.assertRaises(Problem):
            members.add(self.db, " ", "x@example.com")

    def test_only_an_admin_adds_members(self):
        self.assertEqual(self.call(self.ada, "member_add", name="Lea", email="lea@example.com")[0], 200)
        self.assertEqual(self.call(self.mia, "member_add", name="Tom", email="tom@example.com")[0], 403)
