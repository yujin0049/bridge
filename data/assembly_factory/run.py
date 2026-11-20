"""조립 공장 실행 입구. 표준 라이브러리 + Pillow·pymupdf(이미 깔린 것)만 쓴다.

  python -I -X utf8 run.py build <spec.json>      # validate → text_qa → build → qa → 리포트
  python -I -X utf8 run.py gate <out/job 폴더>    # 사람 체크리스트를 읽어 delivered 결정
  python -I -X utf8 run.py test                    # 테스트 전부
  python -I -X utf8 run.py integrity selftest|scan <경로>|lock|verify-lock
  python -I -X utf8 run.py evidence red|green <id> <test_파일.py> [메모]
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))   # -I 로 돌리면 스크립트 폴더가 경로에 없다

from factory import build  # noqa: E402
from factory.qa import report, test_integrity as TI  # noqa: E402

TESTS = HERE / "tests"


def show(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=1))


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "build":
        rep = build.run(argv[2], argv[3] if len(argv) > 3 else None)
        print(f"verdict={rep['verdict']}  {rep['summary_human']}")
        for c in rep["checks"]:
            print(f"  [{c['result']:>11}] {c['id']:<24} {json.dumps(c['measured'], ensure_ascii=False)[:110]}")
        print("artifacts:", [a["path"] for a in rep["artifacts"]], " delivered:", rep["delivered"])
        return 1 if rep["verdict"] == "block" else 0
    if cmd == "gate":
        rep = report.gate(argv[2])
        print("human_gate:", rep["human_gate"], " verdict:", rep["verdict"], " delivered:", rep["delivered"])
        return 0 if rep["delivered"] else 1
    if cmd == "test":
        return subprocess.call([sys.executable, "-I", "-X", "utf8", "-m", "unittest", "discover", "-s", "tests"], cwd=HERE)
    if cmd == "integrity":
        sub = argv[2]
        if sub == "selftest":
            st = TI.self_test(TESTS / "fixtures" / "gaming", TESTS / "baseline_gaming.json")
            show(st)
            return 0 if st["ok"] else 1
        if sub == "scan":
            target = Path(argv[3])
            files = sorted(target.rglob("*")) if target.is_dir() else [target]
            findings = [f for p in files if p.is_file() for f in TI.scan_file(p)]
            show({"files": sum(1 for p in files if p.is_file()), "findings": findings,
                  "not_checked": [{"rule_id": f"gaming.{k}", "reason": v} for k, v in TI.NOT_CHECKED.items()]})
            return 1 if any(f["severity"] == "block" for f in findings) else 0
        if sub == "lock":
            lock = TI.write_lock(TESTS, argv[3] if len(argv) > 3 else "")
            print(f"잠금: {len(lock['files'])}개 파일, {lock['locked_at']}")
            return 0
        if sub == "verify-lock":
            findings, n = TI.check_lock(TESTS / "SPEC_LOCK.json")
            show({"locked_files": n, "changed": findings})
            return 1 if findings else 0
    if cmd == "evidence":
        ev = TI.run_and_record(TESTS, argv[3], argv[4], argv[2], argv[5] if len(argv) > 5 else "")
        show(ev)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
