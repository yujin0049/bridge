"""build 전 검사 (002 4-1절 Stage 2). 여기서 block이 나오면 build에 들어가지 않는다."""
import re
from pathlib import Path

from .qa import numbers as N
from .spec import SOURCE_PREFIXES, scan, squash, texts

# 프로파일과 무관하게 항상 도는 규칙. 프로파일 규칙과 같은 모양이라 coverage에 함께 센다.
BUILTIN_RULES = [
    {"id": "spec.required", "check": "spec_required", "severity": "block", "value": True},
    {"id": "text.source_lock", "check": "source_lock", "severity": "block", "value": True},
    {"id": "text.numbers_traced", "check": "numbers_traced", "severity": "block", "value": True},
    {"id": "text.derived_recalc", "check": "derived_recalc", "severity": "block", "value": True},
    {"id": "text.numbers_in_output", "check": "numbers_in_output", "severity": "block", "value": True},
    {"id": "meta.test_integrity", "check": "test_integrity", "severity": "block", "value": True},
    {"id": "meta.red_green", "check": "red_green", "severity": "warn", "value": True,
     "reason_if_unmeasured": "tests/evidence/에 Red→Green 증거 파일 없음"},
    {"id": "meta.gaming.5", "check": "manual", "severity": "warn", "value": None,
     "reason_if_unmeasured": "편법 5번(자기 비교·기대값 복사)은 정적 탐지 불가 — 변이 테스트 영역(008 5-1절, 미도입)"},
    {"id": "meta.gaming.6", "check": "manual", "severity": "warn", "value": None,
     "reason_if_unmeasured": "편법 6번(전부 mock)은 정당한 단위 테스트와 기계로 구분 못 함 — 사람 확인"},
]
JOB_ID = re.compile(r"^[a-z0-9][a-z0-9_-]{2,60}$")


def rules_for(profile, adapter):
    mine = [r for r in profile.get("rules", []) if adapter in r.get("applies_to", profile.get("applies_to", []))]
    return BUILTIN_RULES + mine


def spec_required(value, spec, profile, in_text):
    found = []
    keys = ("spec_version", "job_id", "profile_id", "adapter", "inputs")
    for k in keys:
        if not spec.get(k):
            found.append({"where": k, "problem": "없음"})
    if spec.get("job_id") and not JOB_ID.match(str(spec["job_id"])):
        found.append({"where": "job_id", "found": spec["job_id"], "problem": "영문 소문자·숫자·-_ 만"})
    if spec.get("adapter") not in profile.get("applies_to", []):
        found.append({"where": "adapter", "found": spec.get("adapter"), "problem": "프로파일이 허용하지 않는 어댑터"})
    if spec.get("profile_id") != profile.get("profile_id"):
        found.append({"where": "profile_id", "found": spec.get("profile_id"), "problem": "프로파일 불일치"})
    for name in spec.get("inputs", []):
        if not (Path(spec["_dir"]) / name).is_file():
            found.append({"where": "inputs", "found": name, "problem": "원본 파일 없음"})
    return (not found, {"required_keys": len(keys), "problems": len(found)}, found)


def source_lock(value, spec, profile, in_text):
    """글자가 있는 모든 필드는 {"text","source"} 노드여야 하고 source는 정해진 어휘로 시작해야 한다."""
    nodes, bare = scan(spec)
    found = []
    for where, n in nodes:
        if n.get("text") is None:      # 미채움은 placeholders 규칙이 본다
            continue
        s = n.get("source")
        if not (isinstance(s, str) and s.startswith(SOURCE_PREFIXES) and s.split(":", 1)[1].strip()):
            found.append({"where": where, "found": n.get("text"), "problem": f"source 없음·형식 오류: {s!r}"})
    found += [{"where": w, "found": s, "problem": "source 없이 놓인 문자열"} for w, s in bare]
    return (not found, {"text_nodes": len(nodes), "bare_strings": len(bare), "without_source": len(found)}, found)


def placeholders(value, spec, profile, in_text):
    pats = [re.compile(p) for p in value.get("patterns", [])]
    nodes, _ = scan(spec)
    found = []
    for where, n in nodes:
        t = n.get("text")
        if t is None:
            if value.get("null_is_placeholder", True):
                found.append({"where": where, "found": None, "problem": "null(미채움)"})
            continue
        for p in pats:
            m = p.search(t)
            if m:
                found.append({"where": where, "found": t, "problem": f"자리표시자 '{m.group(0)}'"})
                break
    return (not found, {"text_nodes": len(nodes), "placeholders": len(found)}, found)


def forbidden_phrases(value, spec, profile, in_text):
    ts = texts(spec)
    found = [{"where": w, "found": t, "problem": f"금지표현 '{ph}'"} for w, t in ts for ph in value if ph in t]
    return (not found, {"text_nodes": len(ts), "phrases": len(value), "hits": len(found)}, found)


def traceable(value, spec, profile, in_text):
    """글이 원본 입력에 글자 그대로 있는 비율. LLM이 고쳐 쓴 문장을 사람이 볼 곳으로 좁힌다."""
    sq = squash(in_text)
    ts = texts(spec)
    miss = [{"where": w, "found": t, "problem": "원본에 글자 그대로 없음"} for w, t in ts if squash(t) not in sq]
    ratio = 1.0 if not ts else (len(ts) - len(miss)) / len(ts)
    return (ratio >= value, {"text_nodes": len(ts), "literal": len(ts) - len(miss), "ratio": round(ratio, 3)}, miss)


PRE = {
    "spec_required": spec_required,
    "source_lock": source_lock,
    "numbers_traced": N.traced,
    "derived_recalc": N.derived,
    "placeholders": placeholders,
    "forbidden_phrases": forbidden_phrases,
    "traceable": traceable,
}


def run_pre(spec, profile, rules, in_text):
    return {r["id"]: PRE[r["check"]](r.get("value"), spec, profile, in_text) for r in rules if r["check"] in PRE}
