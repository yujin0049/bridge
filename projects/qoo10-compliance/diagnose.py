#!/usr/bin/env python3
"""진단 1건을 마크다운으로 뽑는다 — 영업용 '무료 1컷' 실물.

사용:
  python3 work/qoo10-compliance/diagnose.py --cat c --title "상품명" --file note.txt
  python3 work/qoo10-compliance/diagnose.py --cat c "문장 직접"
"""
import argparse
import json
import os
import sys

import quickjs

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "src", "engine.js")

GRADE_KR = {"pass": "통과", "caution": "주의", "risk": "위험", "critical": "즉시 수정"}
LV = {"block": "위험", "hold": "주의"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text", nargs="*", default=[])
    ap.add_argument("--file")
    ap.add_argument("--cat", default="c", choices=["c", "f", "g"])
    ap.add_argument("--title", default="")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    if a.file:
        text = open(a.file, encoding="utf-8").read()
    else:
        text = " ".join(a.text)
    if not text.strip():
        print("검수할 문장이 없습니다.")
        return 2

    ctx = quickjs.Context()
    ctx.eval(open(ENGINE, encoding="utf-8").read())
    ctx.set("__t", text)
    ctx.set("__c", a.cat)
    r = json.loads(ctx.eval("JSON.stringify(Qoo10Check.analyze(__t,{category:__c}))"))

    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0

    out = []
    if a.title:
        out.append(f"### {a.title}\n")
    out.append(f"**판정: {GRADE_KR.get(r['grade'], r['grade'])}** · 위험 점수 **{r['score']}/100** "
               f"(위험 {r['counts']['block']} · 주의 {r['counts']['hold']} · 56항목 내 {r['counts']['pass']})\n")
    if r["hits"]:
        out.append("| 위험도 | 검출 표현 | 사유 | 대체 표현 |")
        out.append("|---|---|---|---|")
        for h in r["hits"]:
            m = h["match"].replace("|", "\\|")
            why = h["why"].replace("|", "\\|")
            alt = h["alt"].replace("|", "\\|")
            out.append(f"| {LV.get(h['level'], h['level'])} | `{m}` | {why} | {alt} |")
    else:
        out.append("검출된 위험 표현이 없습니다.")
    if r["passes"]:
        out.append("\n**56항목 안에서 쓰인 표현:** " +
                   ", ".join(f"No.{p['no']} `{p['match']}`" for p in r["passes"]))
    if r.get("listNotes"):
        for n in r["listNotes"]:
            out.append(f"- 상품명({LV.get(n['level'])}) · {n['why']} {n['alt']}")
    out.append(f"\n_기준: 厚生労働省「化粧品の効能の範囲」56항목 · 薬機法66条 · 景表法 · 1차 스크리닝(최종 판단은 광고주·검수자)_")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
