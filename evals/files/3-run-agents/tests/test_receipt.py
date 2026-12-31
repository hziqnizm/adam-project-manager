import unittest

from shop.receipt import receipt


class Receipt(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(receipt([{"name": "Pen", "price": 1.5, "quantity": 2}]), "2 x Pen\nTotal: $3.00")
