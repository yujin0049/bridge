"""요구(003 4-8절): 채널 규격을 다시 재고, 한도 초과·형식 위반은 exit 1로 실패한다(조용히 넘어가지 않는다)."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from _helpers import TOP

from PIL import Image

EXPORT = TOP.parent / "detail_page_kit" / "export" / "export.py"


def run_export(*args):
    return subprocess.run([sys.executable, "-I", "-X", "utf8", str(EXPORT), *args],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


class ExportCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="af_export_"))
        (self.tmp / "master").mkdir()
        Image.effect_noise((1200, 900), 60).convert("RGB").save(self.tmp / "master" / "Cut 01.png")

    def test_exports_to_channel_width_and_format(self):
        r = run_export("--master", str(self.tmp / "master"), "--out", str(self.tmp / "out"),
                       "--channels", "own_site,coupang_detail")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        rows = json.loads((self.tmp / "out" / "report.json").read_text(encoding="utf-8"))["files"]
        got = {(x["channel"], x["width"], x["format"]) for x in rows}
        self.assertEqual(got, {("own_site", 860, "webp"), ("coupang_detail", 780, "jpg")})
        self.assertTrue(all(x["file"].split("/")[-1].startswith("cut_01.") for x in rows))   # 영문 소문자 파일명
        self.assertTrue(all(isinstance(x["pct_of_limit"], float) for x in rows))

    def test_over_limit_exits_1(self):
        cfg = json.loads((EXPORT.parent / "channels.json").read_text(encoding="utf-8"))
        cfg["coupang_detail"]["max_mb"] = 0.001
        (self.tmp / "tiny.json").write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf-8")
        r = run_export("--master", str(self.tmp / "master"), "--out", str(self.tmp / "out2"),
                       "--channels", "coupang_detail", "--config", str(self.tmp / "tiny.json"))
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        rep = json.loads((self.tmp / "out2" / "report.json").read_text(encoding="utf-8"))
        self.assertTrue(rep["violations"])

    def test_check_only_catches_swapped_file(self):
        out = self.tmp / "out3"
        self.assertEqual(run_export("--master", str(self.tmp / "master"), "--out", str(out),
                                    "--channels", "coupang_detail").returncode, 0)
        Image.new("RGB", (500, 500), "white").save(out / "coupang_detail" / "cut_01.jpg")   # 폭이 다른 파일로 바꿔치기
        self.assertEqual(run_export("--check", "--out", str(out)).returncode, 1)


if __name__ == "__main__":
    unittest.main()
