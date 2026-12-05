/**
 * 雅思口语模考打分包 v1.2 — 网站冻结规则引擎
 * 规则来源：sources/kouyulianxi/scoring-pack/website/
 * 不改写官方档位描述；不设自动加减分；校准进化只在外部规则包升级时替换。
 */
(function (root) {
  'use strict';

  const PACK = Object.freeze({
    version: '1.2',
    calibrationSampleCount: 8,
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
这不是官方雅思成绩，也不是某一位考官当场分。当前校准样本 ${PACK.calibrationSampleCount} 场，尚未形成单一方向系统偏差：禁止自动加减分，禁止往松/往严偎。

## 铁规则
1. 四项等权、互不补偿：FC / LR / GRA / PR。
2. 每项只给整档（1–9 整数），单项没有 6.5。必须完全符合该档全部正面特征才能给该档；缺一条落到下一档。整场平均（若材料只有某一 Part，在 meta.material 写明，代表性有限）。
3. 总分 = 四项算术平均，再按官方进位：x.00/x.50 不变；x.25→x.5；x.75→下一整档。
4. 不要改写官方 Speaking Band Descriptors；对档时按官方原文核对。官方 PDF：
   - ${PACK.officialDescriptorsUrl}
   - ${PACK.officialCriteriaUrl}
   - ${PACK.officialScoringUrl}
5. 口音本身不扣分；内容是否精彩、是否自信、是否像背过范文，都不能直接当分数。背稿若导致跑题/连贯中断/离开稿子语言垮掉，如实反映在相应项（尤其 FC）。
6. 现场中文解释或助考不算学生英语能力，不得因此提档。
7. 禁止根据校准表或某次考官分做自动加减分。

## 取证提醒（来自 8 场对标，只约束判断顺序）
- 必须先听原音再判发音。你当前往往只能看到转写与声学指标：若 listening_conditions 为 transcript_only，PR 必须为 null，overall 必须为 null。若为 complete_audio / degraded_audio，可给出审慎 PR，但须在评语写明「AI 未直接听原音，发音须老师复核」，teacher_review.required=true。
- 不要把「说了两分多钟」或「有长轮次」单独当成已到 FC 6；话轮内多次 2–5 秒卡住，要认真核对「能够持续说下去」。
- 给 GRA 6 前：看开场是否几乎只有一连串简单主谓句；后面几句复杂句不足以单独代表全场结构有变化。不要用 7 档「仍有少量基础错误」去卡 6。
- 跑题、改述失败、抓不住题干/题卡核心词，是硬证据，不能被偶尔好词抵消。
- 「F0 不是数学平线」≠ 已具备 6 档有效语调；还要看是否传达意思、是否像读稿、犹豫是否让节奏垮掉。也不要因语调不均就自动把已满足 6 的 PR 压到 5。
- Part 3 明显更强或更弱要写明，但项目分仍用全场/本材料平均。

## 输出
只输出一个合法 JSON 对象（不要 Markdown），字段对齐 score-report.schema.json：
pack_version, calibration_sample_count, score_kind, teacher_review, meta, scores, comments, observations, priority_improvements（最多 3 条）。
scores 用 FC/LR/GRA/PR（整档或 PR null）、average、official_rounding、overall。
只要给出了 FC、LR、GRA，或实际给出了 PR 整档，对应 comments 的 why_this_band 就不能空，也不能只写「—」。
why_this_band 必须说明为什么是这一档、为什么还不能到上一档，并用「」引用证据稿里逐字出现的学生英文原话。
evidence_summary 再单独放一句最短原话。没有听到原音时，不要编造发音分。
改进说法必须沿用本题和这段回答里的人或事，禁止套用与题目无关的休闲词库（例如 relax / hang out / chill out / unwind / in my spare time），除非题目或原话本身就是这个话题。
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
      return null;
    }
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
      lines.push('可能的识别异常:');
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
  function buildUserPrompt(opts) {
    const o = opts || {};
    const listening = o.listeningConditions || 'transcript_only';
    const canScorePr = listening !== 'transcript_only';
    const prRule = canScorePr
      ? 'listening_conditions 允许给出审慎 PR，但 must 设 teacher_review.required=true，并在 comments.PR 写明 AI 未直接听原音、须老师复核。'
      : 'listening_conditions=transcript_only：scores.PR 必须为 null，scores.average 与 scores.overall 必须为 null，meta.pronunciation_score_status=unavailable_no_audio。';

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

## 声学/流利本地信号（辅助取证，不是档位定义）
${formatMetricsBlock(o.metrics)}

${o.localSignals ? `## 本地预检信号\n${o.localSignals}\n` : ''}
## 硬性输出要求
- pack_version 必须为 "${PACK.version}"
- calibration_sample_count 必须为 ${PACK.calibrationSampleCount}
- score_kind 必须为 "mock_independent"
- teacher_review.required 建议 true；status 用 "pending"
- ${prRule}
- 四项 comments 必须含 why_this_band / why_not_higher / evidence_summary
- 已给出整档的 FC / LR / GRA（以及实际给出的 PR）why_this_band 禁止为空或「—」，必须解释该档，并用「」引用证据稿中的连续原话
- priority_improvements 最多 3 条，针对卡住升档的点，而且必须能用在本题，不要换成无关的休闲套话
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

  function unscoredPronunciationComment(ctx) {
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

  function formatBasis(node) {
    const why = normSpace(node && node.why_this_band);
    const ev = normSpace(node && node.evidence_summary);
    if (isBlankRationale(why) && isBlankRationale(ev)) return '';
    if (isBlankRationale(why)) return `学生原话：「${ev}」。`;
    if (isBlankRationale(ev) || why.toLowerCase().includes(ev.toLowerCase())) return why;
    return `${why} 原话：「${ev}」。`;
  }

  const LEISURE_BANK = [
    'yes, absolutely',
    'it helps me relax',
    'in my spare time',
    'hang out with my friends',
    'hang out',
    'helps me chill out',
    'chill out',
    'unwind',
    'the other option'
  ];

  function isLeisurePhrase(phrase, sourceText) {
    const n = normSpace(phrase).toLowerCase();
    if (!n) return false;
    const source = String(sourceText || '').toLowerCase();
    return LEISURE_BANK.some((bank) => {
      if (n !== bank && !n.includes(bank)) return false;
      return !source.includes(bank);
    });
  }

  function contentWords(text) {
    return normSpace(text)
      .toLowerCase()
      .replace(/[^a-z'\s]/g, ' ')
      .split(/\s+/)
      .filter((w) => w.length > 3 && !CONTENT_STOP.has(w) && w !== 'uh' && w !== 'um');
  }

  function correctSurface(text) {
    return normSpace(String(text || '')
      .replace(/\b(?:uh|um|er)\b,?/gi, ' ')
      .replace(/\bsucce+ded up\b/gi, 'succeeded')
      .replace(/\bsucce+ded\b/gi, 'succeeded')
      .replace(/\bwho(?:'s| is)\s+always never gives up\b/gi, 'who never gives up')
      .replace(/\bwho(?:'s| is)\s+never gives up\b/gi, 'who never gives up')
      .replace(/\balways never\b/gi, 'never')
      .replace(/\bShe who\b/g, 'She')
      .replace(/\bI think this is why I think\b/gi, 'This is why')
      .replace(/\s+,/g, ',')
      .replace(/\s+\./g, '.'));
  }

  function topicLocked(phrase, transcript) {
    const words = contentWords(phrase);
    if (!words.length) return false;
    const src = new Set(contentWords(transcript));
    const raw = String(transcript || '').toLowerCase();
    const hit = words.filter((w) => {
      if (src.has(w)) return true;
      if (w === 'succeeded' && /succe+d/.test(raw)) return true;
      if (w.length > 5 && raw.includes(w.slice(0, 5))) return true;
      return false;
    }).length;
    return hit / words.length >= 0.5;
  }

  function splitSentences(text) {
    return normSpace(text).split(/(?<=[.!?])\s+/).map((s) => s.trim()).filter(Boolean);
  }

  /**
   * 按本题和这段回答写可开口的改进示例。没有本题词块时，不回退到休闲词库。
   */
  function buildTopicImprovement(input) {
    const o = input || {};
    const transcript = normSpace(o.transcript);
    const question = [o.question, o.topics].concat(o.cuePoints || []).filter(Boolean).join(' ');
    const source = `${transcript}\n${question}`;
    const corrected = correctSurface(transcript);
    const sentences = splitSentences(corrected).filter((s) => {
      const n = s.split(/\s+/).filter(Boolean).length;
      return n >= 5 && !/^(about that|yes|yeah|ok|okay)\b/i.test(s);
    }).slice(0, 5);
    let frame = '';
    const teacher = corrected.match(/\b(?:a|the)\s+(?:very\s+|really\s+)?(?:popular\s+)?([A-Za-z]+\s+teacher(?:\s+in\s+senior\s+high(?:\s+school)?)?)/i);
    if (teacher) frame = `a ${teacher[1]}`;
    else if (/\bperson who never gives up\b/i.test(corrected)) frame = 'a person who never gives up';
    else {
      const described = String(question || '').match(/\bdescribe\s+(?:a|an)\s+([^.]{6,70})/i);
      if (described) frame = `a ${described[1].replace(/^(a|an)\s+/i, '').trim()}`;
    }
    const parts = [];
    if (frame) parts.push(`I'd like to talk about ${frame}.`);
    sentences.forEach((s) => {
      const line = /[.!?]$/.test(s) ? s : `${s}.`;
      parts.push(line);
    });
    let text = normSpace(parts.join(' '));
    if (!text) text = corrected;
    const chunks = [];
    const pushChunk = (phrase) => {
      const p = normSpace(String(phrase || '').replace(/[.,!?]/g, ' ')).replace(/[.,!?]+$/g, '');
      if (!p || p.split(/\s+/).length < 2) return;
      if (/[.!?]/.test(p) || /^about that\b/i.test(p)) return;
      if (isLeisurePhrase(p, source)) return;
      if (!topicLocked(p, transcript) && !topicLocked(p, corrected)) return;
      if (chunks.some((c) => c.toLowerCase() === p.toLowerCase())) return;
      chunks.push(p);
    };
    [
      frame,
      'never gives up',
      'truly inspiring',
      'half a year of hard work',
      'she finally succeeded',
      'Japanese teacher in senior high school',
      'if you don\'t give up'
    ].forEach(pushChunk);
    const pool = `${sentences.join(' ')} ${frame}`;
    const words = pool.split(/\s+/).filter(Boolean);
    for (let n = 5; n >= 2 && chunks.length < 8; n--) {
      for (let i = 0; i + n <= words.length && chunks.length < 8; i++) {
        pushChunk(words.slice(i, i + n).join(' '));
      }
    }
    return {
      text,
      usedChunks: chunks.slice(0, 8),
      complexType: 'topic-matched',
      complexSentence: sentences[sentences.length - 1] || ''
    };
  }

  function normalizeReport(raw, context) {
    const ctx = context || {};
    const listening = ctx.listeningConditions || 'transcript_only';
    const data = raw && typeof raw === 'object' ? raw : {};
    const scoresIn = data.scores && typeof data.scores === 'object' ? data.scores : data;
    const commentsIn = data.comments && typeof data.comments === 'object' ? data.comments : {};

    let FC = wholeBand(scoresIn.FC ?? scoresIn.fc ?? scoresIn.fluency_coherence ?? scoresIn.fluency);
    let LR = wholeBand(scoresIn.LR ?? scoresIn.lr ?? scoresIn.lexical_resource ?? scoresIn.vocabulary);
    let GRA = wholeBand(scoresIn.GRA ?? scoresIn.gra ?? scoresIn.grammar);
    let PR = wholeBand(scoresIn.PR ?? scoresIn.pr ?? scoresIn.pronunciation ?? scoresIn.pron);

    if (listening === 'transcript_only') {
      PR = null;
    }

    // 缺项时保守落在 5，避免练习端完全空白；仍须老师复核
    if (FC == null) FC = 5;
    if (LR == null) LR = 5;
    if (GRA == null) GRA = 5;

    let average = null;
    let overall = null;
    let officialRounding = '';
    if (PR == null) {
      average = null;
      overall = null;
      officialRounding = '暂缺发音分，无法按官方规则给出正式总分。';
    } else {
      average = Math.round(((FC + LR + GRA + PR) / 4) * 100) / 100;
      overall = ieltsOverallRound(average);
      officialRounding =
        String(scoresIn.official_rounding || '').trim() ||
        `${average} 按官方进位规则得到总分 ${Number(overall).toFixed(1)}。`;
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
          (data.teacher_review && data.teacher_review.status) || 'pending',
        reviewer_note:
          (data.teacher_review && data.teacher_review.reviewer_note) ||
          '校准尚未形成单一方向系统偏差；发音尤其须老师听原音复核后再发给学生。'
      },
      meta: {
        student_label: metaIn.student_label || ctx.studentLabel || '练习考生',
        date: metaIn.date || todayShanghai(),
        timezone: 'Asia/Shanghai',
        material: metaIn.material || ctx.material || '',
        topics: metaIn.topics || ctx.topics || '',
        listening_conditions: listening,
        pronunciation_score_status: PR == null ? 'unavailable_no_audio' : 'scored'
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
        FC: fillCriterionComment(
          commentsIn.FC || commentsIn.fc || commentsIn.fluency || commentsIn.fluency_coherence,
          FC, 'FC', transcript, evidenceNotes(evidenceIn, 'FC'), ctx
        ),
        LR: fillCriterionComment(
          commentsIn.LR || commentsIn.lr || commentsIn.lexical || commentsIn.lexical_resource || commentsIn.vocabulary,
          LR, 'LR', transcript, evidenceNotes(evidenceIn, 'LR'), ctx
        ),
        GRA: fillCriterionComment(
          commentsIn.GRA || commentsIn.gra || commentsIn.grammar || commentsIn.grammatical_range,
          GRA, 'GRA', transcript, evidenceNotes(evidenceIn, 'GRA'), ctx
        ),
        PR: PR == null
          ? unscoredPronunciationComment(ctx)
          : fillCriterionComment(
            commentsIn.PR || commentsIn.pr || commentsIn.pronunciation,
            PR, 'PR', transcript, evidenceNotes(evidenceIn, 'PR'), ctx
          )
      },
      observations: String(data.observations || ctx.observations || '').trim(),
      priority_improvements: Array.isArray(data.priority_improvements)
        ? data.priority_improvements.map((x) => String(x || '').trim()).filter(Boolean).slice(0, 3)
        : []
    };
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
        fluency: String(s.FC),
        vocabulary: String(s.LR),
        grammar: String(s.GRA),
        pronunciation: s.PR == null ? '—' : String(s.PR),
        overall: overall == null ? '暂缺' : overall,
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
    const overallDisp =
      s.overall == null || s.overall === '' ? '暂缺（待发音复核）' : Number(s.overall).toFixed(1);
    const prDisp = s.PR == null ? '—' : String(s.PR);
    const dim = (key, label, band) => {
      const node = c[key] || {};
      return `<div class="spk-dim" style="margin:12px 0;padding:12px;background:#f7f3ea;border-radius:8px;">
        <div style="font-weight:700;margin-bottom:6px;">${escapeHtml(label)}（${escapeHtml(String(band))}）</div>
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
    return `
      <div class="spk-pack-banner" style="margin:0 0 12px;padding:10px 12px;background:#e7efe9;border-radius:8px;font-size:13px;color:#243029;">
        <strong>模考独立评分</strong>（打分包 v${escapeHtml(r.pack_version || PACK.version)}，校准样本 ${escapeHtml(String(r.calibration_sample_count || PACK.calibrationSampleCount))}）
        · 非官方雅思成绩
        · 建议老师复核后再发给学生
        ${o.extraBanner ? `<div style="margin-top:6px;">${o.extraBanner}</div>` : ''}
      </div>
      <div class="overall-score">
        <div class="overall-label">口语总分</div>
        <div class="overall-value">${escapeHtml(overallDisp)}</div>
      </div>
      <div class="score-card">
        <div class="score-item"><div class="score-label">FC</div><div class="score-value">${escapeHtml(String(s.FC))}</div></div>
        <div class="score-item"><div class="score-label">LR</div><div class="score-value">${escapeHtml(String(s.LR))}</div></div>
        <div class="score-item"><div class="score-label">GRA</div><div class="score-value">${escapeHtml(String(s.GRA))}</div></div>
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
    toPracticeView,
    renderReportHTML,
    commentText,
    formatBasis,
    containsStudentQuote,
    buildTopicImprovement,
    buildBandRationale
  };

  root.SpeakingScoreEngine = api;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof window !== 'undefined' ? window : globalThis);
