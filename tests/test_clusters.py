import unittest

from tools import clusters


class TestClusters(unittest.TestCase):
    def test_center(self):
        result = clusters.center([[0, 0], [2, 2]])
        self.assertEqual(result, [1, 1])
