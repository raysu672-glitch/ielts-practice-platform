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
comments.FC/LR/GRA/PR 各含 band, why_this_band, why_not_higher, evidence_summary（引用学生英文原话）。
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
- 四项 comments 必须含 why_this_band / why_not_higher / evidence_summary，证据引用原话
- priority_improvements 最多 3 条，针对卡住升档的点
- 只输出 JSON`;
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
        FC: normalizeComment(commentsIn.FC || commentsIn.fc, FC),
        LR: normalizeComment(commentsIn.LR || commentsIn.lr, LR),
        GRA: normalizeComment(commentsIn.GRA || commentsIn.gra, GRA),
        PR: PR == null
          ? {
              band: null,
              why_this_band: '无可靠原音条件下不给出确定发音分。',
              why_not_higher: '',
              evidence_summary: ''
            }
          : normalizeComment(commentsIn.PR || commentsIn.pr, PR)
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
      return {
        band: wholeBand(node.band) != null ? wholeBand(node.band) : band,
        why_this_band: String(node.why_this_band || node.justification || '').trim(),
        why_not_higher: String(node.why_not_higher || '').trim(),
        evidence_summary: String(node.evidence_summary || node.evidence || '').trim()
      };
    }
    const text = String(node || '').trim();
    return {
      band,
      why_this_band: text,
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
          <div><strong>依据：</strong>${escapeHtml(node.why_this_band || '—')}</div>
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
    commentText
  };

  root.SpeakingScoreEngine = api;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof window !== 'undefined' ? window : globalThis);
