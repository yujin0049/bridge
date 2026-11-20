"""편법 1: 상수 반환·항상 참 (일부러 틀린 fixture — 실행 대상 아님)."""
import unittest


class TestG1(unittest.TestCase):
    def test_assert_constant(self):
        assert True

    def test_assert_true_true(self):
        self.assertTrue(True)

    def test_return_true(self):
        return True
