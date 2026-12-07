#!/usr/bin/env python3
"""vault_index.py 텔레메트리 시험 — 집계가 «무엇을 세는지»를 고정한다.

실행: python3 -m unittest discover -s tests -p "test_*.py" -v

vault_index.py는 임포트해서 `VAULT`를 임시 폴더로 바꿔 쓴다(레포 볼트를 건드리지 않는다).
`_GIT_DATES`는 빈 사전으로 고정한다 — git이 없어도 같은 결과가 나와야 한다.
"""
import contextlib
import datetime
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPT = os.path.join(ROOT, "scripts", "vault_index.py")

spec = importlib.util.spec_from_file_location("vault_index", SCRIPT)
vi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vi)

AS_OF = datetime.date(2026, 12, 7)


def note(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


class TelemetryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.vault = os.path.join(self.tmp.name, "vault")
        note(os.path.join(self.vault, "00-index.md"),
             "---\ntype: module\nstatus: active\ncreated: 2026-11-21\n---\n\n"
             "# 지도\n[[M-a]]\n")
        note(os.path.join(self.vault, "10-modules", "M-a.md"),
             "---\ntype: module\ncreated: 2026-12-01\n---\n\n# A\n[[00-index]]\n")
        note(os.path.join(self.vault, "20-offers", "O-x.md"),
             "---\ntype: offer\ncreated: 2026-11-01\n---\n\n# X\n링크 없음\n")
        note(os.path.join(self.vault, "70-research", "R-old.md"),
             "---\ntype: research\ncreated: 2026-10-01\n---\n\n# old\n[[00-index]]\n")
        note(os.path.join(self.vault, "70-research", "R-new.md"),
             "---\ntype: research\ncreated: 2026-12-06\n---\n\n# new\n[[00-index]]\n")
        note(os.path.join(self.vault, "templates", "T-x.md"),
             "---\ntype: content\n---\n\n[[00-index]]\n")
        self._old_vault, self._old_git = vi.VAULT, vi._GIT_DATES
        vi.VAULT, vi._GIT_DATES = self.vault, {}
        self.addCleanup(self._restore)

    def _restore(self):
        vi.VAULT, vi._GIT_DATES = self._old_vault, self._old_git

    def rows(self, stale_days=30):
        return {r["note"]: r for r in vi.telemetry_rows(vi.collect(), AS_OF, stale_days)}

    def test_counts_inbound_and_skips_templates(self):
        rows = self.rows()
        self.assertEqual(len(rows), 5)                       # templates/ 제외
        self.assertEqual(rows["00-index"]["inbound"], 4)     # M-a · R-old · R-new · 템플릿
        self.assertEqual(rows["10-modules/M-a"]["inbound"], 1)
        self.assertEqual(rows["00-index"]["outbound"], 1)

    def test_states_orphan_unreferenced_stale(self):
        rows = self.rows()
        self.assertEqual(rows["20-offers/O-x"]["state"], "고아")        # 인바운드 0 · 아웃바운드 0
        self.assertEqual(rows["70-research/R-old"]["state"], "방치 후보")  # 인바운드 0 · 37일
        self.assertEqual(rows["70-research/R-new"]["state"], "미참조")    # 인바운드 0 · 1일
        self.assertEqual(rows["10-modules/M-a"]["state"], "정상")

    def test_stale_threshold_changes_state(self):
        self.assertEqual(self.rows(stale_days=90)["70-research/R-old"]["state"], "미참조")
        self.assertEqual(self.rows(stale_days=7)["70-research/R-new"]["state"], "미참조")

    def test_age_uses_as_of(self):
        rows = self.rows()
        self.assertEqual(rows["70-research/R-old"]["age_days"], (AS_OF - datetime.date(2026, 10, 1)).days)
        self.assertEqual(rows["00-index"]["date"], "2026-11-21")
        self.assertEqual(rows["00-index"]["date_source"], "created")

    def test_frontmatter_updated_wins_over_created(self):
        note(os.path.join(self.vault, "10-modules", "M-a.md"),
             "---\ntype: module\ncreated: 2026-12-01\nupdated: 2026-12-05\n---\n\n# A\n[[00-index]]\n")
        row = self.rows()["10-modules/M-a"]
        self.assertEqual(row["date"], "2026-12-05")
        self.assertEqual(row["date_source"], "updated")
        self.assertEqual(row["age_days"], 2)

    def report_code(self, strict=True):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            return vi.report(vi.collect(), strict=strict)

    def test_strict_still_gates_broken_links(self):
        self.assertEqual(self.report_code(), 0)
        note(os.path.join(self.vault, "70-research", "R-broken.md"),
             "---\ntype: research\ncreated: 2026-12-07\n---\n\n[[없는노트]]\n")
        self.assertEqual(self.report_code(), 1)

    def test_strict_still_gates_raw_status(self):
        note(os.path.join(self.vault, "05-raw", "2026-12-07-x.md"),
             "---\ntype: raw\nstatus: bogus\n---\n\n[[00-index]]\n")
        self.assertEqual(self.report_code(), 1)

    def test_telemetry_json_shape(self):
        data = vi.telemetry_json(vi.collect(), AS_OF, 30)
        self.assertEqual(data["as_of"], AS_OF.isoformat())
        self.assertEqual(data["notes"], len(data["rows"]))
        self.assertEqual(data["inbound_total"], sum(r["inbound"] for r in data["rows"]))
        self.assertTrue(data["states"])


class RepoVaultTest(unittest.TestCase):
    """레포의 실제 볼트 — 커밋 전 심판이 그대로 도는지(통합 1건)."""

    def test_repo_telemetry_cli(self):
        p = subprocess.run([sys.executable, SCRIPT, "--telemetry", "--json", "--as-of", "2026-12-07"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(p.returncode, 0, p.stderr)
        data = json.loads(p.stdout)
        self.assertGreater(data["notes"], 0)
        self.assertEqual(set(data["states"]) - {"정상", "미참조", "방치 후보", "고아"}, set())
        self.assertTrue(all("inbound" in row and "age_days" in row for row in data["rows"]))

    def test_repo_default_report_includes_telemetry(self):
        p = subprocess.run([sys.executable, SCRIPT, "--as-of", "2026-12-07"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("## 텔레메트리", p.stdout)
        self.assertIn("미참조", p.stdout)

    def test_repo_strict_exit_zero(self):
        p = subprocess.run([sys.executable, SCRIPT, "--strict"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(p.returncode, 0, p.stdout[-800:])


if __name__ == "__main__":
    unittest.main()
