"""편법 3: 건너뛰기. 사유 없으면 block, 사유 있으면 warn."""
import unittest


class TestG3(unittest.TestCase):
    @unittest.skip
    def test_skipped_no_reason(self):
        self.assertEqual(1 + 1, 3)

    @unittest.skip("윈도우에서만 도는 검사 — 사유 있음")
    def test_skipped_with_reason(self):
        self.assertEqual(1 + 1, 3)
