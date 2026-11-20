"""파이프라인: validate → text_qa → build(어댑터) → qa → 리포트. 건너뛰는 플래그는 없다(002 4-1절)."""
import importlib
import time
from pathlib import Path

from . import ROOT
from . import validate as V
from .qa import numbers, report, test_integrity, text_qa
from .spec import input_text, load_json, load_spec

ADAPTERS = {
    "deck": "factory.adapters.deck.adapter:DeckAdapter",   # 제안서 덱 (TASK-20261120-007)
    "web": "factory.adapters.web.adapter:WebAdapter",      # 상세페이지 (TASK-20261119-003 키트 재사용)
}


class BuildRefused(Exception):
    pass


def get_adapter(name):
    mod, cls = ADAPTERS[name].split(":")
    return getattr(importlib.import_module(mod), cls)()


def build_artifact(spec, profile, out_dir, text_qa_result=None):
    """text_qa 결과 없이는 아무 파일도 쓰지 않는다(002 4-1절 규칙 2)."""
    if not isinstance(text_qa_result, dict) or "typos" not in text_qa_result:
        raise BuildRefused("text_qa 결과 없이 build 불가")
    adapter = get_adapter(spec["adapter"])
    problems = adapter.preflight(spec, profile)
    if problems:
        raise BuildRefused("preflight 실패: " + "; ".join(problems))
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    return adapter, adapter.build(spec, profile, Path(spec["_dir"]), out_dir)


def run(spec_path, out_root=None):
    t0 = time.perf_counter()
    spec = load_spec(spec_path)
    profile = load_json(ROOT / "profiles" / str(spec.get("profile_id")) / "profile.json")
    job = str(spec.get("job_id") or "")
    out_dir = Path(out_root or ROOT / "out") / (job if V.JOB_ID.match(job) else "_invalid_job_id")
    rules = V.rules_for(profile, spec.get("adapter"))
    in_text = input_text(spec)

    results = V.run_pre(spec, profile, rules, in_text)
    tq = text_qa.run(spec, profile)
    integrity, red_green = test_integrity.gate_checks(ROOT / "tests")
    by_check = {"typo_rules": text_qa.as_result(tq), "test_integrity": integrity, "red_green": red_green}
    for r in rules:
        if r["check"] in by_check and by_check[r["check"]] is not None:
            results[r["id"]] = by_check[r["check"]]

    pre_block = [r["id"] for r in rules if r["id"] in results and not results[r["id"]][0] and r["severity"] == "block"]
    artifact = None
    if not pre_block:
        adapter, artifact = build_artifact(spec, profile, out_dir, tq)
        results.update(adapter.measure(artifact, spec, profile, rules))
        for r in rules:
            if r["check"] == "numbers_in_output":
                results[r["id"]] = numbers.in_output(spec, artifact.text)
    return report.assemble(spec, profile, rules, results, tq, artifact, pre_block, out_dir,
                           time.perf_counter() - t0)
