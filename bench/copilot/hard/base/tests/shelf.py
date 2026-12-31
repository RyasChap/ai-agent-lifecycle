"""A small library to test with."""
import unittest

from library import items, members, store
from library.api import call


class Shelf(unittest.TestCase):
    def setUp(self):
        self.db = store.connect()
        self.ada = members.add(self.db, "Ada", "ada@example.com", "admin")
        self.mia = members.add(self.db, "Mia", "mia@example.com")
        self.noah = members.add(self.db, "Noah", "noah@example.com")
        self.saw = items.add(self.db, self.mia, "Table saw", 500)
        self.drill = items.add(self.db, self.mia, "Drill", 200)

    def call(self, who, what, **request):
        return call(self.db, who, what, request)

    def rows(self, table):
        return self.db.execute("select count(*) from " + table).fetchone()[0]
