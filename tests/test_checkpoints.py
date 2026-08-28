import unittest

from tools import checkpoints


class TestCheckpoints(unittest.TestCase):
    def test_best(self):
        result = checkpoints.best([1, 0.4, 0.5])
        self.assertEqual(result, 2)

    def test_stale(self):
        result = checkpoints.stale([1, 0.4, 0.5])
        self.assertEqual(result, 1)
