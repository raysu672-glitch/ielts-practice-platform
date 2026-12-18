# -*- coding: utf-8 -*-
"""把 p2_cue_materials.CUE_MATERIALS 合并进 p2-data.js / p2_heat_questions.py。"""
from __future__ import annotations

import json
import pprint
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from p2_cue_materials import CUE_MATERIALS  # noqa: E402
from p2_heat_questions import QUESTIONS  # noqa: E402

P2_PATH = ROOT / "sources" / "kouyulianxi" / "p2-data.js"
HEAT_PATH = ROOT / "scripts" / "p2_heat_questions.py"


def extract_questions(text: str) -> list[dict]:
    i = text.find("questions:")
    j = text.find("[", i)
    depth = 0
    for k in range(j, len(text)):
        if text[k] == "[":
            depth += 1
        elif text[k] == "]":
            depth -= 1
            if depth == 0:
                return json.loads(text[j : k + 1])
    raise SystemExit("questions not found")


def extract_materials_js(text: str) -> str:
    m = re.search(r"\bmaterials\s*:\s*\[", text)
    if not m:
        raise SystemExit("materials array not found")
    start = m.start()
    i = m.end() - 1
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "[":
            depth += 1
        elif text[j] == "]":
            depth -= 1
            if depth == 0:
                end = j + 1
                if end < len(text) and text[end] == ",":
                    end += 1
                return text[start:end]
    raise SystemExit("unclosed materials")


def word_count(s: str) -> int:
    return len((s or "").split())


def merge_question(q: dict, patch: dict) -> dict:
    out = dict(q)
    for k, v in patch.items():
        out[k] = v
    # 有本题素材时，不再依赖旧素材挂载
    out.pop("applyMaterialAngle", None)
    out.pop("materialHintById", None)
    out["materialHint"] = (
        "本题按题卡小问编写，直接背 cueSteps；不套用旧九套故事。"
    )
    if word_count(out.get("sampleEn", "")) < 120:
        raise SystemExit(f"{out.get('title')} sampleEn too short")
    cues = out.get("cuePoints") or []
    steps = out.get("cueSteps") or []
    if cues and steps and len(steps) < len(cues) - 1:
        raise SystemExit(f"{out.get('title')} cueSteps fewer than cues")
    return out


def write_heat(questions: list[dict]) -> None:
    header = '''# -*- coding: utf-8 -*-
"""Embedded P2 heat-list question definitions (56) — cue-first materials where present."""

QUESTIONS = '''
    HEAT_PATH.write_text(
        header + pprint.pformat(questions, width=100, sort_dicts=False) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    text = P2_PATH.read_text(encoding="utf-8")
    materials_js = extract_materials_js(text)
    # 以 heat 为底，合并 cue 素材；再写回两边
    by_title = {q["title"]: dict(q) for q in QUESTIONS}
    # 保留 p2 里已有但 heat 没有的字段（若有）
    for q in extract_questions(text):
        t = q["title"]
        if t not in by_title:
            by_title[t] = dict(q)
        else:
            # 保留 cueSteps 若 heat 尚未写入
            if q.get("cueSteps") and not by_title[t].get("cueSteps"):
                by_title[t]["cueSteps"] = q["cueSteps"]

    merged = 0
    for title, patch in CUE_MATERIALS.items():
        if title not in by_title:
            raise SystemExit(f"title missing in heat: {title}")
        by_title[title] = merge_question(by_title[title], patch)
        merged += 1

    # 保持原热度顺序
    order = [q["title"] for q in QUESTIONS]
    questions = [by_title[t] for t in order]

    write_heat(questions)

    meta = "// P2 data - cue-first materials (旧 materials 仅备份) + 56 题\n"
    q_json = json.dumps(questions, ensure_ascii=False, indent=2)
    q_indented = "\n".join(("  " + line if line else line) for line in q_json.splitlines())
    out = (
        meta
        + "const P2_DATA = {\n"
        + "  "
        + materials_js.strip()
        + "\n"
        + "  questions: "
        + q_indented.lstrip()
        + "\n};\n"
    )
    P2_PATH.write_text(out, encoding="utf-8")
    print(f"merged cue materials: {merged}/{len(CUE_MATERIALS)}")
    print(f"wrote {HEAT_PATH}")
    print(f"wrote {P2_PATH}")


if __name__ == "__main__":
    main()
