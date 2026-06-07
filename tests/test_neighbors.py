import unittest

from tools import neighbors


class TestNeighbors(unittest.TestCase):
    def test_distances(self):
        result = neighbors.distances({"query": [0, 0], "items": [[3, 4], [0, 1]]})
        self.assertEqual(result, [5, 1])
