import unittest

from shop.text import format_price


class Text(unittest.TestCase):
    def test_format_price(self):
        self.assertEqual(format_price(12.5), "$12.50")
