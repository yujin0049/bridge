#!/usr/bin/env python3
"""
scripts/check_updates.py — 규칙 원천 자동 점검 · 버전·검증일·변경 로그 갱신

하는 일
  1. src/rules.json 의 sources[] 를 하나씩 열어 지금 내용의 SHA-256 을 뜨고 기준선과 비교한다.
  2. HTML 원천은 expect 문자열이 실제로 있는지 확인한다. 없으면 '차단·오류 페이지'로 판정하고
     변경으로 세지 않는다(없는 변경을 만들지 않는다).
  3. 바뀐 원천이 있으면 version 을 올리고 changelog 에 '감지' 항목을 남기며 review_pending=true 로 둔다.
     바뀐 것이 없으면 last_verified_at(마지막 정상 점검)만 갱신한다. 규칙 문구는 자동으로 고치지 않는다.
  4. engine.js 의 RULES_META 블록(마커 사이)을 다시 써서 검수기 화면이 같은 값을 띄우게 한다.
  5. 기본값으로 build.py 를 다시 돌려 dist/index.html 까지 맞춘다(--no-build 로 끈다).

버전 규칙 (rules.json version_policy 와 같은 내용)
  원천 변경 감지          → minor  (예: 1.1.0 → 1.2.0)  · 대조는 사람이 한다
  대조 완료 확인(--ack)   → patch
  56항목 자체 개정        → 사람이 --bump major 로 올린다
  변경 없음               → 버전 그대로, 검증일만 갱신

사용
  python3 scripts/check_updates.py                       # 점검 + 갱신 + 빌드
  python3 scripts/check_updates.py --dry-run             # 네트워크만 확인, 파일 안 씀
  python3 scripts/check_updates.py --only mhlw-hanni-pdf # 원천 1개만
  python3 scripts/check_updates.py --ack --note "56항목 변화 없음 확인"
  python3 scripts/check_updates.py --bump major --note "56항목 개정 반영"
  python3 scripts/check_updates.py --print-json

종료 코드
  0 정상(필수 원천 전부 응답) · 1 필수 원천 실패 · 2 규칙 파일·엔진 블록 이상
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES_PATH = os.path.join(BASE, "src", "rules.json")
ENGINE_PATH = os.path.join(BASE, "src", "engine.js")
UA = "Qoo10CheckUpdater/1.1 (+bridge/qoo10-compliance; contact via repository)"

OK_STATUSES = ("first_seen", "unchanged", "changed", "verified")
CHANGELOG_KEEP = 20
CHECKS_KEEP = 24
META_CHANGELOG_KEEP = 10
META_CHECKS_KEEP = 6


# --------------------------------------------------------------------------- #
# 잡동사니
# --------------------------------------------------------------------------- #
def now_kst() -> datetime:
    return datetime.now(KST).replace(microsecond=0)


def iso(dt: datetime) -> str:
    return dt.isoformat(timespec="seconds")


def parse_iso(s: str | None) -> datetime | None:
    if not s:
        return None
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=KST)


def bump_version(version: str, kind: str) -> str:
    """1.2.3 + patch|minor|major → 다음 버전. 형식이 깨져 있으면 0.0.0 을 기준으로 삼는다."""
    try:
        major, minor, patch = (int(x) for x in str(version).split("."))
    except Exception:
        major = minor = patch = 0
    if kind == "major":
        return f"{major + 1}.0.0"
    if kind == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def read_text(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def load_rules(path: str = RULES_PATH) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def save_rules(rules: dict, path: str = RULES_PATH) -> None:
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(rules, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)


# --------------------------------------------------------------------------- #
# 원천 가져오기 · 판정
# --------------------------------------------------------------------------- #
def fetch(url: str, timeout: float = 30.0) -> dict:
    """실패해도 예외를 올리지 않는다 — 결과에 상태를 담아 돌려준다."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept": "text/html,application/xhtml+xml,application/pdf,*/*;q=0.8",
            "Accept-Language": "ja,en;q=0.7",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return {
                "http_status": getattr(r, "status", None),
                "body": r.read(),
                "last_modified": r.headers.get("Last-Modified"),
                "content_type": (r.headers.get("Content-Type") or "").split(";")[0],
            }
    except urllib.error.HTTPError as e:
        try:
            body = e.read()
        except Exception:
            body = b""
        return {"http_status": e.code, "body": body, "error": f"HTTP {e.code}"}
    except Exception as e:  # URLError·timeout·SSL 등
        return {"error": f"{type(e).__name__}: {e}"}


def inspect(source: dict, result: dict, now: datetime) -> dict:
    """한 원천의 관측 결과. 상태: first_seen | unchanged | changed | unreachable | blocked | wrong_content"""
    obs = {
        "id": source["id"],
        "checked_at": iso(now),
        "http_status": result.get("http_status"),
        "bytes": 0,
        "sha256": None,
        "last_modified": result.get("last_modified"),
        "note": "",
    }
    body = result.get("body") or b""
    obs["bytes"] = len(body)

    if result.get("error") and not body:
        obs["status"] = "blocked" if "HTTP 403" in result["error"] or "HTTP 429" in result["error"] else "unreachable"
        obs["note"] = result["error"]
        return obs

    status_code = result.get("http_status")
    if status_code != 200:
        obs["status"] = "blocked" if status_code in (401, 403, 429, 451, 503) else "unreachable"
        obs["note"] = f"HTTP {status_code}"
        return obs

    # 내용이 우리가 아는 문서인지 먼저 확인한다 — 아니면 '변경'이 아니라 '차단/오류'다
    problems = []
    magic = source.get("expect_magic")
    if magic and not body[: len(magic)].startswith(magic.encode()):
        problems.append(f"문서 형식 불일치({magic} 아님)")
    min_bytes = source.get("min_bytes")
    if min_bytes and len(body) < int(min_bytes):
        problems.append(f"본문이 너무 짧음({len(body):,} < {int(min_bytes):,} bytes)")
    expect = source.get("expect") or []
    if expect:
        text = body.decode(source.get("encoding", "utf-8"), "replace")
        missing = [k for k in expect if k not in text]
        if missing:
            title = ""
            m = re.search(r"<title[^>]*>(.*?)</title>", text, re.S | re.I)
            if m:
                title = re.sub(r"\s+", " ", m.group(1)).strip()[:60]
            problems.append("기대 문구 없음: " + " / ".join(missing) + (f" (문서 제목: {title})" if title else ""))
    if problems:
        obs["status"] = "wrong_content"
        obs["sha256"] = sha256(body)
        obs["note"] = "; ".join(problems)
        return obs

    obs["sha256"] = sha256(body)
    baseline = source.get("baseline_sha256")
    if not baseline:
        obs["status"] = "first_seen"
        obs["note"] = "기준선 없음 — 이번 내용을 기준선으로 기록"
    elif obs["sha256"] == baseline:
        obs["status"] = "unchanged"
    else:
        obs["status"] = "changed"
        obs["previous_sha256"] = baseline
    return obs


def apply_observations(rules: dict, observations: list[dict], now: datetime,
                       interval_days: int | None = None) -> dict:
    """관측을 규칙 DB 에 반영한다. 반환값은 이번 점검의 요약."""
    by_id = {s["id"]: s for s in rules.get("sources", [])}
    changed, failed = [], []
    for obs in observations:
        src = by_id.get(obs["id"])
        if src is None:
            continue
        src["last_checked_at"] = obs["checked_at"]
        src["http_status"] = obs["http_status"]
        src["last_seen_sha256"] = obs["sha256"]
        src["last_seen_bytes"] = obs["bytes"]
        src["last_modified"] = obs.get("last_modified")
        if obs["status"] == "first_seen" and obs["sha256"]:
            src["baseline_sha256"] = obs["sha256"]
        src["status"] = obs["status"]
        if obs.get("note"):
            src["status_note"] = obs["note"]
        else:
            src.pop("status_note", None)
        if obs["status"] == "changed":
            changed.append(obs)
        if obs["status"] in ("unreachable", "blocked", "wrong_content"):
            failed.append(obs)

    rules["last_checked_at"] = iso(now)
    days = int(interval_days or rules.get("check_interval_days") or 7)
    rules["next_check_at"] = iso(now + timedelta(days=days))

    required_failed = [f for f in failed if by_id.get(f["id"], {}).get("required")]
    reached = [o for o in observations if o["status"] in OK_STATUSES]
    if reached and not required_failed:
        rules["last_verified_at"] = iso(now)

    version_before = rules.get("version")
    if changed:
        impacts = {by_id[o["id"]].get("impact", "rules") for o in changed}
        kind = "minor" if "rules" in impacts else "patch"
        rules["version"] = bump_version(version_before, kind)
        if not rules.get("review_pending_since"):
            rules["review_pending_since"] = iso(now)
        rules["review_pending"] = True
        items = []
        for o in changed:
            src = by_id[o["id"]]
            items.append(
                f"{src['name']}: SHA-256 {str(o.get('previous_sha256'))[:12]} → {str(o['sha256'])[:12]}"
                f" (HTTP {o['http_status']}, {o['bytes']:,} bytes)"
            )
        rules.setdefault("changelog", []).append({
            "version": rules["version"],
            "date": now.date().isoformat(),
            "kind": "detected",
            "title": "원천 변경 감지 — 규칙 대조 대기",
            "items": items + ["규칙 문구는 자동으로 고치지 않았습니다. 대조 후 --ack 로 확인을 남기십시오."],
            "source_ids": [o["id"] for o in changed],
        })

    # 점검 이력(버전과 무관)
    summary = {
        "at": iso(now),
        "version": rules["version"],
        "statuses": {o["id"]: o["status"] for o in observations},
        "changed": [o["id"] for o in changed],
        "failed": [o["id"] for o in failed],
        "required_failed": [o["id"] for o in required_failed],
    }
    checks = rules.setdefault("checks", [])
    checks.append(summary)
    rules["checks"] = checks[-CHECKS_KEEP:]
    rules["changelog"] = rules.get("changelog", [])[-CHANGELOG_KEEP:]
    return summary


# --------------------------------------------------------------------------- #
# engine.js 동기화
# --------------------------------------------------------------------------- #
def engine_meta(rules: dict) -> dict:
    """검수기 화면이 쓰는 최소 사본. rules.json 이 원본이고 이건 파생값이다."""
    return {
        "schema": rules.get("schema"),
        "version": rules.get("version"),
        "released_at": rules.get("released_at"),
        "last_verified_at": rules.get("last_verified_at"),
        "last_checked_at": rules.get("last_checked_at"),
        "next_check_at": rules.get("next_check_at"),
        "check_interval_days": rules.get("check_interval_days"),
        "review_pending": bool(rules.get("review_pending")),
        "review_pending_since": rules.get("review_pending_since"),
        "version_policy": rules.get("version_policy", {}),
        "sources": [
            {
                "id": s.get("id"),
                "name": s.get("name"),
                "authority": s.get("authority"),
                "url": s.get("url"),
                "required": bool(s.get("required")),
                "impact": s.get("impact"),
                "affects": s.get("affects", []),
                "status": s.get("status") or "not_checked",
                "last_checked_at": s.get("last_checked_at"),
                "note": s.get("status_note") or s.get("note") or "",
            }
            for s in rules.get("sources", [])
        ],
        "manual_watch": rules.get("manual_watch", []),
        "changelog": [
            {k: c.get(k) for k in ("version", "date", "kind", "title", "items")}
            for c in rules.get("changelog", [])[-META_CHANGELOG_KEEP:]
        ],
        "checks": [
            {"at": c.get("at"), "version": c.get("version"), "changed": c.get("changed", []),
             "failed": c.get("failed", [])}
            for c in rules.get("checks", [])[-META_CHECKS_KEEP:]
        ],
    }


def render_js_block(rules: dict) -> str:
    start = rules["engine"]["marker_start"]
    end = rules["engine"]["marker_end"]
    payload = json.dumps(engine_meta(rules), ensure_ascii=False, indent=2)
    # 인라인 <script> 안에 들어가므로 태그 종료·행 구분자만 막는다
    payload = payload.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return (
        f"{start}\n"
        f"  /* 자동 생성 블록 — scripts/check_updates.py 가 다시 씁니다. 직접 고치지 마십시오. */\n"
        f"  var RULES_META = {payload};\n"
        f"{end}"
    )


def sync_engine(rules: dict, engine_path: str = ENGINE_PATH, dry_run: bool = False) -> str:
    start = rules["engine"]["marker_start"]
    end = rules["engine"]["marker_end"]
    src = read_text(engine_path)
    if src.count(start) != 1 or src.count(end) != 1:
        raise SystemExit(f"engine.js 에 마커가 정확히 1쌍 있어야 합니다: {start} / {end}")
    block = render_js_block(rules)
    new = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _m: block, src, flags=re.S)
    if new == src:
        return "unchanged"
    if not dry_run:
        with open(engine_path, "w", encoding="utf-8") as fh:
            fh.write(new)
    return "updated"


def engine_fingerprint(engine_path: str = ENGINE_PATH, rules: dict | None = None) -> dict:
    """RULES_META 블록을 뺀 엔진 본문의 지문 — 규칙이 언제 바뀌었는지 남기기 위한 값."""
    src = read_text(engine_path)
    start = (rules or {}).get("engine", {}).get("marker_start", "/*__RULES_META_START__*/")
    end = (rules or {}).get("engine", {}).get("marker_end", "/*__RULES_META_END__*/")
    body = re.sub(re.escape(start) + r".*?" + re.escape(end), "", src, flags=re.S)
    rule_ids = re.findall(r"\{\s*id:\s*'([A-Z]\d{2})'", body)
    items = len(re.findall(r"\{\s*no:\s*\d+,", body))
    return {
        "sha256": sha256(body.encode("utf-8")),
        "bytes": len(body.encode("utf-8")),
        "rule_count": len(rule_ids),
        "rule_ids": rule_ids,
        "mhlw_items": items,
    }


def local_verify(rules: dict, engine_path: str = ENGINE_PATH) -> list[str]:
    """파일만으로 확인할 수 있는 정합성 — 규칙 수·56항목 수·메타 사본."""
    problems = []
    fp = engine_fingerprint(engine_path, rules)
    if fp["mhlw_items"] != 56:
        problems.append(f"engine.js 56항목이 {fp['mhlw_items']}개입니다(56이어야 함)")
    base = rules.get("engine_baseline") or {}
    if base.get("mhlw_items") not in (None, fp["mhlw_items"]):
        problems.append("engine_baseline.mhlw_items 와 engine.js 가 다릅니다")
    js = read_text(engine_path)
    m = re.search(r"var RULES_META = (\{.*?\});\n\s*" + re.escape(rules["engine"]["marker_end"]), js, re.S)
    if not m:
        problems.append("engine.js 에서 RULES_META 를 읽지 못했습니다")
    else:
        try:
            embedded = json.loads(m.group(1).replace("<\\/", "</"))
        except json.JSONDecodeError as e:
            problems.append(f"engine.js RULES_META 가 JSON 이 아닙니다: {e}")
            embedded = None
        if embedded and embedded.get("version") != rules.get("version"):
            problems.append(
                f"버전 불일치 — rules.json {rules.get('version')} vs engine.js {embedded.get('version')}"
            )
    return problems


# --------------------------------------------------------------------------- #
# 사람 확인(--ack) · 수동 버전 변경(--bump)
# --------------------------------------------------------------------------- #
def ack(rules: dict, note: str, now: datetime) -> dict:
    pending = [s for s in rules.get("sources", []) if s.get("status") == "changed"]
    if not pending and not rules.get("review_pending"):
        return {"ok": False, "reason": "대기 중인 변경이 없습니다", "acked": []}
    items = []
    for s in pending:
        old, new = s.get("baseline_sha256"), s.get("last_seen_sha256")
        s["baseline_sha256"] = new or old
        s["status"] = "verified"
        s["reviewed_at"] = iso(now)
        items.append(f"{s['name']}: 기준선 {str(old)[:12]} → {str(new)[:12]} (사람 대조 완료)")
    rules["review_pending"] = False
    rules["review_pending_since"] = None
    rules["version"] = bump_version(rules["version"], "patch")
    rules.setdefault("changelog", []).append({
        "version": rules["version"],
        "date": now.date().isoformat(),
        "kind": "review",
        "title": "원천 대조 완료" + (f" — {note}" if note else ""),
        "items": items or ["대기 상태만 해제"],
        "source_ids": [s["id"] for s in pending],
    })
    return {"ok": True, "acked": [s["id"] for s in pending], "version": rules["version"]}


def manual_bump(rules: dict, kind: str, note: str, now: datetime) -> dict:
    rules["version"] = bump_version(rules["version"], kind)
    rules.setdefault("changelog", []).append({
        "version": rules["version"],
        "date": now.date().isoformat(),
        "kind": "manual",
        "title": note or f"{kind} 버전 변경",
        "items": [f"사람이 {kind} 로 올렸습니다."],
        "source_ids": [],
    })
    return {"ok": True, "version": rules["version"]}


# --------------------------------------------------------------------------- #
# 실행
# --------------------------------------------------------------------------- #
def run_build() -> dict:
    p = subprocess.run([sys.executable, os.path.join(BASE, "build.py")],
                       cwd=BASE, capture_output=True, text=True)
    return {"ok": p.returncode == 0, "code": p.returncode,
            "out": (p.stdout or "").strip(), "err": (p.stderr or "").strip()[-400:]}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="규칙 원천 자동 점검·버전 갱신")
    ap.add_argument("--rules", default=RULES_PATH)
    ap.add_argument("--engine", default=ENGINE_PATH)
    ap.add_argument("--only", action="append", default=[], help="원천 id 만 점검(여러 번 가능)")
    ap.add_argument("--dry-run", action="store_true", help="네트워크만 확인, 파일·빌드 안 함")
    ap.add_argument("--no-write", action="store_true", help="rules.json·engine.js 를 쓰지 않음")
    ap.add_argument("--no-build", action="store_true", help="build.py 를 돌리지 않음")
    ap.add_argument("--ack", action="store_true", help="감지된 변경을 사람이 대조했다고 기록")
    ap.add_argument("--bump", choices=["patch", "minor", "major"], help="사람이 버전을 올린다")
    ap.add_argument("--note", default="", help="changelog 에 남길 한 줄")
    ap.add_argument("--timeout", type=float, default=30.0)
    ap.add_argument("--print-json", action="store_true")
    a = ap.parse_args(argv)

    rules = load_rules(a.rules)
    now = now_kst()
    report: dict = {"ok": True, "version": rules["version"], "wrote": []}

    # 1) 엔진 본문 지문 — 사람이 규칙을 고친 흔적
    fp = engine_fingerprint(a.engine, rules)
    base_fp = rules.get("engine_baseline")
    engine_changed = bool(base_fp) and base_fp.get("sha256") != fp["sha256"]
    if engine_changed:
        rules["version"] = bump_version(rules["version"], "patch")
        rules["changelog"].append({
            "version": rules["version"],
            "date": now.date().isoformat(),
            "kind": "engine",
            "title": "engine.js 본문 변경 감지",
            "items": [
                f"규칙 {base_fp.get('rule_count')}→{fp['rule_count']}종 · 56항목 {base_fp.get('mhlw_items')}→{fp['mhlw_items']}개"
            ],
            "source_ids": [],
        })

    # 2) 원천 점검
    sources = [s for s in rules.get("sources", []) if not a.only or s["id"] in a.only]
    if a.only and not sources:
        print("점검할 원천이 없습니다:", a.only)
        return 2
    observations = []
    for s in sources:
        result = fetch(s["url"], timeout=a.timeout)
        observations.append(inspect(s, result, now))

    summary = apply_observations(rules, observations, now)
    first_baseline = not base_fp
    if first_baseline:
        rules["engine_baseline"] = fp
        reached = [o for o in observations if o["status"] in OK_STATUSES]
        missed = [o for o in observations if o["status"] not in OK_STATUSES]
        items = [
            f"원천 {len(reached)}곳의 첫 해시를 기준선으로 기록했습니다 — 전부 응답 정상(HTTP 200).",
            f"engine.js 기준선: 규칙 {fp['rule_count']}종 · 56항목 {fp['mhlw_items']}개 · 지문 {fp['sha256'][:12]}",
            "규칙 문구는 바꾸지 않았습니다. 이 기록은 '지금 무엇을 근거로 판정하는지'를 고정한 것입니다.",
        ]
        if missed:
            items.insert(1, "점검 실패: " + ", ".join(o["id"] for o in missed))
        rules["changelog"].append({
            "version": bump_version(rules["version"], "minor"),
            "date": now.date().isoformat(),
            "kind": "baseline",
            "title": "자동 점검 체계 도입 — 원천 기준선 수립",
            "items": items,
            "source_ids": [o["id"] for o in observations],
        })
        rules["version"] = rules["changelog"][-1]["version"]

    report.update({
        "ok": not summary["required_failed"],
        "version": rules["version"],
        "last_verified_at": rules.get("last_verified_at"),
        "next_check_at": rules.get("next_check_at"),
        "review_pending": bool(rules.get("review_pending")),
        "statuses": summary["statuses"],
        "changed": summary["changed"],
        "failed": summary["failed"],
        "required_failed": summary["required_failed"],
        "engine": {"rule_count": fp["rule_count"], "mhlw_items": fp["mhlw_items"], "changed": engine_changed},
        "problems": [],
    })

    # 3) 사람 확인 · 수동 버전
    if a.ack:
        report["ack"] = ack(rules, a.note, now)
        report["version"] = rules["version"]
    if a.bump:
        report["bump"] = manual_bump(rules, a.bump, a.note, now)
        report["version"] = rules["version"]

    # 4) 쓰기
    if a.dry_run or a.no_write:
        report["wrote"] = []
    else:
        save_rules(rules, a.rules)
        report["wrote"].append(os.path.relpath(a.rules, BASE))
        report["engine_sync"] = sync_engine(rules, a.engine, dry_run=False)
        report["wrote"].append(os.path.relpath(a.engine, BASE))
        if not a.no_build:
            report["build"] = run_build()
            if not (report["build"]["ok"]):
                report["ok"] = False
        report["problems"] = local_verify(rules, a.engine)
        if report["problems"]:
            report["ok"] = False

    if a.print_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_text(report, rules, now))

    if report["problems"]:
        return 2
    return 0 if not summary["required_failed"] else 1


STATUS_KO = {
    "first_seen": "기준선 기록",
    "unchanged": "변경 없음",
    "changed": "변경 감지",
    "verified": "사람 대조 완료",
    "unreachable": "응답 없음",
    "blocked": "접근 차단",
    "wrong_content": "다른 문서",
    "not_checked": "미점검",
}


def render_text(report: dict, rules: dict, now: datetime) -> str:
    lines = [
        f"규칙 점검 — {iso(now)}",
        f"  버전        {report['version']}"
        + ("  ⚠ 변경 감지 · 대조 대기" if report.get("review_pending") else ""),
        f"  마지막 검증 {report.get('last_verified_at') or '—'}",
        f"  다음 점검   {report.get('next_check_at') or '—'}",
        f"  엔진        규칙 {report['engine']['rule_count']}종 · 56항목 {report['engine']['mhlw_items']}개"
        + (" · 본문 변경 감지" if report["engine"]["changed"] else ""),
        "",
    ]
    for s in rules.get("sources", []):
        st = s.get("status") or "not_checked"
        flag = "" if st in ("unchanged", "first_seen", "verified") else "  ←"
        lines.append(f"  [{STATUS_KO.get(st, st)}] {s['name']}{flag}")
        if s.get("status_note"):
            lines.append(f"      {s['status_note']}")
    lines.append("")
    if report.get("changed"):
        lines.append("  변경된 원천: " + ", ".join(report["changed"]) + " → 규칙 대조 후 --ack")
    if report.get("required_failed"):
        lines.append("  필수 원천 실패: " + ", ".join(report["required_failed"]))
    if report.get("problems"):
        lines.append("  정합성 문제: " + "; ".join(report["problems"]))
    if report.get("wrote"):
        lines.append("  기록: " + ", ".join(report["wrote"]))
    if report.get("build"):
        lines.append(f"  빌드: {'ok' if report['build']['ok'] else 'FAIL'} {report['build']['out']}")
    if report.get("ack"):
        lines.append(f"  확인 기록: {report['ack']}")
    if report.get("bump"):
        lines.append(f"  버전 변경: {report['bump']}")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.exit(main())
