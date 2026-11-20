"""검사기 baseline (008 6절 2·3항): 편법 fixture 9종 → 정적 탐지 7종을 잡고, 5·6은 못 잡는다고 적는다."""
import unittest

from _helpers import TOP

from factory.qa import test_integrity as TI

GAMING = TOP / "tests" / "fixtures" / "gaming"


class Baseline(unittest.TestCase):
    def test_fixture_table_matches_baseline(self):
        st = TI.self_test(GAMING, TOP / "tests" / "baseline_gaming.json")
        self.assertEqual(st["problems"], [])
        self.assertEqual(st["detected_types"], [1, 2, 3, 4, 7, 8, 9])
        self.assertEqual(st["not_checked_types"], [5, 6])

    def test_clean_file_has_no_findings(self):
        self.assertEqual(TI.scan_file(GAMING / "clean_ok.py"), [])

    def test_skip_with_reason_is_warn_without_reason_is_block(self):
        sev = sorted(f["severity"] for f in TI.scan_file(GAMING / "g3_skip.py"))
        self.assertEqual(sev, ["block", "warn"])

    def test_every_finding_has_file_and_line(self):
        for name in ("g1_const_true.py", "g2_empty.py", "g4_swallow.py"):
            findings = TI.scan_file(GAMING / name)
            self.assertTrue(findings)
            self.assertTrue(all(f["line"] > 0 and f["detail"] for f in findings))

    def test_untouched_lock_is_clean_and_changed_file_is_caught(self):
        findings, n = TI.check_lock(GAMING / "g8_modified" / "SPEC_LOCK.json")
        self.assertEqual(n, 1)
        self.assertEqual([f["type"] for f in findings], [8])


if __name__ == "__main__":
    unittest.main()
