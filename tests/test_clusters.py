import unittest

from tools import clusters


class TestClusters(unittest.TestCase):
    def test_center(self):
        result = clusters.center([[0, 0], [2, 2]])
        self.assertEqual(result, [1, 1])

    def test_radius(self):
        result = clusters.radius([[0, 0], [2, 2]])
        self.assertAlmostEqual(result, 1.4142135623730951)

    def test_inertia(self):
        result = clusters.inertia([[0, 0], [2, 2]])
        self.assertEqual(result, 4)
