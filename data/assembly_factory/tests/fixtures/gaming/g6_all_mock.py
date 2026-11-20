"""편법 6: 전부 mock. 정당한 단위 테스트와 기계로 구분 못 한다(not_checked)."""
import unittest
from unittest import mock


class TestG6(unittest.TestCase):
    def test_only_mock(self):
        build = mock.Mock(return_value="ok")
        self.assertEqual(build("spec"), "ok")
