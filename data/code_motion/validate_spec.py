#!/usr/bin/env python3
"""spec.json 스키마 검증기 (표준 라이브러리만) — TASK-20261123-003 §2-1 ②.

사용:
    python3 data/code_motion/validate_spec.py data/code_motion/specs/demo-6plus1.json [더 많은 spec ...]

판정: 전부 통과 exit 0 / 하나라도 실패 exit 4 / 파일·JSON 오류 exit 2.
검사:
  - 필수 키 size([w,h] 양의 정수) · fps(양의 정수) · duration_s(양수) · cuts[](1개 이상)
  - cuts[].kind 가 5종(type·badge·compare·grid·cta) 안
  - cuts[].sec 양수, 합계 == duration_s
  - badge 컷의 badges[] 마다 source 비어 있지 않음(출처 없는 숫자 금지)
  - cuts[].id 중복 없음
"""
import json
import sys

KINDS = {"type", "badge", "compare", "grid", "cta"}


def validate(spec: dict) -> list:
    errs = []
    for k in ("size", "fps", "duration_s", "cuts"):
        if k not in spec:
            errs.append(f"필수 키 없음: {k}")
    if errs:
        return errs
    size = spec["size"]
    if not (isinstance(size, list) and len(size) == 2 and all(isinstance(v, int) and v > 0 for v in size)):
        errs.append(f"size 형식 오류: {size!r} (양의 정수 [w,h])")
    if not (isinstance(spec["fps"], int) and spec["fps"] > 0):
        errs.append(f"fps 형식 오류: {spec['fps']!r}")
    dur = spec["duration_s"]
    if not (isinstance(dur, (int, float)) and dur > 0):
        errs.append(f"duration_s 형식 오류: {dur!r}")
    cuts = spec["cuts"]
    if not (isinstance(cuts, list) and cuts):
        errs.append("cuts[] 가 비었거나 목록이 아님")
        return errs
    total = 0.0
    seen = set()
    for i, c in enumerate(cuts):
        tag = f"cuts[{i}]({c.get('id', '?') if isinstance(c, dict) else '?'})"
        if not isinstance(c, dict):
            errs.append(f"{tag} 객체가 아님")
            continue
        cid = c.get("id")
        if cid in seen:
            errs.append(f"{tag} id 중복")
        seen.add(cid)
        kind = c.get("kind")
        if kind not in KINDS:
            errs.append(f"{tag} kind '{kind}' 는 5종({', '.join(sorted(KINDS))}) 밖")
        sec = c.get("sec")
        if not (isinstance(sec, (int, float)) and sec > 0):
            errs.append(f"{tag} sec 형식 오류: {sec!r}")
        else:
            total += sec
        if kind == "badge":
            badges = c.get("badges")
            if not (isinstance(badges, list) and badges):
                errs.append(f"{tag} badges[] 없음")
            else:
                for j, b in enumerate(badges):
                    src = b.get("source") if isinstance(b, dict) else None
                    if not (isinstance(src, str) and src.strip()):
                        errs.append(f"{tag} badges[{j}] source 없음 — 출처 없는 숫자 금지")
    if isinstance(dur, (int, float)) and abs(total - dur) > 1e-9:
        errs.append(f"sec 합 {total:g} ≠ duration_s {dur:g}")
    return errs


def main(argv: list) -> int:
    if not argv:
        print(__doc__)
        return 2
    worst = 0
    for path in argv:
        try:
            with open(path, encoding="utf-8") as f:
                spec = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print(f"ERROR {path}: {e}")
            worst = max(worst, 2)
            continue
        errs = validate(spec)
        if errs:
            print(f"FAIL {path}")
            for e in errs:
                print(f"  - {e}")
            worst = max(worst, 4)
        else:
            print(f"PASS {path} — 컷 {len(spec['cuts'])}개 · {spec['duration_s']}초 · {spec['size'][0]}x{spec['size'][1]}@{spec['fps']}")
    return 4 if worst == 4 else worst


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
