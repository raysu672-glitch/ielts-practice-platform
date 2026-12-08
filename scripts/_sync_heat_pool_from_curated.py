# -*- coding: utf-8 -*-
"""Replace POOL dict in _build_p1_heat_2026_9_12.py with Tongzhuo curated questions."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURATED = json.loads((ROOT / "_p1_curated_questions.json").read_text(encoding="utf-8"))
BUILD = ROOT / "scripts" / "_build_p1_heat_2026_9_12.py"


def main() -> None:
    text = BUILD.read_text(encoding="utf-8")
    lines = ["POOL: dict[str, list[str]] = {"]
    for te, meta in CURATED.items():
        lines.append(f'    "{te}": [')
        for q in meta["qs"]:
            q_esc = q.replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'        "{q_esc}",')
        lines.append("    ],")
    lines.append("}")
    new_pool = "\n".join(lines)
    m = re.search(r"^POOL: dict\[str, list\[str\]\] = \{.*?\n\}\n", text, re.M | re.S)
    if not m:
        raise SystemExit("POOL block not found")
    BUILD.write_text(text[: m.start()] + new_pool + "\n" + text[m.end() :], encoding="utf-8")
    print(f"updated POOL topics={len(CURATED)} qs={sum(len(v['qs']) for v in CURATED.values())}")


if __name__ == "__main__":
    main()
