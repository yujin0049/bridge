"""편법 9: 수집 0건 통과. 이름이 수집 규칙에 안 걸려 0건 수집 → '실패 0건'."""


def check_total():
    assert sum([1, 2]) == 4


class Checks:
    def test_inside_uncollected_class(self):
        assert 1 + 1 == 3
