import unittest

from tools import neighbors


class TestNeighbors(unittest.TestCase):
    def test_distances(self):
        result = neighbors.distances({"query": [0, 0], "items": [[3, 4], [0, 1]]})
        self.assertEqual(result, [5, 1])

    def test_order(self):
        result = neighbors.order({"query": [0, 0], "items": [[3, 4], [0, 1]]})
        self.assertEqual(result, [1, 0])

    def test_nearest(self):
        result = neighbors.nearest({"query": [0, 0], "items": [[3, 4], [0, 1]]})
        self.assertEqual(result, [0, 1])
