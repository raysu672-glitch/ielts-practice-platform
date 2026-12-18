# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
bank_path = ROOT / "scripts" / "p1_material_bank.py"
bank = bank_path.read_text(encoding="utf-8")
snip = (ROOT / "_p1_kit_allow_tongzhuo_snippet.py").read_text(encoding="utf-8")
marker = "\n}\n\n\ndef effective_topics"
if marker not in bank:
    raise SystemExit("marker not found")
if "AUTO: Tongzhuo 2026.9-12 curated QUESTION_KIT_ALLOW" in bank:
    # already merged once — strip previous auto block roughly
    start = bank.index("    # ===== AUTO: Tongzhuo 2026.9-12 curated QUESTION_KIT_ALLOW =====")
    end = bank.index(marker)
    bank = bank[:start] + bank[end:]
bank2 = bank.replace(marker, "\n" + snip + marker, 1)
bank_path.write_text(bank2, encoding="utf-8")
print("merged ok")
