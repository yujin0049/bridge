"""spec 로드·문자열 노드 순회·source 어휘 (002 4-3절, 003 5-3절과 같은 어휘)."""
import json
from pathlib import Path

SOURCE_PREFIXES = ("input:", "intake:", "profile:", "asset:", "user:", "legal:")
CONTENT_KEYS = ("slides", "sections", "content", "fields", "image_slots")
# 글이 아니라 구조를 가리키는 키. 여기 없는 키의 문자열은 전부 {"text","source"} 노드여야 한다.
STRUCT_KEYS = {"id", "layout", "accent", "no", "component", "type", "slot", "path", "source", "file"}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_spec(path):
    path = Path(path).resolve()
    spec = load_json(path)
    spec["_dir"] = str(path.parent)
    return spec


def _walk(node, where, nodes, bare):
    if isinstance(node, dict):
        if "text" in node:
            nodes.append((where, node))
            return
        for k, v in node.items():
            if isinstance(v, str):
                if k not in STRUCT_KEYS:
                    bare.append((f"{where}.{k}", v))
            else:
                _walk(v, f"{where}.{k}", nodes, bare)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            if isinstance(v, str):
                bare.append((f"{where}[{i}]", v))
            else:
                _walk(v, f"{where}[{i}]", nodes, bare)


def scan(spec):
    """(text 노드 목록, source 없이 놓인 맨 문자열 목록)."""
    nodes, bare = [], []
    for k in CONTENT_KEYS:
        if k in spec:
            _walk(spec[k], k, nodes, bare)
    return nodes, bare


def texts(spec):
    return [(w, n["text"]) for w, n in scan(spec)[0] if isinstance(n.get("text"), str)]


def _flatten(v, out):
    if isinstance(v, dict):
        for x in v.values():
            _flatten(x, out)
    elif isinstance(v, list):
        for x in v:
            _flatten(x, out)
    elif v is not None:
        out.append(str(v))


def input_text(spec):
    """spec.inputs 파일들의 글 전체. 수치·문장이 원본에 있는지 대조하는 기준."""
    parts = []
    for name in spec.get("inputs", []):
        p = Path(spec["_dir"]) / name
        if not p.is_file():
            continue
        if p.suffix == ".json":
            _flatten(load_json(p), parts)
        else:
            parts.append(p.read_text(encoding="utf-8"))
    return "\n".join(parts)


def squash(s):
    return "".join(str(s).split())
