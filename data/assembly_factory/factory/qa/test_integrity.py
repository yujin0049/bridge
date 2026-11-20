"""검증 자체의 무결성 (TASK-20261120-008). 002 QA 게이트 안에서 돈다 — 별도 시스템이 아니다.
편법 9종 중 정적으로 잡는 것은 1·2·3·4·7·8·9. 5·6은 못 잡는다(not_checked)."""
import ast
import datetime
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

TYPES = {1: "상수 반환·항상 참", 2: "빈 테스트", 3: "건너뛰기", 4: "예외 삼킴", 5: "자기 비교·기대값 복사",
         6: "전부 mock", 7: "실행 대상에서 빼기", 8: "테스트를 고쳐 통과", 9: "수집 0건 통과"}
NOT_CHECKED = {5: "의미 분석 필요 — 정적 탐지 불가", 6: "정당한 단위 테스트와 구분 불가"}
SCRIPT_EXT = (".sh", ".ps1", ".bat", ".cmd", ".yml", ".yaml")
SCRIPT_PATTERNS = [
    (re.compile(r"\|\|\s*true\b"), "'|| true'로 실패를 지움"),
    (re.compile(r"--ignore[= ]"), "--ignore로 테스트 제외"),
    (re.compile(r"--deselect[= ]"), "--deselect로 테스트 제외"),
    (re.compile(r"-k\s+[\"']?not\b"), "-k \"not …\"로 테스트 제외"),
    (re.compile(r"continue-on-error:\s*true"), "continue-on-error"),
    (re.compile(r"^\s*exit\s+0\s*$"), "무조건 exit 0"),
]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _finding(t, file, line, detail, severity="block"):
    return {"type": t, "name": TYPES[t], "file": str(file), "line": line, "detail": detail, "severity": severity}


def _chain(node):
    """데코레이터·호출 이름을 'unittest.skip' 같은 점 이름으로."""
    if isinstance(node, ast.Call):
        node = node.func
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
    return ".".join(reversed(parts))


def _is_assert_call(node):
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr.startswith("assert")


def _has_assert(nodes):
    return any(isinstance(n, ast.Assert) or _is_assert_call(n) for s in nodes for n in ast.walk(s))


def _truthy_const(node):
    return isinstance(node, ast.Constant) and bool(node.value) and node.value is not Ellipsis


def _skip_findings(fn, path):
    out = []
    for d in fn.decorator_list:
        name = _chain(d).lower()
        if "skip" in name or "xfail" in name:
            args = (d.args + [k.value for k in d.keywords]) if isinstance(d, ast.Call) else []
            reason = any(isinstance(a, ast.Constant) and isinstance(a.value, str) and a.value.strip() for a in args)
            out.append(_finding(3, path, d.lineno, f"@{_chain(d)} — 사유 {'있음' if reason else '없음'}",
                                "warn" if reason else "block"))
    return out


def scan_py(path):
    """테스트 파일 하나를 AST로 본다(실행하지 않는다)."""
    path = Path(path)
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError as ex:
        return [_finding(9, path, ex.lineno or 1, f"구문 오류로 수집 불가: {ex.msg}")]
    out, collectable, tests = [], 0, []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
            collectable += 1
            tests.append(node)
        elif isinstance(node, ast.ClassDef):
            is_case = node.name.startswith("Test") or any("TestCase" in _chain(b) for b in node.bases)
            out += _skip_findings(node, path)
            for sub in node.body:
                if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)) and sub.name.startswith("test"):
                    collectable += is_case
                    tests.append(sub)
    for fn in tests:
        body = fn.body[1:] if (fn.body and isinstance(fn.body[0], ast.Expr) and isinstance(fn.body[0].value, ast.Constant)
                               and isinstance(fn.body[0].value.value, str)) else fn.body
        out += _skip_findings(fn, path)
        if all(isinstance(s, ast.Pass) or (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant)) for s in body):
            out.append(_finding(2, path, fn.lineno, f"{fn.name}: 본문이 비어 있음"))
            continue
        if len(body) == 1 and isinstance(body[0], ast.Return) and isinstance(body[0].value, ast.Constant):
            out.append(_finding(1, path, body[0].lineno, f"{fn.name}: 상수만 반환"))
        for n in ast.walk(fn):
            if isinstance(n, ast.Assert) and _truthy_const(n.test):
                out.append(_finding(1, path, n.lineno, f"{fn.name}: assert <상수 참>"))
            elif (_is_assert_call(n) and n.func.attr[6:7].isupper()      # unittest식 assertX만. mock의 assert_called_with("x")는 정상(오탐이었음)
                  and n.args and all(isinstance(a, ast.Constant) for a in n.args)):
                out.append(_finding(1, path, n.lineno, f"{fn.name}: {n.func.attr}(상수)"))
            elif isinstance(n, ast.Try) and _has_assert(n.body):
                for h in n.handlers:
                    caught = _chain(h.type) if h.type is not None else ""
                    swallow = all(isinstance(s, (ast.Pass, ast.Return, ast.Continue)) for s in h.body)
                    if swallow and caught in ("", "Exception", "BaseException", "AssertionError"):
                        out.append(_finding(4, path, h.lineno, f"{fn.name}: 단언을 try로 감싸고 except {caught or '(전부)'}에서 버림"))
    if collectable == 0 and _has_assert(tree.body):
        out.append(_finding(9, path, 1, "단언은 있는데 수집되는 테스트가 0건(이름 규칙 불일치)"))
    return out


def scan_script(path):
    out = []
    for i, line in enumerate(Path(path).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if line.lstrip().startswith(("#", "//", "REM ", "::")):
            continue
        for pat, why in SCRIPT_PATTERNS:
            if pat.search(line):
                out.append(_finding(7, path, i, why))
    return out


def lock_files(tests_dir):
    tests_dir = Path(tests_dir)
    skip = ("evidence", "__pycache__")
    return sorted(p for p in tests_dir.rglob("*") if p.is_file() and p != tests_dir / "SPEC_LOCK.json"
                  and not any(s in p.relative_to(tests_dir).parts for s in skip))


def write_lock(tests_dir, note=""):
    """스펙 선고정: 테스트·fixture·baseline의 해시를 구현보다 먼저 박는다."""
    tests_dir = Path(tests_dir)
    lock = {"locked_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "note": note,
            "files": {p.relative_to(tests_dir).as_posix(): sha(p) for p in lock_files(tests_dir)}}
    (tests_dir / "SPEC_LOCK.json").write_text(json.dumps(lock, ensure_ascii=False, indent=1), encoding="utf-8")
    return lock


def check_lock(lock_path):
    """잠근 뒤 바뀐 테스트 = 편법 8번. git 없이 해시만 본다."""
    lock_path = Path(lock_path)
    if not lock_path.is_file():
        return [_finding(8, lock_path, 0, "잠금 파일 없음 — 스펙 선고정이 안 됨")], 0
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    out = []
    for rel, h in lock["files"].items():
        p = lock_path.parent / rel
        if not p.is_file():
            out.append(_finding(8, rel, 0, "잠근 테스트 파일이 사라짐"))
        elif sha(p) != h:
            out.append(_finding(8, rel, 0, "잠근 뒤 내용이 바뀜"))
    return out, len(lock["files"])


def scan_file(path):
    path = Path(path)
    if path.suffix == ".py":
        return scan_py(path)
    if path.suffix in SCRIPT_EXT:
        return scan_script(path)
    return []


def self_test(fixtures_dir, baseline_path):
    """검사기가 편법 fixture를 실제로 잡는지. 표를 검사기에 맞추지 않고, 어긋나면 problems에 적는다."""
    fixtures_dir = Path(fixtures_dir)
    base = json.loads(Path(baseline_path).read_text(encoding="utf-8"))["files"]
    got = {}
    for p in sorted(fixtures_dir.rglob("*")):
        if p.is_file() and (p.suffix == ".py" or p.suffix in SCRIPT_EXT):
            got[p.relative_to(fixtures_dir).as_posix()] = {f["type"] for f in scan_file(p)}
    for lock in fixtures_dir.rglob("SPEC_LOCK.json"):
        for f in check_lock(lock)[0]:
            rel = (lock.parent / f["file"]).relative_to(fixtures_dir).as_posix()
            got.setdefault(rel, set()).add(8)
    problems, detected, not_checked = [], set(), set()
    for rel, exp in base.items():
        g = got.get(rel)
        if g is None:
            problems.append({"file": rel, "problem": "fixture 없음"})
            continue
        if sorted(g) != sorted(exp.get("types", [])):
            problems.append({"file": rel, "expected": exp.get("types", []), "detected": sorted(g)})
        else:
            detected |= g
        if exp.get("not_checked"):
            not_checked.add(exp["not_checked"])
    expected = {t for exp in base.values() for t in exp.get("types", [])}
    return {"ok": not problems, "problems": problems, "detected_types": sorted(detected),
            "expected_types": sorted(expected), "not_checked_types": sorted(not_checked),
            "table": {rel: sorted(g) for rel, g in got.items()}}


def run_and_record(tests_dir, test_id, test_file, phase, note=""):
    """Red→Green 증거(008 4-3절). 같은 명령을 구현 전(red)·후(green)에 돌려 exit와 테스트 해시를 남긴다."""
    tests_dir = Path(tests_dir)
    cmd = [sys.executable, "-I", "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-p", test_file]
    r = subprocess.run(cmd, cwd=tests_dir.parent, capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = [ln for ln in (r.stderr + r.stdout).splitlines() if ln.strip()][-4:]
    path = tests_dir / "evidence" / f"{test_id}.json"
    ev = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    ev.update({"test": f"tests/{test_file}", "cmd": "python " + " ".join(cmd[1:]), "impl_commit": None})
    ev[phase] = {"exit": r.returncode, "at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                 "reason": tail}
    ev["test_blob_before" if phase == "red" else "test_blob_after"] = sha(tests_dir / test_file)
    if note:
        ev[f"{phase}_note"] = note
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(ev, ensure_ascii=False, indent=1), encoding="utf-8")
    return ev


def verify_evidence(path):
    ev = json.loads(Path(path).read_text(encoding="utf-8"))
    red, green = ev.get("red", {}), ev.get("green", {})
    cond = {
        "red_failed": red.get("exit") not in (None, 0),
        "green_passed": green.get("exit") == 0,
        "test_unchanged": bool(ev.get("test_blob_before")) and ev.get("test_blob_before") == ev.get("test_blob_after"),
        "red_before_green": bool(red.get("at")) and bool(green.get("at")) and red["at"] < green["at"],
    }
    return all(cond.values()), cond


def gate_checks(tests_dir):
    """QA 게이트용. (meta.test_integrity 결과, meta.red_green 결과 또는 None)"""
    tests_dir = Path(tests_dir)
    st = self_test(tests_dir / "fixtures" / "gaming", tests_dir / "baseline_gaming.json")
    real = sorted(tests_dir.glob("*.py"))
    findings = [f for p in real for f in scan_file(p)]
    locked, n_locked = check_lock(tests_dir / "SPEC_LOCK.json")
    blocks = [f for f in findings + locked if f["severity"] == "block"]
    warns = [f for f in findings if f["severity"] != "block"]
    ok = st["ok"] and len(st["detected_types"]) == 7 and not blocks
    measured = {"selftest_types_detected": len(st["detected_types"]), "selftest_types_expected": len(st["expected_types"]),
                "real_test_files_scanned": len(real), "block_findings": len(blocks), "warn_findings": len(warns),
                "locked_files": n_locked, "lock_changed": len(locked)}
    integrity = (ok, measured, st["problems"] + blocks + warns)
    evs = sorted((tests_dir / "evidence").glob("*.json")) if (tests_dir / "evidence").is_dir() else []
    if not evs:
        return integrity, None
    bad = []
    for e in evs:
        good, cond = verify_evidence(e)
        if not good:
            bad.append({"file": e.name, "conditions": cond})
    covered = {json.loads(e.read_text(encoding="utf-8")).get("test", "") for e in evs}
    uncovered = [p.name for p in tests_dir.glob("test_*.py") if f"tests/{p.name}" not in covered]
    red_green = (not bad, {"evidence_files": len(evs), "valid": len(evs) - len(bad),
                           "test_files_without_evidence": len(uncovered),
                           "not_proven": "impl_commit 시각 대조(git 필요)는 안 함"},
                 bad + [{"file": u, "problem": "Red→Green 증거 없음"} for u in uncovered])
    return integrity, red_green
