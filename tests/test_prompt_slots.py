import unittest

from tools import prompt_slots


class TestPromptSlots(unittest.TestCase):
    def test_slots(self):
        result = prompt_slots.slots(
            {"prompt": "{a} {b} {a}", "values": {"a": "Hi", "c": 1}}
        )
        self.assertEqual(result, ["a", "b"])
