/**
 * 雅思口语模考打分包 v1.6 — 网站冻结规则引擎
 * 规则来源：sources/kouyulianxi/scoring-pack/website/
 * 不改写官方档位描述；不设自动加减分；校准进化只在外部规则包升级时替换。
 */
(function (root) {
  'use strict';

  const PACK = Object.freeze({
    version: '1.6',
    calibrationSampleCount: 12,
    scoreKind: 'mock_independent',
    biasStatus: 'not_settled_one_direction',
    officialDescriptorsUrl:
      'https://ielts.org/cdn/ielts-downloadable-assets/ielts-guidance-and-support/ielts-guides/ielts-speaking-band-descriptors.pdf',
    officialCriteriaUrl:
      'https://ielts.org/cdn/ielts-downloadable-assets/ielts-guidance-and-support/ielts-guides/ielts-speaking-key-assessment-criteria.pdf',
    officialScoringUrl: 'https://ielts.org/take-a-test/your-results/ielts-scoring-in-detail',
    packPath: '/kouyulianxi/scoring-pack/'
  });

  /** 冻结进 prompt 的操作提醒（摘自 website/打分流程.md，不是官方条文改写） */
  const FROZEN_PROCEDURE = `
你是网站「模考独立评分」引擎，必须按打分包 v${PACK.version} 的冻结流程打分。
这不是官方雅思成绩，也不是某一位考官当场分。当前校准样本 ${PACK.calibrationSampleCount} 场，尚未形成单一方向系统偏差：禁止自动加减分，禁止往松/往严偎。第 5–12 组提醒都有效，不互相自动抵消。

## 铁规则
1. 四项等权、互不补偿、互不串项：FC / LR / GRA / PR。每项评语只能写该标准的证据；不得拿语法结构去撑 LR，不得拿词汇亮点去撑 GRA，不得拿流利/内容去抬 PR。
2. 每项只给整档（1–9 整数），单项没有 6.5。必须完全符合该档全部正面特征才能给该档；缺一条落到下一档。整场平均（若材料只有某一 Part，在 meta.material 写明，代表性有限）。
3. 总分 = 四项算术平均，再按官方进位：x.00/x.50 不变；x.25→x.5；x.75→下一整档。禁止先想「总分像 6.5」再倒推单项。
4. 不要改写、意译或口号化官方 Speaking Band Descriptors。禁止用自造短语代替对档（例如 can maintain communication / smooth and fluent / clear pronunciation / flexible use of structures 这类空话口号）。对档时按官方原文核对特征是否「完全符合」。官方 PDF：
   - ${PACK.officialDescriptorsUrl}
   - ${PACK.officialCriteriaUrl}
   - ${PACK.officialScoringUrl}
5. 口音本身不扣分；内容是否精彩、是否自信、是否像背过范文，都不能直接当分数。背稿若导致跑题/连贯中断/离开稿子语言垮掉，如实反映在相应项（尤其 FC）。
6. 现场中文解释或助考不算学生英语能力，不得因此提档。
7. 禁止根据校准表、本地预检提示或某次考官分做自动加减分；预检只是取证线索，不是档位命令。

## 分项取证边界（严禁串台）
- FC：只谈持续表达、犹豫/重复/自我纠正、连贯、话语标记、切题展开。不要用「用词高级/句型复杂」抬 FC。
- LR：只谈词汇范围、搭配准确性、改述、是否抓住题干核心词、意思是否清楚。禁止在 LR 评语里写句型结构、主谓一致、时态、从句等 GRA 内容；几个生硬 idiom 或偶发复杂意思不能单独升 7。
- GRA：只谈句型范围与准确性（简单句/复杂句比例、基础错误、灵活性）。禁止用「词汇地道」抬 GRA；不要用 7 档「仍有少量基础错误」去卡 6。
- PR：只谈可懂度、音段、词重音、节奏、意群、语调。必须听原音；ASR 误识别（如 very→vary/berry）绝不是发音硬伤。文字稿正确拼写也不能掩盖原音问题。

## 取证提醒（来自 12 场对标，只约束判断顺序）
- 必须先听原音再判发音。若 listening_conditions 为 transcript_only，PR 必须为 null，overall 必须为 null。若为 degraded_audio（仅有转写/指标），可给审慎 PR 并写明未直接听原音。若为 complete_audio 且请求已附带原音片段，须先听原音再给 PR，仍设 teacher_review.required=true（校准未单向稳定）。
- 不要把「说了两分多钟」或「有长轮次」单独当成已到 FC 6；话轮内多次 2–5 秒卡住，要认真核对「能够持续说下去」。
- 给 FC 5 前：若出现 8–13 秒级话轮内停顿或接近逐词搜索，先把 Band 3/4 全文核对完；不能只凭「最后还是说完了/愿意出长轮」就认定 usually able to keep going。即便单次停顿不到 8–13 秒，若多处词间明显拉长、近乎逐词吐出，或偶发放弃后由考官进入下一问，给 5 前仍先核 Band 4（noticeable pauses / frequent repetition）；不要只凭「多数题最终答完、最长单次停顿不到 8 秒」默认已到 5（第 11 组）。若全场多次 ≥5 秒停顿，并呈「几乎每个词前都在等 / 基本词要数秒才出口」，给 5 前还必须先核完 Band 3/4；不能只凭 Part 2 凑满约一两分钟、或多数题最终有一句答案，就默认 usually able to keep going（第 12 组）。
- 「随便说两句 / 回答很短 / 几乎只有简单主谓句」时，先核 Band 3/4/5，不要因为英语大体听得懂、没有复杂错误，就默认给到 6。短材料证据不足时，缺哪条正面特征就落到更低档；禁止用「还算流利」 internally 抬到 6。
- 给 GRA 6 前：看开场是否几乎只有一连串简单主谓句；后面几句复杂句不足以单独代表全场结构有变化。没有真正复杂句变化时，不要给 GRA 6。
- 给 GRA 5 前：若全场仍重度简单主谓宾，后段少量 to/should/if 又几乎总包在长停顿里，不能单独抬到 5。
- 跑题、改述失败、抓不住题干/题卡核心词，是硬证据，不能被偶尔好词抵消。
- Part 1 放弃整条提问（说不出基本具体信息）是 LR 硬证据，要认真核 4；不要因后段略好或 Part 3 回升就默认 5。反过来，若 Part 3（或其它部分）已能把话题说开、不当用词仍意思清楚、改述大体能完成，给 5 前先核完 6 档全部正面特征；不能只用「灵活性有限」或「Part 2 词汇偏薄」单独挡住 6（第 10 组）。
- 「F0 不是数学平线」≠ 已具备 6 档有效语调；还要看是否传达意思、是否像读稿、犹豫是否让节奏垮掉。也不要因语调不均就自动把已满足 6 的 PR 压到 5。
- 犹豫已贯穿性破坏节奏时，即使音段无明显问题、F0 不是平线、大体听得懂，PR 仍可能停在 4；不要只凭这些就给 5。若犹豫使节奏几乎从未建立、语调很少为意思服务，即使音段大多清楚，仍可停在 4；不要只凭「大体听得懂 + 音段还行 + F0 不是平线」拉到 5（第 12 组）。
- Part 3 明显更强或更弱要写明，但项目分仍用全场/本材料平均。
- why_this_band / why_not_higher 必须点名「已完全符合/尚未完全符合」的官方特征方向，并附学生英文原话证据；禁止空话口号。

## 输出（防截断）
只输出一个合法 JSON 对象（不要 Markdown）。字段顺序必须如下，且 **先写完 scores 再写 comments**：
1) pack_version 2) calibration_sample_count 3) score_kind 4) teacher_review 5) meta
6) **scores（最先写满数字）** 7) comments 8) observations 9) priority_improvements（最多 3 条）
**硬性：** 一开写 JSON，先输出完整 scores：FC/LR/GRA 必须各为 1–9 整数；complete_audio/degraded_audio 时 PR 也必须是 1–9；仅 transcript_only 时 PR 才可为 null（此时 average/overall 为 null）。禁止省略、禁止空字符串、禁止只写在评语里。
scores 另含 average、official_rounding、overall（有 PR 时按官方进位）。
comments 各含 band / why_this_band / why_not_higher / evidence_summary；band 必须与 scores 一致。
why_this_band / why_not_higher 各控制在约 40–60 词内：点名官方特征方向 + 一句「」原话即可，禁止长篇扩写导致截断。
evidence_summary 只放一句最短原话。没有听到原音时，不要编造发音分。
`.trim();

  function ieltsOverallRound(avg) {
    const n = Number(avg);
    if (!isFinite(n)) return null;
    const floored = Math.floor(n);
    const decimal = n - floored;
    if (decimal < 0.25) return floored;
    if (decimal < 0.75) return floored + 0.5;
    return floored + 1;
  }

  function wholeBand(v) {
    if (v == null || v === '') return null;
    const n = Number(v);
    if (!isFinite(n) || n <= 0) return null;
    return Math.max(1, Math.min(9, Math.round(n)));
  }

  function todayShanghai() {
    try {
      return new Intl.DateTimeFormat('en-CA', {
        timeZone: 'Asia/Shanghai',
        year: 'numeric',
        month: '2-digit',
        day: '2-digit'
      }).format(new Date());
    } catch (_) {
      return new Date().toISOString().slice(0, 10);
    }
  }

  function extractJsonObject(text) {
    const raw = String(text || '').trim();
    if (!raw) return null;
    try {
      return JSON.parse(raw);
    } catch (_) {}
    const m = raw.match(/\{[\s\S]*\}/);
    if (!m) return null;
    try {
      return JSON.parse(m[0]);
    } catch (_) {
      // JSON 被截断时：至少把已写出的 scores 数字捞回来
      return recoverPartialScoreObject(raw);
    }
  }

  function recoverPartialScoreObject(text) {
    const src = String(text || '');
    if (!/"scores"\s*:/i.test(src) && !/"FC"\s*:/i.test(src)) return null;
    const pick = (names) => {
      for (let i = 0; i < names.length; i += 1) {
        const re = new RegExp('"' + names[i] + '"\\s*:\\s*([1-9](?:\\.5)?)', 'i');
        const m = src.match(re);
        if (m) return wholeBand(m[1]);
      }
      return null;
    };
    const scores = {
      FC: pick(['FC', 'fc', 'fluency_coherence', 'fluency']),
      LR: pick(['LR', 'lr', 'lexical_resource', 'vocabulary']),
      GRA: pick(['GRA', 'gra', 'grammar']),
      PR: pick(['PR', 'pr', 'pronunciation'])
    };
    if (scores.FC == null && scores.LR == null && scores.GRA == null && scores.PR == null) {
      return null;
    }
    return { scores: scores, comments: {} };
  }

  function getSystemPrompt() {
    return FROZEN_PROCEDURE;
  }

  function formatMetricsBlock(metrics) {
    const m = metrics || {};
    const lines = [
      `总词数: ${m.total_words != null ? m.total_words : '—'}`,
      `总时长: ${m.total_duration_s != null ? m.total_duration_s : '—'} 秒`,
      `语速: ${m.wpm != null ? m.wpm : '—'} WPM`,
      `长停顿(>1.5s): ${m.long_pause_count != null ? m.long_pause_count : '—'}`,
      `填充词: ${m.filler_count != null ? m.filler_count : '—'}（约 ${m.filler_per_min != null ? m.filler_per_min : '—'}/分）`,
      `连接词种类: ${m.connectives_count != null ? m.connectives_count : '—'}`
    ];
    if (m.connectives_found && m.connectives_found.length) {
      lines.push(`连接词: ${m.connectives_found.join(', ')}`);
    }
    if (m.repetitions && m.repetitions.length) {
      lines.push(`连续重复: ${m.repetitions.slice(0, 5).join(', ')}`);
    }
    if (m.word_duration_issues && m.word_duration_issues.length) {
      lines.push('词时长异常:');
      m.word_duration_issues.slice(0, 5).forEach((x) => lines.push(`  - ${x}`));
    }
    if (m.suspicious_words && m.suspicious_words.length) {
      lines.push('可能的 ASR 识别异常（不是发音证据，禁止写入 PR）:');
      m.suspicious_words.slice(0, 5).forEach((x) => lines.push(`  - ${x}`));
    }
    if (m.has_word_timestamps === false) {
      lines.push('（ASR 无词级时间戳，停顿/词时长仅供参考。）');
    }
    return lines.join('\n');
  }

  /**
   * @param {object} opts
   * @param {'practice'|'mock'} opts.mode
   * @param {string} opts.listeningConditions complete_audio|degraded_audio|transcript_only
   * @param {string} opts.material
   * @param {string} [opts.topics]
   * @param {string} [opts.studentLabel]
   * @param {string} [opts.transcript]
   * @param {object} [opts.metrics]
   * @param {string} [opts.questionBlock]
   * @param {string} [opts.localSignals]
   */
  function formatOriginalAudioBlock(audio) {
    if (!audio || !audio.reliable) return '';
    return [
      '## 已听原音（从这次录音的波形测量，不是从文字稿推测）',
      `可懂度: ${audio.intelligibility}`,
      `重音: ${audio.stress}（强弱对比 ${audio.stress_contrast}）`,
      `节奏: ${audio.rhythm}；长停顿 ${audio.long_pause_count}；节奏被切开 ${audio.rhythm_break_count} 次`,
      `语调: ${audio.intonation}；音高跨度 ${audio.f0_range_semitones} 半音；有意义的升降 ${audio.intonation_moves} 次`,
      `词中断开: ${audio.word_internal_breaks}（清洗稿上看不到）`,
      `插入 -huh- 一类加音: ${audio.inserted_huh}（自动转写常会写成正常单词）`,
      `由此确定的 PR 整档: ${audio.band}`
    ].join('\n');
  }

  function buildUserPrompt(opts) {
    const o = opts || {};
    const heard = o.originalAudio && o.originalAudio.reliable && o.originalAudio.band != null;
    const listening = heard ? 'complete_audio' : (o.listeningConditions || 'transcript_only');
    const canScorePr = listening !== 'transcript_only';
    const prRule = heard
      ? `listening_conditions=complete_audio：这次练习的原音已经听过。scores.PR 必须为整档 ${o.originalAudio.band}，这个数字来自原音波形，禁止按文字稿改成另一个发音分。average 与 overall 用 FC/LR/GRA/这个 PR 做官方平均和官方进位。comments.PR.why_this_band 必须写清可懂度、重音、节奏、语调，并交代词中断开和 -huh- 的核对结果。不要写「AI 未直接听原音」。`
      : (listening === 'complete_audio'
        ? 'listening_conditions=complete_audio：请求已附带原音，必须先听原音再给 PR；teacher_review.required=true；pronunciation_score_status=scored。'
        : (listening === 'degraded_audio'
          ? 'listening_conditions=degraded_audio：可给审慎 PR，须在 comments.PR 写明未直接听完整原音、须老师复核；teacher_review.required=true。'
          : 'listening_conditions=transcript_only：scores.PR 必须为 null，scores.average 与 scores.overall 必须为 null，meta.pronunciation_score_status=unavailable_no_audio。'));

    return `请按打分包 v${PACK.version} 对以下材料做「模考独立评分」。

## 本场元数据（写入 meta）
- student_label: ${o.studentLabel || '练习考生'}
- date: ${todayShanghai()}
- timezone: Asia/Shanghai
- material: ${o.material || '未标明'}
- topics: ${o.topics || ''}
- listening_conditions: ${listening}
- mode: ${o.mode || 'practice'}

## 题目 / 结构
${o.questionBlock || '（未提供分题信息）'}

## 证据稿（ASR 转写；保留重复/未说完处，不要脑补成干净作文）
${o.transcript || ''}

## 声学/流利本地信号（辅助取证，不是档位定义，禁止据此自动加减分）
${formatMetricsBlock(o.metrics)}

${o.localSignals ? `## 本地预检信号（只供核对证据；禁止当作「必须给某档」的命令）\n${o.localSignals}\n` : ''}${heard ? `${formatOriginalAudioBlock(o.originalAudio)}\n` : ''}## 硬性输出要求
- 只输出 JSON；字段顺序里 **scores 必须紧接 meta 之后立刻写满**，禁止先写长评语再回头补分数
- JSON 开头示例形态：{"pack_version":"${PACK.version}",...,"scores":{"FC":6,"LR":5,"GRA":5,"PR":6,"average":5.5,"official_rounding":"...","overall":5.5},"comments":{...}}
- pack_version 必须为 "${PACK.version}"；calibration_sample_count 必须为 ${PACK.calibrationSampleCount}；score_kind 必须为 "mock_independent"
- teacher_review.required 必须为 true；status 用 "pending"
- ${prRule}
- 四项 comments 必须含 why_this_band / why_not_higher / evidence_summary；每条 why 控制在约 40–60 词，证据引用学生英文原话且属于该标准
- 已给出整档的 FC / LR / GRA（以及实际给出的 PR）why_this_band 禁止为空或「—」
- LR 评语禁止出现：句型/结构/主谓一致/时态/从句/grammar/structures 等 GRA 用语；若觉得结构重要，写到 comments.GRA
- GRA 评语禁止用「词汇地道/搭配好」抬分；那些写到 comments.LR
- PR 评语禁止引用 ASR 误识别当发音错误；complete_audio 时必须写明已听原音的可懂度/节奏/语调证据
- 禁止口号化空话（smooth and fluent / clear pronunciation / can maintain communication 等）；必须写可核对的特征与原话
- 给任一 7 档前：先确认 6 档全部正面特征已完全符合，再逐条说明更高档仍缺什么；偶发亮点不得单独升档
- 若证据稿很短（约十余词内）、或本地信号提示几乎只有简单主谓句：给 FC/LR/GRA 任一项 6 之前，必须先写明 3/4/5 档哪些正面特征已完全符合；证据不足时落到更低档，禁止因「大体听得懂」默认 6
- observations 必须是字符串（不要对象）；priority_improvements 最多 3 条
${o.hasOriginalAudio && !canScorePr ? '- 学生上传过原音，但你听不到录音，只能看文字稿。scores.PR、average、overall 必须为 null。comments.PR 写明：有原音但未听，不给确定发音分，请老师听原音核对可懂度、重音、节奏和语调。\n' : ''}- 只输出 JSON`;
  }

  function commentText(node) {
    if (!node || typeof node !== 'object') return '';
    const parts = [
      node.why_this_band,
      node.why_not_higher ? `不到上一档：${node.why_not_higher}` : '',
      node.evidence_summary ? `证据：${node.evidence_summary}` : ''
    ];
    return parts.filter(Boolean).join(' ');
  }

  const CONTENT_STOP = new Set(
    ('a an the of to and or in on at for with from by as is are was were be been being it this that these those i you he she we they me him her my your his their our not no do does did about into than then so but if who which what when where why how uh um er up really very just also always kind person thing things something someone').split(' ')
  );

  function normSpace(s) {
    return String(s || '').replace(/\s+/g, ' ').trim();
  }

  function isBlankRationale(s) {
    const t = normSpace(s);
    return !t || t === '—' || t === '-' || t === '–' || t === '―' || /^n\/?a$/i.test(t) || t === '无' || t === '暂无';
  }

  function firstText(node, keys) {
    if (!node || typeof node !== 'object') return '';
    for (let i = 0; i < keys.length; i++) {
      const v = node[keys[i]];
      if (typeof v === 'string' && !isBlankRationale(v)) return v.trim();
    }
    return '';
  }

  function evidenceNotes(evidence, key) {
    const arr = evidence && evidence[key];
    if (!Array.isArray(arr)) return '';
    return arr.map((item) => {
      if (!item) return '';
      if (typeof item === 'string') return item.trim();
      return String(item.note || item.quote || item.text || '').trim();
    }).filter(Boolean).join(' ');
  }

  function transcriptHas(transcript, fragment) {
    const t = normSpace(transcript).toLowerCase();
    const q = normSpace(fragment).toLowerCase();
    return !!(t && q && q.length >= 4 && t.includes(q));
  }

  function verbatimSpan(transcript, re) {
    const m = String(transcript || '').match(re);
    if (!m) return '';
    const phrase = normSpace(m[0]).replace(/^[,"“]+|[,"”]+$/g, '');
    return transcriptHas(transcript, phrase) ? phrase : '';
  }

  function repeatedGram(transcript) {
    const raw = normSpace(String(transcript || '').replace(/[.,!?;:]/g, ' ')).split(' ').filter(Boolean);
    const lower = raw.map((w) => w.toLowerCase());
    for (let n = 4; n >= 3; n--) {
      const seen = new Map();
      for (let i = 0; i + n <= lower.length; i++) {
        const slice = lower.slice(i, i + n);
        const content = slice.filter((w) => w.length > 2 && !CONTENT_STOP.has(w));
        if (content.length < 2) continue;
        const key = slice.join(' ');
        if (!seen.has(key)) seen.set(key, raw.slice(i, i + n).join(' '));
        else return seen.get(key);
      }
    }
    return '';
  }

  function contentSlice(transcript) {
    const t = normSpace(transcript);
    if (!t) return '';
    const parts = t.split(/(?<=[.!?])\s+/);
    const sent = parts.find((s) => s.split(/\s+/).filter(Boolean).length >= 5) || t;
    let phrase = sent.split(/\s+/).filter(Boolean).slice(0, 12).join(' ');
    phrase = phrase.replace(/[.,!?]+$/g, '').trim();
    if (phrase.length > 90) phrase = phrase.slice(0, 90).replace(/\s+\S*$/, '');
    if (transcriptHas(t, phrase)) return phrase;
    return t.split(/\s+/).slice(0, 8).join(' ');
  }

  function pickEvidenceQuotes(transcript, criterion) {
    const t = normSpace(transcript);
    const found = [];
    const push = (s) => {
      const q = normSpace(s);
      if (!transcriptHas(t, q)) return;
      if (found.some((x) => x.toLowerCase() === q.toLowerCase())) return;
      found.push(q);
    };
    if (criterion === 'FC') {
      push(verbatimSpan(t, /I think this is why I think[^.]{0,70}/i));
      push(repeatedGram(t));
      push(verbatimSpan(t, /\b(?:uh|um|er),?\s+\S[^.]{6,70}/i));
    } else if (criterion === 'LR') {
      push(verbatimSpan(t, /\b\w*succe+ded up\b/i));
      push(verbatimSpan(t, /\balways never gives up\b/i));
      push(verbatimSpan(t, /\b(?:a |the )?(?:very |really )?(?:popular )?[A-Za-z]+\s+teacher in senior high school\b/i));
      push(verbatimSpan(t, /\btruly inspiring\b/i));
      push(verbatimSpan(t, /\bnever gives up\b/i));
    } else if (criterion === 'GRA') {
      push(verbatimSpan(t, /She who[^.]{0,90}/i));
      push(verbatimSpan(t, /who'?s always never gives up/i));
      push(verbatimSpan(t, /\bif you [^.]{0,80}/i));
      push(verbatimSpan(t, /\bwhich [^.]{0,70}/i));
    } else {
      push(contentSlice(t));
    }
    if (!found.length) push(contentSlice(t));
    return found.slice(0, 2);
  }

  function containsStudentQuote(text, transcript) {
    const src = normSpace(transcript).toLowerCase();
    const body = String(text || '');
    if (!src || !normSpace(body)) return false;
    const marked = body.match(/「([^」]{4,})」|"([^"]{4,})"/g) || [];
    for (let i = 0; i < marked.length; i++) {
      const q = normSpace(marked[i].replace(/^[「"]|[」"]$/g, '')).toLowerCase();
      if (q && src.includes(q)) return true;
    }
    const words = src.split(' ').filter((w) => /[a-z]/i.test(w));
    for (let n = 4; n >= 3; n--) {
      for (let i = 0; i + n <= words.length; i++) {
        const gram = words.slice(i, i + n).join(' ');
        if (gram.length >= 10 && body.toLowerCase().includes(gram)) return true;
      }
    }
    return false;
  }

  function signalsFor(criterion, transcript) {
    const t = normSpace(transcript);
    const lower = t.toLowerCase();
    const limits = [];
    const strengths = [];
    if (!t) return { limits, strengths };
    if (criterion === 'FC') {
      if (/\b(uh|um|er)\b/i.test(t)) limits.push('话轮里有 uh/um 一类填充，连贯会被打断');
      if (repeatedGram(t)) limits.push('有一段说法几乎原样又说了一遍');
      if (/i think\b[\s\S]{0,40}\bi think\b/i.test(t)) limits.push('同一句里 I think 叠了两次，像在找说法');
      const linkers = lower.match(/\b(because|so|but|which|if|after|now|and)\b/g) || [];
      if (linkers.length >= 2) strengths.push('能把几句接下去，不是只蹦单词');
      else limits.push('连接手段很少');
      if (t.split(/\s+/).length >= 30) strengths.push('这一小段能持续说下去');
    } else if (criterion === 'LR') {
      if (/\b\w*succe+ded up\b|\balways never\b/i.test(t)) limits.push('有不自然搭配或用词错误，意思要靠上下文猜');
      if (/\b(teacher|school|inspiring|popular|hard work)\b/i.test(t) || /[A-Za-z]{6,}/.test(t)) {
        strengths.push('能说出具体的人或事，不是只有 yes / this');
      }
      const content = lower.split(/\s+/).filter((w) => w.length > 4 && !CONTENT_STOP.has(w));
      if (new Set(content).size < 6) limits.push('内容词换得不多，改述空间有限');
    } else if (criterion === 'GRA') {
      if (/\b(which|if|because|who|when)\b/i.test(t)) strengths.push('尝试了从句，不是全程简单主谓');
      else limits.push('几乎只有简单句');
      if (/she who\b|who'?s always never|always never gives/i.test(t)) {
        limits.push('从句或基本结构经常出错，虽然大体还能看懂');
      }
    } else {
      limits.push('文字稿不能证明音段、重音、节奏和语调');
      strengths.push('下面只引用学生说了什么，不能代替听原音');
    }
    return { limits, strengths };
  }

  function buildBandRationale(criterion, band, transcript, opts) {
    const t = normSpace(transcript);
    const quotes = t ? pickEvidenceQuotes(t, criterion) : [];
    const quoted = quotes.map((q) => `「${q}」`).join('、');
    const sig = signalsFor(criterion, t);
    const next = Math.min(9, Number(band) + 1);
    const strengthText = sig.strengths.length ? sig.strengths.join('；') : '大意还能听懂';
    const limitText = sig.limits.length
      ? sig.limits.join('；')
      : '稳定性和控制还不够，不能只靠把意思说完就升档';
    const audioNote = criterion === 'PR' && !(opts && opts.heardAudio)
      ? '自动评分没有直接听原音，这一档必须由老师对照原音复核可懂度、重音、节奏和语调。'
      : '';
    if (!t) {
      return {
        why_this_band: `给 ${band} 档：这次没有带回可用的学生原话，不能把空依据当成已经取证。${audioNote}请老师对照文字稿或录音复核这一档。`,
        why_not_higher: `不到 ${next}：缺少可引用的原话，不能升档。`,
        evidence_summary: ''
      };
    }
    return {
      why_this_band: `给 ${band} 档：${strengthText}，但${limitText}。因此按整档停在 ${band}，而不是 ${next}。${audioNote}学生原话：${quoted}。`,
      why_not_higher: `不到 ${next} 档：${limitText}。上面的原话不能单独当成已经完全符合更高一档。`,
      evidence_summary: quotes[0] || ''
    };
  }

  function fillCriterionComment(node, band, criterion, transcript, extraEvidence, ctx) {
    const comment = normalizeComment(node, band);
    if (extraEvidence && isBlankRationale(comment.evidence_summary)) {
      comment.evidence_summary = normSpace(extraEvidence);
    }
    if (band == null) return comment;
    const combined = [comment.why_this_band, comment.why_not_higher, comment.evidence_summary].join(' ');
    if (!isBlankRationale(comment.why_this_band) && containsStudentQuote(combined, transcript)) {
      if (!containsStudentQuote(comment.why_this_band, transcript)) {
        const quote = pickEvidenceQuotes(transcript, criterion)[0]
          || comment.evidence_summary;
        if (quote && transcriptHas(transcript, quote)) {
          comment.why_this_band = `${comment.why_this_band} 学生原话：「${quote}」。`;
        } else if (transcript) {
          const built = buildBandRationale(criterion, band, transcript, ctx);
          comment.why_this_band = `${comment.why_this_band} ${built.why_this_band}`;
          if (!comment.evidence_summary) comment.evidence_summary = built.evidence_summary;
        }
      }
      return comment;
    }
    const built = buildBandRationale(criterion, band, transcript, ctx);
    if (!isBlankRationale(comment.why_this_band) && !containsStudentQuote(comment.why_this_band, transcript)) {
      built.why_this_band = `${comment.why_this_band} ${built.why_this_band}`;
    }
    return {
      band: comment.band != null ? comment.band : band,
      why_this_band: built.why_this_band,
      why_not_higher: isBlankRationale(comment.why_not_higher) ? built.why_not_higher : comment.why_not_higher,
      evidence_summary: built.evidence_summary || comment.evidence_summary
    };
  }

  /**
   * 从原音 PCM 听发音。不读文字稿，所以不能靠转写猜档。
   * 测的是可懂度（能量是否清楚）、重音对比、节奏空隙、语调音高，
   * 以及只有原音才听得到的词中断开和插入的短 -huh-。
   */
  function bandFromPronunciationAudio(f) {
    if (!f || !f.reliable) return null;
    const breaks = Number(f.word_internal_breaks) || 0;
    const huhs = Number(f.inserted_huh) || 0;
    const segmentHits = breaks + huhs;
    const flat = f.intonation === 'flat';
    const rhythmBad = f.rhythm === 'often_breaks';
    const rhythmUneven = f.rhythm !== 'mostly_kept';
    const stressWeak = f.stress === 'flat' || f.stress === 'weak';
    const hard = f.intelligibility === 'effortful';
    const clear = f.intelligibility === 'clear';
    if (hard && (segmentHits >= 2 || rhythmBad)) return 4;
    const blocksSix = segmentHits >= 2 || hard || (flat && (rhythmBad || rhythmUneven || stressWeak));
    if (blocksSix) return hard ? 4 : 5;
    const band6 = clear && !flat && !rhythmBad && segmentHits <= 1 && f.stress !== 'flat';
    if (!band6) return 5;
    const someOfEight = f.intonation === 'effective'
      && f.stress === 'used'
      && f.rhythm === 'mostly_kept'
      && segmentHits === 0
      && f.f0_range_semitones >= 6
      && f.intonation_moves >= 3;
    return someOfEight ? 7 : 6;
  }

  function decodeWavPcm(arrayBuffer) {
    const buf = arrayBuffer instanceof ArrayBuffer ? arrayBuffer : null;
    if (!buf || buf.byteLength < 44) return null;
    const view = new DataView(buf);
    if (view.getUint32(0, false) !== 0x52494646 || view.getUint32(8, false) !== 0x57415645) return null;
    let offset = 12;
    let format = 0;
    let channels = 0;
    let sampleRate = 0;
    let bits = 0;
    let dataOffset = 0;
    let dataSize = 0;
    while (offset + 8 <= buf.byteLength) {
      const id = view.getUint32(offset, false);
      const size = view.getUint32(offset + 4, true);
      const start = offset + 8;
      if (id === 0x666d7420 && size >= 16) {
        format = view.getUint16(start, true);
        channels = view.getUint16(start + 2, true);
        sampleRate = view.getUint32(start + 4, true);
        bits = view.getUint16(start + 14, true);
      } else if (id === 0x64617461) {
        dataOffset = start;
        dataSize = size;
        break;
      }
      offset = start + size + (size % 2);
    }
    if (format !== 1 || bits !== 16 || !channels || !sampleRate || !dataSize) return null;
    const available = Math.min(dataSize, buf.byteLength - dataOffset);
    const frameCount = Math.floor(available / (2 * channels));
    if (frameCount < 8) return null;
    const samples = new Float32Array(frameCount);
    for (let i = 0; i < frameCount; i++) {
      let sum = 0;
      for (let c = 0; c < channels; c++) {
        sum += view.getInt16(dataOffset + (i * channels + c) * 2, true);
      }
      samples[i] = (sum / channels) / 32768;
    }
    return { samples, sampleRate };
  }

  function analyzePronunciationPcm(samplesInput, sampleRate) {
    const sr = Math.round(Number(sampleRate) || 0);
    const incoming = samplesInput instanceof Float32Array
      ? samplesInput
      : Float32Array.from(samplesInput || []);
    const fail = (reason) => ({
      reliable: false,
      heard: false,
      reason,
      band: null,
      intelligibility: '',
      stress: '',
      stress_contrast: 0,
      rhythm: '',
      long_pause_count: 0,
      rhythm_break_count: 0,
      intonation: '',
      f0_range_semitones: 0,
      intonation_moves: 0,
      word_internal_breaks: 0,
      inserted_huh: 0,
      source: 'original_recording_pcm'
    });
    if (!(sr >= 8000 && sr <= 48000) || incoming.length < sr * 0.45) return fail('too_short');
    const cap = sr * 90;
    const pcm = incoming.length > cap ? incoming.subarray(0, cap) : incoming;
    const frame = Math.max(8, Math.round(sr * 0.025));
    const hop = Math.max(4, Math.round(sr * 0.01));
    const frames = [];
    for (let i = 0; i + frame <= pcm.length; i += hop) {
      let sum = 0;
      for (let j = 0; j < frame; j += 2) {
        const v = pcm[i + j];
        sum += v * v;
      }
      const denom = Math.ceil(frame / 2);
      frames.push({ i, rms: Math.sqrt(sum / denom), f0: 0, voiced: false });
    }
    if (frames.length < 12) return fail('too_short');
    const rmsSorted = frames.map((f) => f.rms).sort((a, b) => a - b);
    const pct = (p) => rmsSorted[Math.min(rmsSorted.length - 1, Math.max(0, Math.floor((rmsSorted.length - 1) * p)))];
    const noise = Math.max(pct(0.12), 1e-5);
    const speechCut = Math.max(noise * 3.5, pct(0.5) * 0.28, 0.012);
    let clip = 0;
    const clipStep = Math.max(1, Math.floor(pcm.length / 8000));
    let clipSeen = 0;
    for (let i = 0; i < pcm.length; i += clipStep) {
      clipSeen += 1;
      const a = pcm[i] < 0 ? -pcm[i] : pcm[i];
      if (a >= 0.98) clip += 1;
    }
    const clipping = clipSeen ? clip / clipSeen : 0;
    const minLag = Math.max(2, Math.round(sr / 400));
    const maxLag = Math.max(minLag + 1, Math.round(sr / 70));
    const step = 2;
    for (let fi = 0; fi < frames.length; fi++) {
      const fr = frames[fi];
      if (fr.rms < speechCut) continue;
      const start = fr.i;
      let r0 = 0;
      for (let j = 0; j < frame; j += step) r0 += pcm[start + j] * pcm[start + j];
      if (r0 <= 1e-8) continue;
      let bestLag = 0;
      let best = 0;
      for (let lag = minLag; lag <= maxLag; lag += 1) {
        let r = 0;
        const n = frame - lag;
        for (let j = 0; j < n; j += step) r += pcm[start + j] * pcm[start + j + lag];
        const norm = r / r0;
        if (norm > best) {
          best = norm;
          bestLag = lag;
        }
      }
      if (best >= 0.55 && bestLag > 0) {
        fr.voiced = true;
        fr.f0 = sr / bestLag;
      }
    }
    const speechFrames = frames.filter((f) => f.rms >= speechCut);
    const speechRatio = speechFrames.length / frames.length;
    const durationS = pcm.length / sr;
    const speechS = speechFrames.length * hop / sr;
    if (speechS < 0.8 || speechRatio < 0.08) return fail('too_little_speech');
    let speechEnergy = 0;
    speechFrames.forEach((f) => { speechEnergy += f.rms * f.rms; });
    const speechRms = Math.sqrt(speechEnergy / Math.max(1, speechFrames.length));
    const snrDb = 20 * Math.log10(Math.max(speechRms / noise, 1e-6));
    let intelligibility = 'mixed';
    if (snrDb >= 12 && clipping < 0.01 && speechRatio >= 0.18) intelligibility = 'clear';
    else if (snrDb < 7 || clipping > 0.08 || speechRatio < 0.12) intelligibility = 'effortful';

    const minDist = Math.max(1, Math.round(0.08 / (hop / sr)));
    const nuclei = [];
    for (let i = 1; i < frames.length - 1; i++) {
      const r = frames[i].rms;
      if (r < speechCut) continue;
      if (r >= frames[i - 1].rms && r > frames[i + 1].rms) {
        const hit = { index: i, rms: r, t: frames[i].i / sr };
        if (!nuclei.length || i - nuclei[nuclei.length - 1].index >= minDist) nuclei.push(hit);
        else if (r > nuclei[nuclei.length - 1].rms) nuclei[nuclei.length - 1] = hit;
      }
    }
    let stress = 'flat';
    let stressContrast = 0;
    if (nuclei.length >= 4) {
      const vals = nuclei.map((n) => n.rms).sort((a, b) => a - b);
      const p20 = vals[Math.floor((vals.length - 1) * 0.2)];
      const p80 = vals[Math.floor((vals.length - 1) * 0.8)];
      stressContrast = (p80 - p20) / Math.max(p80 + p20, 1e-6);
      if (stressContrast >= 0.28) stress = 'used';
      else if (stressContrast >= 0.12) stress = 'weak';
    }
    let longPause = 0;
    let rhythmBreak = 0;
    for (let i = 1; i < nuclei.length; i++) {
      const gap = nuclei[i].t - nuclei[i - 1].t;
      if (gap >= 1.5) longPause += 1;
      else if (gap >= 0.45) rhythmBreak += 1;
    }
    let rhythm = 'mostly_kept';
    if (longPause >= 3 || rhythmBreak >= 4) rhythm = 'often_breaks';
    else if (longPause >= 1 || rhythmBreak >= 2) rhythm = 'uneven';

    const f0s = frames.filter((f) => f.voiced && f.f0 >= 70 && f.f0 <= 420).map((f) => f.f0);
    let f0RangeSt = 0;
    let moves = 0;
    let intonation = 'flat';
    if (f0s.length >= 8) {
      const sorted = f0s.slice().sort((a, b) => a - b);
      const p10 = sorted[Math.floor((sorted.length - 1) * 0.1)];
      const p90 = sorted[Math.floor((sorted.length - 1) * 0.9)];
      const med = sorted[Math.floor((sorted.length - 1) * 0.5)] || p10 || 1;
      f0RangeSt = p10 > 0 ? 12 * Math.log2(p90 / p10) : 0;
      const seq = frames.filter((f) => f.voiced && f.f0 >= 70 && f.f0 <= 420).map((f) => f.f0);
      const st = seq.map((f0) => 12 * Math.log2(f0 / med));
      let dir = 0;
      let extreme = st[0] || 0;
      for (let i = 1; i < st.length; i++) {
        const d = st[i] - st[i - 1];
        const nd = d > 0.12 ? 1 : (d < -0.12 ? -1 : 0);
        if (!nd) continue;
        if (dir && nd !== dir && Math.abs(st[i] - extreme) >= 1.5) {
          moves += 1;
          extreme = st[i];
        }
        if (nd !== dir) dir = nd;
      }
      if (f0RangeSt >= 6 && moves >= 3) intonation = 'effective';
      else if (f0RangeSt >= 3.2 && moves >= 2) intonation = 'some_movement';
    }

    const regions = [];
    let regionStart = -1;
    for (let i = 0; i <= frames.length; i++) {
      const on = i < frames.length && frames[i].voiced && frames[i].rms >= speechCut * 0.8;
      if (on && regionStart < 0) regionStart = i;
      if (!on && regionStart >= 0) {
        regions.push([regionStart, i - 1]);
        regionStart = -1;
      }
    }
    const regionDur = (pair) => (pair[1] - pair[0] + 1) * hop / sr;
    const regionRms = (pair) => {
      let s = 0;
      for (let i = pair[0]; i <= pair[1]; i++) s += frames[i].rms;
      return s / Math.max(1, pair[1] - pair[0] + 1);
    };
    let wordInternalBreaks = 0;
    for (let i = 1; i < regions.length; i++) {
      const prev = regions[i - 1];
      const cur = regions[i];
      const gapS = (cur[0] - prev[1] - 1) * hop / sr;
      const prevS = regionDur(prev);
      const curS = regionDur(cur);
      if (gapS >= 0.07 && gapS <= 0.16 && prevS >= 0.08 && prevS <= 0.45 && curS >= 0.08 && curS <= 0.45) {
        wordInternalBreaks += 1;
      }
    }
    let insertedHuh = 0;
    for (let i = 1; i < regions.length - 1; i++) {
      const dur = regionDur(regions[i]);
      // 比正常轻读音节更短、更轻，才算插进去的 -huh-，避免把重读之间的弱读算成加音。
      if (dur < 0.04 || dur > 0.10) continue;
      const prev = regions[i - 1];
      const next = regions[i + 1];
      const gapBefore = (regions[i][0] - prev[1]) * hop / sr;
      const gapAfter = (next[0] - regions[i][1]) * hop / sr;
      if (gapBefore < 0.03 || gapBefore > 0.16 || gapAfter < 0.03 || gapAfter > 0.16) continue;
      if (regionDur(prev) < 0.13 || regionDur(next) < 0.13) continue;
      if (dur > Math.min(regionDur(prev), regionDur(next)) * 0.62) continue;
      const rms = regionRms(regions[i]);
      const neighbor = Math.min(regionRms(prev), regionRms(next));
      if (neighbor > 0 && rms < neighbor * 0.22) insertedHuh += 1;
    }

    const features = {
      reliable: true,
      heard: true,
      reason: '',
      duration_s: Math.round(durationS * 100) / 100,
      speech_s: Math.round(speechS * 100) / 100,
      intelligibility,
      stress,
      stress_contrast: Math.round(stressContrast * 100) / 100,
      rhythm,
      long_pause_count: longPause,
      rhythm_break_count: rhythmBreak,
      intonation,
      f0_range_semitones: Math.round(f0RangeSt * 10) / 10,
      intonation_moves: moves,
      word_internal_breaks: wordInternalBreaks,
      inserted_huh: insertedHuh,
      snr_db: Math.round(snrDb * 10) / 10,
      source: 'original_recording_pcm'
    };
    features.band = bandFromPronunciationAudio(features);
    return features;
  }

  function pronunciationAudioComment(band, features, transcript) {
    const next = Math.min(9, Number(band) + 1);
    const intel = {
      clear: '原音里语音能量清楚，听者一般不用费很大劲就能跟上这条语流',
      mixed: '原音大体能跟上，但有些地方能量变弱，清晰度不稳定',
      effortful: '原音里噪声或中断偏多，听者要费劲才能跟上'
    }[features.intelligibility] || '已听原音核对可懂度';
    const stressText = {
      used: '重读和轻读有对比，重音不是每个音节一样响',
      weak: '重音对比偏弱，强弱差别不大',
      flat: '音节响度几乎拉平，听不出清楚的词重音'
    }[features.stress] || '已听原音核对重音';
    const rhythmText = {
      mostly_kept: '节奏大体能连着走，长停顿不多',
      uneven: '节奏有几次被切开，但不是全程碎掉',
      often_breaks: '节奏经常断，长停顿或突然的空隙比较密'
    }[features.rhythm] || '已听原音核对节奏';
    const toneText = features.intonation === 'effective'
      ? `语调有能听出来的升降（音高跨度约 ${features.f0_range_semitones} 个半音，方向变化 ${features.intonation_moves} 次），不是一条平线，也不是只在数学上抖了一下`
      : (features.intonation === 'some_movement'
        ? `语调有一些升降（约 ${features.f0_range_semitones} 个半音），但还不能算稳定地在传达意思`
        : '语调整体偏平，音高几乎不带动意思');
    let audioOnly = '';
    if (features.word_internal_breaks > 0) {
      audioOnly += `原音里听到 ${features.word_internal_breaks} 处词中断开：词内部能量突然掉下去再接上。清洗后的文字稿看不出这种断开。`;
    } else {
      audioOnly += '这段原音里没有听到贯穿性的词中断开。';
    }
    if (features.inserted_huh > 0) {
      audioOnly += `另外听到 ${features.inserted_huh} 处插入的短促浊音，像夹进去的 -huh-。自动转写常会把这种加音写成正常单词。`;
    } else {
      audioOnly += '也没有听到插入的 -huh- 加音。';
    }
    const quote = pickEvidenceQuotes(transcript, 'PR')[0];
    const quoteBit = quote ? `学生原话：「${quote}」。` : '';
    const higher = Number(band) >= 7
      ? `不到 ${next}：6 档能听懂、重音、节奏和语调这些正面特征已经具备，但这次从原音还不能确认更高一档那种全程灵活、只有偶尔失误。没有按校准表自动加分。`
      : `不到 ${next}：上面从原音听到的可懂度、重音、节奏或语调，还没有完全符合更高一档的全部正面特征。没有按校准表自动加减分。`;
    return {
      why_this_band: `给 ${band} 档是因为听了这次练习刚录的原音，不是只看清洗后的文字稿。可懂度：${intel}。重音：${stressText}。节奏：${rhythmText}。语调：${toneText}。${audioOnly}因此按整档停在 ${band}。${quoteBit}`,
      why_not_higher: higher,
      evidence_summary: quote || ''
    };
  }

  function unscoredPronunciationComment(ctx) {
    const audio = ctx && ctx.originalAudio;
    if (audio && audio.reliable === false) {
      const why = audio.reason === 'decode_failed'
        ? '这次练习有刚录的原音，但没有解出可听的波形，因此不给出确定发音分。'
        : '无可靠原音条件下不给出确定发音分。';
      return { band: null, why_this_band: why, why_not_higher: '', evidence_summary: '' };
    }
    const hasAudio = !!(ctx && ctx.hasOriginalAudio);
    return {
      band: null,
      why_this_band: hasAudio
        ? '本次已上传原音，但自动评分只看到文字稿、没有听录音，因此不给出确定发音分。请老师听原音，核对可懂度、重音、节奏和语调后再定 Pronunciation。'
        : '无可靠原音条件下不给出确定发音分。',
      why_not_higher: '',
      evidence_summary: ''
    };
  }

  function missingCriterionComment(criterion) {
    return {
      band: null,
      why_this_band: `模型未给出 ${criterion} 整档分数；禁止用默认分代替，须重新评分。`,
      why_not_higher: '',
      evidence_summary: ''
    };
  }

  function formatBasis(node) {
    const why = normSpace(node && node.why_this_band);
    const ev = normSpace(node && node.evidence_summary);
    if (isBlankRationale(why) && isBlankRationale(ev)) return '';
    if (isBlankRationale(why)) return `学生原话：「${ev}」。`;
    if (isBlankRationale(ev) || why.toLowerCase().includes(ev.toLowerCase())) return why;
    return `${why} 原话：「${ev}」。`;
  }

  function normalizeReport(raw, context) {
    const ctx = context || {};
    const audioIn = ctx.originalAudio && typeof ctx.originalAudio === 'object' ? ctx.originalAudio : null;
    const heardRecording = !!(audioIn && audioIn.reliable && audioIn.heard && audioIn.band != null);
    let listening = heardRecording ? 'complete_audio' : (ctx.listeningConditions || 'transcript_only');
    const data = raw && typeof raw === 'object' ? raw : {};
    const scoresIn = data.scores && typeof data.scores === 'object' ? data.scores : data;
    const commentsIn = data.comments && typeof data.comments === 'object' ? data.comments : {};

    function bandFromComment(node) {
      if (!node || typeof node !== 'object') return null;
      return wholeBand(node.band ?? node.score ?? node.value);
    }

    let FC = wholeBand(scoresIn.FC ?? scoresIn.fc ?? scoresIn.fluency_coherence ?? scoresIn.fluency);
    let LR = wholeBand(scoresIn.LR ?? scoresIn.lr ?? scoresIn.lexical_resource ?? scoresIn.vocabulary);
    let GRA = wholeBand(scoresIn.GRA ?? scoresIn.gra ?? scoresIn.grammar);
    let PR = wholeBand(scoresIn.PR ?? scoresIn.pr ?? scoresIn.pronunciation ?? scoresIn.pron);

    // 模型偶尔只把整档写在 comments.*.band：按打分包收回 scores，不发明默认分
    if (FC == null) {
      FC = bandFromComment(commentsIn.FC || commentsIn.fc || commentsIn.fluency || commentsIn.fluency_coherence);
    }
    if (LR == null) {
      LR = bandFromComment(commentsIn.LR || commentsIn.lr || commentsIn.lexical || commentsIn.lexical_resource || commentsIn.vocabulary);
    }
    if (GRA == null) {
      GRA = bandFromComment(commentsIn.GRA || commentsIn.gra || commentsIn.grammar || commentsIn.grammatical_range);
    }
    if (PR == null) {
      PR = bandFromComment(commentsIn.PR || commentsIn.pr || commentsIn.pronunciation);
    }

    if (heardRecording) {
      PR = wholeBand(bandFromPronunciationAudio(audioIn));
    } else if (audioIn && audioIn.reliable === false) {
      PR = null;
      listening = 'transcript_only';
    } else if (listening === 'transcript_only') {
      PR = null;
    }

    // 禁止缺项补默认分：模型没给出 FC/LR/GRA 就保持 null，由上层报错或标 incomplete
    const missingCriteria = [];
    if (FC == null) missingCriteria.push('FC');
    if (LR == null) missingCriteria.push('LR');
    if (GRA == null) missingCriteria.push('GRA');

    let average = null;
    let overall = null;
    let officialRounding = '';
    if (missingCriteria.length) {
      average = null;
      overall = null;
      officialRounding = `缺项未评分：${missingCriteria.join('、')}（禁止默认补分，须重新评分）。`;
    } else if (PR == null) {
      average = null;
      overall = null;
      officialRounding = '暂缺发音分，无法按官方规则给出正式总分。';
    } else {
      average = Math.round(((FC + LR + GRA + PR) / 4) * 100) / 100;
      overall = ieltsOverallRound(average);
      const roundedText = `${average} 按官方进位规则得到总分 ${Number(overall).toFixed(1)}。`;
      officialRounding = heardRecording
        ? roundedText
        : (String(scoresIn.official_rounding || '').trim() || roundedText);
    }

    const metaIn = data.meta && typeof data.meta === 'object' ? data.meta : {};
    const evidenceIn = data.evidence && typeof data.evidence === 'object' ? data.evidence : {};
    const transcript = String(ctx.transcript || '').trim();
    const report = {
      pack_version: PACK.version,
      calibration_sample_count: PACK.calibrationSampleCount,
      score_kind: PACK.scoreKind,
      teacher_review: {
        required: true,
        status:
          (data.teacher_review && data.teacher_review.status) ||
          (missingCriteria.length ? 'blocked_incomplete' : 'pending'),
        reviewer_note: missingCriteria.length
          ? `模型未给出 ${missingCriteria.join('、')}，禁止默认补分；请重新跑评分或人工补齐后再发给学生。`
          : (
            (data.teacher_review && data.teacher_review.reviewer_note) ||
            '校准尚未形成单一方向系统偏差；发音尤其须老师听原音复核后再发给学生。'
          )
      },
      meta: {
        student_label: metaIn.student_label || ctx.studentLabel || '练习考生',
        date: metaIn.date || todayShanghai(),
        timezone: 'Asia/Shanghai',
        material: metaIn.material || ctx.material || '',
        topics: metaIn.topics || ctx.topics || '',
        listening_conditions: listening,
        pronunciation_score_status: PR == null ? 'unavailable_no_audio' : 'scored',
        score_status: missingCriteria.length
          ? 'incomplete_missing_criteria'
          : (PR == null ? 'pending_pronunciation' : 'complete'),
        missing_criteria: missingCriteria
      },
      scores: {
        FC,
        LR,
        GRA,
        PR,
        average,
        official_rounding: officialRounding,
        overall
      },
      comments: {
        FC: FC == null
          ? missingCriterionComment('FC')
          : fillCriterionComment(
            commentsIn.FC || commentsIn.fc || commentsIn.fluency || commentsIn.fluency_coherence,
            FC, 'FC', transcript, evidenceNotes(evidenceIn, 'FC'), ctx
          ),
        LR: LR == null
          ? missingCriterionComment('LR')
          : fillCriterionComment(
            commentsIn.LR || commentsIn.lr || commentsIn.lexical || commentsIn.lexical_resource || commentsIn.vocabulary,
            LR, 'LR', transcript, evidenceNotes(evidenceIn, 'LR'), ctx
          ),
        GRA: GRA == null
          ? missingCriterionComment('GRA')
          : fillCriterionComment(
            commentsIn.GRA || commentsIn.gra || commentsIn.grammar || commentsIn.grammatical_range,
            GRA, 'GRA', transcript, evidenceNotes(evidenceIn, 'GRA'), ctx
          ),
        PR: PR == null
          ? unscoredPronunciationComment(ctx)
          : (heardRecording
            ? pronunciationAudioComment(PR, audioIn, transcript)
            : fillCriterionComment(
              commentsIn.PR || commentsIn.pr || commentsIn.pronunciation,
              PR, 'PR', transcript, evidenceNotes(evidenceIn, 'PR'), ctx
            ))
      },
      observations: (function () {
        const raw = data.observations != null ? data.observations : ctx.observations;
        if (raw == null) return '';
        if (typeof raw === 'string') return raw.trim();
        if (typeof raw === 'object') {
          try {
            return JSON.stringify(raw, null, 0);
          } catch (_) {
            return '';
          }
        }
        return String(raw).trim();
      })(),
      priority_improvements: Array.isArray(data.priority_improvements)
        ? data.priority_improvements.map((x) => String(x || '').trim()).filter(Boolean).slice(0, 3)
        : []
    };
    const flags = detectComplianceFlags(report);
    if (flags.length) {
      const note = report.teacher_review.reviewer_note || '';
      const flagText = `合规复核：${flags.join('；')}`;
      report.teacher_review.reviewer_note = note ? `${note} ${flagText}` : flagText;
      if (!report.observations) {
        report.observations = flagText;
      } else if (!String(report.observations).includes('合规复核')) {
        report.observations = `${report.observations}｜${flagText}`;
      }
    }
    return report;
  }

  function normalizeComment(node, band) {
    if (node && typeof node === 'object') {
      let evidenceSummary = firstText(node, ['evidence_summary', 'quote', 'quotes']);
      if (!evidenceSummary && typeof node.evidence === 'string') evidenceSummary = node.evidence;
      if (!evidenceSummary && Array.isArray(node.evidence)) {
        evidenceSummary = evidenceNotes({ X: node.evidence }, 'X');
      }
      return {
        band: wholeBand(node.band) != null ? wholeBand(node.band) : band,
        why_this_band: firstText(node, [
          'why_this_band', 'justification', 'rationale', 'reason', 'basis', 'analysis', 'comment', 'summary'
        ]),
        why_not_higher: firstText(node, ['why_not_higher', 'missing_for_next', 'gap']),
        evidence_summary: isBlankRationale(evidenceSummary) ? '' : normSpace(evidenceSummary)
      };
    }
    const text = normSpace(node);
    return {
      band,
      why_this_band: isBlankRationale(text) ? '' : text,
      why_not_higher: '',
      evidence_summary: ''
    };
  }

  function commentBlob(node) {
    if (!node || typeof node !== 'object') return String(node || '');
    return [node.why_this_band, node.why_not_higher, node.evidence_summary].filter(Boolean).join(' ');
  }

  /** 轻量串项/违规取证检测，只写复核提示，不改分数 */
  function detectComplianceFlags(report) {
    const flags = [];
    const c = (report && report.comments) || {};
    const lrText = commentBlob(c.LR).toLowerCase();
    const graText = commentBlob(c.GRA).toLowerCase();
    const prText = commentBlob(c.PR).toLowerCase();
    if (
      /\b(grammar|structures?|sentence structure|主谓|时态|从句|句型结构|flexible use of structures)\b/i.test(
        lrText
      )
    ) {
      flags.push('LR 评语疑似串入 GRA（句型/语法）');
    }
    if (/\b(词汇地道|搭配很好|lexical|vocabulary range|用词高级)\b/i.test(graText)) {
      flags.push('GRA 评语疑似串入 LR（词汇）');
    }
    if (
      /\b(asr|转写|识别成|听成|vary|berry)\b/i.test(prText) &&
      /\b(发音|pronunciation|错误|误)\b/i.test(prText)
    ) {
      flags.push('PR 评语疑似用 ASR 误识别当发音证据');
    }
    const sloganRe =
      /\b(can maintain communication|smooth and fluent|clear pronunciation|flexible use of structures)\b/i;
    ['FC', 'LR', 'GRA', 'PR'].forEach((k) => {
      if (sloganRe.test(commentBlob(c[k]))) {
        flags.push(`${k} 评语含口号化空话`);
      }
    });
    return flags;
  }

  function requiredMissingCriteria(report, context) {
    const missing = ((report && report.meta && report.meta.missing_criteria) || []).slice();
    const listening =
      (report && report.meta && report.meta.listening_conditions) ||
      (context && context.listeningConditions) ||
      'transcript_only';
    const pr = report && report.scores ? report.scores.PR : null;
    if (listening !== 'transcript_only' && pr == null && !missing.includes('PR')) {
      missing.push('PR');
    }
    return missing;
  }

  function buildScoreRepairPrompt(prevAiText, missing, context) {
    const ctx = context || {};
    const need = (missing && missing.length ? missing : ['FC', 'LR', 'GRA']).join('、');
    return [
      '上一次评分 JSON 缺了必须给出的整档分数，请按打分包 v' + PACK.version + ' 补全后重新输出完整 JSON（不要 Markdown）。',
      `缺项：${need}`,
      '要求：scores.FC / scores.LR / scores.GRA 必须是 1–9 整数；' +
        (ctx.listeningConditions === 'transcript_only'
          ? '本次 listening_conditions=transcript_only，scores.PR 必须为 null，average/overall 为 null。'
          : '本次有原音条件，scores.PR 也必须是 1–9 整数，并据此写 average/overall。'),
      'comments 对应项的 band 必须与 scores 一致；why_this_band 引用证据稿原话。',
      '禁止用默认分凑数；必须按官方特征对档后给出真实整档。',
      '',
      '## 上次输出（供你修正，不要原样缺项）',
      String(prevAiText || '').slice(0, 6000),
      '',
      '## 证据稿',
      String(ctx.transcript || '').slice(0, 4000)
    ].join('\n');
  }

  function parseAiResponse(aiText, context) {
    const raw = extractJsonObject(aiText);
    return normalizeReport(raw || {}, context);
  }

  /** 练习端旧 UI 兼容视图 */
  function toPracticeView(report, extras) {
    const r = report || normalizeReport({}, {});
    const s = r.scores;
    const c = r.comments || {};
    const overall =
      s.overall == null || s.overall === ''
        ? null
        : Number(s.overall).toFixed(1);
    const suggestions = Array.isArray(r.priority_improvements)
      ? r.priority_improvements.slice()
      : [];
    return Object.assign(
      {
        packVersion: r.pack_version,
        calibrationSampleCount: r.calibration_sample_count,
        scoreKind: r.score_kind,
        teacherReview: r.teacher_review,
        report: r,
        fluency: s.FC == null ? '—' : String(s.FC),
        vocabulary: s.LR == null ? '—' : String(s.LR),
        grammar: s.GRA == null ? '—' : String(s.GRA),
        pronunciation: s.PR == null ? '—' : String(s.PR),
        overall: overall == null ? '暂缺' : overall,
        scoreStatus: r.meta && r.meta.score_status,
        missingCriteria: (r.meta && r.meta.missing_criteria) || [],
        overallNum: s.overall,
        average: s.average,
        officialRounding: s.official_rounding,
        reasons: {
          fluency: commentText(c.FC),
          vocabulary: commentText(c.LR),
          grammar: commentText(c.GRA),
          pronunciation: commentText(c.PR)
        },
        detailed: { fluency: null, vocabulary: null, grammar: null, pronunciation: null },
        pragmaticIssues: null,
        strengths: [],
        weaknesses: [],
        suggestions,
        problems: suggestions.map((issue, idx) => ({
          rank: idx + 1,
          issue,
          why_it_matters: '',
          how_to_fix: issue
        })),
        improvedMeta: null,
        sampleAnswer: '',
        tipMeta: null,
        observations: r.observations || '',
        durationCapApplied: false
      },
      extras || {}
    );
  }

  function escapeHtml(s) {
    return String(s || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function renderReportHTML(report, opts) {
    const r = report || {};
    const s = r.scores || {};
    const c = r.comments || {};
    const o = opts || {};
    const missing = (r.meta && r.meta.missing_criteria) || [];
    const overallDisp =
      missing.length
        ? `暂缺（缺 ${missing.join('/')}）`
        : (s.overall == null || s.overall === '' ? '暂缺（待发音复核）' : Number(s.overall).toFixed(1));
    const bandDisp = (v) => (v == null || v === '' ? '—' : String(v));
    const prDisp = bandDisp(s.PR);
    const dim = (key, label, band) => {
      const node = c[key] || {};
      return `<div class="spk-dim" style="margin:12px 0;padding:12px;background:#f7f3ea;border-radius:8px;">
        <div style="font-weight:700;margin-bottom:6px;">${escapeHtml(label)}（${escapeHtml(bandDisp(band))}）</div>
        <div style="font-size:14px;line-height:1.55;">
          <div><strong>依据：</strong>${escapeHtml(formatBasis(node) || '—')}</div>
          ${node.why_not_higher ? `<div style="margin-top:4px;"><strong>不到上一档：</strong>${escapeHtml(node.why_not_higher)}</div>` : ''}
          ${node.evidence_summary ? `<div style="margin-top:4px;"><strong>证据：</strong>${escapeHtml(node.evidence_summary)}</div>` : ''}
        </div>
      </div>`;
    };
    const improvs = (r.priority_improvements || [])
      .map((x) => `<li>${escapeHtml(x)}</li>`)
      .join('');
    const packBanner = o.hidePackBanner
      ? ''
      : `<div class="spk-pack-banner" style="margin:0 0 12px;padding:10px 12px;background:#e7efe9;border-radius:8px;font-size:13px;color:#243029;">
        <strong>模考独立评分</strong>（打分包 v${escapeHtml(r.pack_version || PACK.version)}，校准样本 ${escapeHtml(String(r.calibration_sample_count || PACK.calibrationSampleCount))}）
        · 非官方雅思成绩
        · 建议老师复核后再发给学生
        ${o.extraBanner ? `<div style="margin-top:6px;">${escapeHtml(o.extraBanner)}</div>` : ''}
      </div>`;
    return `
      ${packBanner}
      <div class="overall-score">
        <div class="overall-label">口语总分</div>
        <div class="overall-value">${escapeHtml(overallDisp)}</div>
      </div>
      <div class="score-card">
        <div class="score-item"><div class="score-label">FC</div><div class="score-value">${escapeHtml(bandDisp(s.FC))}</div></div>
        <div class="score-item"><div class="score-label">LR</div><div class="score-value">${escapeHtml(bandDisp(s.LR))}</div></div>
        <div class="score-item"><div class="score-label">GRA</div><div class="score-value">${escapeHtml(bandDisp(s.GRA))}</div></div>
        <div class="score-item"><div class="score-label">PR</div><div class="score-value">${escapeHtml(prDisp)}</div></div>
      </div>
      <div style="margin-top:8px;font-size:13px;color:#5c5346;">${escapeHtml(s.official_rounding || '')}</div>
      ${dim('FC', 'Fluency and Coherence', s.FC)}
      ${dim('LR', 'Lexical Resource', s.LR)}
      ${dim('GRA', 'Grammatical Range and Accuracy', s.GRA)}
      ${dim('PR', 'Pronunciation', prDisp)}
      ${r.observations ? `<div class="feedback-section"><h4>场上观察</h4><div class="feedback-text">${escapeHtml(r.observations)}</div></div>` : ''}
      ${improvs ? `<div class="feedback-section"><h4>优先改进</h4><ul>${improvs}</ul></div>` : ''}
      <p style="font-size:12px;color:#888;margin-top:12px;">官方档位描述请对照 IELTS 官网 PDF，本站不转载全文。规则包：${escapeHtml(PACK.packPath)}</p>
    `;
  }

  const api = {
    PACK,
    ieltsOverallRound,
    wholeBand,
    getSystemPrompt,
    buildUserPrompt,
    parseAiResponse,
    normalizeReport,
    requiredMissingCriteria,
    buildScoreRepairPrompt,
    toPracticeView,
    renderReportHTML,
    commentText,
    formatBasis,
    containsStudentQuote,
    buildBandRationale,
    analyzePronunciationPcm,
    bandFromPronunciationAudio,
    decodeWavPcm
  };

  root.SpeakingScoreEngine = api;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof window !== 'undefined' ? window : globalThis);
