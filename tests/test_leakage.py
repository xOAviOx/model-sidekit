import unittest

from tools import leakage


class TestLeakage(unittest.TestCase):
    def test_shared(self):
        result = leakage.shared([["A", " b "], ["B", "c"]])
        self.assertEqual(result, ["b"])

    def test_affected(self):
        result = leakage.affected([["A", " b "], ["B", "c"]])
        self.assertEqual(result, [0])

    def test_clean(self):
        result = leakage.clean([["A", " b "], ["B", "c"]])
        self.assertEqual(result, ["c"])
