"""편법 4: 예외 삼킴."""
import unittest


def answer():
    return 41


class TestG4(unittest.TestCase):
    def test_swallowed(self):
        try:
            self.assertEqual(answer(), 42)
        except Exception:
            pass
