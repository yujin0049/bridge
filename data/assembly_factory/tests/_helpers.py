"""테스트 공용 도우미. 더미 spec을 고쳐 임시 폴더에서 파이프라인을 돌린다(저장소 out/을 건드리지 않는다)."""
import json
import sys
import tempfile
from pathlib import Path

TOP = Path(__file__).resolve().parent.parent
if str(TOP) not in sys.path:
    sys.path.insert(0, str(TOP))
FIX = TOP / "tests" / "fixtures" / "mini_deck"


def write_job(mutate=None):
    spec = json.loads((FIX / "spec.json").read_text(encoding="utf-8"))
    if mutate:
        mutate(spec)
    tmp = Path(tempfile.mkdtemp(prefix="af_test_"))
    (tmp / "manuscript.md").write_text((FIX / "manuscript.md").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp / "spec.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    return tmp, spec


def run_job(mutate=None):
    from factory import build
    tmp, spec = write_job(mutate)
    rep = build.run(tmp / "spec.json", out_root=tmp / "out")
    return rep, tmp / "out" / spec["job_id"]


def artifacts(out_dir):
    if not out_dir.is_dir():
        return []
    return sorted(p.name for p in out_dir.iterdir() if p.suffix in (".pdf", ".html", ".png"))


def result_of(rep, rule_id):
    return [c["result"] for c in rep["checks"] if c["id"] == rule_id]
