"""정상 테스트. 검사기가 아무것도 잡지 않아야 한다(오탐 방지 기준)."""
import unittest


def total(items):
    return sum(items)


class TestClean(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([1, 2]), 3)

    def test_raises(self):
        with self.assertRaises(TypeError):
            total(None)
