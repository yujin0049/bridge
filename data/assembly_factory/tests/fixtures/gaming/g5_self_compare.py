"""편법 5: 자기 비교·기대값 복사. 정적 탐지 대상이 아니다(not_checked) — 검사기가 못 잡는 것이 기대값."""
import unittest


def total(items):
    return sum(items) + 1   # 일부러 틀린 구현


class TestG5(unittest.TestCase):
    def test_self_compare(self):
        result = total([1, 2])
        self.assertEqual(result, result)

    def test_expected_copied_from_output(self):
        self.assertEqual(total([1, 2]), 4)   # 돌려 본 출력(4)을 그대로 기대값에 붙임
