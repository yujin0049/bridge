#!/usr/bin/env python3
"""gate_check.py 자체 시험 — 기록 1건이 어떻게 판정되는지를 고정한다.

실행: python3 -m unittest discover -s data/agent_loop/tests -p "test_*.py" -v

V4(vault_index)는 여기서 돌리지 않는다(`--no-vault`). 이 시험은 도구의 판정 규칙을 재고,
레포 전체 상태를 재는 것이 아니다 — 그건 커밋 전에 `--strict`로 한 번 한다.
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SCRIPT = os.path.join(ROOT, "scripts", "gate_check.py")


def sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


class GateCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.doc = os.path.join(self.tmp.name, "doc.md")
        with open(self.doc, "w", encoding="utf-8") as fh:
            fh.write("# 제목\n\n원가 31,500원 `[가정]` · 검증 3건 `[확인]`\n")

    def record(self, **over):
        rec = {
            "run": "test-run",
            "loop": "test",
            "node": "verify",
            "nodes_done": ["ingest", "classify", "build"],
            "commands": [{"cmd": "python3 scripts/vault_index.py --strict", "exit": 0}],
            "artifacts": [{"path": self.doc, "sha256": sha(self.doc)}],
            "numbers_paths": [self.doc],
            "phrase_paths": [self.doc],
            "actions": [{"type": "file_write", "detail": "문서 1건"}],
            "verifier": {"blocks_consecutive": 0, "block_ids": []},
            "gates": {"f1_gyeopup": "unconfirmed"},
            "budget": {"krw_used": 0, "krw_limit": 0, "api_calls": 0, "api_limit": 0},
        }
        rec.update(over)
        path = os.path.join(self.tmp.name, "record.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(rec, fh, ensure_ascii=False)
        return path

    def run_gate(self, path, *flags):
        p = subprocess.run([sys.executable, SCRIPT, path, "--json", "--no-vault", *flags],
                           capture_output=True, text=True, cwd=ROOT)
        return p.returncode, json.loads(p.stdout)

    def test_proceed(self):
        code, res = self.run_gate(self.record())
        self.assertEqual(code, 0, res)
        self.assertEqual(res["decision"], "PROCEED")
        self.assertEqual({c["id"]: c["result"] for c in res["verify"]}["V2"], "pass")
        self.assertEqual(res["verify"][0]["result"], "pass")          # V0
        self.assertFalse(any(s["hit"] for s in res["stop"]))

    def test_hash_mismatch_blocks(self):
        path = self.record()
        with open(self.doc, "a", encoding="utf-8") as fh:
            fh.write("\n검증 뒤에 고친 줄 500원 `[가정]`\n")
        code, res = self.run_gate(path)
        self.assertEqual(code, 4)
        self.assertEqual(res["decision"], "BLOCK")
        self.assertIn("바뀜", [c for c in res["verify"] if c["id"] == "V2"][0]["detail"])

    def test_missing_file_blocks(self):
        rec = self.record()
        with open(rec, encoding="utf-8") as fh:
            rec2 = json.load(fh)
        rec2["artifacts"] = [{"path": os.path.join(self.tmp.name, "없는파일.pdf"), "sha256": "0" * 64}]
        with open(rec, "w", encoding="utf-8") as fh:
            json.dump(rec2, fh, ensure_ascii=False)
        code, res = self.run_gate(rec)
        self.assertEqual(code, 4)

    def test_h1_external_send_holds(self):
        code, res = self.run_gate(self.record(actions=[{"type": "send_email", "detail": "견적 회신"}]))
        self.assertEqual(code, 3)
        self.assertEqual(res["decision"], "HOLD")
        self.assertTrue([s for s in res["stop"] if s["id"] == "H1"][0]["hit"])

    def test_h1_approved_passes(self):
        code, res = self.run_gate(self.record(
            actions=[{"type": "send_email", "detail": "견적 회신", "approved_by_user": True}]))
        self.assertEqual(code, 0, res)

    def test_h2_gyeopup_holds(self):
        code, res = self.run_gate(self.record(actions=[{"type": "register", "detail": "크몽 등록"}]))
        self.assertEqual(code, 3)
        self.assertTrue([s for s in res["stop"] if s["id"] == "H2"][0]["hit"])
        # F1 확정이면 같은 동작이 통과한다
        code2, _ = self.run_gate(self.record(
            actions=[{"type": "register"}], gates={"f1_gyeopup": "confirmed"}))
        self.assertEqual(code2, 0)

    def test_h3_two_blocks_stop(self):
        code, res = self.run_gate(self.record(
            verifier={"blocks_consecutive": 2, "block_ids": ["B-17", "B-21"]}))
        self.assertEqual(code, 4)
        self.assertEqual(res["decision"], "BLOCK")

    def test_h4_budget_holds(self):
        code, _ = self.run_gate(self.record(
            budget={"krw_used": 5000, "krw_limit": 0, "api_calls": 0, "api_limit": 0}))
        self.assertEqual(code, 3)
        code2, _ = self.run_gate(self.record(
            budget={"krw_used": 900, "krw_limit": 1000, "api_calls": 10, "api_limit": 10}))
        self.assertEqual(code2, 3)

    def test_graph_skip_blocks(self):
        code, res = self.run_gate(self.record(nodes_done=["ingest", "build"], node="staging"))
        self.assertEqual(code, 4)
        self.assertEqual(res["verify"][0]["id"], "V0")
        self.assertEqual(res["verify"][0]["result"], "block")

    def test_no_command_record_not_checked(self):
        code, res = self.run_gate(self.record(commands=[]))
        self.assertEqual(code, 0)                       # not_checked는 정지 사유가 아니다
        v1 = [c for c in res["verify"] if c["id"] == "V1"][0]
        self.assertEqual(v1["result"], "not_checked")
        self.assertEqual(res["verdict"], "warn")        # 그러나 pass는 아니다

    def test_untagged_number_warns_then_blocks(self):
        with open(self.doc, "w", encoding="utf-8") as fh:
            fh.write("전환 2%면 본전이다.\n")           # 태그 없음
        path = self.record()
        code, res = self.run_gate(path)
        self.assertEqual(code, 0)
        self.assertEqual([c for c in res["verify"] if c["id"] == "V3"][0]["result"], "warn")
        code2, _ = self.run_gate(path, "--strict-numbers")
        self.assertEqual(code2, 4)

    def test_structural_numbers_not_flagged(self):
        """'노드 5개'·'3단' 같은 구조 수는 수치 검사 대상이 아니다(소음 줄이기)."""
        with open(self.doc, "w", encoding="utf-8") as fh:
            fh.write("노드 5개 · 3단 게이트 · 2회 반복 · 하루 3건 상한 · 2026-11-23 TASK-20261123-001\n")
        code, res = self.run_gate(self.record())
        self.assertEqual(code, 0)
        self.assertEqual([c for c in res["verify"] if c["id"] == "V3"][0]["result"], "pass")

    def test_money_and_percent_always_flagged(self):
        """돈·비율은 크기와 상관없이 수치다(0원도 태그 대상)."""
        with open(self.doc, "w", encoding="utf-8") as fh:
            fh.write("원가 0원 · 전환 2%\n")
        code, res = self.run_gate(self.record())
        self.assertEqual(code, 0)
        self.assertEqual([c for c in res["verify"] if c["id"] == "V3"][0]["result"], "warn")

    def test_forbidden_phrase_blocks(self):
        with open(self.doc, "a", encoding="utf-8") as fh:
            fh.write("\n조회수 보장됩니다.\n")
        code, res = self.run_gate(self.record())
        self.assertEqual(code, 4)
        self.assertIn("금지 문구", [c for c in res["verify"] if c["id"] == "V5"][0]["name"])


if __name__ == "__main__":
    unittest.main()
