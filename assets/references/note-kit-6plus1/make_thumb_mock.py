#!/usr/bin/env python3
"""6+1 노트 키트 썸네일 생성기 (초안) — 1080×1350 PNG · 현금 지출 0원

용도: 판매 썸네일 1장에 「9요소 패키징 공식」을 그대로 그린다.
      ① 권수 1줄 ② 주제+연도 ③ 3요소 리본 ④ 6권 선반 ⑤ 금색 +1 ⑥ 단위 다른 배지 2개
      ⑦ CTA 없음(여기서는 생략 — 판매 페이지가 가진다) ⑧ 기준일 ⑨ 견본 표기

실행:
    python3 make_thumb_mock.py [출력경로]

의존: PyMuPDF(있으면 됨, 추가 설치 없음) + Noto CJK(OFL) 폰트.
주의: 이 파일은 **견본 생성기**다. 뱃지 숫자·권 제목은 사람이 확정한 값만 넣는다
      (원고 완성 뒤 `build_kit.py`가 실물 카운트로 채우는 자리).
"""
from __future__ import annotations

import os
import sys

import pymupdf as fitz

W, H = 1080, 1350

FONT_CANDIDATES = [
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf",
    "C:/Windows/Fonts/malgun.ttf",
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
]
SERIF_CANDIDATES = [
    "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf",
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "C:/Windows/Fonts/batang.ttc",
    "/System/Library/Fonts/AppleMyungjo.ttc",
]

# ---- 값은 여기서만 바꾼다 (뱃지 숫자는 실물 카운트로 확정된 값) -------------------
KIT = {
    "count_line": "전자책 · 노트 7권",
    "title_1": "1인 릴스 · 로컬 AI",
    "title_2": "공장 실전 키트 2027",
    "ribbon": ["맵", "실측", "실행 카드"],
    "spines": [
        ("01", "장비 · 환경"),
        ("02", "수집 · 표본"),
        ("03", "대본 · 검증"),
        ("04", "조립 공장"),
        ("05", "로컬 AI"),
        ("06", "납품 · 단가"),
    ],
    "bonus": ["복붙", "실행 카드", "60장"],
    "bonus_tag": "+1 선물",
    "badges": [("120", "검증 명령 · 줄"), ("18", "실측 표 · 개")],
    "foot_note": "2026-11 기준 · 개정 미반영",
    "foot_mock": "견본 — 숫자는 원고 완성 후 실물에서 센 값으로 확정",
}
INK = (0.102, 0.102, 0.094)
CREAM = (0.965, 0.945, 0.894)
GOLD = (0.722, 0.569, 0.184)
GOLD_L = (0.86, 0.75, 0.46)
GRAY = (0.42, 0.41, 0.38)
WORN = (0.60, 0.56, 0.48)
SPINE_COLORS = [
    (0.184, 0.365, 0.314), (0.169, 0.290, 0.451), (0.420, 0.247, 0.388),
    (0.651, 0.384, 0.227), (0.243, 0.420, 0.431), (0.478, 0.184, 0.184),
]


def pick(paths):
    for p in paths:
        if os.path.exists(p):
            return p
    raise SystemExit("한글 폰트를 찾지 못했습니다 — FONT_CANDIDATES에 경로를 추가하세요.")


def build(out_path: str) -> str:
    sans = pick(FONT_CANDIDATES)
    serif = pick(SERIF_CANDIDATES)
    fonts = {sans: fitz.Font(fontfile=sans), serif: fitz.Font(fontfile=serif)}
    doc = fitz.open()
    page = doc.new_page(width=W, height=H)

    def text(x, y, s, size, font=sans, color=INK, rm=0, rot=0):
        page.insert_text((x, y), s, fontname="F1", fontfile=font, fontsize=size,
                         color=color, render_mode=rm, rotate=rot)

    def center(cx, y, s, size, font=sans, color=INK, rm=0):
        text(cx - fonts[font].text_length(s, size) / 2, y, s, size, font, color, rm)

    def vertical(cx, y_top, s, size, color):
        text(cx - size * 0.36, y_top, s, size, sans, color, rot=270)

    page.draw_rect(fitz.Rect(0, 0, W, H), color=None, fill=CREAM)
    page.draw_rect(fitz.Rect(30, 30, W - 30, H - 30), color=(0.86, 0.82, 0.73), width=1.1)

    # ① 권수 1줄
    page.draw_rect(fitz.Rect(W / 2 - 202, 92, W / 2 + 202, 146), color=(0.32, 0.30, 0.26),
                   width=1.3, radius=0.5)
    center(W / 2, 128, KIT["count_line"], 26)

    # ② 주제 + 연도
    center(W / 2, 284, KIT["title_1"], 86, serif, INK, rm=2)
    center(W / 2, 386, KIT["title_2"], 78, serif, INK, rm=2)

    # ③ 3요소 리본
    page.draw_rect(fitz.Rect(W / 2 - 342, 434, W / 2 + 342, 496), color=INK, fill=INK, radius=0.12)
    center(W / 2, 476, "  ·  ".join(KIT["ribbon"]), 31, sans, CREAM)

    # ④ 6권 선반 + ⑤ 금색 보너스
    shelf_y = 906
    page.draw_rect(fitz.Rect(72, shelf_y, 808, shelf_y + 20),
                   color=(0.76, 0.66, 0.48), fill=(0.86, 0.77, 0.61))
    x, bw, gap, bh = 98, 96, 22, 344
    for color, (no, title) in zip(SPINE_COLORS, KIT["spines"]):
        page.draw_rect(fitz.Rect(x, shelf_y - bh, x + bw, shelf_y), color=None, fill=color)
        page.draw_rect(fitz.Rect(x + 6, shelf_y - bh + 7, x + bw - 6, shelf_y - 7),
                       color=(1, 1, 1), width=0.6)
        center(x + bw / 2, shelf_y - bh + 28, no, 12, sans, (0.86, 0.83, 0.75))
        y_top = shelf_y - bh + 56
        avail = (shelf_y - 78) - y_top
        size = 15.5
        while size > 10 and fonts[sans].text_length(title, size) > avail:
            size -= 0.5
        vertical(x + bw / 2 - 6, y_top, title, size, (0.98, 0.96, 0.90))
        cy = shelf_y - 46
        page.draw_circle((x + bw / 2, cy), 21, color=None, fill=(0.97, 0.95, 0.88))
        center(x + bw / 2, cy + 5, "2027", 12.5)
        x += bw + gap

    # ⑥ 단위가 다른 배지 2개
    for cx, cy, big, small in [(928, 712) + KIT["badges"][0], (928, 880) + KIT["badges"][1]]:
        page.draw_circle((cx, cy), 74, color=None, fill=(0.955, 0.928, 0.855))
        page.draw_circle((cx, cy), 74, color=GOLD, width=2.2)
        page.draw_circle((cx, cy), 66, color=GOLD_L, width=0.8)
        center(cx, cy + 3, big, 46, serif)
        center(cx, cy + 35, small, 12, sans, GRAY)

    gr = fitz.Rect(432, 1002, 648, 1234)
    page.draw_rect(gr, color=(0.55, 0.42, 0.11), fill=GOLD, width=1.3)
    page.draw_rect(fitz.Rect(gr.x0 + 11, gr.y0 + 11, gr.x1 - 11, gr.y1 - 11),
                   color=(1, 0.96, 0.83), width=0.8)
    cxg = (gr.x0 + gr.x1) / 2
    for i, line in enumerate(KIT["bonus"]):
        center(cxg, gr.y0 + 70 + i * 40, line, 30, sans, (0.16, 0.12, 0.04))
    page.draw_line((gr.x0 + 38, gr.y0 + 170), (gr.x1 - 38, gr.y0 + 170),
                   color=(0.55, 0.42, 0.11), width=0.9)
    center(cxg, gr.y1 - 32, KIT["bonus_tag"], 19, sans, (0.99, 0.95, 0.85))

    # ⑧ 기준일 ⑨ 견본 표기
    center(W / 2, 1286, KIT["foot_note"], 20, sans, GRAY)
    center(W / 2, 1318, KIT["foot_mock"], 15, sans, WORN)

    pix = page.get_pixmap(alpha=False)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    pix.save(out_path)
    return out_path


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "thumb-formula-mock.png")
    path = build(target)
    raw = open(path, "rb").read(33)
    import struct
    w, h = struct.unpack(">II", raw[16:24])
    print(f"{path} · {w}×{h}px")
