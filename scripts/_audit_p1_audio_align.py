# -*- coding: utf-8 -*-
"""Audit P1 question text vs prebuilt audio mapping."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "sources/kouyulianxi/p1-data.js"
MANIFEST = ROOT / "sources/kouyulianxi/audio/manifest.js"
AUDIO = ROOT / "sources/kouyulianxi"


def text_key(q: str) -> str:
    t = re.sub(r"[^a-z0-9]+", "", (q or "").lower())
    return "q:" + t


def load_manifest() -> dict[str, str]:
    raw = MANIFEST.read_text(encoding="utf-8")
    m = re.search(r"const P1_AUDIO_MANIFEST\s*=\s*(\{[\s\S]*\});?\s*$", raw)
    if not m:
        # strip trailing
        m = re.search(r"=\s*(\{[\s\S]*\})", raw)
    obj = json.loads(m.group(1).rstrip().rstrip(";"))
    return obj


def load_questions() -> list[dict]:
    text = DATA.read_text(encoding="utf-8")
    # categories with id + questions[].id/q/title
    cats = []
    for cm in re.finditer(
        r'"id"\s*:\s*"([^"]+)"\s*,\s*"name"\s*:\s*"([^"]*)"[\s\S]*?"questions"\s*:\s*\[',
        text,
    ):
        cats.append({"id": cm.group(1), "name": cm.group(2), "start": cm.end()})
    # naive: extract all question blocks with nearby category by scanning
    # Better: parse with a lightweight walk
    out = []
    # Find each category object roughly
    for m in re.finditer(
        r'\{\s*"id"\s*:\s*"([^"]+)"\s*,\s*"name"\s*:\s*"([^"]*)"[\s\S]*?"questions"\s*:\s*\[([\s\S]*?)\]\s*(?:,\s*"tip"|\}|\])',
        text,
    ):
        cid, cname, qblock = m.group(1), m.group(2), m.group(3)
        # skip non-category if id looks wrong
        qs = []
        for qm in re.finditer(
            r'\{\s*"id"\s*:\s*(\d+)[\s\S]*?"(?:q|title)"\s*:\s*"((?:\\.|[^"\\])*)"',
            qblock,
        ):
            qid = int(qm.group(1))
            # prefer field named "q"
            pass
        # more reliable: for each question object extract id and q
        for qm in re.finditer(r'\{\s*"id"\s*:\s*(\d+)([\s\S]*?)(?=\{\s*"id"\s*:\s*\d+|$)', qblock):
            qid = int(qm.group(1))
            body = qm.group(2)
            qq = re.search(r'"q"\s*:\s*"((?:\\.|[^"\\])*)"', body)
            if not qq:
                continue
            qtext = bytes(qq.group(1), "utf-8").decode("unicode_escape")
            qs.append({"id": qid, "q": qtext})
        if qs:
            out.append({"id": cid, "name": cname, "questions": qs})
    return out


def main() -> None:
    # Use node-like extraction via regex on p1-data for "q" under categories
    text = DATA.read_text(encoding="utf-8")
    # Extract category id then questions until next category-level id after questions array is hard.
    # Simpler: run JS via node if available.
    import subprocess

    js = r"""
const fs=require('fs');
const vm=require('vm');
const code=fs.readFileSync('sources/kouyulianxi/p1-data.js','utf8');
const sandbox={console};
vm.createContext(sandbox);
vm.runInContext(code+'\nthis.P1_DATA=typeof P1_DATA!=="undefined"?P1_DATA:P1_DATA;', sandbox);
// file may use const P1_DATA
"""
    # Read as text and eval with Function after rewriting
    code = text
    # find assignment
    if "const P1_DATA" in code:
        code = code.replace("const P1_DATA", "var P1_DATA", 1)
    elif "var P1_DATA" not in code and "P1_DATA =" in code:
        pass
    script = (
        code
        + "\n;const cats=(P1_DATA.categories||P1_DATA.topics||[]);"
        + "const out=[]; for (const c of cats){ for (const q of (c.questions||[])){"
        + "out.push({catId:c.id,catName:c.name||c.titleZh||'',qId:q.id,q:q.q||q.title||''}); } }"
        + "console.log(JSON.stringify(out));"
    )
    Path("_tmp_p1_qs_extract.js").write_text(script, encoding="utf-8")
    raw = subprocess.check_output(["node", "_tmp_p1_qs_extract.js"], cwd=str(ROOT))
    questions = json.loads(raw.decode("utf-8"))
    manifest = load_manifest()

    by_path_texts = defaultdict(list)
    for k, v in manifest.items():
        if k.startswith("q:"):
            by_path_texts[v].append(k)

    mismatches = []
    missing_file = []
    text_hit = 0
    id_hit = 0
    fallback = 0
    for item in questions:
        cat, qid, q = item["catId"], item["qId"], item["q"]
        tk = text_key(q)
        idk = f"{cat}:{qid}"
        rel = None
        via = None
        if tk in manifest:
            rel = manifest[tk]
            via = "text"
            text_hit += 1
        elif idk in manifest:
            rel = manifest[idk]
            via = "id"
            id_hit += 1
        else:
            rel = f"audio/{cat}/{qid}.mp3"
            via = "fallback"
            fallback += 1
        path = AUDIO / rel
        if not path.exists():
            missing_file.append((cat, qid, q, rel, via))
            continue
        # If resolved via id/fallback, check whether file's text keys match current q
        if via != "text":
            expected = by_path_texts.get(rel) or []
            cur = tk
            if expected and cur not in expected:
                # also allow if no text keys (id-only file)
                sample = expected[0][2:60] if expected else ""
                mismatches.append(
                    {
                        "cat": cat,
                        "qid": qid,
                        "q": q,
                        "via": via,
                        "file": rel,
                        "file_text_keys": expected[:3],
                        "current_text_key": cur,
                    }
                )
        else:
            # text hit but also verify id mapping conflict
            id_rel = manifest.get(idk)
            if id_rel and id_rel != rel:
                mismatches.append(
                    {
                        "cat": cat,
                        "qid": qid,
                        "q": q,
                        "via": "text_vs_id_conflict",
                        "file": rel,
                        "id_file": id_rel,
                        "file_text_keys": by_path_texts.get(rel, [])[:2],
                        "current_text_key": tk,
                    }
                )

    print(f"questions={len(questions)} text_hit={text_hit} id_hit={id_hit} fallback={fallback}")
    print(f"missing_file={len(missing_file)} mismatches={len(mismatches)}")
    print("\n=== MISSING FILE (first 30) ===")
    for row in missing_file[:30]:
        print(f"  [{row[4]}] {row[0]}:{row[1]} -> {row[3]} | {row[2][:80]}")
    print("\n=== MISMATCH (first 40) ===")
    for row in mismatches[:40]:
        print(
            f"  [{row['via']}] {row['cat']}:{row['qid']} file={row['file']}\n"
            f"    Q: {row['q'][:100]}\n"
            f"    keys: {row.get('file_text_keys')}"
        )
    # also: text_hit where file exists but audio was built for different wording? can't know without ASR
    Path("_p1_audio_align_audit.json").write_text(
        json.dumps(
            {
                "counts": {
                    "questions": len(questions),
                    "text_hit": text_hit,
                    "id_hit": id_hit,
                    "fallback": fallback,
                    "missing_file": len(missing_file),
                    "mismatches": len(mismatches),
                },
                "missing_file": [
                    {"cat": a, "qid": b, "q": c, "file": d, "via": e}
                    for a, b, c, d, e in missing_file
                ],
                "mismatches": mismatches,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
