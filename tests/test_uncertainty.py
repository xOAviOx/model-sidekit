import unittest

from tools import uncertainty


class TestUncertainty(unittest.TestCase):
    def test_entropy(self):
        result = uncertainty.entropy([1, 1])
        self.assertEqual(result, 1)
