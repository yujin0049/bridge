#!/usr/bin/env python3
"""vault_index.py — 옵시디언 볼트 점검/집계 스크립트 (표준 라이브러리만 사용)

사용:
    python3 scripts/vault_index.py              # 점검 리포트
    python3 scripts/vault_index.py --drafts     # 발행 재료 5필드 → 80-content/_draft-큐.md 생성
    python3 scripts/vault_index.py --strict     # 깨진 링크 또는 05-raw 상태값 이상이면 exit 1 (커밋 훅용)

규격은 vault/00-index.md 참고. 프론트매터는 아래 최소 YAML만 해석한다.
    type / status / module / price / tags / source / created

05-raw/ 규칙(vault/05-raw/00-raw-inbox.md): 모든 노트의 status는
    raw / promoted / held / discarded 중 하나여야 한다(인덱스 문서는 status: active).
"""
from __future__ import annotations

import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = os.path.join(ROOT, "vault")

LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
DRAFT_FIELDS = ["hook", "proof", "contrast", "action", "cta"]
RAW_DIR = "05-raw"
RAW_STATUSES = ("raw", "promoted", "held", "discarded")
RAW_INDEX = "05-raw/00-raw-inbox"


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
            notes[rel] = {"meta": meta, "body": body, "links": set(LINK_RE.findall(body))}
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

    inbound: dict = defaultdict(set)
    for rel, note in notes.items():
        for target in note["links"]:
            hit = resolve(target, notes)
            if hit and hit != rel:
                inbound[hit].add(rel)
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


def main() -> int:
    if not os.path.isdir(VAULT):
        print(f"볼트 폴더가 없습니다: {VAULT}")
        return 2
    notes = collect()
    if "--drafts" in sys.argv:
        return drafts(notes)
    return report(notes, strict="--strict" in sys.argv)


if __name__ == "__main__":
    raise SystemExit(main())
