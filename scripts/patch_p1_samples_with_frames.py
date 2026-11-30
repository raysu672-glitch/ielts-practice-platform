# -*- coding: utf-8 -*-
"""把 P1 参考答案自然地用上步骤2/3/4句型：嵌不进就跳过，禁止万能套话。"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P1 = ROOT / "sources" / "kouyulianxi" / "p1-data.js"


def load_p1() -> tuple[str, dict, int, int]:
    text = P1.read_text(encoding="utf-8")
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
    return text, json.loads(text[brace:end]), brace, end


def split_sents(sample: str) -> list[str]:
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+", (sample or "").strip()) if p.strip()]


def join_sents(sents: list[str]) -> str:
    out = []
    for s in sents:
        s = re.sub(r"\bi\b", "I", s.strip())
        if not s:
            continue
        if s[-1] not in ".!?":
            s += "."
        out.append(s[0].upper() + s[1:])
    return " ".join(out)


def strip_tail(s: str) -> str:
    return re.sub(r"[.!?]+$", "", (s or "").strip())


def lower_first(s: str) -> str:
    s = s.strip()
    if not s:
        return s
    if s.startswith(("I ", "I'm ", "I'd ", "I've ", "I'll ")):
        return s
    return s[0].lower() + s[1:]


def family(name: str, pattern: str) -> str:
    n = f"{name} {pattern}".lower()
    if "which" in n:
        return "which"
    if "whenever" in n or "as long as" in n:
        return "whenever"
    if "most days" in n or "from time to time" in n:
        return "most_days"
    if "free time" in n or "at weekends" in n or "in my free time" in n:
        return "free_time"
    if "for the reason that" in n or "句型3" in (name or "") or "since /" in n:
        return "since"
    if re.search(r"\bsince\b", n) and "business" not in n:
        return "since"
    if "1a" in n or "it is + adj" in n or "it is ______ for me" in n:
        return "it_is"
    if "1b" in n or "i find it" in n:
        return "find_it"
    if "句型2" in (name or "") or "i find this" in n:
        return "find_this"
    if "overall" in n:
        return "overall"
    if "to be honest" in n or "makes me feel" in n:
        return "honest"
    if "目的" in (name or "") or "to do" in n or "to ______" in n:
        return "to_do"
    if "main reason" in n:
        return "main_reason"
    if "rather" in n:
        return "rather"
    if "prefer" in n:
        return "prefer"
    if "what i like most" in n:
        return "like_most"
    if "cheers me up" in n or "unwind" in n:
        return "unwind"
    if "in my view" in n or "strongly believe" in n:
        return "view"
    if "after that" in n or "then /" in n:
        return "then"
    if "still remember" in n or "one example" in n or "back in those days" in n or "primary" in n:
        return "memory"
    return "skip"


FREQ_RE = re.compile(
    r"\b(every|often|usually|sometimes|weekday|weekends?|each day|most (?:days|evenings|nights|weeks)|from monday|at night|after school|in the evening)\b",
    re.I,
)
FEEL_RE = re.compile(
    r"\b(feel|feels|felt|happy|tired|busy|convenient|comfortable|stress|worth|helpful|relax|clear|safe|positive|no regret)\b",
    re.I,
)


def idx_freq(sents: list[str]) -> int | None:
    for i, s in enumerate(sents):
        if i == 0:
            continue
        if FREQ_RE.search(s):
            return i
    return None


def idx_feel(sents: list[str]) -> int:
    for i in range(len(sents) - 1, 0, -1):
        if FEEL_RE.search(sents[i]):
            return i
    return len(sents) - 1


def idx_example(sents: list[str]) -> int:
    """举例/原因：优先最长的非首非纯感受句。"""
    feel_i = idx_feel(sents)
    best, best_len = 1 if len(sents) > 1 else 0, -1
    for i, s in enumerate(sents):
        if i == 0:
            continue
        if i == feel_i and len(sents) >= 4:
            continue
        if len(s) > best_len:
            best, best_len = i, len(s)
    return best


def feel_adj(sent: str) -> str:
    m = re.search(
        r"\b(busy|tired|happy|useful|convenient|comfortable|stressed|clear|safe|practical|positive|relaxed)\b",
        sent,
        re.I,
    )
    if not m:
        return ""
    adj = m.group(1)
    return "OK" if adj.lower() == "ok" else adj


def try_which(sents: list[str]) -> tuple[list[str], bool]:
    """把举例句收成 which；从句必须接得上原意，并避免与末句感受重复。"""
    if any(", which " in s.lower() for s in sents):
        return sents, False
    ex_i = idx_example(sents)
    feel_i = idx_feel(sents)
    ex = strip_tail(sents[ex_i])
    feel = strip_tail(sents[feel_i])
    ex_l = ex.lower()
    feel_l = feel.lower()

    # 按原句内容选 which 从句（先具体场景，再学习；避免 before I study 误触）
    if re.search(r"\b(tidy|desk|storage|put .+ away|room|clean)\b", ex_l):
        clause = "which keeps my space clearer"
    elif re.search(r"\b(sneaker|shoe|walk|commute|bike|cycle)\b", ex_l):
        clause = "which I still use for walking every day"
    elif re.search(r"\b(headphone|listen|music|song)\b", ex_l):
        clause = "which helps me focus"
    elif re.search(r"\b(website|search|link|article|portal)\b", ex_l):
        clause = "which saves me time on coursework"
    elif re.search(r"\b(parent|mum|mom|dad|bought|gave)\b", ex_l):
        clause = "which I still use a lot"
    elif re.search(r"\b(library|homework|exam|classes|coursework|notes)\b", ex_l):
        clause = "which takes up most of my study time"
    elif FEEL_RE.search(feel) and feel_i != ex_i:
        core = lower_first(feel)
        core = re.sub(r"^(i feel|they feel|it feels|this feels|i'm|i am)\s+", "", core, flags=re.I)
        if len(core) <= 60 and not re.search(r"\b(happy|clear|busy)\b", core):
            clause = f"which is why {core}" if not core.startswith("i ") else f"which is why {core}"
        else:
            clause = "which is a normal part of my week"
    else:
        clause = "which is a normal part of my week"

    sents = list(sents)
    sents[ex_i] = f"{ex}, {clause}."
    # 若末句感受和 which 明显重复 busy/comfortable 等，轻轻缩短末句
    if feel_i != ex_i and feel_i == len(sents) - 1:
        if re.search(r"which (makes me feel|keeps my|helps me|saves me|I still use)", sents[ex_i], re.I):
            # 去掉末句里重复的同一形容词堆砌，保留一句短感受
            if re.match(r"^(I feel|They feel|I'm|A clear desk feels)\b", feel, re.I) and len(feel) < 80:
                # 保留，但若与 which 同词则改成更短收束
                adj = feel_adj(feel)
                if adj and adj.lower() in sents[ex_i].lower():
                    sents[feel_i] = "That still feels natural to me."
    return sents, True


def try_whenever(sents: list[str]) -> tuple[list[str], bool]:
    fi = idx_freq(sents)
    if fi is None:
        return sents, False
    raw = strip_tail(sents[fi])
    if re.search(r"\bwhenever\b|\bas long as\b", raw, re.I):
        return sents, False
    # 频次句改写：Whenever + 原行为（现在时）
    body = lower_first(raw)
    body = re.sub(r"\bused\b", "use", body)
    body = re.sub(r"\bwore\b", "wear", body)
    body = re.sub(r"\bdid that\b", "do that", body, flags=re.I)
    body = re.sub(r"\bdid this\b", "do this", body, flags=re.I)
    # 去掉句首频次状语，避免 Whenever + every day 叠床架屋太重；保留后半频次也可
    if body.startswith("I "):
        new = f"Whenever I can manage it, {body}."
    else:
        new = f"Whenever I can manage it, {body}."
    sents = list(sents)
    sents[fi] = new
    return sents, True


def try_most_days(sents: list[str]) -> tuple[list[str], bool]:
    fi = idx_freq(sents)
    if fi is None:
        return sents, False
    raw = strip_tail(sents[fi])
    if re.match(r"^(Most days|From time to time)\b", raw, re.I):
        return sents, False
    body = lower_first(raw)
    # 若已有 most/every，改成 Most days 开头更顺
    body2 = re.sub(r"^(i do that |i do this )", "I ", body, flags=re.I)
    sents = list(sents)
    sents[fi] = f"Most days, {body2}."
    return sents, True


def try_free_time(sents: list[str]) -> tuple[list[str], bool]:
    fi = idx_freq(sents)
    if fi is None:
        # 尝试带 weekend/evening 的举例句
        for i, s in enumerate(sents):
            if i and re.search(r"weekend|evening|free|after school|night", s, re.I):
                fi = i
                break
    if fi is None:
        return sents, False
    raw = strip_tail(sents[fi])
    if re.match(r"^(In my free time|At weekends)\b", raw, re.I):
        return sents, False
    sents = list(sents)
    if re.search(r"weekend", raw, re.I):
        sents[fi] = f"At weekends, {lower_first(raw)}."
    else:
        sents[fi] = f"In my free time, {lower_first(raw)}."
    return sents, True


def try_since(sents: list[str]) -> tuple[list[str], bool]:
    # 只改带 because 的句子，或「I chose/I decided」原因句
    for i, s in enumerate(sents):
        if i == 0:
            continue
        raw = strip_tail(s)
        if re.search(r"\bsince\b|for the reason that", raw, re.I):
            return sents, False
        if " because " in raw.lower():
            left, right = re.split(r"\sbecause\s", raw, maxsplit=1, flags=re.I)
            sents = list(sents)
            sents[i] = f"Since {lower_first(right)}, {lower_first(left)}."
            return sents, True
        if re.match(r"^I (chose|decided|prefer|like|enjoy)\b", raw, re.I) and i == 1:
            # 没有 because 不强造 Since that is true
            continue
    return sents, False


def try_main_reason(sents: list[str]) -> tuple[list[str], bool]:
    for i, s in enumerate(sents):
        raw = strip_tail(s)
        if "main reason" in raw.lower():
            return sents, False
        if " because " in raw.lower():
            left, right = re.split(r"\sbecause\s", raw, maxsplit=1, flags=re.I)
            sents = list(sents)
            sents[i] = f"The main reason is that {lower_first(right)}, so {lower_first(left)}."
            return sents, True
    return sents, False


def try_it_is(sents: list[str]) -> tuple[list[str], bool]:
    # 找含 hard/difficult/challenging/easy 的句子
    for i, s in enumerate(sents):
        if re.match(r"^It is\b", s):
            return sents, False
        m = re.search(r"\b(hard|hardest|difficult|challenging|easy|easier|stressful|busy)\b", s, re.I)
        if not m:
            continue
        adj = m.group(1).lower()
        if adj in ("hardest", "difficult", "challenging"):
            adj = "hard"
        if adj == "easier":
            adj = "easier"
        raw = strip_tail(s)
        # Heavy reading is the hardest part for me → It is hard for me to deal with heavy reading
        m2 = re.match(r"^(.+?) is the (?:hardest|most \w+) part for me\b(.*)$", raw, re.I)
        if m2:
            topic = lower_first(m2.group(1))
            sents = list(sents)
            sents[i] = f"It is hard for me to deal with {topic}."
            return sents, True
        if raw.lower().startswith("i "):
            sents = list(sents)
            sents[i] = f"It is {adj} for me to {raw[2:]}."
            return sents, True
    return sents, False


def try_find_it(sents: list[str]) -> tuple[list[str], bool]:
    fi = idx_feel(sents)
    raw = strip_tail(sents[fi])
    if re.search(r"\bi find it\b", raw, re.I):
        return sents, False
    # 已有 I find those/this → 收成 I find it ... to ...
    m = re.match(
        r"^I find (those|these|this|that)\s+(.+?)\s+(really |quite |very )?(convenient|useful|comfortable|helpful|clear)\b(.*)$",
        raw,
        re.I,
    )
    if m:
        det, noun, intens, adj, rest = (
            m.group(1),
            m.group(2).strip(),
            (m.group(3) or ""),
            m.group(4),
            (m.group(5) or "").strip(),
        )
        rest = rest.lstrip(" ,and").strip()
        target = f"{det} {noun}".strip() if noun else det
        sents = list(sents)
        if rest:
            sents[fi] = f"I find it {intens}{adj} to use {target}, and {lower_first(rest)}."
        else:
            sents[fi] = f"I find it {intens}{adj} to use {target}."
        return sents, True
    # 感受句：用句里已有的词，不要改成 useful
    m2 = re.search(r"\b(warm|tired|busy|happy|convenient|comfortable|stressed|relaxing|helpful)\b", raw, re.I)
    if not m2:
        return sents, False
    adj = m2.group(1).lower()
    if adj == "warm":
        adj = "warming"
    core = lower_first(raw)
    # 去掉与 adj 重复的片段
    core = re.sub(rf"\b(it )?felt {m2.group(1)}\b,?\s*", "", core, flags=re.I)
    core = re.sub(rf"\b{m2.group(1)}\b,?\s*", "", core, flags=re.I)
    core = re.sub(r"^(and|,)\s+", "", core.strip(), flags=re.I).strip(" ,")
    sents = list(sents)
    if core:
        sents[fi] = f"I find it {adj} — {core}."
    else:
        sents[fi] = f"I find it {adj}."
    return sents, True


def try_find_this(sents: list[str]) -> tuple[list[str], bool]:
    fi = idx_feel(sents)
    raw = strip_tail(sents[fi])
    if re.search(r"\bi find this\b", raw, re.I):
        return sents, False
    # happy/busy 不适合作 I find this + adj 的宾补时，改用更稳的说法
    if re.match(r"^(I'm|I am)\s+happy\b", raw, re.I) or re.search(r"\bno regret\b", raw, re.I):
        sents = list(sents)
        sents[fi] = f"I find this choice solid — {lower_first(raw)}."
        return sents, True
    if re.match(r"^(They|It|This|That)\b", raw):
        sents = list(sents)
        sents[fi] = f"I find this helpful, because {lower_first(raw)}."
        return sents, True
    adj = feel_adj(raw)
    if adj and adj.lower() in ("happy", "busy", "tired"):
        sents = list(sents)
        sents[fi] = f"I find this works for me: {lower_first(raw)}."
        return sents, True
    adj = adj or "helpful"
    sents = list(sents)
    sents[fi] = f"I find this {adj}: {lower_first(raw)}."
    return sents, True


def try_overall(sents: list[str]) -> tuple[list[str], bool]:
    fi = idx_feel(sents)
    raw = strip_tail(sents[fi])
    if raw.lower().startswith("overall"):
        return sents, False
    sents = list(sents)
    sents[fi] = f"Overall, {lower_first(raw)}."
    return sents, True


def try_honest(sents: list[str]) -> tuple[list[str], bool]:
    fi = idx_feel(sents)
    raw = strip_tail(sents[fi])
    if raw.lower().startswith("to be honest"):
        return sents, False
    sents = list(sents)
    sents[fi] = f"To be honest, {lower_first(raw)}."
    return sents, True


def try_to_do(sents: list[str]) -> tuple[list[str], bool]:
    """只改 I + 行为句，补一个贴题的 to 目的，不碰第三人称描述。"""
    for i, s in enumerate(sents):
        raw = strip_tail(s)
        if not re.match(r"^I\b", raw):
            continue
        if re.search(r"\bto (keep|save|make|get|avoid|check|walk|study|focus|listen|buy|find)\b", raw, re.I):
            return sents, False
        # 根据原句抽目的
        purpose = "to stay on track"
        if re.search(r"library|study|class|exam|note", raw, re.I):
            purpose = "to study more efficiently"
        elif re.search(r"walk|sneaker|shoe|commute|bike|cycle", raw, re.I):
            purpose = "to walk more comfortably"
        elif re.search(r"headphone|listen|music|song", raw, re.I):
            purpose = "to focus better"
        elif re.search(r"tidy|desk|put .+ away|storage", raw, re.I):
            purpose = "to keep my desk clear"
        elif re.search(r"shop|buy|market|mall", raw, re.I):
            purpose = "to get what I need"
        elif re.search(r"watch|time", raw, re.I):
            purpose = "to check the time quickly"
        else:
            # 目的说不清就跳过，避免万能 to keep things simple
            continue
        sents = list(sents)
        sents[i] = f"{raw} {purpose}."
        return sents, True
    return sents, False


def try_prefer(sents: list[str]) -> tuple[list[str], bool]:
    for i, s in enumerate(sents):
        raw = strip_tail(s)
        if ", which " in raw.lower():
            continue
        if re.search(r"\b(prefer|rather|first choice|I like|I'd go for)\b", raw, re.I):
            sents = list(sents)
            sents[i] = f"{raw}, which is why I stick with it."
            return sents, True
    # 感受句收 prefer which
    fi = idx_feel(sents)
    raw = strip_tail(sents[fi])
    sents = list(sents)
    sents[fi] = f"{raw}, which is why I prefer it this way."
    return sents, True


def try_rather(sents: list[str]) -> tuple[list[str], bool]:
    for i, s in enumerate(sents):
        if "rather" in s.lower():
            return sents, False
    fi = idx_feel(sents)
    raw = strip_tail(sents[fi])
    sents = list(sents)
    sents[fi] = f"I'd rather keep it this way: {lower_first(raw)}."
    return sents, True


def try_like_most(sents: list[str]) -> tuple[list[str], bool]:
    ei = idx_example(sents)
    raw = strip_tail(sents[ei])
    sents = list(sents)
    sents[ei] = f"What I like most is this: {lower_first(raw)}."
    return sents, True


def try_unwind(sents: list[str]) -> tuple[list[str], bool]:
    fi = idx_feel(sents)
    raw = strip_tail(sents[fi])
    sents = list(sents)
    sents[fi] = f"It helps me unwind — {lower_first(raw)}."
    return sents, True


def try_view(sents: list[str]) -> tuple[list[str], bool]:
    # 观点句：开场或原因
    for i, s in enumerate(sents[:2]):
        raw = strip_tail(s)
        if re.search(r"\b(think|believe|important|necessary|should|view)\b", raw, re.I) or i == 0:
            if raw.lower().startswith("in my view"):
                return sents, False
            sents = list(sents)
            sents[i] = f"In my view, {lower_first(raw)}."
            return sents, True
    return sents, False


def try_then(sents: list[str]) -> tuple[list[str], bool]:
    if len(sents) < 3:
        return sents, False
    # 时间线中间句
    i = 2 if len(sents) >= 4 else 1
    raw = strip_tail(sents[i])
    if re.match(r"^(Then|After that)\b", raw, re.I):
        return sents, False
    sents = list(sents)
    sents[i] = f"After that, {lower_first(raw)}."
    return sents, True


def try_memory(sents: list[str]) -> tuple[list[str], bool]:
    for i, s in enumerate(sents):
        raw = strip_tail(s)
        if re.search(r"\b(child|primary|school|junior|senior high|when I was|as a child)\b", raw, re.I):
            if re.search(r"back in those days|still remember", raw, re.I):
                return sents, False
            if i == 0 and re.match(r"^(As a child|When I was)\b", raw, re.I):
                # 开场已是童年，改下一句
                continue
            sents = list(sents)
            sents[i] = f"I still remember that {lower_first(raw)}."
            return sents, True
    return sents, False


HANDLERS = {
    "which": try_which,
    "whenever": try_whenever,
    "most_days": try_most_days,
    "free_time": try_free_time,
    "since": try_since,
    "main_reason": try_main_reason,
    "it_is": try_it_is,
    "find_it": try_find_it,
    "find_this": try_find_this,
    "overall": try_overall,
    "honest": try_honest,
    "to_do": try_to_do,
    "prefer": try_prefer,
    "rather": try_rather,
    "like_most": try_like_most,
    "unwind": try_unwind,
    "view": try_view,
    "then": try_then,
    "memory": try_memory,
}


def patch_one(sample: str, frames: dict, rotate_idx: int) -> tuple[str, str]:
    sents = split_sents(sample)
    if len(sents) < 2:
        return sample, "skip:short"

    # 轮换主句型；失败则试同一步 alts，再试其他步，避免硬套
    order = [str((rotate_idx + k) % 3 + 1) for k in range(3)]
    tried = []
    for step_key in order:
        frame = frames.get(step_key) or {}
        if not isinstance(frame, dict):
            continue
        cands = [frame] + list(frame.get("alts") or [])
        for fr in cands:
            if not isinstance(fr, dict):
                continue
            fam = family(fr.get("name") or "", fr.get("pattern") or "")
            if fam == "skip" or fam in tried:
                continue
            tried.append(fam)
            handler = HANDLERS.get(fam)
            if not handler:
                continue
            new_sents, ok = handler(list(sents))
            if not ok:
                continue
            new_sample = join_sents(new_sents)
            if new_sample == join_sents(sents):
                continue
            # 粗滤：禁止已知万能套话
            bad = (
                "which works for me day to day",
                "whenever i follow my routine",
                "since that is true for me",
                "since it fits my day",
                "to keep things simple",
                "i do that to keep",
                "to keep this up",
            )
            low = new_sample.lower()
            if any(b in low for b in bad):
                continue
            return new_sample, f"step{int(step_key)+1}:{fam}:{fr.get('name') or ''}"
    return sample, "skip:no-natural-fit"


def main() -> None:
    text, data, brace, end = load_p1()
    changed = skipped = 0
    by_step = {"2": 0, "3": 0, "4": 0}
    by_fam: dict[str, int] = {}
    notes: list[str] = []
    qi = 0
    for cat in data["categories"]:
        for q in cat["questions"]:
            sample = q.get("sample") or ""
            if not sample:
                continue
            frames = q.get("frames") or {}
            new_sample, note = patch_one(sample, frames, qi)
            variants = q.get("kitVariants")
            variant_items: list[tuple[int, dict]] = []
            if isinstance(variants, dict):
                variant_items = list(enumerate(variants.values()))
            elif isinstance(variants, list):
                variant_items = list(enumerate(variants))
            for vi, v in variant_items:
                if not isinstance(v, dict) or not v.get("sample"):
                    continue
                vs2, n2 = patch_one(v["sample"], v.get("frames") or frames, qi + vi + 1)
                if not n2.startswith("skip"):
                    v["sample"] = vs2
            qi += 1
            if note.startswith("skip"):
                skipped += 1
                continue
            q["sample"] = new_sample
            # Keep page-facing kit sample in sync when UI prefers kitVariants[kitId].
            kit_id = q.get("kitId")
            if isinstance(variants, dict) and kit_id and isinstance(variants.get(kit_id), dict):
                variants[kit_id]["sample"] = new_sample
            changed += 1
            step_n = note.split(":", 1)[0].replace("step", "")
            fam = note.split(":")[1] if ":" in note else "?"
            by_step[step_n] = by_step.get(step_n, 0) + 1
            by_fam[fam] = by_fam.get(fam, 0) + 1
            if len(notes) < 12:
                notes.append(f"{(q.get('q') or '')[:48]} | {note}\n  {sample}\n  => {new_sample}")

    out = text[:brace] + json.dumps(data, ensure_ascii=False, indent=2) + text[end:]
    tmp = P1.with_suffix(".js.tmp")
    tmp.write_text(out, encoding="utf-8")
    tmp.replace(P1)
    print(f"changed={changed} skipped={skipped} by_step={by_step}")
    print("by_fam:", dict(sorted(by_fam.items(), key=lambda x: -x[1])))
    for n in notes:
        print("-", n)


if __name__ == "__main__":
    main()
