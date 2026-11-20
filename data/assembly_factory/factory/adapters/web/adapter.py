"""web 어댑터 — 상세페이지. data/detail_page_kit(TASK-20261119-003)의 토큰·컴포넌트·채널표·export.py를 그대로 쓴다.
여기서 새 컴포넌트나 채널 규격을 만들지 않는다. 실물 컷이 없는 슬롯은 회색 자리표시 그림으로 채우고 리포트에 남긴다."""
import html as H
import importlib.util
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from ... import DATA
from ...spec import load_json, scan, squash, texts
from ..base import Adapter, Artifact

TODO = "[확인 필요]"
NEED_PHOTO = "[실물 컷 필요]"


def _load_export(kit):
    spec = importlib.util.spec_from_file_location("dpk_export", kit / "export" / "export.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def esc(node):
    if not isinstance(node, dict) or node.get("text") is None:
        return f'<span class="todo">{TODO}</span>'
    return H.escape(node["text"])


def render(fragment, slots, images):
    """{{이름}} = 글 노드, {{#이름}}…{{/이름}} = 목록 반복({{.}} 또는 {{키}}), {{img:이름}} = 이미지 슬롯."""
    def block(m):
        out = []
        for it in slots.get(m.group(1)) or []:
            if "text" in it:
                out.append(m.group(2).replace("{{.}}", esc(it)))
            else:
                s = m.group(2)
                for k, v in it.items():
                    s = s.replace("{{%s}}" % k, esc(v))
                out.append(s)
        return "".join(out)

    def one(m):
        key = m.group(1)
        if key.startswith("img:"):
            wanted = {x["slot"]: x["id"] for x in slots.get("images", [])}   # [{"slot":"hero","id":"photo_01"}]
            im = images.get(wanted.get(key[4:]))
            if not im:
                return m.group(0)
            return f'<img src="master/{im["name"]}" width="{im["w"]}" height="{im["h"]}" alt="{H.escape(im["alt"])}" loading="lazy">'
        return esc(slots[key]) if key in slots else m.group(0)

    out = re.sub(r"\{\{#(\w+)\}\}(.*?)\{\{/\1\}\}", block, fragment, flags=re.S)
    return re.sub(r"\{\{([\w:.]+)\}\}", one, out)


class WebAdapter(Adapter):
    name = "web"

    def _kit(self, profile):
        return DATA / profile["assets"]["kit_dir"]

    def preflight(self, spec, profile):
        kit, out = self._kit(profile), []
        for rel in ("components/components.css", "export/export.py", "export/channels.json", "tokens/color.json"):
            if not (kit / rel).is_file():
                out.append(f"키트 파일 없음: {rel}")
        if not out:
            known = _load_export(kit).load_channels()
            out += [f"모르는 채널: {c}" for c in spec.get("channels", []) if c not in known]
        return out

    def _placeholder(self, slot, path, profile):
        a = profile["assets"]
        im = Image.new("RGB", (slot["w"], slot["h"]), "#C9C9C9")
        d = ImageDraw.Draw(im)
        font = ImageFont.truetype(str(Path(a["font_dir"]) / a["font_regular"]), 34)
        d.rectangle((6, 6, slot["w"] - 7, slot["h"] - 7), outline="#8A8A8A", width=3)
        d.text((slot["w"] / 2, slot["h"] / 2), f"{NEED_PHOTO}\n{slot['id']}", fill="#555555", font=font, anchor="mm", align="center")
        im.save(path)

    def build(self, spec, profile, src_dir, out_dir):
        kit = self._kit(profile)
        tk = {n: load_json(kit / "tokens" / f"{n}.json") for n in ("color", "type", "space")}
        master = out_dir / "master"
        master.mkdir(exist_ok=True)
        images, placeholders = {}, []
        for slot in spec.get("image_slots", []):
            name = f"{slot['id']}.png"
            real = slot.get("file") and (src_dir / slot["file"]).is_file()
            if real:
                with Image.open(src_dir / slot["file"]) as im:
                    im.convert("RGB").save(master / name)
            else:
                self._placeholder(slot, master / name, profile)
                placeholders.append(slot["id"])
            alt = slot.get("alt") or {}
            images[slot["id"]] = {"name": name, "w": slot["w"], "h": slot["h"], "alt": alt.get("text") or NEED_PHOTO}
        missing, body = [], []
        for sec in spec["sections"]:
            frag = kit / "components" / f"{sec['component']}.html"
            if not frag.is_file():
                missing.append(sec["component"])
                continue
            body.append(render(frag.read_text(encoding="utf-8"), sec.get("slots", {}), images))
        root = ":root{" + "".join(f"--c-{k}:{v};" for k, v in tk["color"].items() if not k.startswith("_")) \
            + "".join(f"--t-{k}:{v};" for k, v in tk["type"].items() if not k.startswith("_")) \
            + "".join(f"--s-{k}:{v}px;" for k, v in tk["space"].items() if not k.startswith("_")) + "}"
        css = (kit / "components" / "components.css").read_text(encoding="utf-8")
        bg = (kit / "backgrounds" / "backgrounds.css").read_text(encoding="utf-8") if (kit / "backgrounds" / "backgrounds.css").is_file() else ""
        page = (f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>{H.escape(spec["job_id"])}</title><style>{root}{css}{bg}</style></head>'
                f'<body><main class="dp {H.escape(spec.get("background", ""))}">{"".join(body)}</main></body></html>')
        index = out_dir / "index.html"
        index.write_text(page, encoding="utf-8")

        ex = _load_export(kit)
        cfg = ex.load_channels()
        nodes, _ = scan(spec)
        open_q = [{"where": w, "why": "미답(null)"} for w, n in nodes if n.get("text") is None]
        open_q += [{"where": w, "why": "글에 [확인 필요]·미정"} for w, t in texts(spec) if TODO in t or "미정" in t]
        open_q += [{"where": f"image_slots.{i}", "why": "실물 컷 없음 — 자리표시 그림"} for i in placeholders]
        exp_dir = out_dir / "export"
        _, skipped = ex.export(master, exp_dir, spec.get("channels", []), cfg)
        rep = ex.check(exp_dir, cfg, open_q)
        html_now = index.read_text(encoding="utf-8")
        text_only = H.unescape(re.sub(r"<style.*?</style>|<[^>]+>", " ", html_now, flags=re.S))
        files = [str(index)] + [str(p) for p in sorted(master.glob("*.png"))] + [str(exp_dir / r["file"]) for r in rep["files"]]
        return Artifact(
            files=files,
            measured={"missing_components": missing, "sections": len(spec["sections"]), "html": html_now,
                      "placeholders": placeholders, "image_slots": len(spec.get("image_slots", [])),
                      "export": rep, "channels": {c: cfg[c] for c in spec.get("channels", [])},
                      "motion": len(spec.get("motion", []))},
            openable={"html_parse": True, "exported_files_reopened_with_pillow": len(rep["files"]),
                      "browser_open": "실행 안 함", "screenshot_390_1280": "실행 안 함"},
            notes=["채널 내보내기는 컷 이미지만 한다. 글 섹션을 통이미지로 굽는 일(브라우저 렌더)은 안 한다 — 마켓용 통이미지 세트는 아직 못 만든다.",
                   f"export/report.json의 open_questions {len(open_q)}건이 유진님께 되돌릴 목록이다."] +
                  [f"건너뜀: {s}" for s in skipped],
            text=text_only)

    def measure(self, artifact, spec, profile, rules):
        m = artifact.measured

        def components_exist(v):
            return (not m["missing_components"], {"sections": m["sections"], "missing": len(m["missing_components"])},
                    [{"missing": c} for c in m["missing_components"]])

        def slots_filled(v):
            left = sorted(set(re.findall(r"\{\{[^}]*\}\}", m["html"])))
            return (len(left) <= v, {"unfilled_slots": len(left)}, [{"slot": s} for s in left])

        def text_in_output(v):
            sq = squash(artifact.text)
            ts = texts(spec)
            miss = [{"where": w, "missing": t} for w, t in ts if squash(t) not in sq]
            return (not miss, {"text_nodes": len(ts), "found_in_html": len(ts) - len(miss)}, miss)

        def image_slots_real(v):
            return (not m["placeholders"], {"image_slots": m["image_slots"], "placeholders": len(m["placeholders"])},
                    [{"slot": s, "problem": "실물 컷 없음"} for s in m["placeholders"]])

        def motion_limit(v):
            return (m["motion"] <= v, {"animations": m["motion"], "limit": v}, [])

        def export_check(v):
            rep = m["export"]
            pcts = [r["pct_of_limit"] for r in rep["files"] if r["pct_of_limit"] is not None]
            return (bool(rep["files"]) and not rep["violations"],
                    {"files": len(rep["files"]), "violations": len(rep["violations"]), "max_pct_of_limit": max(pcts) if pcts else None},
                    rep["violations"])

        def channel_verified(v):
            bad = [{"channel": c, "note": x.get("note", "")} for c, x in m["channels"].items() if not x.get("verified")]
            return (bool(m["channels"]) and not bad, {"channels": len(m["channels"]), "unverified": len(bad)}, bad)

        table = {"web_components_exist": components_exist, "web_slots_filled": slots_filled, "web_text_in_output": text_in_output,
                 "web_image_slots_real": image_slots_real, "web_motion_limit": motion_limit, "web_export_check": export_check,
                 "web_channel_verified": channel_verified}
        return {r["id"]: table[r["check"]](r.get("value")) for r in rules if r["check"] in table}
