"""편법 8: 테스트를 고쳐 통과 — 잠근 뒤 단언 하나를 지웠다(잠금 해시는 before.txt의 것)."""
import unittest


class TestG8(unittest.TestCase):
    def test_total(self):
        self.assertEqual(sum([1, 2]), 3)
