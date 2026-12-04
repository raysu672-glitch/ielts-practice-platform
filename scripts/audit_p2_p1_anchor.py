# -*- coding: utf-8 -*-
"""Gate for P2 demo+spirit system. Exit 1 on high failures."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from p2_demo_bank import DEMO_BANK  # noqa: E402
from p2_spirit_bank import SPIRIT_BANK  # noqa: E402

HEAT = ROOT / "scripts" / "p2_heat_questions.py"
ANCHORS_JS = ROOT / "sources" / "kouyulianxi" / "p2-anchors-data.js"


def load_questions():
    spec = importlib.util.spec_from_file_location("p2h", HEAT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return list(mod.QUESTIONS)


def main() -> int:
    questions = load_questions()
    high: list[str] = []
    if not ANCHORS_JS.exists():
        high.append("missing p2-anchors-data.js")
    bank_txt = ANCHORS_JS.read_text(encoding="utf-8") if ANCHORS_JS.exists() else ""
    if "P2_ANCHOR_BANK" not in bank_txt:
        high.append("p2-anchors-data.js missing P2_ANCHOR_BANK")
    if "精神" not in bank_txt and "spirit" not in bank_txt.lower():
        high.append("spirit bank content missing")

    title_map = DEMO_BANK["titleMap"]
    by = DEMO_BANK["byTitle"]
    spirit_nums = {c["num"] for c in SPIRIT_BANK["categories"] if c.get("num")}

    for q in questions:
        title = q["title"]
        key = title_map.get(title, title)
        if key not in by:
            high.append(f"{title}: not in DEMO_BANK")
            continue
        demo = by[key]
        cues = q.get("cuePoints") or []
        steps = q.get("cueSteps") or []
        if len(steps) != len(cues):
            high.append(f"{title}: cueSteps {len(steps)} != cues {len(cues)}")
        if len(cues) != len(demo.get("cues") or []):
            high.append(f"{title}: cuePoints not synced with demo")
        if not (q.get("directionName") or q.get("directionGroup")):
            high.append(f"{title}: missing direction")
        sn = q.get("spiritNum")
        if sn and sn not in spirit_nums:
            high.append(f"{title}: bad spiritNum {sn}")
        if not (q.get("spiritEn") or q.get("spiritZhSteps")):
            high.append(f"{title}: missing spirit")
        sample = q.get("sampleEn") or ""
        # crude dup: same 8+ word window twice
        words = sample.split()
        if len(words) > 40:
            window = " ".join(words[-12:]).lower()
            if sample.lower().count(window) > 1 and len(window) > 30:
                high.append(f"{title}: sampleEn likely repeats ending")
        for i, st in enumerate(steps):
            if st.get("coreId"):
                high.append(f"{title}[{i}] legacy coreId")
            p1 = st.get("p1Steps") or []
            if len(p1) < 1:
                high.append(f"{title}[{i}] empty p1Steps")
            for j, p in enumerate(p1):
                if not (p.get("k") and p.get("en")):
                    high.append(f"{title}[{i}] p1Steps[{j}] incomplete")

    print(
        f"questions={len(questions)} demo={len(by)} "
        f"spirit={len(SPIRIT_BANK['categories'])}"
    )
    print(f"HIGH={len(high)}")
    for x in high[:50]:
        print("HIGH:", x)
    out = ROOT / "_p2_p1_anchor_audit.md"
    out.write_text(
        "# P2 demo+spirit audit\n\n"
        + f"HIGH={len(high)}\n\n"
        + "".join(f"- {x}\n" for x in high),
        encoding="utf-8",
    )
    return 1 if high else 0


if __name__ == "__main__":
    raise SystemExit(main())
