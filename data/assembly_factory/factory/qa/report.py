"""qa_report.json + human_checklist.md 조립, 사람 게이트 (002 9-4·9-5절, 008 2-4절)."""
import datetime
import json
import re
from pathlib import Path

from . import common

HUMAN_ITEMS = {
    "deck": [
        ("H1", "제목·수신자·목적이 맞는가 (첫 장만 보고 누구에게 무엇을 파는지 알 수 있는가)"),
        ("H2", "수치 2개를 골라 원고(manuscript)와 직접 대조했다"),
        ("H3", "글꼴·색·박스 배치가 리포트와 같고, 검사가 통과시킨 것 1건을 직접 확인했다(오탐·누락 1건 확인). not_checked 목록을 읽었다"),
        ("H4", "나가면 안 되는 정보(개인정보·미공개 금액·남의 자료·가상 수치)가 없다"),
        ("H5", "PDF를 실제로 열어 글자 잘림·폰트 대체가 없는지, 흑백 인쇄에서도 읽히는지 봤다"),
    ],
    "web": [
        ("H1", "첫 화면 제목이 상품과 일치하는가"),
        ("H2", "가격·규격 2개를 골라 인테이크 답변과 직접 대조했다"),
        ("H3", "폭·형식이 채널 규격대로이고, 검사가 통과시킨 것 1건을 직접 확인했다(오탐·누락 1건 확인). not_checked 목록을 읽었다"),
        ("H4", "나가면 안 되는 정보(개인정보·남의 로고와 사진·없는 후기)가 없다"),
        ("H5", "휴대폰 폭에서 실제로 열어 레이아웃이 깨지지 않는지 봤다"),
    ],
}


def assemble(spec, profile, rules, results, tq, artifact, pre_block, out_dir, machine_s):
    checks = []
    for r in rules:
        res = results.get(r["id"])
        if res is None:
            why = "build 미진입 — 선행 검사 block" if pre_block and r["check"] != "manual" else \
                r.get("reason_if_unmeasured") or f"검사기 미구현: {r['check']}"
            checks.append(common.not_checked(r, why))
        else:
            checks.append(common.make(r, res))
    cov = common.coverage(checks)
    verdict = common.verdict(checks)
    n = {k: sum(1 for c in checks if c["result"] == k) for k in common.RESULTS}
    files = []
    if artifact:
        for f in artifact.files:
            p = Path(f)
            if verdict == "block" and p.parent == out_dir:   # 9-5절: block 산출물은 이름에 표시하고 전달 대상에서 뺀다
                q = p.with_name(p.stem + "_NEEDS_REVIEW" + p.suffix)
                p.rename(q)
                p = q
            files.append({"path": p.relative_to(out_dir).as_posix(), "bytes": p.stat().st_size})
    report = {
        "job_id": spec.get("job_id"), "adapter": spec.get("adapter"), "profile_id": profile.get("profile_id"),
        "profile_version": profile.get("version"), "verdict": verdict, "coverage": cov,
        "checked_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "summary_human": f"block {n['block']} · warn {n['warn']} · 측정 안 함 {n['not_checked']} · pass {n['pass']} "
                         f"(규칙 {cov['rules_total']}개 중 {cov['rules_measured']}개 측정)"
                         + (" — build에 들어가지 않음: " + ", ".join(pre_block) if pre_block else ""),
        "artifacts": files,
        "openable": artifact.openable if artifact else None,
        "checks": checks,
        "text_qa": tq,
        "not_checked": [{"rule_id": c["id"], "reason": c["reason"]} for c in checks if c["result"] == "not_checked"],
        "notes": artifact.notes if artifact else [],
        "human_gate": [{"id": h, "checked": False} for h, _ in HUMAN_ITEMS[spec.get("adapter", "deck")]],
        "dismissed": [],
        "delivered": False,
        "timing": {"machine_s": round(machine_s, 2), "human_s": None},
    }
    errors = common.validate_report(report, [r["id"] for r in rules])
    if errors:
        raise ValueError("qa_report 스키마 위반: " + "; ".join(errors))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "qa_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    (out_dir / "human_checklist.md").write_text(checklist_md(report, spec.get("adapter", "deck")), encoding="utf-8")
    return report


def checklist_md(report, adapter):
    lines = [f"# 사람 검수 — {report['job_id']}", "",
             f"기계 판정: **{report['verdict']}** — {report['summary_human']}", "",
             "아래를 전부 `[x]`로 바꾼 뒤 `run.py gate <이 폴더>`를 돌려야 delivered가 true가 된다. block이면 체크해도 false다.", ""]
    lines += [f"- [ ] {h} {txt}" for h, txt in HUMAN_ITEMS[adapter]]
    lines += ["", "## 기계가 측정하지 않은 것 (사람이 봐야 한다)"]
    lines += [f"- {x['rule_id']}: {x['reason']}" for x in report["not_checked"]] or ["- 없음"]
    lines += ["", "## block·warn"]
    bw = [c for c in report["checks"] if c["result"] in ("block", "warn")]
    for c in bw:
        lines.append(f"- [{c['result']}] {c['id']} — 측정 {json.dumps(c['measured'], ensure_ascii=False)}")
        lines += [f"  - {json.dumps(f, ensure_ascii=False)}" for f in c["found"][:5]]
    if not bw:
        lines.append("- 없음")
    return "\n".join(lines) + "\n"


def gate(out_dir):
    """체크리스트를 읽어 delivered를 정한다. 전부 체크 + block 아님일 때만 true."""
    out_dir = Path(out_dir)
    report = json.loads((out_dir / "qa_report.json").read_text(encoding="utf-8"))
    md = (out_dir / "human_checklist.md").read_text(encoding="utf-8")
    ticked = set(re.findall(r"^- \[[xX]\] (H\d)", md, flags=re.M))
    for h in report["human_gate"]:
        h["checked"] = h["id"] in ticked
    report["delivered"] = all(h["checked"] for h in report["human_gate"]) and report["verdict"] != "block"
    (out_dir / "qa_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report
