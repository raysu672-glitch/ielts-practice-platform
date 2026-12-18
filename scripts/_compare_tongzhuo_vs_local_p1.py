# -*- coding: utf-8 -*-
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def norm(s: str) -> str:
    s = (s or "").lower().strip().rstrip("?")
    return re.sub(r"[^a-z0-9]+", "", s)


def load_p1() -> dict[str, list[dict]]:
    text = (ROOT / "sources/kouyulianxi/p1-data.js").read_text(encoding="utf-8")
    brace = text.find("{", text.find("const P1_DATA ="))
    depth = 0
    end = brace
    for i, ch in enumerate(text[brace:], brace):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    data = json.loads(text[brace:end])
    local: dict[str, list[dict]] = {}
    for cat in data["categories"]:
        for q in cat["questions"]:
            te = q.get("topicEn") or ""
            local.setdefault(te, []).append(
                {
                    "q": q.get("q"),
                    "ok": q.get("sampleOk"),
                    "kit": q.get("kitId"),
                    "cat": cat["id"],
                }
            )
    return local


def main() -> None:
    local = load_p1()
    inv = json.loads((ROOT / "_tongzhuo_p1_inventory_2026_9_12.json").read_text(encoding="utf-8"))

    print("=== Opportunities local ===")
    for x in local.get("Opportunities", []):
        print(f"  [{x['cat']}] ok={x['ok']} kit={x['kit']} | {x['q']}")

    print("\n=== Gaps (skip full OK) ===")
    rows = []
    for _name, meta in inv["topics"].items():
        can = meta["canonical"]
        tz_qs = meta["questions"]
        loc_qs = [x["q"] for x in local.get(can, [])]
        tz_set = {norm(q) for q in tz_qs}
        loc_set = {norm(q) for q in loc_qs}
        only_tz = [q for q in tz_qs if norm(q) not in loc_set]
        only_loc = [q for q in loc_qs if norm(q) not in tz_set]
        inter = len(tz_set & loc_set)
        # For evergreen huge pools, local usually keeps 3-6 curated; treat as partial by design
        rows.append((can, len(tz_qs), len(loc_qs), inter, only_tz, only_loc, meta.get("newFlag")))

    rows.sort(key=lambda r: (len(r[4]) == 0 and len(r[5]) == 0, r[3] / max(1, r[1]), -len(r[4])))
    mismatch = []
    for can, nt, nl, inter, only_tz, only_loc, flag in rows:
        if not only_tz and not only_loc:
            continue
        if inter == 0:
            status = "MISMATCH"
        else:
            status = "PARTIAL"
        # Highlight new-season topics where local misses Tongzhuo core qs
        mark = " *" if flag == 238 else ""
        print(f"{status:8}{mark} {can}: tz={nt} local={nl} overlap={inter}")
        for q in only_tz[:4]:
            print(f"    +tz {q}")
        for q in only_loc[:4]:
            print(f"    -loc {q}")
        if inter == 0 or (flag == 238 and only_tz):
            mismatch.append(can)

    print("\nPriority newFlag=238 with missing Tongzhuo qs:", ", ".join(mismatch) or "(none)")


if __name__ == "__main__":
    main()
