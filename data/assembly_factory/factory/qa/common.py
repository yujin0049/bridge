"""판정 어휘와 리포트 스키마 검증 (002 9-1절 + 008 2-4절 수정안)."""

RESULTS = ("pass", "warn", "block", "not_checked")
VERDICTS = ("pass", "warn", "block")


def empty(m):
    return m is None or m == "" or m == {} or m == []


def make(rule, res):
    ok, measured, found = res
    return {"id": rule["id"], "check": rule["check"], "severity": rule["severity"],
            "result": "pass" if ok else rule["severity"], "expected": rule.get("value"),
            "measured": measured, "found": found[:20]}


def not_checked(rule, reason):
    return {"id": rule["id"], "check": rule["check"], "severity": rule["severity"],
            "result": "not_checked", "expected": rule.get("value"), "measured": None, "reason": reason}


def coverage(checks):
    nc = sum(1 for c in checks if c["result"] == "not_checked")
    return {"rules_total": len(checks), "rules_measured": len(checks) - nc, "rules_not_checked": nc}


def verdict(checks):
    """측정 안 한 규칙이 하나라도 있으면 pass를 주지 않는다(최대 warn)."""
    results = [c["result"] for c in checks]
    if "block" in results:
        return "block"
    if "warn" in results or "not_checked" in results:
        return "warn"
    return "pass"


def validate_report(report, expected_ids):
    """리포트가 스스로를 속이지 못하게 하는 검증. 오류 목록(빈 목록이면 통과)."""
    errors = []
    checks = report.get("checks", [])
    ids = [c.get("id") for c in checks]
    for missing in [i for i in expected_ids if i not in ids]:
        errors.append(f"규칙 {missing}이 checks[]에 없음(없음은 통과가 아니다)")
    for c in checks:
        if c.get("result") not in RESULTS:
            errors.append(f"{c.get('id')}: 모르는 result '{c.get('result')}'")
        if c.get("result") in ("pass", "warn", "block") and empty(c.get("measured")):
            errors.append(f"{c.get('id')}: 측정값 없이 {c.get('result')}")
        if c.get("result") == "not_checked" and not str(c.get("reason") or "").strip():
            errors.append(f"{c.get('id')}: not_checked인데 이유 없음")
    cov = report.get("coverage") or {}
    if cov != coverage(checks):
        errors.append(f"coverage가 checks[]와 다름: {cov} != {coverage(checks)}")
    if report.get("verdict") not in VERDICTS:
        errors.append(f"모르는 verdict '{report.get('verdict')}'")
    if report.get("verdict") == "pass" and cov.get("rules_measured", 0) < cov.get("rules_total", 0):
        errors.append("측정 안 한 규칙이 있는데 verdict가 pass")
    if report.get("verdict") != verdict(checks):
        errors.append(f"verdict '{report.get('verdict')}'가 checks[]에서 계산한 '{verdict(checks)}'와 다름")
    listed = sorted(x.get("rule_id") for x in report.get("not_checked", []))
    if listed != sorted(c["id"] for c in checks if c.get("result") == "not_checked"):
        errors.append("not_checked 목록이 checks[]의 not_checked와 다름")
    if any(not str(x.get("reason") or "").strip() for x in report.get("not_checked", [])):
        errors.append("not_checked 항목에 이유 없음")
    return errors
