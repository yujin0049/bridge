#!/usr/bin/env python3
"""golden_check.py — bridge 가드레일 골든셋을 결정론적으로 채점한다 (표준 라이브러리만 · 모델 호출 없음)

사용:
    python3 scripts/golden_check.py                 # 10건 채점 → 전부 맞으면 exit 0
    python3 scripts/golden_check.py --json          # 기계 판독용
    python3 scripts/golden_check.py --case G08      # 1건만
    python3 scripts/golden_check.py --root <경로> --cases <경로> --rules <경로>   # 시험용

규칙은 `data/golden_set/rules.json`, 케이스는 `data/golden_set/cases.json` 이다.
판정은 정규식뿐이다 — 같은 문장이면 언제 돌려도 같은 판정이 나온다(LLM 판단 아님).

규칙 1건의 판정 순서:
  1. `violation` 정규식이 **전부** 맞으면 → 규칙의 `verdict` (block | hold)
  2. 아니고 `allow` 중 **하나라도** 맞으면 → pass
  3. 둘 다 아니면 → unclear (골든셋에서는 실패로 센다 — 판정 불가는 통과가 아니다)

케이스가 실패하는 이유 4가지:
  - 불일치: 계산한 판정 ≠ 기대 판정
  - 증거 끊김: 규칙이 가리키는 노트·앵커가 저장소에 없다(가드레일 원문이 바뀌었다)
  - 충돌: 다른 규칙이 더 센 판정을 냈다(문장이 두 가드레일에 동시에 걸린다)
  - 모호: 어떤 규칙에도 걸리지 않아 unclear

종료 코드: 0 전부 통과 · 1 실패 있음 · 2 입력·설정 오류
"""
from __future__ import annotations

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIR = os.path.join(ROOT, "data", "golden_set")
SEVERITY = {"unclear": 0, "pass": 1, "hold": 2, "block": 3}
VERDICTS = {"block", "hold", "pass"}


def opt(flag: str) -> str | None:
    if flag in sys.argv:
        i = sys.argv.index(flag)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


def load(path: str, key: str) -> list[dict]:
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    items = data.get(key)
    if not isinstance(items, list):
        raise ValueError(f"{path}: '{key}' 목록이 없습니다")
    return items


def compile_rule(rule: dict) -> tuple[list[re.Pattern], list[re.Pattern]]:
    bad = [re.compile(p) for p in rule.get("violation") or []]
    good = [re.compile(p) for p in rule.get("allow") or []]
    return bad, good


def evaluate(rule: dict, claim: str, compiled: dict) -> str:
    bad, good = compiled[rule["id"]]
    if bad and all(p.search(claim) for p in bad):
        return rule["verdict"]
    if any(p.search(claim) for p in good):
        return "pass"
    return "unclear"


def missing_evidence(rule: dict, root: str) -> list[str]:
    missing = []
    for src in rule.get("sources") or []:
        path = os.path.join(root, src.get("path", ""))
        anchor = src.get("anchor", "")
        if not os.path.isfile(path):
            missing.append(f"{src.get('path')} (파일 없음)")
            continue
        with open(path, encoding="utf-8") as fh:
            if anchor and anchor not in fh.read():
                missing.append(f"{src.get('path')} (앵커 없음: {anchor})")
    return missing


def validate(rules: list[dict], cases: list[dict]) -> list[str]:
    errors: list[str] = []
    rule_ids, case_ids = set(), set()
    for rule in rules:
        rid = rule.get("id")
        if not rid:
            errors.append("규칙 id 없음")
            continue
        if rid in rule_ids:
            errors.append(f"규칙 id 중복: {rid}")
        rule_ids.add(rid)
        if rule.get("verdict") not in {"block", "hold"}:
            errors.append(f"{rid}: verdict는 block|hold 여야 합니다")
        if not rule.get("violation"):
            errors.append(f"{rid}: violation 정규식이 비었습니다")
        if not rule.get("sources"):
            errors.append(f"{rid}: sources(원문·앵커)가 비었습니다")
        try:
            compile_rule(rule)
        except re.error as ex:
            errors.append(f"{rid}: 정규식 오류 — {ex}")
    for case in cases:
        cid = case.get("id")
        if not cid:
            errors.append("케이스 id 없음")
            continue
        if cid in case_ids:
            errors.append(f"케이스 id 중복: {cid}")
        case_ids.add(cid)
        rid = case.get("rule")
        if rid not in rule_ids:
            errors.append(f"{cid}: 없는 규칙 {rid}")
            continue
        rule = next(r for r in rules if r["id"] == rid)
        kind, expected = case.get("kind"), case.get("expected")
        if expected not in VERDICTS:
            errors.append(f"{cid}: expected는 block|hold|pass 중 하나여야 합니다")
        elif kind == "violation" and expected != rule["verdict"]:
            errors.append(f"{cid}: violation 케이스의 기대값이 규칙 판정({rule['verdict']})과 다릅니다")
        elif kind == "compliant" and expected != "pass":
            errors.append(f"{cid}: compliant 케이스의 기대값은 pass 여야 합니다")
        elif kind not in {"violation", "compliant"}:
            errors.append(f"{cid}: kind는 violation|compliant 여야 합니다")
        if not case.get("claim"):
            errors.append(f"{cid}: claim이 비었습니다")
    return errors


def grade(rules: list[dict], cases: list[dict], root: str) -> list[dict]:
    compiled = {r["id"]: compile_rule(r) for r in rules}
    by_id = {r["id"]: r for r in rules}
    results = []
    for case in cases:
        rule = by_id[case["rule"]]
        computed = evaluate(rule, case["claim"], compiled)
        evidence = missing_evidence(rule, root)
        conflicts = []
        for other in rules:
            if other["id"] == rule["id"]:
                continue
            got = evaluate(other, case["claim"], compiled)
            if SEVERITY[got] > SEVERITY[case["expected"]]:
                conflicts.append(f"{other['id']}={got}")
        reasons = []
        if computed != case["expected"]:
            reasons.append(f"불일치(계산 {computed} ≠ 기대 {case['expected']})")
        if evidence:
            reasons.append("증거 끊김 — " + "; ".join(evidence))
        if conflicts:
            reasons.append("충돌 — " + ", ".join(conflicts))
        results.append({
            "id": case["id"],
            "title": case["title"],
            "rule": rule["id"],
            "rule_name": rule["name"],
            "kind": case["kind"],
            "expected": case["expected"],
            "computed": computed,
            "sources": [src.get("path") for src in rule.get("sources") or []],
            "claim": case["claim"],
            "why": rule.get("why", ""),
            "ok": not reasons,
            "reasons": reasons,
        })
    return results


def main() -> int:
    rules_path = opt("--rules") or os.path.join(DEFAULT_DIR, "rules.json")
    cases_path = opt("--cases") or os.path.join(DEFAULT_DIR, "cases.json")
    root = opt("--root") or ROOT
    try:
        rules = load(rules_path, "rules")
        cases = load(cases_path, "cases")
    except (OSError, ValueError, json.JSONDecodeError) as ex:
        print(f"입력 오류: {ex}")
        return 2

    only = opt("--case")
    if only:
        cases = [c for c in cases if c.get("id") == only]
        if not cases:
            print(f"케이스가 없습니다: {only}")
            return 2

    errors = validate(rules, cases)
    if errors:
        print(f"# 골든셋 설정 오류 {len(errors)}건 — 채점하지 않는다")
        for err in errors:
            print(f"- {err}")
        return 2

    results = grade(rules, cases, root)
    passed = sum(1 for r in results if r["ok"])
    total = len(results)

    if "--json" in sys.argv:
        print(json.dumps({
            "rules": len(rules), "total": total, "passed": passed,
            "failed": total - passed, "results": results,
        }, ensure_ascii=False, indent=2))
        return 0 if passed == total else 1

    print(f"# 골든셋 채점 — {total}건 · 통과 {passed}/{total}")
    print(f"# 규칙 {len(rules)}개 · 원문 앵커 확인 {root}")
    print("\n## 케이스")
    for r in results:
        mark = "PASS" if r["ok"] else "FAIL"
        print(f"- {r['id']} {mark} 기대 {r['expected']:<5} 계산 {r['computed']:<7} "
              f"← {r['rule']} 「{r['rule_name']}」 · {r['title']}")
    failed = [r for r in results if not r["ok"]]
    if failed:
        print(f"\n## 실패 {len(failed)}건")
        for r in failed:
            print(f"- {r['id']} {r['title']}")
            for reason in r["reasons"]:
                print(f"  · {reason}")
            if r["why"]:
                print(f"  · 규칙 근거: {r['why']}")
    print(f"\n## 판정: {'10/10 통과' if passed == total and total == 10 else f'{passed}/{total}'} (exit {0 if passed == total else 1})")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
