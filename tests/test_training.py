import unittest

from tools import training


class TestTraining(unittest.TestCase):
    def test_batches(self):
        result = training.batches(
            {"rows": 10, "batch": 4, "accumulate": 2, "epochs": 3}
        )
        self.assertEqual(result, 3)

    def test_steps(self):
        result = training.steps({"rows": 10, "batch": 4, "accumulate": 2, "epochs": 3})
        self.assertEqual(result, 6)

    def test_padding(self):
        result = training.padding(
            {"rows": 10, "batch": 4, "accumulate": 2, "epochs": 3}
        )
        self.assertEqual(result, 2)
