#!/usr/bin/env python3
"""vault_index.py — 옵시디언 볼트 점검/집계 스크립트 (표준 라이브러리만 사용)

사용:
    python3 scripts/vault_index.py              # 점검 리포트(+ 텔레메트리 요약)
    python3 scripts/vault_index.py --telemetry  # 노트별 인바운드·경과일·미참조/방치 표를 전부 출력
    python3 scripts/vault_index.py --drafts     # 발행 재료 5필드 → 80-content/_draft-큐.md 생성
    python3 scripts/vault_index.py --strict     # 깨진 링크 또는 05-raw 상태값 이상이면 exit 1 (커밋 훅용)

`--strict`의 판정 조건은 이 파일을 만들 때와 같다(깨진 링크·05-raw 상태값).
텔레메트리는 **새 정보만 더한다** — 노트별 인바운드 참조 수, 최종 수정일 기준 경과일,
미참조(인바운드 0)/고아(링크 0)/방치 후보(인바운드 0 + 기준일 초과)를 집계한다.
기준일은 `--as-of YYYY-MM-DD`(기본 오늘), 방치 기준은 `--stale-days N`(기본 30)이다.

규격은 vault/00-index.md 참고. 프론트매터는 아래 최소 YAML만 해석한다.
    type / status / module / price / tags / source / created / updated

05-raw/ 규칙(vault/05-raw/00-raw-inbox.md): 모든 노트의 status는
    raw / promoted / held / discarded 중 하나여야 한다(인덱스 문서는 status: active).
"""
from __future__ import annotations

import datetime
import os
import re
import subprocess
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = os.path.join(ROOT, "vault")

LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
DRAFT_FIELDS = ["hook", "proof", "contrast", "action", "cta"]
RAW_DIR = "05-raw"
RAW_STATUSES = ("raw", "promoted", "held", "discarded")
RAW_INDEX = "05-raw/00-raw-inbox"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
STALE_DAYS_DEFAULT = 30


def read_note(path: str) -> tuple[dict, str]:
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    meta: dict = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].splitlines():
                if ":" not in line:
                    continue
                key, _, val = line.partition(":")
                key, val = key.strip(), val.strip()
                if val.startswith("[") and val.endswith("]"):
                    meta[key] = [v.strip() for v in val[1:-1].split(",") if v.strip()]
                else:
                    meta[key] = val
            body = text[end + 4 :]
        else:
            body = text
    else:
        body = text
    return meta, body


def collect() -> dict:
    notes = {}
    for base, _dirs, files in os.walk(VAULT):
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(base, name)
            rel = os.path.relpath(path, VAULT)[:-3].replace(os.sep, "/")
            meta, body = read_note(path)
            notes[rel] = {
                "meta": meta,
                "body": body,
                "links": set(LINK_RE.findall(body)),
                "path": path,
            }
    return notes


def skip(rel: str) -> bool:
    """템플릿과 자동 생성물은 링크 해석에는 쓰되, 점검 리포트에서는 뺀다."""
    return rel.startswith("templates/") or rel.endswith("/_draft-큐")


def resolve(target: str, notes: dict) -> str | None:
    t = target.strip().lstrip("./")
    if t.endswith(".md"):
        t = t[:-3]
    if t in notes:
        return t
    hits = [k for k in notes if k.split("/")[-1] == t or k.endswith("/" + t)]
    return hits[0] if len(hits) == 1 else None


def inbound_map(notes: dict) -> dict:
    """노트별 인바운드(백링크) 출처 집합. 자기 링크·중복은 세지 않는다."""
    inbound: dict = defaultdict(set)
    for rel, note in notes.items():
        for target in note["links"]:
            hit = resolve(target, notes)
            if hit and hit != rel:
                inbound[hit].add(rel)
    return inbound


_GIT_DATES: dict | None = None


def _git_last_dates() -> dict:
    """`vault/` 파일별 마지막 커밋 날짜(YYYY-MM-DD). git이 없으면 빈 사전.

    mtime은 클론할 때마다 체크아웃 시각으로 바뀌므로, 커밋이 있으면 그것이 가장 정직한
    "최종 수정일"이다. 실패는 조용하다 — 텔레메트리는 git 없이도 돌아야 한다.
    """
    global _GIT_DATES
    if _GIT_DATES is not None:
        return _GIT_DATES
    dates: dict = {}
    try:
        out = subprocess.run(
            ["git", "-C", ROOT, "log", "-n", "400", "--format=%cs", "--name-only", "--", "vault"],
            capture_output=True, text=True, timeout=20,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        out = ""
    current = None
    for line in out.splitlines():
        line = line.strip()
        if not line:
            continue
        if DATE_RE.match(line):
            current = line
        elif current and line.startswith("vault/"):
            rel = line[len("vault/"):]
            if rel.endswith(".md"):
                dates.setdefault(rel[:-3], current)
    _GIT_DATES = dates
    return dates


def note_date(rel: str, note: dict) -> tuple[datetime.date | None, str]:
    """최종 수정일 후보 — 프론트매터 `updated` → 마지막 커밋 날짜 → `created` → mtime 순.

    `created`는 만든 날이라 그대로 쓰면 오늘 고친 노트가 오래된 것처럼 보인다.
    """
    meta = note["meta"]
    raw = str(meta.get("updated", "")).strip()
    if DATE_RE.match(raw):
        try:
            return datetime.date.fromisoformat(raw), "updated"
        except ValueError:
            pass
    git_date = _git_last_dates().get(rel)
    if git_date:
        try:
            return datetime.date.fromisoformat(git_date), "git"
        except ValueError:
            pass
    raw = str(meta.get("created", "")).strip()
    if DATE_RE.match(raw):
        try:
            return datetime.date.fromisoformat(raw), "created"
        except ValueError:
            pass
    try:
        stamp = os.path.getmtime(note["path"])
    except OSError:
        return None, "없음"
    return datetime.date.fromtimestamp(stamp), "mtime"


def telemetry_rows(notes: dict, as_of: datetime.date, stale_days: int) -> list[dict]:
    inbound = inbound_map(notes)
    rows = []
    for rel in sorted(notes):
        if skip(rel):
            continue
        note = notes[rel]
        date, date_src = note_date(rel, note)
        age = (as_of - date).days if date else None
        inb = len(inbound.get(rel, ()))
        outb = len(note["links"])
        if inb == 0 and outb == 0:
            state = "고아"
        elif inb == 0 and age is not None and age >= stale_days:
            state = "방치 후보"
        elif inb == 0:
            state = "미참조"
        else:
            state = "정상"
        rows.append({
            "note": rel,
            "inbound": inb,
            "outbound": outb,
            "date": date.isoformat() if date else None,
            "date_source": date_src,
            "age_days": age,
            "state": state,
        })
    return rows


def print_telemetry(notes: dict, as_of: datetime.date, stale_days: int, full: bool = False) -> None:
    rows = telemetry_rows(notes, as_of, stale_days)
    total_inbound = sum(r["inbound"] for r in rows)
    states: dict = defaultdict(int)
    for r in rows:
        states[r["state"]] += 1
    stale = [r for r in rows if r["state"] == "방치 후보"]
    unreferenced = [r for r in rows if r["inbound"] == 0]

    print(f"\n## 텔레메트리 (기준일 {as_of.isoformat()} · 방치 기준 {stale_days}일)")
    print(
        f"- 노트 {len(rows)}개 · 인바운드 참조 {total_inbound}건 · "
        f"미참조 {len(unreferenced)}개 · 고아 {states['고아']}개 · 방치 후보 {len(stale)}개"
    )

    top = sorted(rows, key=lambda r: (-r["inbound"], r["note"]))[:5]
    print("- 최다 참조: " + " · ".join(f"[[{r['note']}]] {r['inbound']}" for r in top if r["inbound"]))

    dated = [r for r in rows if r["age_days"] is not None]
    oldest = sorted(dated, key=lambda r: (-r["age_days"], r["note"]))[:5]
    if oldest:
        print("- 가장 오래됨: " + " · ".join(
            f"[[{r['note']}]] {r['date']}({r['age_days']}일)" for r in oldest))

    if unreferenced:
        print(f"- 미참조 {len(unreferenced)}개: " + ", ".join(
            f"[[{r['note']}]]" for r in unreferenced[:8]) + (" …" if len(unreferenced) > 8 else ""))
    if stale:
        print(f"- 방치 후보 {len(stale)}개: " + ", ".join(
            f"[[{r['note']}]] {r['age_days']}일" for r in stale[:8]) + (" …" if len(stale) > 8 else ""))

    if not full:
        print("- 노트별 표는 `--telemetry` 로 전부 출력한다.")
        return

    print(f"\n### 노트별 ({len(rows)}개, 인바운드 내림차순)")
    print("| 노트 | 인바운드 | 아웃바운드 | 최종 수정 | 경과일 | 상태 |")
    print("|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (-r["inbound"], -(r["age_days"] or -1), r["note"])):
        age = "—" if r["age_days"] is None else str(r["age_days"])
        src = "" if r["date_source"] in ("git", "updated") else f" ({r['date_source']})"
        print(f"| {r['note']} | {r['inbound']} | {r['outbound']} | "
              f"{r['date'] or '—'}{src} | {age} | {r['state']} |")


def telemetry_json(notes: dict, as_of: datetime.date, stale_days: int) -> dict:
    rows = telemetry_rows(notes, as_of, stale_days)
    return {
        "as_of": as_of.isoformat(),
        "stale_days": stale_days,
        "notes": len(rows),
        "inbound_total": sum(r["inbound"] for r in rows),
        "states": dict(sorted({s: sum(1 for r in rows if r["state"] == s) for s in {
            r["state"] for r in rows
        }}.items())),
        "rows": rows,
    }


def report(notes: dict, strict: bool = False) -> int:
    print(f"# 볼트 점검 · 노트 {len(notes)}개 · 경로 {VAULT}")

    visible = {r: n for r, n in notes.items() if not skip(r)}
    by_type: dict = defaultdict(int)
    for note in visible.values():
        by_type[note["meta"].get("type", "(없음)")] += 1
    print("\n## 타입별")
    for key, count in sorted(by_type.items(), key=lambda kv: -kv[1]):
        print(f"- {key}: {count}")

    broken = []
    for rel, note in visible.items():
        for target in note["links"]:
            if resolve(target, notes) is None:
                broken.append((rel, target))
    print(f"\n## 깨진 링크 {len(broken)}개")
    for rel, target in broken:
        print(f"- {rel} → [[{target}]]")

    inbound = inbound_map(notes)
    orphans = [r for r, n in visible.items() if not inbound[r] and not n["links"]]
    print(f"\n## 고아 노트(링크 없음) {len(orphans)}개")
    for rel in orphans:
        print(f"- {rel}")

    missing_module = [
        r
        for r, n in visible.items()
        if n["meta"].get("type") in {"lead", "client", "case"} and not n["meta"].get("module")
    ]
    print(f"\n## module 누락(lead/client/case) {len(missing_module)}개")
    for rel in missing_module:
        print(f"- {rel}")

    leads = [(r, n["meta"].get("status", "?")) for r, n in visible.items() if n["meta"].get("type") == "lead"]
    if leads:
        print("\n## 리드 상태")
        for status in sorted({s for _r, s in leads}):
            names = [r.split("/")[-1] for r, s in leads if s == status]
            print(f"- {status}: {len(names)} ({', '.join(names[:5])})")

    print("\n## 모듈별 금액 합계(price 필드, 원)")
    totals: dict = defaultdict(float)
    for note in visible.values():
        module = note["meta"].get("module")
        price = note["meta"].get("price", "")
        if module and price.isdigit():
            totals[module] += int(price)
    for module, total in sorted(totals.items()):
        print(f"- {module}: {int(total):,}")

    raw = {r: n for r, n in visible.items() if r.startswith(RAW_DIR + "/") and r != RAW_INDEX}
    bad_raw = [
        (r, n["meta"].get("status", "(없음)"))
        for r, n in raw.items()
        if n["meta"].get("status") not in RAW_STATUSES
    ]
    print(f"\n## 05-raw 수집함 (노트 {len(raw)}개)")
    for status in RAW_STATUSES:
        names = [r.split("/")[-1] for r, n in raw.items() if n["meta"].get("status") == status]
        print(f"- {status}: {len(names)}" + (f" ({', '.join(names[:5])})" if names else ""))
    if bad_raw:
        print(f"## 05-raw 상태값 이상 {len(bad_raw)}개 (status는 {'/'.join(RAW_STATUSES)} 중 하나)")
        for rel, status in bad_raw:
            print(f"- {rel} → status: {status}")

    if strict and (broken or bad_raw):
        return 1
    return 0


def drafts(notes: dict) -> int:
    out = []
    for rel, note in sorted(notes.items()):
        if skip(rel) or "## 발행 재료" not in note["body"]:
            continue
        section = note["body"].split("## 발행 재료", 1)[1]
        fields: dict = {}
        for line in section.splitlines():
            m = re.match(r"\s*-\s*([a-z]+)\s*:\s*(.+)", line)
            if m and m.group(1) in DRAFT_FIELDS:
                fields[m.group(1)] = m.group(2).strip()
        missing = [f for f in DRAFT_FIELDS if f not in fields]
        out.append((rel, fields, missing))

    target_dir = os.path.join(VAULT, "80-content")
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "_draft-큐.md")
    lines = [
        "---",
        "type: content",
        "status: draft",
        "module: ",
        "tags: [queue]",
        "created: auto",
        "---",
        "",
        "# 발행 대기 큐 (자동 생성 — 수정 금지, 원본 노트를 고친다)",
        "",
        "search_order: ['hook','proof','contrast','action','cta']",
        "",
    ]
    for rel, fields, missing in out:
        lines += [f"## [[{rel}]]" + (f"  <!-- 누락: {', '.join(missing)} -->" if missing else "")]
        for key in DRAFT_FIELDS:
            lines.append(f"- {key}: {fields.get(key, '⛔ 없음')}")
        lines.append("")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"초안 큐 {len(out)}건 → {os.path.relpath(path, ROOT)}")
    for rel, _f, missing in out:
        flag = f" (누락 {len(missing)})" if missing else ""
        print(f"- {rel}{flag}")
    return 0


def _opt_value(flag: str, default: str | None = None) -> str | None:
    """`--flag 값` 형태의 옵션 값을 읽는다."""
    if flag in sys.argv:
        i = sys.argv.index(flag)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return default


def main() -> int:
    if not os.path.isdir(VAULT):
        print(f"볼트 폴더가 없습니다: {VAULT}")
        return 2
    as_of_raw = _opt_value("--as-of")
    if as_of_raw:
        try:
            as_of = datetime.date.fromisoformat(as_of_raw)
        except ValueError:
            print(f"--as-of 는 YYYY-MM-DD 형식이어야 합니다: {as_of_raw}")
            return 2
    else:
        as_of = datetime.date.today()
    stale_raw = _opt_value("--stale-days", str(STALE_DAYS_DEFAULT))
    try:
        stale_days = int(stale_raw or STALE_DAYS_DEFAULT)
    except ValueError:
        print(f"--stale-days 는 정수여야 합니다: {stale_raw}")
        return 2

    notes = collect()
    if "--drafts" in sys.argv:
        return drafts(notes)
    if "--telemetry" in sys.argv:
        if "--json" in sys.argv:
            import json
            print(json.dumps(telemetry_json(notes, as_of, stale_days), ensure_ascii=False, indent=2))
            return 0
        print(f"# 볼트 점검 · 노트 {len(notes)}개 · 경로 {VAULT}")
        print_telemetry(notes, as_of, stale_days, full=True)
        return 0
    code = report(notes, strict="--strict" in sys.argv)
    print_telemetry(notes, as_of, stale_days)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
