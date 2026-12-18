#!/usr/bin/env python3
"""진단 md → 1장 PDF(첨부용). playwright chromium 사용.
사용: LD_LIBRARY_PATH=/workspace/.pwlibs/root/usr/lib/x86_64-linux-gnu python3 build_pdf.py diag/01-fau.md ...
브랜드·상품명·수동 확인 항목은 meta.json 에서 key(파일명) 로 찾는다.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

TMPL = """<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">
<style>
@page {{ size: A4; margin: 16mm 15mm; }}
body {{ font-family: "Noto Sans CJK KR","NanumGothic",sans-serif; color:#1c1b19;
        font-size: 10.5pt; line-height:1.6; -webkit-print-color-adjust:exact; }}
h1 {{ font-size: 13.5pt; margin:0 0 3px; letter-spacing:-0.01em; }}
.brand {{ font-size:9pt; color:#5f7569; margin:0 0 2px; letter-spacing:.04em; }}
.sub {{ font-size:8.5pt; color:#6e6a62; margin:0 0 10px; }}
.product {{ font-size:9.5pt; margin:0 0 12px; padding:6px 8px; border-left:2px solid #1c1b19;
            background:#fbfaf6; }}
.score {{ display:inline-block; border:1px solid #1c1b19; padding:3px 10px; font-size:9.5pt;
          margin:0 0 14px; }}
table {{ width:100%; border-collapse:collapse; font-size:9.5pt; table-layout:fixed; }}
th,td {{ text-align:left; padding:7px 6px; border-bottom:1px solid #d8d2c6; vertical-align:top;
        word-break:keep-all; overflow-wrap:anywhere; }}
th {{ font-size:7.5pt; letter-spacing:.06em; color:#5f7569; border-bottom:1px solid #1c1b19;
      white-space:nowrap; }}
code {{ font-family:"Noto Sans Mono CJK KR",monospace; background:#f4f1ea; padding:1px 4px; }}
.row {{ margin:8px 0 0; }}
.manual {{ margin-top:12px; padding:8px 10px; background:#f4f1ea; font-size:9pt; }}
.foot {{ margin-top:16px; font-size:7.6pt; color:#6e6a62; border-top:1px solid #d8d2c6; padding-top:8px; }}
</style></head><body>
{body}
<div class="foot">기준: 厚生労働省「化粧品の効能の範囲」56項目(薬食発0721第1号, 2011-07-21) · 薬機法66条 · 景表法5条<br>
1차 스크리닝 결과입니다. 최종 판단은 광고주·일본어 검수자·행정서사의 영역입니다.</div>
</body></html>"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def md_to_html(md, meta):
    title, verdict, passes = "", "", ""
    rows, notes = [], []
    for raw in md.strip().splitlines():
        l = raw.rstrip()
        if l.startswith("### "):
            title = l[4:].strip()
        elif l.startswith("**판정"):
            verdict = l.replace("**", "").strip()
        elif l.startswith("|") and not l.startswith("|---") and "위험도" not in l:
            cells = [c.strip() for c in l.strip("|").split("|")]
            if len(cells) == 4:
                rows.append(cells)
        elif l.startswith("**56항목"):
            passes = l.replace("**", "").strip()
        elif l.startswith("- 상품명"):
            notes.append(l[2:].strip())

    out = []
    if meta.get("brand"):
        out.append(f'<p class="brand">{esc(meta["brand"])}</p>')
    out.append(f"<h1>{esc(meta.get('title') or title)}</h1>")
    out.append('<p class="sub">Qoo10 Japan · 상품명·상세 문구 1차 스크리닝 · {}</p>'.format(esc(meta.get("seen","2026-12-18"))))
    if meta.get("product"):
        out.append(f'<div class="product">상품명: {esc(meta["product"])}'
                   + (f'<br>Qoo10: {esc(meta["url"])}' if meta.get("url") else "") + "</div>")
    if verdict:
        out.append(f'<div class="score">{esc(verdict)}</div>')
    if rows:
        out.append('<table><colgroup><col style="width:11%"><col style="width:16%">'
                   '<col style="width:39%"><col style="width:34%"></colgroup>'
                   "<tr><th>위험도</th><th>검출 표현</th><th>사유</th><th>대체 표현</th></tr>")
        for r in rows:
            tds = []
            for i, c in enumerate(r):
                if i == 1:
                    tds.append("<td><code>" + esc(c.strip("`")) + "</code></td>")
                else:
                    tds.append("<td>" + esc(c) + "</td>")
            out.append("<tr>" + "".join(tds) + "</tr>")
        out.append("</table>")
    if passes:
        out.append(f'<p class="row" style="font-size:9pt">{esc(passes)}</p>')
    for n in notes:
        out.append(f'<p class="row" style="font-size:9pt">{esc(n)}</p>')
    if meta.get("manual"):
        out.append(f'<div class="manual">{meta["manual"]}</div>')
    return TMPL.format(body="\n".join(out))


def main():
    from playwright.sync_api import sync_playwright

    cfg = json.load(open(os.path.join(HERE, "meta.json"), encoding="utf-8"))
    with sync_playwright() as p:
        b = p.chromium.launch()
        for src in sys.argv[1:]:
            key = os.path.basename(src).replace(".md", "")
            html = md_to_html(open(src, encoding="utf-8").read(), cfg.get(key, {}))
            tmp = os.path.join(HERE, "diag", key + ".html")
            open(tmp, "w", encoding="utf-8").write(html)
            page = b.new_page()
            page.goto("file://" + os.path.abspath(tmp))
            pdf = os.path.splitext(src)[0] + ".pdf"
            page.pdf(path=pdf, format="A4", print_background=True)
            page.close()
            os.remove(tmp)
            print("made", pdf)
        b.close()


if __name__ == "__main__":
    main()
