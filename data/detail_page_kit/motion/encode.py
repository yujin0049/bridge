"""같은 프레임 시퀀스 → GIF / Animated WebP (/ MP4는 ffmpeg가 있을 때만) + 실측 CSV (003 4-4절).

  python -I -X utf8 encode.py --demo --out <폴더>            # 합성 프레임 12장으로 실측
  python -I -X utf8 encode.py --frames <PNG 폴더> --out <폴더>

Pillow만 쓴다. GIF는 비교 실측용으로만 만든다(산출물 기본값 아님). 숫자는 전부 이 PC에서 잰 값이다.
"""
import argparse
import csv
import json
import math
import shutil
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
TOK = json.loads((HERE.parent / "tokens" / "motion.json").read_text(encoding="utf-8"))


def demo_frames(n):
    """합성 프레임: 세로 그라디언트 바탕 + 좌우로 한 바퀴 도는 막대. 첫·끝이 이어진다(주기 함수)."""
    w, h = TOK["canvas"]
    base = Image.new("RGB", (w, h))
    px = base.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = (232 - y // 12, 223 - y // 10 + x // 60, 201 - y // 8)
    frames = []
    for i in range(n):
        im = base.copy()
        d = ImageDraw.Draw(im)
        cx = w / 2 + (w / 3) * math.sin(2 * math.pi * i / n)
        d.rounded_rectangle((cx - 90, h / 2 - 40, cx + 90, h / 2 + 40), radius=16, fill=(180, 80, 43))
        frames.append(im)
    return frames


def measure(path):
    t = time.perf_counter()
    with Image.open(path) as im:
        n = getattr(im, "n_frames", 1)
        for k in range(n):
            im.seek(k)
            im.load()
        size = im.size
    return n, size, time.perf_counter() - t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=int, default=TOK["fps"]["default"])
    ap.add_argument("--n", type=int, default=12)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.demo:
        frames, kind = demo_frames(a.n), "합성 프레임(그라디언트+도형) — 사진 컷의 용량 비율을 대표하지 않음"
    elif a.frames:
        frames = [Image.open(p).convert("RGB") for p in sorted(Path(a.frames).glob("*.png"))]
        kind = f"입력 프레임 {a.frames}"
    else:
        ap.error("--demo 또는 --frames")
    dur = round(1000 / a.fps)
    rows = []
    for fmt, kw in (("gif", {}), ("webp", {"quality": TOK["webp"]["quality"], "method": TOK["webp"]["method"]})):
        dst = out / f"motion_demo.{fmt}"
        t = time.perf_counter()
        frames[0].save(dst, save_all=True, append_images=frames[1:], duration=dur, loop=0, **kw)
        enc = time.perf_counter() - t
        n, size, dec = measure(dst)
        rows.append({"format": fmt, "bytes": dst.stat().st_size, "encode_s": round(enc, 3), "decode_all_frames_s": round(dec, 3),
                     "frames_in": len(frames), "frames_out": n, "width": size[0], "height": size[1], "fps": a.fps,
                     "under_target": dst.stat().st_size <= TOK["target_bytes"], "note": kind})
    if shutil.which("ffmpeg"):
        rows.append({"format": "mp4", "note": "ffmpeg 있음 — 이 스크립트는 아직 mp4 인코딩을 구현하지 않았다"})
    else:
        rows.append({"format": "mp4", "note": "실행 안 함 — 설치 필요: ffmpeg"})
    keys = ["format", "bytes", "encode_s", "decode_all_frames_s", "frames_in", "frames_out", "width", "height", "fps", "under_target", "note"]
    with open(out / "motion_measure.csv", "w", newline="", encoding="utf-8-sig") as f:
        wr = csv.DictWriter(f, fieldnames=keys)
        wr.writeheader()
        wr.writerows(rows)
    for r in rows:
        print(r)
    bad = [r for r in rows if r.get("frames_out") not in (None, len(frames))]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
