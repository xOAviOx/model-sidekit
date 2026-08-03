import unittest

from tools import leakage


class TestLeakage(unittest.TestCase):
    def test_shared(self):
        result = leakage.shared([["A", " b "], ["B", "c"]])
        self.assertEqual(result, ["b"])
