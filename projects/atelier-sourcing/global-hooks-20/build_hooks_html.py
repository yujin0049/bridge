#!/usr/bin/env python3
"""build_hooks_html.py — hooks-20-en.md → hooks-20-en.html (원클릭 복사 버튼)

사용:
    python3 build_hooks_html.py            # 같은 폴더의 hooks-20-en.md 를 읽어 hooks-20-en.html 생성

원칙:
- 원고는 md 하나만 고친다. HTML은 md에서 다시 만든다(문구 불일치 방지).
- 외부 라이브러리 0개. 버튼은 navigator.clipboard → textarea 폴백.
- 숫자·출처는 md에 있는 그대로 옮긴다(HTML에서 새로 만들지 않는다).
"""
from __future__ import annotations

import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "hooks-20-en.md")
OUT = os.path.join(HERE, "hooks-20-en.html")

CATS = {
    "🪑": ("Furniture · Lighting · Objects", "furniture"),
    "🧵": ("Couture · Vintage Apparel", "couture"),
    "💎": ("Jewelry · Stone · Glass", "jewelry"),
    "💅": ("High-end Nails · Charms", "nails"),
}


def parse(md: str):
    """md 한 장에서 20개 훅을 뽑는다. 헤딩 위치로 카테고리를 정한다."""
    cat_marks = []
    for m in re.finditer(r"\n##\s+(.*)", md):
        name = m.group(1).strip()
        if name and name[0] in CATS:
            cat_marks.append((m.start(), CATS[name[0]][1]))

    items = []
    for m in re.finditer(r"\n###\s+(.*?)(?=\n###\s|\n##\s|\Z)", md, flags=re.S):
        block = "### " + m.group(1)
        pos = m.start()
        cat = None
        for mark_pos, slug in cat_marks:
            if mark_pos < pos:
                cat = slug
        title = block.split("\n")[0][4:].strip()
        meta = re.search(r"\*\*Category\*\*\s*(.+?)\s*·\s*\*\*Angle\*\*\s*(.+)", block)
        category = meta.group(1).strip() if meta else ""
        angle = meta.group(2).strip() if meta else ""
        bodies = re.findall(r"\*\*(X|Threads|Reddit[^*]*)\*\*\n```text\n(.*?)```", block, flags=re.S)
        facts = re.search(r"\*\*Facts\*\*.*?—\s*(.+?)\n", block)
        rule = re.search(r"\*\*Link rule\*\*.*?—\s*(.+?)\n", block)
        no, _, rest_title = title.partition("·")
        items.append(
            {
                "no": no.strip(),
                "title": rest_title.strip() or title,
                "cat": cat,
                "category": category,
                "angle": angle,
                "bodies": [(k.strip(), v.strip()) for k, v in bodies],
                "facts": facts.group(1).strip() if facts else "",
                "rule": rule.group(1).strip() if rule else "",
            }
        )
    return md.split("\n## 0.")[0], items


CSS = """
:root{
  --ink:#14100e; --ink2:#241c18; --paper:#f4eee7; --paper2:#eae2d8;
  --celadon:#8ba79a; --rose:#c9a0a0; --gold:#b08d57; --mute:#7a6f66;
}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,"Helvetica Neue",Arial,sans-serif;
  line-height:1.55;-webkit-text-size-adjust:100%}
header{background:var(--ink);color:var(--paper);padding:28px 20px 22px;border-bottom:3px solid var(--gold)}
header .kicker{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--celadon)}
header h1{margin:8px 0 6px;font-size:23px;letter-spacing:-.01em;font-weight:650}
header p{margin:6px 0 0;font-size:13px;color:#cfc6bd;max-width:760px}
header a{color:var(--rose);text-decoration:none;border-bottom:1px solid rgba(201,160,160,.5)}
.wrap{max-width:880px;margin:0 auto;padding:18px 16px 60px}
.legend{display:flex;flex-wrap:wrap;gap:6px;margin:16px 0 22px}
.legend button{font:inherit;font-size:12px;padding:6px 12px;border-radius:999px;cursor:pointer;
  border:1px solid #cfc4b8;background:#fff;color:var(--ink2)}
.legend button[aria-pressed="true"]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.cathead{margin:34px 0 10px;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--mute);
  border-bottom:1px solid #d8ccc0;padding-bottom:6px}
article{background:#fff;border:1px solid #e2d8cc;border-radius:14px;padding:16px 16px 14px;margin:0 0 16px;
  box-shadow:0 1px 0 rgba(20,16,14,.03)}
article .no{font-size:11px;letter-spacing:.16em;color:var(--gold);font-weight:700}
article h2{margin:4px 0 4px;font-size:17px;line-height:1.3;letter-spacing:-.01em}
article .angle{margin:0 0 12px;font-size:12.5px;color:var(--mute)}
.block{margin:10px 0 0;border:1px solid #e8dfd4;border-radius:10px;overflow:hidden;background:var(--paper2)}
.block .bar{display:flex;align-items:center;gap:8px;padding:6px 10px;background:#f7f2ec;border-bottom:1px solid #e8dfd4}
.block .tag{font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink2)}
.block .count{font-size:11px;color:var(--mute);margin-left:auto}
.block .count.over{color:#a33;font-weight:700}
.block pre{margin:0;padding:11px 12px;white-space:pre-wrap;word-wrap:break-word;
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12.5px;line-height:1.6;color:var(--ink)}
.copy{font:inherit;font-size:11px;font-weight:700;letter-spacing:.06em;padding:4px 10px;border-radius:7px;
  border:1px solid var(--ink);background:var(--ink);color:var(--paper);cursor:pointer}
.copy:hover{background:var(--ink2)}
.copy.done{background:var(--celadon);border-color:var(--celadon);color:#10201a}
.facts{margin:11px 0 0;font-size:11.5px;color:var(--mute)}
.facts b{color:var(--ink2);font-weight:600}
.hide{display:none}
footer{margin-top:40px;font-size:11.5px;color:var(--mute);border-top:1px solid #d8ccc0;padding-top:14px}
@media print{.legend,.copy{display:none}header{background:#fff;color:#000;border-bottom:1px solid #000}
  article{break-inside:avoid;box-shadow:none}}
"""

JS = """
document.querySelectorAll('.copy').forEach(function(btn){
  btn.addEventListener('click', function(){
    var pre = btn.closest('.block').querySelector('pre');
    var text = pre.innerText;
    function ok(){ btn.textContent='COPIED'; btn.classList.add('done');
      setTimeout(function(){ btn.textContent='COPY'; btn.classList.remove('done'); }, 1400); }
    if (navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(ok).catch(function(){ fallback(text); });
    } else { fallback(text); }
    function fallback(t){
      var ta=document.createElement('textarea'); ta.value=t; ta.setAttribute('readonly','');
      ta.style.position='fixed'; ta.style.top='-1000px'; document.body.appendChild(ta);
      ta.select(); try{ document.execCommand('copy'); ok(); }catch(e){ alert('Select the text and copy manually.'); }
      document.body.removeChild(ta);
    }
  });
});
document.querySelectorAll('.legend button').forEach(function(b){
  b.addEventListener('click', function(){
    var on = b.getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.legend button').forEach(function(x){ x.removeAttribute('aria-pressed'); });
    if (!on) b.setAttribute('aria-pressed','true');
    var f = on ? 'all' : b.dataset.f;
    document.querySelectorAll('article').forEach(function(a){
      a.classList.toggle('hide', f !== 'all' && a.dataset.cat !== f);
    });
    document.querySelectorAll('.cathead').forEach(function(h){
      h.classList.toggle('hide', f !== 'all' && h.dataset.cat !== f);
    });
  });
});
"""


def esc(t: str) -> str:
    return html.escape(t, quote=False)


def main() -> None:
    md = open(SRC, encoding="utf-8").read()
    _head, items = parse(md)
    labels = [("all", "All 20"), ("furniture", "🪑 Furniture"), ("couture", "🧵 Couture"),
              ("jewelry", "💎 Jewelry & Glass"), ("nails", "💅 Nails")]

    out = []
    out.append("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">")
    out.append("<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">")
    out.append("<title>20 English hooks — ATELIER SOURCING (Global)</title>")
    out.append(f"<style>{CSS}</style></head><body>")
    out.append("<header><div class=\"kicker\">ATELIER SOURCING · GLOBAL EDITION · 2026.12</div>")
    out.append("<h1>20 English hooks — X · Threads · Reddit</h1>")
    out.append("<p>Tap <b>COPY</b> and paste. Link goes in the first reply on X, at the end on Threads, inside the body on Reddit. "
               "One CTA: <a href=\"https://yujin0049.github.io/atelier-sourcing/en/\" target=\"_blank\" rel=\"noopener\">"
               "yujin0049.github.io/atelier-sourcing/en/</a></p>")
    out.append("<p>Drafts only — nothing here has been posted. Numbers come from the /en/ page and facts.md.</p></header>")
    out.append("<div class=\"wrap\">")
    out.append("<div class=\"legend\">")
    for f, label in labels:
        pressed = " aria-pressed=\"true\"" if f == "all" else ""
        out.append(f"<button data-f=\"{f}\"{pressed}>{esc(label)}</button>")
    out.append("</div>")

    current = None
    for it in items:
        if it["cat"] != current:
            current = it["cat"]
            label = dict((v[1], v[0]) for v in CATS.values())[current]
            out.append(f"<div class=\"cathead\" data-cat=\"{current}\">{esc(label)}</div>")
        out.append(f"<article data-cat=\"{it['cat']}\">")
        catlabel = it["category"][:1].upper() + it["category"][1:]
        out.append(f"<div class=\"no\">{esc(it['no'])} · {esc(catlabel)}</div>")
        out.append(f"<h2>{esc(it['title'])}</h2>")
        if it["angle"]:
            out.append(f"<p class=\"angle\">{esc(it['angle'])}</p>")
        for kind, body in it["bodies"]:
            tag = kind.split("·")[0].strip().upper() if kind.startswith("Reddit") else kind.upper()
            sub = kind.split("·", 1)[1].strip() if "·" in kind else ""
            n = len(body)
            count = ""
            if tag == "X":
                over = " over" if n > 280 else ""
                count = f"<span class=\"count{over}\">{n}/280</span>"
            elif n:
                count = f"<span class=\"count\">{n} chars</span>"
            head = f"{esc(tag)}" + (f" · {esc(sub)}" if sub else "")
            out.append("<div class=\"block\">")
            out.append(f"<div class=\"bar\"><span class=\"tag\">{head}</span>{count}"
                       "<button class=\"copy\" type=\"button\">COPY</button></div>")
            out.append(f"<pre>{esc(body)}</pre></div>")
        if it["facts"]:
            out.append(f"<p class=\"facts\"><b>Facts</b> — {esc(it['facts'])}</p>")
        out.append("</article>")

    out.append("<footer>20 hooks · 4 taste categories · CTA <code>https://yujin0049.github.io/atelier-sourcing/en/</code>"
               "<br>Source of record: <code>hooks-20-en.md</code> (this page is generated from it). "
               "No names, contact details or bank numbers appear anywhere in this file.</footer>")
    out.append("</div>")
    out.append(f"<script>{JS}</script></body></html>")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes, {len(items)} hooks)")


if __name__ == "__main__":
    main()
