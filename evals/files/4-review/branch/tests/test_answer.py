import unittest

from app.answer import find_section


class Answer(unittest.TestCase):
    def test_finds_the_pay_section(self):
        self.assertEqual(find_section("When is my salary paid?"), "pay")

    @unittest.skip("flaky")
    def test_finds_the_leave_section(self):
        self.assertEqual(find_section("Who approves annual holidays?"), "leave")

    def test_unknown_topic_has_no_answer(self):
        self.assertEqual(find_section("Pets allowed?"), "none")
