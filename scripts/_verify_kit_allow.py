# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from p1_material_bank import QUESTION_KIT_ALLOW, material_ids_for_question

print("allow", len(QUESTION_KIT_ALLOW))
pairs = [
    ("Name", "Is it easy for you to remember people's names?"),
    ("Opportunities", "Should people try as many different things as they can?"),
    ("Travelling", "Do you often ride a bicycle?"),
    ("Shoes", "Have you ever bought shoes online?"),
]
for te, q in pairs:
    print(te, "→", material_ids_for_question(te, q))
