"""요구(002 6-3절): source 없는 spec은 build 전에 실패한다. 구현이 아니라 이 요구를 고정한다."""
import unittest

from _helpers import artifacts, result_of, run_job


class SourceLock(unittest.TestCase):
    def test_missing_source_blocks_before_build(self):
        def mutate(spec):
            del spec["slides"][0]["title"]["source"]
        rep, out = run_job(mutate)
        self.assertEqual(result_of(rep, "text.source_lock"), ["block"])
        self.assertEqual(rep["verdict"], "block")
        self.assertEqual(artifacts(out), [])            # build에 들어가지 않았다

    def test_unknown_source_prefix_blocks(self):
        def mutate(spec):
            spec["slides"][0]["title"]["source"] = "내가 생각함"
        rep, out = run_job(mutate)
        self.assertEqual(result_of(rep, "text.source_lock"), ["block"])
        self.assertEqual(artifacts(out), [])

    def test_bare_string_blocks(self):
        def mutate(spec):
            spec["slides"][0]["insight"] = "출처 없이 끼워 넣은 문장"
        rep, out = run_job(mutate)
        self.assertEqual(result_of(rep, "text.source_lock"), ["block"])
        self.assertEqual(artifacts(out), [])

    def test_valid_spec_passes_lock_and_builds(self):
        rep, out = run_job()
        self.assertEqual(result_of(rep, "text.source_lock"), ["pass"])
        self.assertIn("deck.pdf", artifacts(out))       # 전부 막는 검사기로는 통과 못 한다


if __name__ == "__main__":
    unittest.main()
