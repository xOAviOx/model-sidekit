import unittest

from tools import prompt_slots


class TestPromptSlots(unittest.TestCase):
    def test_slots(self):
        result = prompt_slots.slots(
            {"prompt": "{a} {b} {a}", "values": {"a": "Hi", "c": 1}}
        )
        self.assertEqual(result, ["a", "b"])

    def test_missing(self):
        result = prompt_slots.missing(
            {"prompt": "{a} {b} {a}", "values": {"a": "Hi", "c": 1}}
        )
        self.assertEqual(result, ["b"])

    def test_unused(self):
        result = prompt_slots.unused(
            {"prompt": "{a} {b} {a}", "values": {"a": "Hi", "c": 1}}
        )
        self.assertEqual(result, ["c"])
