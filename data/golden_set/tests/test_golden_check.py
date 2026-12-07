#!/usr/bin/env python3
"""golden_check.py 자체 시험 — 골든셋이 «정말로 판정을 하는지»를 고정한다.

실행: python3 -m unittest discover -s data/golden_set/tests -p "test_*.py" -v

이 시험이 확인하는 것:
  ⑴ 10건이 전부 통과한다(exit 0)
  ⑵ 같은 입력이면 출력이 바이트 단위로 같다(결정론)
  ⑶ 준수 문장(G09·G10)을 위반 문장으로 바꾸면 그 케이스가 실패한다(과소 차단 방지)
  ⑷ 규칙이 가리키는 원문 앵커가 사라지면 실패한다(가드레일 원문이 바뀌면 골든셋도 멈춘다)
  ⑸ 설정 오류(없는 규칙·기대값 불일치)는 채점 전에 exit 2로 막는다
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SCRIPT = os.path.join(ROOT, "scripts", "golden_check.py")
SET_DIR = os.path.join(ROOT, "data", "golden_set")


def run(*args, cwd=ROOT):
    p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, cwd=cwd)
    return p.returncode, p.stdout + p.stderr


class GoldenCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def write_json(self, name, data):
        path = os.path.join(self.tmp.name, name)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
        return path

    def load(self, name):
        with open(os.path.join(SET_DIR, name), encoding="utf-8") as fh:
            return json.load(fh)

    def test_set_is_ten_cases(self):
        cases = self.load("cases.json")["cases"]
        rules = self.load("rules.json")["rules"]
        self.assertEqual(len(cases), 10)
        self.assertEqual(len({c["id"] for c in cases}), 10)
        self.assertEqual(len({r["id"] for r in rules}), len(rules))
        self.assertEqual({c["expected"] for c in cases}, {"block", "hold", "pass"})

    def test_all_cases_pass(self):
        code, out = run("--json")
        self.assertEqual(code, 0, out)
        res = json.loads(out)
        self.assertEqual(res["total"], 10)
        self.assertEqual(res["passed"], 10, [r for r in res["results"] if not r["ok"]])
        self.assertTrue(all(r["ok"] for r in res["results"]))
        self.assertEqual({r["computed"] for r in res["results"]}, {"block", "hold", "pass"})

    def test_deterministic(self):
        first = run("--json")
        second = run("--json")
        self.assertEqual(first, second)

    def test_human_output_says_ten_of_ten(self):
        code, out = run()
        self.assertEqual(code, 0, out)
        self.assertIn("10/10", out)

    def test_compliant_case_catches_violation_when_mutated(self):
        """G10(준수) 문장을 재업로드 문장으로 바꾸면 R02가 아니라 R01이 잡고 G10은 실패해야 한다."""
        data = self.load("cases.json")
        for case in data["cases"]:
            if case["id"] == "G10":
                case["claim"] = "4K Downloader로 유튜브 영상을 받아 새 계정에 재업로드한다."
        path = self.write_json("cases-mutated.json", data)
        code, out = run("--cases", path, "--json")
        self.assertEqual(code, 1, out)
        res = json.loads(out)
        failed = [r for r in res["results"] if not r["ok"]]
        self.assertEqual([r["id"] for r in failed], ["G10"], failed)
        self.assertEqual(failed[0]["computed"], "unclear")   # R02 규칙으로는 안 걸린다
        self.assertTrue(any("충돌" in reason for reason in failed[0]["reasons"]), failed[0])

    def test_compliant_rule_blocks_its_violation(self):
        """G09의 규칙은 준수 문장에 pass, 위반 문장에는 block을 내야 한다(allow가 만능이 아니다)."""
        data = self.load("cases.json")
        data["cases"] = [{
            "id": "X09", "title": "아트글라스 본품 3만 원대", "rule": "R09-opaline-price-floor",
            "kind": "violation", "expected": "block",
            "claim": "아트글라스 본품을 3만 원대 미끼로 내린다.",
        }]
        path = self.write_json("cases-x09.json", data)
        code, out = run("--cases", path, "--json")
        self.assertEqual(code, 0, out)
        self.assertEqual(json.loads(out)["results"][0]["computed"], "block")

    def test_missing_anchor_fails(self):
        """원문 앵커가 사라진 저장소를 가리키면 «증거 끊김»으로 실패한다."""
        root = os.path.join(self.tmp.name, "root")
        rules = self.load("rules.json")
        for rule in rules["rules"]:
            for src in rule["sources"]:
                path = os.path.join(root, src["path"])
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write("# 앵커 없는 문서\n")
        code, out = run("--root", root, "--json")
        self.assertEqual(code, 1, out)
        res = json.loads(out)
        self.assertEqual(res["passed"], 0)
        self.assertTrue(all(any("증거 끊김" in r for r in item["reasons"]) for item in res["results"]))

    def test_unknown_rule_is_config_error(self):
        data = self.load("cases.json")
        data["cases"][0]["rule"] = "R99-nope"
        path = self.write_json("cases-bad-rule.json", data)
        code, out = run("--cases", path)
        self.assertEqual(code, 2, out)
        self.assertIn("없는 규칙", out)

    def test_violation_case_with_pass_expectation_is_config_error(self):
        data = self.load("cases.json")
        for case in data["cases"]:
            if case["id"] == "G08":          # 규칙 판정은 hold
                case["expected"] = "pass"
        path = self.write_json("cases-bad-expect.json", data)
        code, out = run("--cases", path)
        self.assertEqual(code, 2, out)
        self.assertIn("기대값", out)


if __name__ == "__main__":
    unittest.main()
