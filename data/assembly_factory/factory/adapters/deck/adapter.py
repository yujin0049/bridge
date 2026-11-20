"""deck 어댑터 — spec(kind=deck) → PDF + 같은 spec의 HTML 미리보기 (TASK-20261120-007 5절).
PDF는 pymupdf가 HTML 조각을 박스마다 조판해 만든다(브라우저 없음). 박스 자리는 여기서 계산한다.
색·글자 크기는 테마 토큰 파일에서, 글꼴은 프로파일에서만 온다."""
import html as H
from pathlib import Path

import pymupdf

from ... import DATA
from ...qa.numbers import UNIT_START
from ...spec import load_json, squash, texts
from ..base import Adapter, Artifact

PW, PH, M = 960, 540, 36          # 16:9 한 장(pt), 바깥 여백
LAYOUTS = ("triad_problem_solution_kpi",)
e = H.escape


def rgb(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _lin(v):
    return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4


def lum(c):
    r, g, b = rgb(c)
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def para_lines(lines, text):
    """조판된 줄 목록에서 이 글에 해당하는 연속 줄을 찾는다."""
    t = squash(text)
    for i in range(len(lines)):
        acc, j = "", i
        while j < len(lines) and len(acc) < len(t):
            acc += squash(lines[j])
            j += 1
            if not t.startswith(acc):
                break
        if acc == t:
            return lines[i:j]
    return None


class DeckAdapter(Adapter):
    name = "deck"

    def _tokens(self, spec, profile):
        return load_json(DATA / profile["assets"]["theme_dir"] / f"{spec.get('theme')}.json")

    def preflight(self, spec, profile):
        a, out = profile["assets"], []
        for k in ("font_regular", "font_bold"):
            if not (Path(a["font_dir"]) / a[k]).is_file():
                out.append(f"폰트 없음: {a['font_dir']}/{a[k]}")
        if not (DATA / a["theme_dir"] / f"{spec.get('theme')}.json").is_file():
            out.append(f"테마 토큰 없음: {spec.get('theme')}")
        for s in spec.get("slides", []):
            if s.get("layout") not in LAYOUTS:
                out.append(f"레이아웃 미구현: {s.get('layout')}")
        return out

    def _css(self, tk, a):
        c, t = tk["color"], tk["type"]
        return (
            f"@font-face{{font-family:kr;src:url({a['font_regular']});}}"
            f"@font-face{{font-family:kr;font-weight:bold;src:url({a['font_bold']});}}"
            f"p{{font-family:kr;margin:0;color:{c['text']};line-height:{t['line_height']};}}"
            f".eyebrow{{font-size:{t['eyebrow']}px;color:{c['accent']['blue']};font-weight:bold;}}"
            f".title{{font-size:{t['title']}px;color:{c['strong']};font-weight:bold;}}"
            f".badge{{font-size:{t['badge']}px;color:{c['strong']};font-weight:bold;text-align:center;}}"
            f".ct{{font-size:{t['card_title']}px;font-weight:bold;}}"
            f".cs{{font-size:{t['card_sub']}px;color:{c['muted']};}}"
            f".bt{{font-size:{t['box_title']}px;color:{c['strong']};font-weight:bold;margin-bottom:3px;}}"
            f".bl{{font-size:{t['box_line']}px;}}"
            f".footer{{font-size:{t['footer']}px;color:{c['muted']};}}"
        )

    def _put(self, page, rect, html, where, ctx):
        spare, scale = page.insert_htmlbox(rect, html, css=ctx["css"], archive=ctx["arch"], scale_low=1)
        over = spare < 0
        if over:   # 넘치면 줄여서라도 그려 두되(사람이 볼 수 있게) 넘침으로 기록한다
            _, scale = page.insert_htmlbox(rect, html, css=ctx["css"], archive=ctx["arch"], scale_low=0)
        ctx["log"].append({"where": where, "box_h_pt": round(rect.height, 1), "spare_pt": round(spare, 1),
                           "scale": round(scale, 3), "overflow": over})

    def _triad(self, page, s, tk, ctx):
        c = tk["color"]
        page.draw_rect(page.rect, fill=rgb(c["bg"]), color=None)
        sid = s["id"]
        self._put(page, pymupdf.Rect(M, 24, PW - M, 40), f'<p class="eyebrow">{e(s["eyebrow"]["text"])}</p>', f"{sid}.eyebrow", ctx)
        self._put(page, pymupdf.Rect(M, 42, PW - M, 84), f'<p class="title">{e(s["title"]["text"])}</p>', f"{sid}.title", ctx)
        top, bottom, gap = 98, 498, 22
        n = len(s["cards"])
        cw = (PW - 2 * M - gap * (n - 1)) / n
        for i, card in enumerate(s["cards"]):
            x0, acc = M + i * (cw + gap), c["accent"][card["accent"]]
            w = f"{sid}.card{card['no']}"
            page.draw_rect(pymupdf.Rect(x0, top, x0 + cw, bottom), fill=rgb(c["panel"]), color=rgb(acc), width=1, radius=0.04)
            page.draw_rect(pymupdf.Rect(x0 + 14, top + 13, x0 + 42, top + 29), fill=rgb(acc), color=None, radius=0.45)
            self._put(page, pymupdf.Rect(x0 + 14, top + 14, x0 + 42, top + 29), f'<p class="badge">{e(card["no"])}</p>', f"{w}.badge", ctx)
            self._put(page, pymupdf.Rect(x0 + 14, top + 34, x0 + cw - 14, top + 58),
                      f'<p class="ct" style="color:{acc}">{e(card["title"]["text"])}</p>', f"{w}.title", ctx)
            self._put(page, pymupdf.Rect(x0 + 14, top + 58, x0 + cw - 14, top + 74),
                      f'<p class="cs">{e(card["subtitle"]["text"])}</p>', f"{w}.subtitle", ctx)
            page.draw_line((x0 + 14, top + 80), (x0 + cw - 14, top + 80), color=rgb(c["border"]), width=0.6)
            boxes, bgap = card["boxes"], 8
            weights = [2.2 + len(b.get("lines", [])) for b in boxes]
            avail = (bottom - 12) - (top + 88) - bgap * (len(boxes) - 1)
            y = top + 88
            for j, (b, wt) in enumerate(zip(boxes, weights)):
                h = avail * wt / sum(weights)
                r = pymupdf.Rect(x0 + 12, y, x0 + cw - 12, y + h)
                page.draw_rect(r, fill=rgb(c["card"]), color=rgb(acc if b.get("emphasis") else c["border"]), width=0.8, radius=0.06)
                body = f'<p class="bt">{e(b["title"]["text"])}</p>' + "".join(
                    f'<p class="bl">{e(ln["text"])}</p>' for ln in b.get("lines", []))
                self._put(page, r + (9, 7, -9, -6), body, f"{w}.box{j + 1}", ctx)
                y += h + bgap
        if s.get("footer"):
            self._put(page, pymupdf.Rect(M, 510, PW - M, 524), f'<p class="footer">{e(s["footer"]["text"])}</p>', f"{sid}.footer", ctx)

    def _html(self, spec, tk, a):
        c, t = tk["color"], tk["type"]
        css = (f"body{{margin:0;background:#000;font-family:'{a['font_family']}',sans-serif;word-break:keep-all}}"
               f".slide{{width:960px;height:540px;margin:16px auto;background:{c['bg']};color:{c['text']};position:relative;"
               f"padding:24px 36px;box-sizing:border-box;line-height:{t['line_height']}}}"
               f".eyebrow{{font-size:{t['eyebrow']}px;color:{c['accent']['blue']};font-weight:700}}"
               f"h1{{font-size:{t['title']}px;color:{c['strong']};margin:4px 0 14px}}"
               f".cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;height:400px}}"
               f".card{{background:{c['panel']};border:1px solid;border-radius:14px;padding:13px 12px;display:flex;flex-direction:column;gap:8px}}"
               f".badge{{display:inline-block;width:28px;border-radius:8px;text-align:center;font-size:{t['badge']}px;color:{c['strong']};font-weight:700}}"
               f"h2{{font-size:{t['card_title']}px;margin:4px 0 0}} .cs{{font-size:{t['card_sub']}px;color:{c['muted']};"
               f"border-bottom:1px solid {c['border']};padding-bottom:6px}}"
               f".box{{flex:1;background:{c['card']};border:1px solid {c['border']};border-radius:8px;padding:7px 9px}}"
               f".bt{{font-size:{t['box_title']}px;color:{c['strong']};font-weight:700;margin:0 0 3px}} .bl{{font-size:{t['box_line']}px;margin:0}}"
               f".footer{{position:absolute;left:36px;bottom:16px;font-size:{t['footer']}px;color:{c['muted']}}}"
               "@media print{@page{size:960px 540px;margin:0} .slide{margin:0;page-break-after:always}}")
        out = [f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{e(spec["job_id"])}</title><style>{css}</style></head><body>']
        for s in spec["slides"]:
            out.append(f'<section class="slide"><div class="eyebrow">{e(s["eyebrow"]["text"])}</div><h1>{e(s["title"]["text"])}</h1><div class="cards">')
            for card in s["cards"]:
                acc = c["accent"][card["accent"]]
                out.append(f'<div class="card" style="border-color:{acc}"><div><span class="badge" style="background:{acc}">{e(card["no"])}</span>'
                           f'<h2 style="color:{acc}">{e(card["title"]["text"])}</h2><div class="cs">{e(card["subtitle"]["text"])}</div></div>')
                for b in card["boxes"]:
                    style = f' style="border-color:{acc}"' if b.get("emphasis") else ""
                    out.append(f'<div class="box"{style}><p class="bt">{e(b["title"]["text"])}</p>'
                               + "".join(f'<p class="bl">{e(ln["text"])}</p>' for ln in b.get("lines", [])) + "</div>")
                out.append("</div>")
            out.append("</div>" + (f'<div class="footer">{e(s["footer"]["text"])}</div>' if s.get("footer") else "") + "</section>")
        return "".join(out) + "</body></html>"

    def build(self, spec, profile, src_dir, out_dir):
        a, tk = profile["assets"], self._tokens(spec, profile)
        ctx = {"css": self._css(tk, a), "arch": pymupdf.Archive(a["font_dir"]), "log": []}
        doc = pymupdf.open()
        for s in spec["slides"]:
            self._triad(doc.new_page(width=PW, height=PH), s, tk, ctx)
        notes = []
        try:
            doc.subset_fonts()
        except Exception as ex:   # 못 줄이면 글꼴 전체가 들어가 파일이 커진다
            notes.append(f"글꼴 subset 실패({ex}) — 파일이 큼")
        pdf = out_dir / "deck.pdf"
        doc.save(pdf, garbage=3, deflate=True)
        doc.close()
        html = out_dir / "deck.html"
        html.write_text(self._html(spec, tk, a), encoding="utf-8")

        doc = pymupdf.open(pdf)   # 다시 열어 측정 — 만든 객체가 아니라 저장된 파일을 잰다
        pages_text, lines, fonts, pngs = [], [], [], []
        for i, p in enumerate(doc):
            pages_text.append(p.get_text())
            pl = []
            for b in p.get_text("dict")["blocks"]:
                for ln in b.get("lines", []):
                    s_ = "".join(sp["text"] for sp in ln["spans"]).strip()
                    if s_:
                        pl.append(s_)
            lines.append(pl)
            fonts += [{"basefont": f[3], "type": f[2], "ext": f[1]} for f in doc.get_page_fonts(i)]
            png = out_dir / f"preview_s{i + 1:02d}.png"
            p.get_pixmap(dpi=110).save(png)
            pngs.append(png)
        n_pages = len(doc)
        doc.close()
        notes.append("deck.html은 같은 spec·토큰으로 만든 미리보기다. PDF와 줄바꿈이 다를 수 있고, 브라우저로 여는 확인은 사람 몫(H5).")
        return Artifact(
            files=[str(pdf), str(html)] + [str(p) for p in pngs],
            measured={"log": ctx["log"], "pages_text": pages_text, "lines": lines, "fonts": fonts, "pages": n_pages, "tokens": tk},
            openable={"pymupdf_reopen": True, "pages": n_pages, "png_render": [p.name for p in pngs],
                      "pdf_viewer_open": "실행 안 함", "browser_open": "실행 안 함"},
            notes=notes, text="\n".join(pages_text))

    def measure(self, artifact, spec, profile, rules):
        m = artifact.measured
        all_lines = [ln for pl in m["lines"] for ln in pl]
        ts = texts(spec)
        paras = [(w, t, para_lines(all_lines, t)) for w, t in ts]

        def overflow(v):
            over = [x for x in m["log"] if x["overflow"]]
            return (len(over) <= v, {"boxes": len(m["log"]), "overflow": len(over),
                                     "min_spare_pt": min(x["spare_pt"] for x in m["log"]),
                                     "min_scale": min(x["scale"] for x in m["log"])}, over)

        def orphan(v):
            found = [{"where": w, "last_line": pl[-1], "lines": len(pl)} for w, t, pl in paras
                     if pl and len(pl) > 1 and len(squash(pl[-1])) <= v]
            return (not found, {"paragraphs": len(paras), "matched": sum(1 for p in paras if p[2]),
                                "multi_line": sum(1 for p in paras if p[2] and len(p[2]) > 1), "orphans": len(found)}, found)

        def unit_split(v):
            found = []
            for w, t, pl in paras:
                for a_, b_ in zip(pl or [], (pl or [])[1:]):
                    if a_[-1:].isdigit() and b_[:1] in UNIT_START:
                        found.append({"where": w, "line_end": a_[-8:], "next_start": b_[:4]})
            return (not found, {"paragraphs": len(paras), "splits": len(found)}, found)

        def extractable(v):
            counts = [len(squash(t)) for t in m["pages_text"]]
            return (bool(counts) and min(counts) >= v, {"chars_per_page": counts, "min": min(counts) if counts else 0}, [])

        def font_embedded(v):
            bad = [f for f in m["fonts"] if f["ext"] in ("n/a", "") or v.replace(" ", "") not in f["basefont"].replace(" ", "")]
            return (bool(m["fonts"]) and not bad, {"fonts": sorted({f["basefont"] for f in m["fonts"]}),
                                                   "embedded": len(m["fonts"]) - len(bad), "total": len(m["fonts"])}, bad)

        def box_count(v):
            found, total = [], 0
            for s, page_text in zip(spec["slides"], m["pages_text"]):
                sq = squash(page_text)
                for card in s["cards"]:
                    for b in card["boxes"]:
                        total += 1
                        if squash(b["title"]["text"]) not in sq:
                            found.append({"where": f"{s['id']}.card{card['no']}", "missing_box": b["title"]["text"]})
            return (not found, {"boxes_in_spec": total, "boxes_in_pdf": total - len(found)}, found)

        def contrast_check(v):
            c = m["tokens"]["color"]
            pairs = {"text/card": (c["text"], c["card"]), "strong/bg": (c["strong"], c["bg"]), "muted/panel": (c["muted"], c["panel"])}
            pairs.update({f"accent.{k}/panel": (x, c["panel"]) for k, x in c["accent"].items()})
            ratios = {k: round(contrast(*p), 2) for k, p in pairs.items()}
            low = [{"pair": k, "ratio": r} for k, r in ratios.items() if k in v["body_pairs"] and r < v["min_ratio"]]
            return (not low, {"ratios": ratios, "basis": "토큰 색 계산(픽셀 측정 아님)"}, low)

        def page_count(v):
            return (m["pages"] == len(spec["slides"]), {"pages": m["pages"], "slides": len(spec["slides"])}, [])

        def reopen(v):
            sq = squash(artifact.text)
            miss = [{"where": w, "missing": t} for w, t in ts if squash(t) not in sq]
            return (not miss, {"text_nodes": len(ts), "found_in_pdf": len(ts) - len(miss)}, miss)

        table = {"deck_overflow": overflow, "deck_orphan": orphan, "number_unit_split": unit_split,
                 "deck_text_extractable": extractable, "deck_font_embedded": font_embedded, "deck_box_count": box_count,
                 "deck_contrast": contrast_check, "deck_page_count": page_count, "doc_reopen": reopen}
        return {r["id"]: table[r["check"]](r.get("value")) for r in rules if r["check"] in table}
