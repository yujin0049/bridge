"""마스터 컷 → 채널별 산출물 + 규격 재측정 (TASK-20261119-003 4-8절). 표준 라이브러리 + Pillow.

  python -I -X utf8 export.py --master <컷 폴더> --out <출력 폴더> --channels own_site,coupang_detail
  python -I -X utf8 export.py --check --out <출력 폴더>          # 이미 내보낸 것을 다시 재기만

한도 초과·형식 위반이 있으면 exit 1. GIF는 --allow-gif 를 줘야만 만든다. MP4는 만들지 않는다(ffmpeg 필요).
하는 일은 '컷 이미지의 채널 규격화'까지다. HTML 섹션을 통이미지로 굽는 일(브라우저 렌더)은 여기 없다.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
FMT = {"JPEG": "jpg", "PNG": "png", "WEBP": "webp", "GIF": "gif"}
WEBP_MAX_SIDE = 16383          # WebP 한 변 한계(3절 2-1)
MASTER_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif")


def load_channels(path=None):
    cfg = json.loads(Path(path or HERE / "channels.json").read_text(encoding="utf-8"))
    return {k: v for k, v in cfg.items() if not k.startswith("_")}


def safe_name(stem):
    return re.sub(r"[^a-z0-9_-]+", "_", stem.lower()).strip("_") or "file"


def _animated(path):
    try:
        with Image.open(path) as im:
            return bool(getattr(im, "is_animated", False))
    except OSError:
        return False


def _still(im, cfg):
    """흰 바탕 RGB로 새로 그려(EXIF 없음) 채널 폭에 맞춘다. 높이가 정해진 채널은 안에 맞추고 여백을 흰색으로."""
    im = im.convert("RGBA")
    flat = Image.new("RGB", im.size, "white")
    flat.paste(im, mask=im.split()[3])
    w = cfg["width"]
    if cfg.get("height"):
        h = cfg["height"]
        flat.thumbnail((w, h), Image.LANCZOS)
        canvas = Image.new("RGB", (w, h), "white")
        canvas.paste(flat, ((w - flat.width) // 2, (h - flat.height) // 2))
        return canvas
    return flat.resize((w, max(1, round(flat.height * w / flat.width))), Image.LANCZOS)


def export(master_dir, out_dir, channels, cfg_all, allow_gif=False):
    out_dir = Path(out_dir)
    files, skipped = [], []
    masters = sorted(p for p in Path(master_dir).iterdir() if p.suffix.lower() in MASTER_EXT)
    for ch in channels:
        cfg = cfg_all[ch]
        fmt = cfg["formats"][0]
        if fmt == "mp4":
            skipped.append({"channel": ch, "reason": "mp4 출력은 ffmpeg 필요 — 설치 필요"})
            continue
        d = out_dir / ch
        d.mkdir(parents=True, exist_ok=True)
        for p in masters:
            name, anim = safe_name(p.stem), _animated(p)
            motion = cfg.get("motion", "none")
            if anim and p.suffix.lower() == ".gif" and not allow_gif:
                skipped.append({"channel": ch, "file": p.name, "reason": "GIF 마스터는 --allow-gif 없이는 쓰지 않음"})
                continue
            if anim and "webp" in motion and p.suffix.lower() == ".webp":
                shutil.copyfile(p, d / f"{name}.webp")
                files.append({"channel": ch, "file": f"{ch}/{name}.webp", "animated": True})
                skipped.append({"channel": ch, "file": p.name, "reason": "같은 구간 MP4 폴백은 ffmpeg 필요 — 설치 필요"})
                continue
            if anim:
                skipped.append({"channel": ch, "file": p.name,
                                "reason": f"이 채널은 움직임 '{motion}' — 첫 프레임 정지 컷만 냄"})
            with Image.open(p) as im:
                im.seek(0)
                out = _still(im.copy(), cfg)
            dst = d / f"{name}.{fmt}"
            if fmt == "jpg":
                out.save(dst, "JPEG", quality=90, optimize=True)
            elif fmt == "webp":
                out.save(dst, "WEBP", quality=80, method=6)
            else:
                out.save(dst, "PNG", optimize=True)
            files.append({"channel": ch, "file": f"{ch}/{dst.name}", "animated": False})
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "manifest.json").write_text(json.dumps({"files": files, "skipped": skipped}, ensure_ascii=False, indent=1), encoding="utf-8")
    return files, skipped


def check(out_dir, cfg_all, open_questions=None):
    """디스크의 파일을 다시 열어 폭·높이·형식·바이트를 재고 한도 대비 %를 적는다."""
    out_dir = Path(out_dir)
    man = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
    rows, violations = [], []
    for m in man["files"]:
        cfg, p, prob = cfg_all[m["channel"]], out_dir / m["file"], []
        if not p.is_file():
            violations.append({"file": m["file"], "problem": "파일 없음"})
            continue
        with Image.open(p) as im:
            w, h = im.size
            fmt = FMT.get(im.format, str(im.format).lower())
            frames = getattr(im, "n_frames", 1)
        size = p.stat().st_size
        limit = int(cfg["max_mb"] * 1024 * 1024) if cfg.get("max_mb") else None
        if fmt not in cfg["formats"]:
            prob.append(f"형식 {fmt} 불가(허용 {cfg['formats']})")
        if w != cfg["width"]:
            prob.append(f"폭 {w} != {cfg['width']}")
        if cfg.get("height") and h != cfg["height"]:
            prob.append(f"높이 {h} != {cfg['height']}")
        if limit and size > limit:
            prob.append(f"용량 {size}B > 한도 {limit}B")
        if fmt == "webp" and max(w, h) > WEBP_MAX_SIDE:
            prob.append(f"WebP 한 변 {max(w, h)} > {WEBP_MAX_SIDE}")
        if frames > 1 and "webp" not in cfg.get("motion", "none"):
            prob.append("움직임을 못 쓰는 채널에 애니메이션 파일")
        if not re.fullmatch(r"[a-z0-9_.-]+", p.name):
            prob.append("파일명이 영문 소문자가 아님")
        rows.append({"channel": m["channel"], "file": m["file"], "width": w, "height": h, "format": fmt, "frames": frames,
                     "bytes": size, "limit_bytes": limit, "pct_of_limit": round(100.0 * size / limit, 3) if limit else None,
                     "channel_verified": cfg.get("verified", False), "ok": not prob, "problems": prob})
        violations += [{"file": m["file"], "problem": x} for x in prob]
    report = {"files": rows, "violations": violations, "skipped": man.get("skipped", []),
              "open_questions": open_questions if open_questions is not None else []}
    (out_dir / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description="상세페이지 컷 채널별 내보내기 + 규격 검증")
    ap.add_argument("--master")
    ap.add_argument("--out", required=True)
    ap.add_argument("--channels", default="")
    ap.add_argument("--config")
    ap.add_argument("--check", action="store_true", help="내보내지 않고 다시 재기만")
    ap.add_argument("--allow-gif", action="store_true")
    a = ap.parse_args(argv)
    cfg = load_channels(a.config)
    prev = None
    if a.check:
        old = Path(a.out) / "report.json"
        prev = json.loads(old.read_text(encoding="utf-8")).get("open_questions") if old.is_file() else None
    else:
        if not a.master or not a.channels:
            ap.error("--master 와 --channels 가 필요하다(또는 --check)")
        unknown = [c for c in a.channels.split(",") if c not in cfg]
        if unknown:
            ap.error(f"모르는 채널: {unknown}")
        export(a.master, a.out, a.channels.split(","), cfg, a.allow_gif)
    rep = check(a.out, cfg, prev)
    for r in rep["files"]:
        pct = f"{r['pct_of_limit']}%" if r["pct_of_limit"] is not None else "-"
        print(f"{'OK ' if r['ok'] else 'BAD'} {r['file']:<44} {r['width']}x{r['height']} {r['format']} {r['bytes']}B 한도대비 {pct}")
    for s in rep["skipped"]:
        print("SKIP", json.dumps(s, ensure_ascii=False))
    print(f"파일 {len(rep['files'])}개, 위반 {len(rep['violations'])}건")
    return 1 if rep["violations"] else 0


if __name__ == "__main__":
    sys.exit(main())
