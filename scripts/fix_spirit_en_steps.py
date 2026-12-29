# -*- coding: utf-8 -*-
"""Attach enSteps (4 English lines) to spirit bank; rewrite anchors JS via rebuild."""
from __future__ import annotations

import pprint
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "scripts" / "p2_spirit_bank.py"

# 与中文记忆四步一一对应的英文小句（来自口说段拆分）
EN_STEPS = {1: ['I really like it.',
     "Whenever I'm there, I feel relaxed, and I can forget about my usual stress for a while. I don't have "
     'to rush, and my mind feels clearer than it does on a normal day.',
     'When I leave, I already want to go again, because that easy feeling stays with me for a bit. Even on a '
     'busy day, just thinking about it can put me in a better mood and make me smile.',
     "That's why I enjoy it, and that's why I'd like to go back."],
 2: ["I really admire him/her, and I'm grateful for what he/she did for me.",
     'When I think about this person, I feel I was lucky to meet him/her, not just because of one moment, '
     'but because of the way he/she treats people. He/she is always patient and kind, even when things get '
     'difficult.',
     'I still look up to him/her, and I often remember the things I learned from this person. Sometimes I '
     'try to follow that example in my own life.',
     "That's how I feel about him/her."],
 3: ["I'm happy with the result. It felt worth it.",
     "I used to worry about it a lot, and I wasn't sure it would work out. There were times when I wondered "
     'if I should just give up.',
     "Now I feel more settled, and I don't regret the time I spent on it. Looking at where things are today, "
     'I can finally relax and enjoy the outcome.',
     "When I look back, I can see it was the right thing to do. That's how I feel about it."],
 4: ['At the time I felt quite frustrated, and a bit helpless.',
     "I kept thinking I should be able to handle it, but I just couldn't, and that made me more anxious. The "
     'more I tried, the more nervous I became.',
     "I didn't know how long it would take, so I just wanted the situation to be over. It was hard to focus "
     'on anything else at that point.',
     "Later I felt a bit better, but I still remember how stuck I was. That's how I felt about it."],
 5: ["I'm often bored, and I wouldn't really want to do this again.",
     "I keep looking at the time, and it feels like it's going on forever, even when it isn't actually that "
     'long. Nothing really holds my attention, so my mind keeps wandering.',
     "I start thinking about other things I'd rather do, and I just want it to be over. I'd much rather be "
     'somewhere I can actually enjoy myself.',
     "Afterwards I usually feel it wasn't worth my time. That's why I don't really like it."],
 6: ['I think this law is useful.',
     "It's not always convenient, and some people may find it hard at first, but I still think it matters. "
     "Without a clear rule, many people simply wouldn't change their habits.",
     "If more people followed it, things could be a bit better organised, though I don't think it would "
     'solve everything overnight. Over time, small changes could add up to something useful.',
     "Even so, I still think we need this kind of rule. That's how I feel about this law."],
 7: ['I think so because this is how he/she usually is, not just once.',
     "You can see it in the way he/she does things, and it doesn't feel like a show for other people. It "
     'comes across as something completely natural, even in small everyday situations.',
     "Over time, that same quality keeps showing up, so it isn't a lucky moment. I didn't come to this idea "
     'after only one day. Other people who know him/her would probably say the same.',
     "That's why I think he/she is like that."],
 8: ['I would go with this because it actually fits the situation, and it would be useful, not just '
     'something that looks good at first.',
     "I also think it matters in the long run, so it wouldn't be forgotten after a short time. The value "
     'should still be there months or even years later.',
     'When I compare it with other options, this one still makes more sense to me. Other choices have good '
     'points, but none of them feels as right as this one.',
     "That's why I would choose it."]}

VARIANT_EN = {('4', '不想住的那家（86 词，约 30–40 秒）'): ["I wouldn't like to live there because it doesn't feel comfortable for "
                                   'daily life.',
                                   "A short visit is fine, but if I stayed there, I don't think I could "
                                   "really relax or get things done in my own way. I'd probably miss my "
                                   'usual routine quite quickly.',
                                   "I'd keep feeling it wasn't quite right for me, even after a few days. "
                                   'Small things that seem fine at first would start to bother me.',
                                   "That's why I like to visit, but I wouldn't like to live there."],
 ('7', '嘈杂地（84 词，约 30–40 秒）'): ["I think it's noisy because the sound is almost always there, not just for a "
                                'moment.',
                                "You can hear people and traffic, and it's hard to ignore, even if you try "
                                'to focus on something else. Sometimes I have to raise my voice to talk to '
                                'someone.',
                                "The noise doesn't really stop, so the place never feels quiet. After a "
                                'while, that is the first thing you notice. Staying too long can make me '
                                'feel tired.',
                                "That's why I feel it's a noisy place."],
 ('8', '8B'): ['I think they do it because it means something to them, and it fits that situation or that '
               'occasion.',
               "It isn't just a random choice; people have a reason to care about it. There is usually "
               'something behind it that connects with their own lives or values.',
               "When you look at it that way, it feels natural that they would do this, and it isn't hard to "
               'understand. In the same position, I think many people would feel the same way.',
               "That's why people care about it."]}

GAIN_EN = [
    "After that, I felt I could handle this kind of thing a bit better.",
    "I became more careful, and I also learned to deal with it instead of just getting stuck.",
    "That's what I got from this experience.",
]
GAIN_ZH = [
    "之后觉得这类事更能应付一点",
    "更仔细，也学会先处理而不是卡住",
    "这就是我从这件事里得到的",
]


def main() -> None:
    import importlib.util

    spec = importlib.util.spec_from_file_location("sb", BANK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    bank = mod.SPIRIT_BANK

    for cat in bank["categories"]:
        num = cat.get("num")
        if cat["id"] == "spirit-gain":
            cat["zhSteps"] = GAIN_ZH
            cat["enSteps"] = GAIN_EN
            cat["en"] = " ".join(GAIN_EN)
            continue
        if num in EN_STEPS:
            cat["enSteps"] = EN_STEPS[num]
            cat["en"] = " ".join(EN_STEPS[num])
        for var in cat.get("variants") or []:
            key = None
            if var.get("id") == "8B":
                key = ("8", "8B")
            elif var.get("id") == "8A":
                key = None  # same as main
                var["enSteps"] = EN_STEPS[8]
                var["en"] = " ".join(EN_STEPS[8])
                continue
            else:
                key = (str(num), var.get("title") or "")
            if key and key in VARIANT_EN:
                var["enSteps"] = VARIANT_EN[key]
                var["en"] = " ".join(VARIANT_EN[key])

    text = (
        "# -*- coding: utf-8 -*-\n"
        '"""P2 精神层面补充（含中英四步 enSteps）"""\n'
        "from __future__ import annotations\n\n"
        "SPIRIT_BANK = "
        + pprint.pformat(bank, width=110, sort_dicts=False)
        + "\n"
    )
    BANK.write_text(text, encoding="utf-8")
    print("ok spirit enSteps attached")


if __name__ == "__main__":
    main()
