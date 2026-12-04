# -*- coding: utf-8 -*-
"""Strip teacher-meta / AI-fluff from student-facing speaking copy (P1 kit hints)."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P1 = ROOT / "sources" / "kouyulianxi" / "p1-data.js"
INDEX = ROOT / "sources" / "kouyulianxi" / "index.html"

FLUFF_PATTERNS = [
    re.compile(r"PDF地点[:：][^；;。]*[；;。]?", re.I),
    re.compile(r"万能句[^；;。]*[；;。]?"),
    re.compile(r"换素材=换一套生活细节；?"),
    re.compile(r"四步名称不变，只换步骤下面的料。?"),
    re.compile(r"素材库对齐课堂[^；;。]*[；;。]?"),
    re.compile(r"按五大题型原步骤填槽；?"),
    re.compile(r"先扣题再套料；?"),
    re.compile(r"同题可切换、同素材可串多题"),
    re.compile(r"同一辆黄自行车也可挂到[^。]*。?"),
    re.compile(r"：?PDF[^；;。]*[；;。]?"),
]


def clean_text(s: str) -> str:
    if not isinstance(s, str) or not s:
        return s
    out = s
    for p in FLUFF_PATTERNS:
        out = p.sub("", out)
    out = re.sub(r"[；;]{2,}", "；", out)
    out = re.sub(r"^[\s；;：:]+|[\s；;]+$", "", out)
    out = re.sub(r"\s{2,}", " ", out).strip()
    # drop trailing orphan punctuation
    out = out.strip("；;，, ")
    return out


def walk(obj, keys=("kitHint", "kitSummary", "material", "note")):
    n = 0
    if isinstance(obj, dict):
        for k, v in list(obj.items()):
            if k in keys and isinstance(v, str):
                nv = clean_text(v)
                if nv != v:
                    obj[k] = nv
                    n += 1
            else:
                n += walk(v, keys)
    elif isinstance(obj, list):
        for x in obj:
            n += walk(x, keys)
    return n


def main() -> None:
    text = P1.read_text(encoding="utf-8")
    m = re.search(r"const\s+P1_DATA\s*=\s*", text)
    if not m:
        raise SystemExit("P1_DATA not found")
    # find matching }; for assignment - use json after extracting object
    start = m.end()
    # file typically ends with }; and window assign
    end_m = re.search(r"\n\};\s*\n", text[start:])
    if not end_m:
        raise SystemExit("P1_DATA end not found")
    json_start = start
    json_end = start + end_m.start() + 1  # include }
    blob = text[json_start:json_end]
    # P1 may use JS trailing commas / unquoted - try json first
    try:
        data = json.loads(blob)
    except json.JSONDecodeError:
        # fallback: regex clean in place for known fields
        changed = 0

        def repl(mm: re.Match) -> str:
            nonlocal changed
            key, val = mm.group(1), mm.group(2)
            nv = clean_text(val)
            if nv != val:
                changed += 1
            return f'"{key}": "{nv}"'

        new_text, _ = re.subn(
            r'"(kitHint|kitSummary|material|note)":\s*"((?:\\.|[^"\\])*)"',
            repl,
            text,
        )
        # also bump cache in index for p1
        idx = INDEX.read_text(encoding="utf-8")
        idx = re.sub(r"p1-data\.js\?v=[^\"]+", "p1-data.js?v=20261204slim", idx)
        idx = re.sub(r"app\.js\?v=[^\"]+", "app.js?v=20261204slim", idx)
        INDEX.write_text(idx, encoding="utf-8")
        if changed:
            P1.write_text(new_text, encoding="utf-8")
        print(f"p1 regex cleaned fields={changed}")
        return

    n = walk(data)
    new_blob = json.dumps(data, ensure_ascii=False, indent=2)
    text = text[:json_start] + new_blob + text[json_end:]
    P1.write_text(text, encoding="utf-8")
    idx = INDEX.read_text(encoding="utf-8")
    idx = re.sub(r"p1-data\.js\?v=[^\"]+", "p1-data.js?v=20261204slim", idx)
    INDEX.write_text(idx, encoding="utf-8")
    print(f"p1 json cleaned fields={n}")


if __name__ == "__main__":
    main()
