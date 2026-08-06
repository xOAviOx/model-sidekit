import unittest

from tools import phrases


class TestPhrases(unittest.TestCase):
    def test_tokens(self):
        result = phrases.tokens("Hi hi Bob")
        self.assertEqual(result, ["hi", "hi", "bob"])
