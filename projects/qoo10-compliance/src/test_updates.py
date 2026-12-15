#!/usr/bin/env python3
"""scripts/check_updates.py 검증 — 네트워크 없이 판정·버전·차분·엔진 동기화를 확인한다.

실행: python3 src/test_updates.py
"""
from __future__ import annotations

import copy
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(BASE, "scripts"))

import check_updates as cu  # noqa: E402

KST = timezone(timedelta(hours=9))
NOW = datetime(2026, 12, 15, 11, 0, tzinfo=KST)


def mini_rules() -> dict:
    """결정적인 판정을 보기 위한 작은 규칙 DB (실제 rules.json 구조를 그대로 쓴다)."""
    return {
        "schema": "test/1",
        "version": "1.0.0",
        "released_at": "2026-12-15",
        "last_verified_at": None,
        "last_checked_at": None,
        "next_check_at": None,
        "check_interval_days": 7,
        "review_pending": False,
        "review_pending_since": None,
        "version_policy": {"patch": "p", "minor": "m", "major": "M"},
        "engine": {"file": "src/engine.js",
                   "marker_start": "/*__RULES_META_START__*/",
                   "marker_end": "/*__RULES_META_END__*/"},
        "engine_baseline": {"sha256": "x" * 64, "rule_count": 28, "mhlw_items": 56, "rule_ids": [], "bytes": 1},
        "sources": [
            {"id": "rules-a", "name": "규칙 원천 A", "authority": "기관", "url": "https://a.example/doc",
             "kind": "html", "required": True, "impact": "rules", "expect": ["効能"]},
            {"id": "platform-b", "name": "플랫폼 원천 B", "authority": "Qoo10", "url": "https://b.example/doc.pdf",
             "kind": "pdf", "required": False, "impact": "platform",
             "expect_magic": "%PDF", "min_bytes": 20},
        ],
        "manual_watch": [],
        "changelog": [{"version": "1.0.0", "date": "2026-12-15", "kind": "init", "title": "init", "items": []}],
        "checks": [],
    }


def html(body: str, status: int = 200) -> dict:
    return {"http_status": status, "body": body.encode("utf-8")}


def pdf(body: str = "%PDF-1.5\n" + "x" * 40, status: int = 200) -> dict:
    return {"http_status": status, "body": body.encode("utf-8")}


def observe(rules: dict, results: dict, now: datetime = NOW) -> list[dict]:
    out = []
    for src in rules["sources"]:
        out.append(cu.inspect(src, results[src["id"]], now))
    return out


class TestVersion(unittest.TestCase):
    def test_bumps(self):
        self.assertEqual(cu.bump_version("1.1.0", "patch"), "1.1.1")
        self.assertEqual(cu.bump_version("1.1.9", "minor"), "1.2.0")
        self.assertEqual(cu.bump_version("1.9.9", "major"), "2.0.0")

    def test_malformed_version_does_not_crash(self):
        self.assertEqual(cu.bump_version("v1", "minor"), "0.1.0")
        self.assertEqual(cu.bump_version("", "patch"), "0.0.1")


class TestInspect(unittest.TestCase):
    def test_first_seen_then_unchanged(self):
        rules = mini_rules()
        src = rules["sources"][0]
        obs = cu.inspect(src, html("効能 いっぱい"), NOW)
        self.assertEqual(obs["status"], "first_seen")
        src["baseline_sha256"] = obs["sha256"]
        self.assertEqual(cu.inspect(src, html("効能 いっぱい"), NOW)["status"], "unchanged")

    def test_changed_keeps_previous_hash(self):
        rules = mini_rules()
        src = rules["sources"][0]
        src["baseline_sha256"] = cu.sha256(b"old")
        obs = cu.inspect(src, html("効能 あたらしい"), NOW)
        self.assertEqual(obs["status"], "changed")
        self.assertEqual(obs["previous_sha256"], cu.sha256(b"old"))

    def test_block_page_is_wrong_content_not_change(self):
        rules = mini_rules()
        src = rules["sources"][0]
        src["baseline_sha256"] = cu.sha256(b"old")
        obs = cu.inspect(src, html("<title>アクセス制限</title> ご案内"), NOW)
        self.assertEqual(obs["status"], "wrong_content")
        self.assertIn("기대 문구 없음", obs["note"])

    def test_small_pdf_is_wrong_content(self):
        rules = mini_rules()
        obs = cu.inspect(rules["sources"][1], {"http_status": 200, "body": b"%PDF-1.5"}, NOW)
        self.assertEqual(obs["status"], "wrong_content")
        self.assertIn("본문이 너무 짧음", obs["note"])

    def test_http_errors(self):
        rules = mini_rules()
        self.assertEqual(cu.inspect(rules["sources"][0], html("x", 500), NOW)["status"], "unreachable")
        self.assertEqual(cu.inspect(rules["sources"][0], {"http_status": 403, "body": b""}, NOW)["status"], "blocked")
        self.assertEqual(cu.inspect(rules["sources"][0], {"error": "TimeoutError: timed out"}, NOW)["status"],
                         "unreachable")


class TestApply(unittest.TestCase):
    def test_baseline_run_sets_verified_and_next_check(self):
        rules = mini_rules()
        summary = cu.apply_observations(rules, observe(rules, {
            "rules-a": html("効能"), "platform-b": pdf()}), NOW)
        self.assertEqual(rules["last_verified_at"], cu.iso(NOW))
        self.assertEqual(rules["next_check_at"], cu.iso(NOW + timedelta(days=7)))
        self.assertEqual(rules["version"], "1.0.0")
        self.assertEqual(summary["changed"], [])
        self.assertEqual(rules["sources"][0]["status"], "first_seen")
        self.assertEqual(rules["checks"][-1]["version"], "1.0.0")

    def test_unchanged_run_keeps_version(self):
        rules = mini_rules()
        cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}), NOW)
        version = rules["version"]
        changelog = len(rules["changelog"])
        later = NOW + timedelta(days=7)
        cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}, later), later)
        self.assertEqual(rules["version"], version)
        self.assertEqual(len(rules["changelog"]), changelog)
        self.assertEqual(rules["last_verified_at"], cu.iso(later))

    def test_rule_change_bumps_minor_and_waits_for_review(self):
        rules = mini_rules()
        cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}), NOW)
        summary = cu.apply_observations(rules, observe(rules, {
            "rules-a": html("効能 改訂"), "platform-b": pdf()}), NOW + timedelta(days=7))
        self.assertEqual(summary["changed"], ["rules-a"])
        self.assertEqual(rules["version"], "1.1.0")
        self.assertTrue(rules["review_pending"])
        self.assertEqual(rules["changelog"][-1]["kind"], "detected")
        self.assertIn("규칙 문구는 자동으로 고치지 않았습니다", " ".join(rules["changelog"][-1]["items"]))
        # 기준선은 자동으로 갱신하지 않는다 — 사람이 대조해야 한다
        self.assertNotEqual(rules["sources"][0]["baseline_sha256"],
                            rules["sources"][0]["last_seen_sha256"])

    def test_platform_change_bumps_patch(self):
        rules = mini_rules()
        cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}), NOW)
        cu.apply_observations(rules, observe(rules, {
            "rules-a": html("効能"), "platform-b": pdf("%PDF-1.5\n" + "y" * 40)}), NOW + timedelta(days=7))
        self.assertEqual(rules["version"], "1.0.1")

    def test_required_failure_holds_verified_date(self):
        rules = mini_rules()
        cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}), NOW)
        verified = rules["last_verified_at"]
        later = NOW + timedelta(days=7)
        summary = cu.apply_observations(rules, observe(rules, {
            "rules-a": html("x", 503), "platform-b": pdf()}, later), later)
        self.assertEqual(summary["required_failed"], ["rules-a"])
        self.assertEqual(rules["last_verified_at"], verified)
        self.assertEqual(rules["sources"][0]["status"], "blocked")

    def test_optional_failure_still_verifies(self):
        rules = mini_rules()
        later = NOW + timedelta(days=7)
        summary = cu.apply_observations(rules, observe(rules, {
            "rules-a": html("効能"), "platform-b": html("blocked", 403)}, later), later)
        self.assertEqual(summary["required_failed"], [])
        self.assertEqual(rules["last_verified_at"], cu.iso(later))

    def test_checks_are_trimmed(self):
        rules = mini_rules()
        for i in range(40):
            t = NOW + timedelta(days=i)
            cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}, t), t)
        self.assertLessEqual(len(rules["checks"]), cu.CHECKS_KEEP)
        self.assertLessEqual(len(rules["changelog"]), cu.CHANGELOG_KEEP)


class TestAck(unittest.TestCase):
    def _pending(self) -> dict:
        rules = mini_rules()
        cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}), NOW)
        cu.apply_observations(rules, observe(rules, {"rules-a": html("効能 改訂"), "platform-b": pdf()}),
                              NOW + timedelta(days=7))
        return rules

    def test_ack_clears_pending_and_moves_baseline(self):
        rules = self._pending()
        res = cu.ack(rules, "56항목 변화 없음", NOW + timedelta(days=8))
        self.assertTrue(res["ok"])
        self.assertFalse(rules["review_pending"])
        self.assertEqual(rules["sources"][0]["status"], "verified")
        self.assertEqual(rules["sources"][0]["baseline_sha256"], rules["sources"][0]["last_seen_sha256"])
        self.assertEqual(rules["changelog"][-1]["kind"], "review")
        self.assertEqual(rules["version"], "1.1.1")

    def test_ack_without_pending_is_noop(self):
        rules = mini_rules()
        res = cu.ack(rules, "", NOW)
        self.assertFalse(res["ok"])
        self.assertEqual(rules["version"], "1.0.0")

    def test_manual_bump(self):
        rules = mini_rules()
        cu.manual_bump(rules, "major", "56항목 개정 반영", NOW)
        self.assertEqual(rules["version"], "2.0.0")
        self.assertEqual(rules["changelog"][-1]["kind"], "manual")


class TestEngineSync(unittest.TestCase):
    def test_js_block_is_parseable_and_escaped(self):
        rules = mini_rules()
        rules["sources"][0]["name"] = "닫는 태그 </script> 포함"
        cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}), NOW)
        block = cu.render_js_block(rules)
        self.assertNotIn("</script", block)
        payload = block.split("var RULES_META = ", 1)[1].rsplit(";", 1)[0]
        meta = json.loads(payload.replace("<\\/", "</"))
        self.assertEqual(meta["version"], rules["version"])
        self.assertEqual(meta["sources"][0]["status"], "first_seen")
        self.assertIn("</script>", meta["sources"][0]["name"])

    def test_sync_engine_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine = os.path.join(tmp, "engine.js")
            shutil.copy(cu.ENGINE_PATH, engine)
            rules = mini_rules()
            cu.apply_observations(rules, observe(rules, {"rules-a": html("効能"), "platform-b": pdf()}), NOW)
            self.assertEqual(cu.sync_engine(rules, engine), "updated")
            first = cu.read_text(engine)
            self.assertEqual(cu.sync_engine(rules, engine), "unchanged")
            self.assertEqual(cu.read_text(engine), first)
            self.assertEqual(first.count(rules["engine"]["marker_start"]), 1)
            self.assertEqual(first.count(rules["engine"]["marker_end"]), 1)

    def test_engine_fingerprint_counts(self):
        fp = cu.engine_fingerprint(cu.ENGINE_PATH, cu.load_rules())
        self.assertEqual(fp["rule_count"], 28)
        self.assertEqual(fp["mhlw_items"], 56)
        self.assertEqual(len(fp["rule_ids"]), len(set(fp["rule_ids"])))


class TestRealFiles(unittest.TestCase):
    """실제 rules.json · engine.js 가 서로 맞는지."""

    def setUp(self):
        self.rules = cu.load_rules()

    def test_schema_and_version(self):
        self.assertTrue(re.match(r"^\d+\.\d+\.\d+$", self.rules["version"]), self.rules["version"])
        self.assertEqual(self.rules["schema"], "qoo10-compliance.rules/2")
        self.assertTrue(self.rules["changelog"])
        self.assertEqual(self.rules["changelog"][0]["version"], "1.0.0")

    def test_sources_are_well_formed(self):
        ids = [s["id"] for s in self.rules["sources"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 4)
        for s in self.rules["sources"]:
            self.assertTrue(s["url"].startswith("https://"), s["id"])
            self.assertIn(s["kind"], ("html", "pdf"))
            self.assertIn(s["impact"], ("rules", "platform"))
            self.assertTrue(s["affects"], s["id"])
            self.assertTrue(s["review_hint"], s["id"])
            if s["kind"] == "html":
                self.assertTrue(s.get("expect"), s["id"])
            else:
                self.assertEqual(s.get("expect_magic"), "%PDF", s["id"])

    def test_engine_meta_matches_rules(self):
        self.assertEqual(cu.local_verify(self.rules), [])

    def test_version_displayed_by_engine(self):
        js = cu.read_text(cu.ENGINE_PATH)
        self.assertIn("RULES_META: RULES_META", js)
        self.assertIn("version: RULES_META.version", js)


class TestCliEndToEnd(unittest.TestCase):
    """fetch 만 가짜로 바꾸고 main() 을 실제로 돌려 파일·엔진·요약을 확인한다."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.rules_path = os.path.join(self.tmp, "rules.json")
        self.engine_path = os.path.join(self.tmp, "engine.js")
        shutil.copy(cu.ENGINE_PATH, self.engine_path)
        self.rules = mini_rules()
        self.rules["engine_baseline"] = None
        json.dump(self.rules, open(self.rules_path, "w", encoding="utf-8"), ensure_ascii=False)
        self.bodies = {"rules-a": html("効能"), "platform-b": pdf()}
        self._real_fetch = cu.fetch
        cu.fetch = lambda url, timeout=30.0: self.bodies["rules-a" if "a.example" in url else "platform-b"]

    def tearDown(self):
        cu.fetch = self._real_fetch
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_cli(self, *args) -> tuple[int, dict, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cu.main(["--rules", self.rules_path, "--engine", self.engine_path,
                            "--no-build", "--print-json", *args])
        out = buf.getvalue()
        try:
            report = json.loads(out[out.index("{"):])
        except Exception:
            report = {}
        return code, report, out

    def test_first_run_writes_baseline_and_engine_meta(self):
        code, report, _ = self.run_cli()
        self.assertEqual(code, 0, report)
        rules = cu.load_rules(self.rules_path)
        self.assertEqual(rules["version"], "1.1.0")
        self.assertEqual(rules["changelog"][-1]["kind"], "baseline")
        self.assertTrue(rules["last_verified_at"])
        self.assertEqual(rules["engine_baseline"]["mhlw_items"], 56)
        meta = re.search(r"var RULES_META = (\{.*?\});", cu.read_text(self.engine_path), re.S)
        self.assertEqual(json.loads(meta.group(1))["version"], "1.1.0")
        self.assertEqual(report["statuses"]["rules-a"], "first_seen")

    def test_second_run_is_quiet(self):
        self.run_cli()
        code, report, _ = self.run_cli()
        self.assertEqual(code, 0)
        self.assertEqual(report["changed"], [])
        rules = cu.load_rules(self.rules_path)
        self.assertEqual(rules["version"], "1.1.0")
        self.assertEqual(rules["changelog"][-1]["kind"], "baseline")

    def test_required_failure_returns_1(self):
        self.run_cli()
        self.bodies["rules-a"] = html("アクセス制限", 200)
        code, report, _ = self.run_cli()
        self.assertEqual(code, 1, report)
        self.assertEqual(report["statuses"]["rules-a"], "wrong_content")
        self.assertEqual(report["required_failed"], ["rules-a"])

    def test_ack_flow_through_cli(self):
        self.run_cli()
        self.bodies["rules-a"] = html("効能 改訂")
        self.run_cli()
        rules = cu.load_rules(self.rules_path)
        self.assertTrue(rules["review_pending"])
        code, report, _ = self.run_cli("--ack", "--note", "변화 없음 확인")
        self.assertEqual(code, 0)
        rules = cu.load_rules(self.rules_path)
        self.assertFalse(rules["review_pending"])
        self.assertEqual(rules["changelog"][-1]["kind"], "review")
        self.assertEqual(report["version"], rules["version"])

    def test_dry_run_does_not_write(self):
        before = cu.read_text(self.rules_path)
        engine_before = cu.read_text(self.engine_path)
        code, report, _ = self.run_cli("--dry-run")
        self.assertEqual(code, 0)
        self.assertEqual(cu.read_text(self.rules_path), before)
        self.assertEqual(cu.read_text(self.engine_path), engine_before)
        self.assertEqual(report["wrote"], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
