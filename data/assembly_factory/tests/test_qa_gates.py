"""요구: text_qa 없이는 안 굽는다 / 측정 안 한 규칙이 있으면 pass 아님 / 지어낸 수치·자리표시자 차단 / 사람 게이트."""
import copy
import tempfile
import unittest
from pathlib import Path

from _helpers import artifacts, result_of, run_job, write_job

from factory import build
from factory.qa import common, report
from factory.spec import load_json, load_spec

CHECK = {"id": "a.rule", "check": "x", "severity": "block", "result": "pass", "measured": {"n": 1}, "found": []}
NC = {"id": "b.rule", "check": "manual", "severity": "warn", "result": "not_checked", "measured": None, "reason": "사람 확인"}


def fake_report(verdict, checks):
    return {"verdict": verdict, "checks": checks, "coverage": common.coverage(checks),
            "not_checked": [{"rule_id": c["id"], "reason": c.get("reason", "")} for c in checks if c["result"] == "not_checked"]}


class CoverageGuard(unittest.TestCase):
    """008 2-4절: 미구현·미측정 검사를 통과로 세지 못하게 한다."""

    def test_pass_with_not_checked_is_rejected(self):
        errors = common.validate_report(fake_report("pass", [CHECK, NC]), ["a.rule", "b.rule"])
        self.assertTrue(errors)

    def test_rule_missing_from_checks_is_rejected(self):
        errors = common.validate_report(fake_report("pass", [CHECK]), ["a.rule", "b.rule"])
        self.assertTrue(errors)

    def test_pass_without_measured_is_rejected(self):
        hollow = dict(CHECK, measured={})
        self.assertTrue(common.validate_report(fake_report("pass", [hollow]), ["a.rule"]))

    def test_not_checked_without_reason_is_rejected(self):
        silent = dict(NC, reason="")
        self.assertTrue(common.validate_report(fake_report("warn", [CHECK, silent]), ["a.rule", "b.rule"]))

    def test_coverage_numbers_must_match_checks(self):
        rep = fake_report("warn", [CHECK, NC])
        rep["coverage"] = {"rules_total": 2, "rules_measured": 2, "rules_not_checked": 0}
        self.assertTrue(common.validate_report(rep, ["a.rule", "b.rule"]))

    def test_honest_reports_are_accepted(self):
        self.assertEqual(common.validate_report(fake_report("warn", [CHECK, NC]), ["a.rule", "b.rule"]), [])
        self.assertEqual(common.validate_report(fake_report("pass", [CHECK]), ["a.rule"]), [])

    def test_real_run_is_not_pass_while_rules_unmeasured(self):
        rep, _ = run_job()
        self.assertGreater(rep["coverage"]["rules_not_checked"], 0)
        self.assertNotEqual(rep["verdict"], "pass")
        self.assertEqual(len(rep["not_checked"]), rep["coverage"]["rules_not_checked"])


class BuildGates(unittest.TestCase):
    def test_build_writes_nothing_without_text_qa(self):
        tmp, _ = write_job()
        spec = load_spec(tmp / "spec.json")
        profile = load_json(build.ROOT / "profiles" / spec["profile_id"] / "profile.json")
        out = Path(tempfile.mkdtemp(prefix="af_test_")) / "job"
        with self.assertRaises(build.BuildRefused):
            build.build_artifact(spec, profile, out, None)
        self.assertFalse(out.exists())

    def test_forged_number_blocks_before_build(self):
        def mutate(spec):
            spec["slides"][0]["cards"][2]["boxes"][0]["lines"][0]["text"] = "전환율 99퍼센트 달성"
        rep, out = run_job(mutate)
        self.assertEqual(result_of(rep, "text.numbers_traced"), ["block"])
        self.assertEqual(artifacts(out), [])

    def test_wrong_derived_value_blocks(self):
        def mutate(spec):
            spec["derived"][0]["value"] = "8"
        rep, out = run_job(mutate)
        self.assertEqual(result_of(rep, "text.derived_recalc"), ["block"])
        self.assertEqual(artifacts(out), [])

    def test_placeholder_blocks_before_build(self):
        def mutate(spec):
            spec["slides"][0]["title"]["text"] = "경쟁사 평균 대비 +XX%"
        rep, out = run_job(mutate)
        self.assertEqual(result_of(rep, "text.placeholders"), ["block"])
        self.assertEqual(artifacts(out), [])

    def test_null_text_blocks_before_build(self):
        def mutate(spec):
            spec["slides"][0]["title"]["text"] = None
        rep, out = run_job(mutate)
        self.assertEqual(result_of(rep, "text.placeholders"), ["block"])
        self.assertEqual(artifacts(out), [])

    def test_overflowing_text_is_measured_as_block(self):
        def mutate(spec):
            spec["slides"][0]["cards"][0]["subtitle"]["text"] = "더미 문제 부제 " * 40
        rep, out = run_job(mutate)
        self.assertEqual(result_of(rep, "deck.overflow"), ["block"])
        self.assertTrue(all("_NEEDS_REVIEW" in n for n in artifacts(out)))


class HumanGate(unittest.TestCase):
    def test_unchecked_means_not_delivered_then_checked_delivers(self):
        rep, out = run_job()
        self.assertNotEqual(rep["verdict"], "block")
        self.assertFalse(report.gate(out)["delivered"])
        md = out / "human_checklist.md"
        md.write_text(md.read_text(encoding="utf-8").replace("- [ ] H", "- [x] H"), encoding="utf-8")
        self.assertTrue(report.gate(out)["delivered"])

    def test_block_is_never_delivered_even_if_checked(self):
        def mutate(spec):
            spec["slides"][0]["cards"][0]["subtitle"]["text"] = "더미 문제 부제 " * 40
        rep, out = run_job(mutate)
        self.assertEqual(rep["verdict"], "block")
        md = out / "human_checklist.md"
        md.write_text(md.read_text(encoding="utf-8").replace("- [ ] H", "- [x] H"), encoding="utf-8")
        self.assertFalse(report.gate(out)["delivered"])


if __name__ == "__main__":
    unittest.main()
