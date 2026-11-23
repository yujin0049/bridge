#!/usr/bin/env python3
"""render_pillow.py — spec.json → 9:16 모션 릴스 (Python 경로: Pillow 프레임 합성 + FFmpeg 인코딩)

정본 설계: vault/70-research/R-code-motion-pipeline-20261123.md
입력 스키마 예: data/code_motion/specs/demo-6plus1.json
    size / fps / duration_s / palette / brand / cuts[{id, kind, sec, ...}]
    kind 5종: type · badge · compare · grid · cta  (15초 = 5컷 × 3초 기본)

사용:
    python3 data/code_motion/render_pillow.py data/code_motion/specs/demo-6plus1.json
    python3 data/code_motion/render_pillow.py <spec> --out data/code_motion/out/x.mp4 --sheet
    python3 data/code_motion/render_pillow.py <spec> --dry-run          # 1프레임만 PNG로 (배선 확인)

설계 규칙
- 프레임은 **RGB24 raw 파이프**로 ffmpeg에 넘긴다(중간 PNG 파일 0개 → 시간·디스크 절약).
- **같은 spec + 같은 폰트 + 같은 ffmpeg 빌드 → 같은 파일**(결정적). 랜덤·시간·네트워크를 쓰지 않는다.
- 폰트는 로컬 파일만 쓴다(OFL 확인된 것만): Noto Sans CJK KR / Pretendard / Nanum 계열 탐색.
- 이 스크립트는 **외부로 아무것도 보내지 않는다**(업로드·API·결제 0).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import time

from PIL import Image, ImageDraw, ImageFont

# ── 폰트 ────────────────────────────────────────────────────────────
FONT_CANDIDATES = [
    # 리눅스(이 작업 환경)
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    # 맥
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
    "/Library/Fonts/NotoSansCJKkr-Regular.otf",
    # 윈도우
    "C:/Windows/Fonts/malgun.ttf",
]


def find_font() -> str:
    env = os.environ.get("CODE_MOTION_FONT")
    if env and os.path.isfile(env):
        return env
    for path in FONT_CANDIDATES:
        if os.path.isfile(path):
            return path
    print("폰트를 찾지 못했습니다. CODE_MOTION_FONT=<경로> 로 지정하세요.", file=sys.stderr)
    raise SystemExit(2)


FONT_PATH = find_font()
FONT_CACHE: dict[int, ImageFont.FreeTypeFont] = {}


def font(size: int) -> ImageFont.FreeTypeFont:
    if size not in FONT_CACHE:
        FONT_CACHE[size] = ImageFont.truetype(FONT_PATH, size)
    return FONT_CACHE[size]


# ── 애니메이션 ──────────────────────────────────────────────────────
def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def ease_out(t: float) -> float:
    """ease-out-cubic — 컷 진입에 쓴다(끝에서 부드럽게 멈춤)."""
    t = clamp(t)
    return 1 - (1 - t) ** 3


def hex_rgb(value: str) -> tuple[int, int, int]:
    v = value.lstrip("#")
    return tuple(int(v[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


# ── 텍스트 ──────────────────────────────────────────────────────────
def wrap(draw: ImageDraw.ImageDraw, text: str, f: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    """한글은 띄어쓰기 단위로 끊는다(Pillow에는 자동 줄바꿈이 없다 — 브라우저와의 차이)."""
    words = text.split(" ")
    lines: list[str] = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if draw.textlength(cand, font=f) <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(
    draw: ImageDraw.ImageDraw,
    xy: tuple[float, float],
    text: str,
    f: ImageFont.FreeTypeFont,
    fill,
    max_w: int,
    line_gap: float = 1.18,
    stroke: int = 0,
) -> int:
    x, y = xy
    lines = wrap(draw, text, f, max_w)
    step = f.size * line_gap
    for i, line in enumerate(lines):
        draw.text((x, y + i * step), line, font=f, fill=fill,
                  stroke_width=stroke, stroke_fill=fill)
    return int(y + step * (len(lines) - 1) + f.size * 1.3)


# ── 배경 ────────────────────────────────────────────────────────────
def make_background(size: tuple[int, int], top: str, bottom: str) -> Image.Image:
    w, h = size
    t, b = hex_rgb(top), hex_rgb(bottom)
    img = Image.new("RGB", (1, h))
    px = img.load()
    for y in range(h):
        k = y / max(1, h - 1)
        px[0, y] = tuple(int(lerp(t[i], b[i], k)) for i in range(3))
    return img.resize((w, h), Image.BILINEAR)


# ── 컷 렌더러 ───────────────────────────────────────────────────────
class Frame:
    def __init__(self, spec: dict, bg: Image.Image):
        self.spec = spec
        self.w, self.h = spec["size"]
        self.m = int(self.w * 0.089)  # 안전 여백(1080 → 96px)
        self.p = {k: hex_rgb(v) for k, v in spec["palette"].items()}
        self.bg = bg
        fg = self.p["fg"]
        # 자간 흉내: Pillow는 letter-spacing이 없다 → 작은 라벨은 대문자+공백으로 대체
        self.f_label = font(int(self.w * 0.024))
        self.f_h1 = font(int(self.w * 0.105))
        self.f_h2 = font(int(self.w * 0.062))
        self.f_body = font(int(self.w * 0.036))
        self.f_num = font(int(self.w * 0.165))
        self.f_small = font(int(self.w * 0.026))
        self.label_color = fg

    def new(self) -> tuple[Image.Image, ImageDraw.ImageDraw]:
        img = self.bg.copy()
        return img, ImageDraw.Draw(img)

    def chrome(self) -> tuple[Image.Image, ImageDraw.ImageDraw]:
        """배경 + 상단 라벨 자리 + 하단 진행 바. 컷마다 여기서 시작한다."""
        img, d = self.new()
        # 상단 로고 자리
        d.text((self.m, self.m * 0.72), self.spec.get("brand", ""), font=self.f_small,
               fill=self.p["dim"])
        # 3분할 가이드(내부 확인용, 실제 납품 렌더에서는 지운다)
        return img, d

    def label(self, d: ImageDraw.ImageDraw, text: str, y: int, color=None) -> None:
        d.text((self.m, y), text, font=self.f_label, fill=color or self.p["accent"])

    # ── kind: type (타이포 모션) ──
    def cut_type(self, cut: dict, t: float, dur: float) -> Image.Image:
        img, d = self.chrome()
        self.label(d, cut.get("label", ""), int(self.h * 0.17))
        k = ease_out(t / (dur * 0.45))
        clip_top = int(self.h * 0.30)
        clip_h = int(self.f_h1.size * 2.9)
        band = Image.new("RGBA", (self.w - 2 * self.m, clip_h), (0, 0, 0, 0))
        bd = ImageDraw.Draw(band)
        lines = wrap(bd, cut["text"], self.f_h1, self.w - 2 * self.m)
        off = int((1 - k) * clip_h)  # 아래에서 위로 올라온다(밴드 밖은 잘린다 = 마스크)
        for i, line in enumerate(lines):
            bd.text((0, off + i * self.f_h1.size * 1.12), line, font=self.f_h1,
                    fill=self.p["fg"])
        img.paste(band, (self.m, clip_top), band)
        if t > dur * 0.5:
            alpha = ease_out((t - dur * 0.5) / (dur * 0.35))
            sub = cut.get("sub", "")
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ld = ImageDraw.Draw(layer)
            draw_text_block(ld, (self.m, clip_top + clip_h + self.f_body.size * 0.6),
                            sub, self.f_body, self.p["dim"] + (int(255 * alpha),), self.w - 2 * self.m)
            img.paste(layer, (0, 0), layer)
        # 악센트 선
        line_w = int((self.w - 2 * self.m) * ease_out(t / (dur * 0.8)))
        d.rectangle([self.m, clip_top - 28, self.m + line_w, clip_top - 22], fill=self.p["accent"])
        return img

    # ── kind: badge (숫자 카운트업) ──
    def cut_badge(self, cut: dict, t: float, dur: float) -> Image.Image:
        img, d = self.chrome()
        self.label(d, cut.get("label", ""), int(self.h * 0.17))
        badges = cut.get("badges", [])[:2]
        card_h = int(self.h * 0.20)
        gap = int(self.h * 0.025)
        y = int(self.h * 0.29)
        for i, b in enumerate(badges):
            k = ease_out((t - i * dur * 0.12) / (dur * 0.55))
            if k <= 0:
                continue
            x0, x1 = self.m, self.w - self.m
            yy = y + i * (card_h + gap)
            d.rounded_rectangle([x0, yy + int((1 - k) * 40), x1, yy + card_h + int((1 - k) * 40)],
                                radius=28, outline=self.p["line"], width=3)
            d.rectangle([x0, yy + int((1 - k) * 40), x0 + 8, yy + card_h + int((1 - k) * 40)],
                        fill=self.p["accent"])
            val = int(b["value"] * clamp((t - i * dur * 0.12) / (dur * 0.6)))
            num_txt = f"{val:,}"
            nx = x0 + 44
            ny = yy + int(card_h * 0.04)
            d.text((nx, ny), num_txt, font=self.f_num, fill=self.p["fg"])
            nw = d.textlength(num_txt, font=self.f_num)
            d.text((nx + nw + 10, ny + self.f_num.size * 0.62), b["unit"],
                   font=self.f_small, fill=self.p["accent"])
            d.text((nx + 4, yy + card_h - self.f_small.size * 1.9), b["label"],
                   font=self.f_body, fill=self.p["dim"])
        return img

    # ── kind: compare (Before/After 와이프) ──
    def cut_compare(self, cut: dict, t: float, dur: float) -> Image.Image:
        img, d = self.chrome()
        self.label(d, cut.get("label", ""), int(self.h * 0.17))
        mid = int(self.h * 0.44)
        # before
        k1 = ease_out(t / (dur * 0.35))
        d.text((self.m, mid - self.f_h2.size * 1.9), "BEFORE", font=self.f_small, fill=self.p["dim"])
        draw_text_block(d, (self.m, mid - self.f_h2.size * 1.2), cut.get("before", ""),
                        self.f_h2, self.p["dim"], self.w - 2 * self.m)
        before_w = min(self.w - 2 * self.m, d.textlength(cut.get("before", ""), font=self.f_h2))
        strike = int(before_w * ease_out(t / (dur * 0.6)))
        d.rectangle([self.m, mid + self.f_h2.size * 0.55, self.m + strike, mid + self.f_h2.size * 0.62],
                    fill=self.p["dim"])
        # after — 와이프로 나타난다
        k2 = ease_out((t - dur * 0.35) / (dur * 0.45))
        if k2 > 0:
            top = mid + self.f_h2.size * 1.7
            wipe = int((self.w - 2 * self.m) * k2)
            layer = Image.new("RGBA", (self.w - 2 * self.m, int(self.f_h2.size * 3.6)), (0, 0, 0, 0))
            ld = ImageDraw.Draw(layer)
            ld.text((0, 0), "AFTER", font=self.f_small, fill=self.p["accent"])
            draw_text_block(ld, (0, self.f_small.size * 1.6), cut.get("after", ""), self.f_h2,
                            self.p["fg"], self.w - 2 * self.m, stroke=1)
            layer = layer.crop((0, 0, max(1, wipe), layer.height))
            img.paste(layer, (self.m, int(top)), layer)
        return img

    # ── kind: grid (6 + 1 선반) ──
    def cut_grid(self, cut: dict, t: float, dur: float) -> Image.Image:
        img, d = self.chrome()
        self.label(d, cut.get("label", ""), int(self.h * 0.17))
        cells = cut.get("cells", [])[:6]
        cols, rows = 3, 2
        gap = int(self.w * 0.028)
        cw = (self.w - 2 * self.m - gap * (cols - 1)) // cols
        ch = int(cw * 1.34)
        top = int(self.h * 0.27)
        for i, name in enumerate(cells):
            k = ease_out((t - i * dur * 0.06) / (dur * 0.4))
            if k <= 0:
                continue
            r, c = divmod(i, cols)
            x = self.m + c * (cw + gap)
            y = top + r * (ch + gap) + int((1 - k) * 60)
            d.rounded_rectangle([x, y, x + cw, y + ch], radius=18, fill=self.p["bg_bottom"],
                                outline=self.p["line"], width=2)
            d.rectangle([x, y + 18, x + 10, y + ch - 18], fill=self.p["accent"])
            d.text((x + 28, y + 26), name, font=self.f_body, fill=self.p["fg"])
            # 속지 줄
            for ln in range(6):
                ly = y + int(ch * 0.34) + ln * int(ch * 0.09)
                d.rectangle([x + 28, ly, x + cw - 28, ly + 2], fill=self.p["line"])
        # +1 — 금색, 살짝 떠서 들어온다(위치·색으로 분리). 6권 선반 아래 한 칸을 따로 쓴다.
        k = ease_out((t - dur * 0.42) / (dur * 0.4))
        if k > 0:
            pw2 = int(cw * 1.25)
            ph2 = int(ch * 0.52)
            x = self.w - self.m - pw2
            y = top + rows * (ch + gap) + gap // 2 - int((1 - k) * 40)
            d.rounded_rectangle([x, y, x + pw2, y + ph2], radius=18, fill=self.p["bg_bottom"],
                                outline=self.p["gold"], width=4)
            d.text((x + 26, y + 22), cut.get("plus", "+1"), font=self.f_body, fill=self.p["gold"])
            d.text((x + 26, y + ph2 - self.f_small.size * 1.9), cut.get("plus_label", ""),
                   font=self.f_small, fill=self.p["gold"])
        return img

    # ── kind: cta ──
    def cut_cta(self, cut: dict, t: float, dur: float) -> Image.Image:
        img, d = self.chrome()
        k = ease_out(t / (dur * 0.5))
        cy = int(self.h * 0.40)
        self.label(d, cut.get("label", ""), int(self.h * 0.17), color=self.p["dim"])
        draw_text_block(d, (self.m, cy), cut.get("text", ""), self.f_h1, self.p["fg"],
                        self.w - 2 * self.m, stroke=1)
        draw_text_block(d, (self.m, cy + self.f_h1.size * 2.0), cut.get("sub", ""), self.f_body,
                        self.p["dim"], self.w - 2 * self.m)
        pw = int((self.w - 2 * self.m) * 0.62 * k)
        py = cy + self.f_h1.size * 3.1
        d.rounded_rectangle([self.m, py, self.m + max(1, pw), py + int(self.h * 0.062)],
                            radius=int(self.h * 0.031), fill=self.p["accent"])
        d.text((self.m + 44, py + int(self.h * 0.062) * 0.28), "보기", font=self.f_body,
               fill=hex_rgb("#0E1116"))
        d.text((self.m, int(self.h * 0.88)), cut.get("foot", ""), font=self.f_small,
               fill=self.p["dim"])
        return img

    def progress(self, img: Image.Image, done: int, total: int) -> None:
        d = ImageDraw.Draw(img)
        w = int((self.w) * done / total)
        d.rectangle([0, self.h - 6, w, self.h], fill=self.p["accent"])

    def render(self, frame_idx: int, total: int, fps: int) -> Image.Image:
        cuts = self.spec["cuts"]
        sec_per = self.spec.get("duration_s", 15) / len(cuts)
        which = min(len(cuts) - 1, int(frame_idx / (sec_per * fps)))
        cut = cuts[which]
        t = frame_idx / fps - which * sec_per
        fn = {"type": self.cut_type, "badge": self.cut_badge, "compare": self.cut_compare,
              "grid": self.cut_grid, "cta": self.cut_cta}[cut.get("kind", "type")]
        img = fn(cut, t, sec_per)
        self.progress(img, frame_idx + 1, total)
        return img


# ── 실행 ────────────────────────────────────────────────────────────
# V5 상당 — 프레임에 들어가는 문구는 md가 아니라 **spec**에서 검사한다.
FORBIDDEN = [
    "조회수 보장", "1위 보장", "무조건", "100% 보장", "완치", "치료 효과", "혈당",
    "수익 보장", "원금 보장", "노출 보장", "매출 보장", "전액 환불 보장",
]


def lint_spec(spec: dict) -> int:
    """금지 문구 + 숫자 출처 태그를 spec 단계에서 막는다. 위반 시 exit 4(게이트의 BLOCK과 같은 뜻)."""
    problems: list[str] = []

    def walk(node, path="spec"):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, f"{path}.{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]")
        elif isinstance(node, str):
            for w in FORBIDDEN:
                if w in node:
                    problems.append(f"금지 문구 '{w}' ← {path}")

    walk(spec)
    for cut in spec.get("cuts", []):
        for i, b in enumerate(cut.get("badges", [])):
            if not b.get("source"):
                problems.append(f"뱃지 숫자에 source 없음 ← cuts[{cut.get('id')}].badges[{i}] "
                                f"(실물 카운트로 교체하고 source에 근거를 적는다)")
    if problems:
        print("LINT FAIL (exit 4)")
        for p in problems:
            print(f"- {p}")
        return 4
    print("LINT PASS — 금지 문구 0 · 뱃지 source 기록됨")
    return 0


def ffmpeg_bin() -> str:
    for cand in (os.environ.get("FFMPEG_BIN"), shutil.which("ffmpeg"),
                 os.path.expanduser("~/.local/bin/ffmpeg"), "/usr/local/bin/ffmpeg"):
        if cand and os.path.isfile(cand):
            return cand
    print("ffmpeg를 찾지 못했습니다. FFMPEG_BIN=<경로> 로 지정하세요.", file=sys.stderr)
    raise SystemExit(2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out")
    ap.add_argument("--sheet", action="store_true", help="5컷 대표 프레임을 1장 PNG로 저장")
    ap.add_argument("--dry-run", action="store_true", help="1프레임 PNG만 저장(배선 확인)")
    ap.add_argument("--lint", action="store_true", help="spec 금지 문구·뱃지 source 검사(V5 상당)")
    args = ap.parse_args()

    with open(args.spec, encoding="utf-8") as fh:
        spec = json.load(fh)
    if args.lint:
        return lint_spec(spec)
    w, h = spec["size"]
    fps = int(spec["fps"])
    total = int(round(spec["duration_s"] * fps))
    bg = make_background((w, h), spec["palette"]["bg_top"], spec["palette"]["bg_bottom"])
    fr = Frame(spec, bg)

    out = args.out or os.path.join("data", "code_motion", "out", f"{spec['id']}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)

    if args.dry_run:
        fr.render(0, total, fps).save(out.replace(".mp4", "-frame000.png"))
        print(f"dry-run OK · {w}x{h} · {total}프레임 예정 · {out.replace('.mp4', '-frame000.png')}")
        return 0

    cmd = [ffmpeg_bin(), "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", out]
    t0 = time.time()
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    for i in range(total):
        proc.stdin.write(fr.render(i, total, fps).tobytes())
    proc.stdin.close()
    code = proc.wait()
    dt = time.time() - t0
    if code != 0:
        print(f"ffmpeg 실패 exit {code}", file=sys.stderr)
        return code
    size = os.path.getsize(out)
    print(f"OK {out} · {w}x{h} · {fps}fps · {total}프레임({total / fps:.1f}초) · "
          f"{size / 1024 / 1024:.1f}MB · 렌더 {dt:.1f}초 · 실시간 대비 {total / fps / dt:.2f}배속")

    if args.sheet:
        per = len(spec["cuts"]) and total // len(spec["cuts"])
        idxs = [min(total - 1, int(per * (i + 0.7))) for i in range(len(spec["cuts"]))]
        cols = len(idxs)
        thumb_w = 360
        thumb_h = int(thumb_w * h / w)
        sheet = Image.new("RGB", (thumb_w * cols, thumb_h), (0, 0, 0))
        for n, i in enumerate(idxs):
            sheet.paste(fr.render(i, total, fps).resize((thumb_w, thumb_h), Image.LANCZOS),
                        (n * thumb_w, 0))
        sheet_path = out.replace(".mp4", "-sheet.png")
        sheet.save(sheet_path)
        print(f"컷 시트 → {sheet_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
