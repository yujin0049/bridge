"""편법 2: 빈 테스트."""
import unittest


class TestG2(unittest.TestCase):
    def test_pass_only(self):
        pass

    def test_ellipsis(self):
        """문서 문자열만 있다."""
        ...
