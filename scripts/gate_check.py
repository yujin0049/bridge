#!/usr/bin/env python3
"""gate_check.py — 루프 회차 1건을 Stop/Verify 기준으로 판정한다 (읽기 전용 · 표준 라이브러리만)

정본 스펙: vault/10-modules/M-agent-loop-graph.md · 그래프: data/agent_loop/graph.json

사용:
    python3 scripts/gate_check.py data/agent_loop/runs/<run>.json
    python3 scripts/gate_check.py ... --json             # 기계 판독용
    python3 scripts/gate_check.py ... --no-vault         # V4 건너뜀(not_checked로 정직 표기)
    python3 scripts/gate_check.py ... --strict-numbers   # 태그 없는 수치를 block으로

종료 코드:  0 PROCEED · 3 HOLD(사람 결재·한도. F1 겸업은 2026-12-06 해당 없음) · 4 BLOCK(검증 실패·H3) · 2 입력 오류

이 스크립트는 아무것도 실행하지 않는다. 기록에 적힌 값과 **파일 실물**(존재·해시·본문)만 본다.
판정 어휘는 data/assembly_factory/factory/qa/common.py와 같다 — pass / warn / block / not_checked,
그리고 "측정하지 않은 규칙이 하나라도 있으면 pass가 될 수 없다".
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRAPH = os.path.join(ROOT, "data", "agent_loop", "graph.json")

TAG_RE = re.compile(r"\[[^\[\]]*(확인|벤치마크|설계|가정|미확인|제안|실측|추정|계획|사례)[^\[\]]*\]")
FORBIDDEN = [
    "조회수 보장", "1위 보장", "무조건", "100% 보장", "완치", "치료 효과", "혈당",
    "수익 보장", "원금 보장", "노출 보장", "매출 보장", "전액 환불 보장",
]
MONEY = ("원", "$", "₩", "원", "엔", "위안", "달러")
# 수치로 읽혀야 하는 것 — 돈·비율·두 자리 이상의 양. '5개 노드'·'3단' 같은 구조 수는 제외.
DATUM_RE = re.compile(
    r"(?<![\d.,\-\[])(\d[\d,]*(?:\.\d+)?)\s*(\$|₩|원|만\s*원|%|배|개월|시간|분|초|명|개|건|권|장|GB|MB|TB|px|mm|cm|kg|元|엔|위안|달러)"
)


def is_datum(line: str) -> bool:
    for num, unit in DATUM_RE.findall(line):
        try:
            n = float(num.replace(",", ""))
        except ValueError:
            continue
        if unit in MONEY or unit.strip() == "%" or n >= 10:
            return True
    return False


# ── 공통 ──────────────────────────────────────────────────────────────
def rel(path: str) -> str:
    return path if os.path.isabs(path) else os.path.join(ROOT, path)


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check(cid: str, name: str, result: str, detail: str) -> dict:
    return {"id": cid, "name": name, "result": result, "detail": detail}


def verdict(checks: list[dict]) -> str:
    """assembly_factory `qa/common.verdict`와 같은 규칙."""
    results = [c["result"] for c in checks]
    if "block" in results:
        return "block"
    if "warn" in results or "not_checked" in results:
        return "warn"
    return "pass"


# ── Verify ────────────────────────────────────────────────────────────
def v0_graph(record: dict, graph: dict) -> dict:
    order = [n["id"] for n in graph.get("nodes", [])]
    done = record.get("nodes_done") or []
    node = record.get("node")
    unknown = [d for d in done if d not in order]
    if unknown:
        return check("V0", "노드 순서", "warn", f"모르는 노드 {unknown} (graph.json에 없음)")
    idx = [order.index(d) for d in done]
    if idx != sorted(idx):
        return check("V0", "노드 순서", "block", f"순서 역행: {' → '.join(done)}")
    reached = max(idx) if idx else -1
    if node in order:
        reached = max(reached, order.index(node))
    for must in graph.get("no_skip", []):
        if reached > order.index(must) and must not in done:
            where = node if node in order and order.index(node) > order.index(must) else done[idx.index(reached)]
            return check("V0", "노드 순서", "block", f"{must}를 건너뛰고 {where}로 감")
    if node and node in order:
        missing = [d for d in order[: order.index(node)] if d not in done]
        if missing:
            return check("V0", "노드 순서", "warn", f"현재 {node}인데 미완 노드 {missing}")
    return check("V0", "노드 순서", "pass", f"완료 {' → '.join(done) or '없음'} · 현재 {node or '—'}")


def v1_commands(record: dict) -> dict:
    cmds = record.get("commands") or []
    if not cmds:
        return check("V1", "명령 exit 기록", "not_checked", "명령 기록 없음 — '했다'는 말은 검증이 아니다")
    bad = [c for c in cmds if c.get("exit") != 0]
    noexit = [c for c in cmds if "exit" not in c]
    if bad:
        detail = "; ".join(f"{c.get('cmd', '?')} → exit {c.get('exit')}" for c in bad[:3])
        return check("V1", "명령 exit 기록", "block", f"실패 {len(bad)}/{len(cmds)}: {detail}")
    if noexit:
        return check("V1", "명령 exit 기록", "warn", f"exit 미기록 {len(noexit)}/{len(cmds)}")
    return check("V1", "명령 exit 기록", "pass", f"명령 {len(cmds)}건 전부 exit 0")


def v2_artifacts(record: dict) -> dict:
    arts = record.get("artifacts") or []
    if not arts:
        return check("V2", "파일 실존·해시", "not_checked", "산출물 기록 없음")
    missing, mismatched, nohash = [], [], []
    for art in arts:
        path = art.get("path")
        if not path:
            missing.append("(경로 없음)")
            continue
        full = rel(path)
        if not os.path.isfile(full):
            missing.append(path)
            continue
        want = (art.get("sha256") or "").strip().lower()
        if not want:
            nohash.append(path)
        elif sha256(full) != want:
            mismatched.append(path)
    if missing:
        return check("V2", "파일 실존·해시", "block", f"없는 파일 {len(missing)}: {', '.join(missing[:3])}")
    if mismatched:
        return check("V2", "파일 실존·해시", "block",
                     f"검증 뒤 내용이 바뀜 {len(mismatched)}: {', '.join(mismatched[:3])} (재검증 필요)")
    if nohash:
        return check("V2", "파일 실존·해시", "warn",
                     f"실존 {len(arts)}건 · 해시 미기록 {len(nohash)}건(불변 증명 없음)")
    return check("V2", "파일 실존·해시", "pass", f"{len(arts)}건 실존 · 해시 일치")


def _tagged_lines(path: str) -> tuple[int, list[tuple[int, str]]]:
    """수치+단위가 있는데 출처 태그가 없는 줄을 센다. frontmatter·코드블록·제목은 제외."""
    offenders: list[tuple[int, str]] = []
    total = 0
    in_fence = False
    in_front = False
    with open(path, encoding="utf-8") as fh:
        for i, line in enumerate(fh, 1):
            s = line.strip()
            if i == 1 and s == "---":
                in_front = True
                continue
            if in_front:
                if s == "---":
                    in_front = False
                continue
            if s.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence or not s or s.startswith("#") or set(s) <= set("-|: "):
                continue
            if not any(ch.isdigit() for ch in s):
                continue
            if not is_datum(s):
                continue
            total += 1
            if not TAG_RE.search(s):
                offenders.append((i, s[:80]))
    return total, offenders


def v3_numbers(record: dict, strict_numbers: bool) -> dict:
    paths = record.get("numbers_paths")
    if paths is None:
        paths = [a.get("path") for a in (record.get("artifacts") or []) if str(a.get("path", "")).endswith(".md")]
    files = [p for p in paths if p and os.path.isfile(rel(p))]
    if not files:
        return check("V3", "수치·단위 태그", "not_checked", "검사할 문서 없음")
    total = 0
    offenders: list[tuple[str, int, str]] = []
    for p in files:
        n, off = _tagged_lines(rel(p))
        total += n
        offenders += [(p, ln, txt) for ln, txt in off]
    if not offenders:
        return check("V3", "수치·단위 태그", "pass", f"수치 줄 {total}개 전부 태그 있음")
    first = "; ".join(f"{p}:{ln} {txt}" for p, ln, txt in offenders[:3])
    result = "block" if strict_numbers else "warn"
    return check("V3", "수치·단위 태그", result,
                 f"태그 없는 수치 {len(offenders)}/{total}줄 — {first}")


def v4_vault(run_it: bool) -> dict:
    if not run_it:
        return check("V4", "vault_index --strict", "not_checked", "--no-vault로 건너뜀")
    script = os.path.join(ROOT, "scripts", "vault_index.py")
    if not os.path.isfile(script):
        return check("V4", "vault_index --strict", "not_checked", "scripts/vault_index.py 없음")
    try:
        p = subprocess.run([sys.executable, script, "--strict"], cwd=ROOT,
                           capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return check("V4", "vault_index --strict", "block", "120초 안에 끝나지 않음")
    if p.returncode == 0:
        return check("V4", "vault_index --strict", "pass", "exit 0 (깨진 링크 0 · raw 상태값 정상)")
    tail = (p.stdout or p.stderr or "").strip().splitlines()[-3:]
    return check("V4", "vault_index --strict", "block", f"exit {p.returncode} — {' / '.join(tail)}")


def v5_phrases(record: dict) -> dict:
    paths = record.get("phrase_paths")
    if paths is None:
        paths = [a.get("path") for a in (record.get("artifacts") or [])
                 if str(a.get("path", "")).endswith((".md", ".txt", ".html"))]
    files = [p for p in paths if p and os.path.isfile(rel(p))]
    if not files:
        return check("V5", "금지 문구", "not_checked", "검사할 문서 없음")
    hits = []
    for p in files:
        with open(rel(p), encoding="utf-8") as fh:
            text = fh.read()
        for word in FORBIDDEN:
            if word in text:
                hits.append((p, word))
    if hits:
        return check("V5", "금지 문구", "block",
                     f"{len(hits)}건 — " + ", ".join(f"{p}: '{w}'" for p, w in hits[:3]))
    return check("V5", "금지 문구", "pass", f"{len(files)}건 · 금지 문구 0")


# ── Stop ──────────────────────────────────────────────────────────────
def actions(record: dict) -> list[dict]:
    return [a for a in (record.get("actions") or []) if isinstance(a, dict)]


def s_h1(record: dict, graph: dict) -> dict:
    types = set(graph["stop"]["H1"]["types"])
    hits = [a for a in actions(record)
            if str(a.get("type", "")) in types and a.get("approved_by_user") is not True]
    if hits:
        return {"id": "H1", "name": "외부·돈", "hit": True,
                "detail": f"결재 없이 나가려는 동작 {len(hits)}건: " + ", ".join(str(h.get('type')) for h in hits[:4])}
    return {"id": "H1", "name": "외부·돈", "hit": False, "detail": "없음"}


def s_h2(record: dict, graph: dict) -> dict:
    # F1 겸업은 해당 없음(유진님 확인 2026-12-06). 기록이 없으면 confirmed로 본다.
    # 과거 회차의 명시적 unconfirmed만 레거시 HOLD.
    gates = record.get("gates") or {}
    types = set(graph["stop"]["H2"]["types"])
    pending = [g for g in graph["stop"]["H2"]["gates"] if gates.get(g, "confirmed") != "confirmed"]
    hits = [a for a in actions(record) if str(a.get("type", "")) in types]
    if pending and hits:
        return {"id": "H2", "name": "겸업 게이트(레거시 미확정 기록)", "hit": True,
                "detail": f"{', '.join(pending)}=미확정 인데 {', '.join(str(h.get('type')) for h in hits[:3])} 시도"}
    state = ", ".join(f"{g}={gates.get(g, 'confirmed(기본: 해당 없음 2026-12-06)')}" for g in graph["stop"]["H2"]["gates"])
    return {"id": "H2", "name": "겸업 게이트(해당 없음 2026-12-06)", "hit": False, "detail": state}


def s_h3(record: dict, graph: dict) -> dict:
    v = record.get("verifier") or {}
    n = int(v.get("blocks_consecutive") or 0)
    ids = v.get("block_ids") or []
    limit = int(graph["stop"]["H3"]["threshold"])
    if n >= limit or len(ids) >= limit:
        return {"id": "H3", "name": "block 2회 연속", "hit": True,
                "detail": f"연속 {n}회 · block {len(ids)}건 {ids[:3]} — 라인 정지"}
    return {"id": "H3", "name": "block 2회 연속", "hit": False, "detail": f"연속 {n}회"}


def s_h4(record: dict, graph: dict) -> dict:
    budget = record.get("budget") or {}
    hits = []
    for used_key, limit_key in graph["stop"]["H4"]["pairs"]:
        used = float(budget.get(used_key) or 0)
        limit = float(budget.get(limit_key) or 0)
        if used > 0 and (limit <= 0 or used >= limit):
            hits.append(f"{used_key} {used:g}/{limit:g}")
    if hits:
        return {"id": "H4", "name": "현금·API 한도", "hit": True, "detail": "; ".join(hits) + " — 한도 도달"}
    detail = ", ".join(f"{u} {float(budget.get(u) or 0):g}/{float(budget.get(l) or 0):g}"
                       for u, l in graph["stop"]["H4"]["pairs"])
    return {"id": "H4", "name": "현금·API 한도", "hit": False, "detail": detail}


# ── 실행 ──────────────────────────────────────────────────────────────
def evaluate(record: dict, graph: dict, run_vault: bool = True, strict_numbers: bool = False) -> dict:
    checks = [
        v0_graph(record, graph),
        v1_commands(record),
        v2_artifacts(record),
        v3_numbers(record, strict_numbers),
        v4_vault(run_vault),
        v5_phrases(record),
    ]
    stops = [s_h1(record, graph), s_h2(record, graph), s_h3(record, graph), s_h4(record, graph)]
    v = verdict(checks)
    if v == "block" or any(s["id"] == "H3" for s in stops if s["hit"]):
        decision, code = "BLOCK", 4
    elif any(s["hit"] for s in stops):
        decision, code = "HOLD", 3
    else:
        decision, code = "PROCEED", 0
    return {"run": record.get("run"), "loop": record.get("loop"), "node": record.get("node"),
            "verdict": v, "decision": decision, "exit": code, "verify": checks, "stop": stops}


def print_human(res: dict) -> None:
    print(f"# 루프 게이트 — {res['run']} (loop: {res['loop']}, node: {res['node']})")
    print("\n## Verify")
    for c in res["verify"]:
        print(f"- {c['id']} {c['name']:<18} {c['result'].upper():<11} {c['detail']}")
    print("\n## Stop")
    for s in res["stop"]:
        state = "멈춤" if s["hit"] else "없음"
        print(f"- {s['id']} {s['name']:<14} {state:<6} {s['detail']}")
    print(f"\n## 판정: {res['decision']} (verdict {res['verdict']}, exit {res['exit']})")
    if res["decision"] == "HOLD":
        print("→ 유진 님 결재·한도 결정 전에는 이 회차를 진행하지 않는다. 멈춘 이유 1줄을 기록에 남긴다.")
    if res["decision"] == "BLOCK":
        print("→ 이 산출물은 대기열에 올리지 않는다. 1회 수정 후 재검증, 2회 연속이면 라인 정지(H3).")


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    flags = {a for a in sys.argv[1:] if a.startswith("-")}
    if not args:
        print(__doc__)
        return 2
    if not os.path.isfile(GRAPH):
        print(f"그래프 정의가 없습니다: {GRAPH}")
        return 2
    try:
        with open(args[0], encoding="utf-8") as fh:
            record = json.load(fh)
        with open(GRAPH, encoding="utf-8") as fh:
            graph = json.load(fh)
    except (OSError, json.JSONDecodeError) as ex:
        print(f"입력 오류: {ex}")
        return 2
    res = evaluate(record, graph, run_vault="--no-vault" not in flags,
                   strict_numbers="--strict-numbers" in flags)
    if "--json" in flags:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print_human(res)
    return res["exit"]


if __name__ == "__main__":
    raise SystemExit(main())
