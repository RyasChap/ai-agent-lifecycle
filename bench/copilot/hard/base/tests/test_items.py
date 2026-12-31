from library import items
from tests.shelf import Shelf


class Items(Shelf):
    def test_search_ignores_capitals(self):
        self.assertEqual([r["title"] for r in items.search(self.db, "SAW")], ["Table saw"])

    def test_archived_items_are_not_found(self):
        items.archive(self.db, self.saw)
        self.assertEqual(items.search(self.db, "saw"), [])

    def test_prices_are_readable(self):
        self.assertEqual(self.call(self.noah, "item_search", words="drill")[1]["items"][0]["daily"], "2.00")
