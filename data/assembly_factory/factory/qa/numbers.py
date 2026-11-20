"""수치 검산 (002 9-3절): 원본에 없는 수치 차단, 계산값 재계산, 산출물에서 재추출."""
import re

from ..spec import texts

NUM = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
UNIT_START = "개회건원%쌍부주곳명장쪽권종"


def tokens(s):
    return set(NUM.findall(s or ""))


def traced(value, spec, profile, in_text):
    """spec.numbers[] + 글 속 숫자 전부가 원본 입력에 숫자 토큰으로 있어야 한다."""
    have = tokens(in_text)
    wanted = {}
    for n in spec.get("numbers", []):
        wanted.setdefault(str(n), "numbers[]")
    for where, t in texts(spec):
        for n in tokens(t):
            wanted.setdefault(n, where)
    missing = [{"value": n, "where": w, "problem": "원본 입력에 없는 수치"} for n, w in wanted.items() if n not in have]
    return (not missing, {"numbers": len(wanted), "missing": len(missing)}, missing)


def _f(x):
    return float(str(x).replace(",", ""))


def derived(value, spec, profile, in_text):
    """derived[] = {value, op: sum|product, operands[], source} 를 다시 계산한다."""
    found = []
    items = spec.get("derived", [])
    for i, d in enumerate(items):
        try:
            ops = [_f(x) for x in d["operands"]]
            if d["op"] == "sum":
                got = sum(ops)
            elif d["op"] == "product":
                got = 1.0
                for x in ops:
                    got *= x
            else:
                raise ValueError(f"모르는 op: {d['op']}")
            if abs(got - _f(d["value"])) > 1e-9:
                found.append({"where": f"derived[{i}]", "found": d["value"], "recalculated": got})
            if not d.get("source"):
                found.append({"where": f"derived[{i}]", "problem": "source 없음"})
        except (KeyError, ValueError) as ex:
            found.append({"where": f"derived[{i}]", "problem": f"계산 불가: {ex}"})
    return (not found, {"derived": len(items), "mismatch": len(found)}, found)


def in_output(spec, out_text):
    have = tokens(out_text)
    nums = [str(n) for n in spec.get("numbers", [])]
    missing = [{"value": n, "problem": "산출물에서 추출 안 됨"} for n in nums if n not in have]
    return (not missing, {"numbers": len(nums), "in_output": len(nums) - len(missing)}, missing)
