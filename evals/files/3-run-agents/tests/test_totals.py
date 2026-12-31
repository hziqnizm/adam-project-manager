import unittest

from shop.totals import item_count, total

ITEMS = [{"name": "Pen", "price": 1.5, "quantity": 2}, {"name": "Book", "price": 10, "quantity": 1}]


class Totals(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total(ITEMS), 13)

    def test_item_count(self):
        self.assertEqual(item_count(ITEMS), 2)
