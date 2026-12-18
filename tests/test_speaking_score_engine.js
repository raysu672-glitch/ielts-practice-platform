/**
 * 打分包 v1.6 引擎：进位、整档、无原音时 PR/overall 为空
 */
const assert = require('assert');
const path = require('path');
const engine = require(path.join(
  __dirname,
  '..',
  'sources',
  'kouyulianxi',
  'speaking-score-engine.js'
));

assert.strictEqual(engine.ieltsOverallRound(6.25), 6.5);
assert.strictEqual(engine.ieltsOverallRound(6.75), 7);
assert.strictEqual(engine.ieltsOverallRound(5.75), 6);
assert.strictEqual(engine.ieltsOverallRound(6.0), 6);
assert.strictEqual(engine.ieltsOverallRound(6.5), 6.5);

assert.strictEqual(engine.wholeBand(6.4), 6);
assert.strictEqual(engine.wholeBand('7'), 7);
assert.strictEqual(engine.wholeBand(null), null);

const withAudio = engine.normalizeReport(
  {
    scores: { FC: 6, LR: 6, GRA: 5, PR: 6 },
    comments: {
      FC: { why_this_band: '能持续说', why_not_higher: '犹豫仍多', evidence_summary: 'Part 2' }
    },
    priority_improvements: ['少重复开头', '练复杂句', '听原音核发音', '多余应丢弃']
  },
  { listeningConditions: 'degraded_audio', material: '完整模考' }
);
assert.strictEqual(withAudio.pack_version, '1.6');
assert.strictEqual(withAudio.calibration_sample_count, 12);
assert.strictEqual(withAudio.score_kind, 'mock_independent');
assert.strictEqual(withAudio.scores.FC, 6);
assert.strictEqual(withAudio.scores.PR, 6);
assert.strictEqual(withAudio.scores.average, 5.75);
assert.strictEqual(withAudio.scores.overall, 6);
assert.strictEqual(withAudio.priority_improvements.length, 3);
assert.strictEqual(withAudio.teacher_review.required, true);

const noAudio = engine.normalizeReport(
  { scores: { FC: 6, LR: 6, GRA: 6, PR: 7 } },
  { listeningConditions: 'transcript_only' }
);
assert.strictEqual(noAudio.scores.PR, null);
assert.strictEqual(noAudio.scores.overall, null);
assert.strictEqual(noAudio.meta.pronunciation_score_status, 'unavailable_no_audio');

const view = engine.toPracticeView(withAudio);
assert.strictEqual(view.fluency, '6');
assert.strictEqual(view.overall, '6.0');
assert.strictEqual(view.overallNum, 6);

const parsed = engine.parseAiResponse(
  '```json\n{"scores":{"FC":5,"LR":5,"GRA":5,"PR":5},"comments":{},"priority_improvements":[]}\n```',
  { listeningConditions: 'degraded_audio' }
);
assert.strictEqual(parsed.scores.overall, 5);

const JAPANESE_TEACHER = [
  'about that. After about half a year of hard work, uh, she finally succeded up.',
  'Now she is a very popular Japanese teacher in senior high school.',
  "Uh, I think this is why I think she is the kind of person who's always never gives up.",
  'She who always never gives up, which is something I find truly inspiring.',
  "Thanks to her, I've come to realize that if you don't give up, good things will always happen to you."
].join(' ');

const teacherQuestion = 'Describe a person who never gives up and inspires you';

const teacherReport = engine.normalizeReport(
  {
    scores: { FC: 5, LR: 5, GRA: 5, PR: 5 },
    comments: {
      FC: { band: 5, why_this_band: '—', why_not_higher: '', evidence_summary: '' },
      LR: { band: 5, why_this_band: '', why_not_higher: '' },
      GRA: { band: 5 }
    },
    evidence: {
      FC: [{ part: 'Part 2', note: '重复了开头，但没把原话写进依据栏' }]
    },
    priority_improvements: []
  },
  {
    listeningConditions: 'transcript_only',
    hasOriginalAudio: true,
    transcript: JAPANESE_TEACHER,
    topics: teacherQuestion,
    material: '仅 Part 2 练习作答'
  }
);

assert.strictEqual(teacherReport.pack_version, '1.6');
assert.strictEqual(teacherReport.calibration_sample_count, 12);
assert.strictEqual(teacherReport.score_kind, 'mock_independent');
assert.strictEqual(teacherReport.teacher_review.required, true);
assert.strictEqual(teacherReport.scores.FC, 5);
assert.strictEqual(teacherReport.scores.LR, 5);
assert.strictEqual(teacherReport.scores.GRA, 5);
assert.strictEqual(teacherReport.scores.PR, null);
assert.strictEqual(teacherReport.scores.overall, null);
assert.strictEqual(teacherReport.scores.average, null);
assert.strictEqual(teacherReport.meta.pronunciation_score_status, 'unavailable_no_audio');

['FC', 'LR', 'GRA'].forEach((key) => {
  const why = teacherReport.comments[key].why_this_band;
  assert.ok(why && why.trim() && why.trim() !== '—', key + ' 依据不能为空');
  assert.ok(
    engine.containsStudentQuote(why, JAPANESE_TEACHER),
    key + ' 依据必须引用学生原话：' + why
  );
  assert.ok(/5/.test(why), key + ' 依据要说明为什么是这一档');
});

assert.ok(teacherReport.comments.PR.why_this_band.includes('已上传原音'));
assert.ok(teacherReport.comments.PR.why_this_band.includes('不给出确定发音分'));
assert.ok(!engine.containsStudentQuote(teacherReport.comments.PR.why_this_band, JAPANESE_TEACHER) || teacherReport.scores.PR == null);

const noAudioCopy = engine.normalizeReport(
  { scores: { FC: 5, LR: 5, GRA: 5, PR: 7 } },
  { listeningConditions: 'transcript_only', transcript: JAPANESE_TEACHER }
);
assert.strictEqual(noAudioCopy.scores.PR, null);
assert.strictEqual(noAudioCopy.scores.overall, null);
assert.ok(noAudioCopy.comments.PR.why_this_band.includes('无可靠原音条件下不给出确定发音分'));

const html = engine.renderReportHTML(teacherReport);
assert.ok(html.includes('暂缺（待发音复核）'));
assert.ok(html.includes('模考独立评分'));
assert.ok(html.includes('打分包 v1.6'));
assert.ok(!html.includes('依据：</strong>—'), '有分数的依据不能渲染成破折号');
assert.ok(html.includes('已上传原音'));

const kept = engine.normalizeReport(
  {
    scores: { FC: 5, LR: 5, GRA: 5 },
    comments: {
      FC: {
        why_this_band: '给 5 档是因为重复。学生原话：「she finally succeded up」。',
        why_not_higher: '还不能到 6',
        evidence_summary: 'she finally succeded up'
      },
      LR: {
        why_this_band: '词汇能表意但不稳。学生原话：「Japanese teacher in senior high school」。',
        why_not_higher: '不到 6',
        evidence_summary: 'Japanese teacher in senior high school'
      },
      GRA: {
        why_this_band: '从句经常出错。学生原话：「if you don\'t give up」。',
        why_not_higher: '不到 6',
        evidence_summary: "if you don't give up"
      }
    }
  },
  { listeningConditions: 'transcript_only', transcript: JAPANESE_TEACHER }
);
assert.ok(kept.comments.FC.why_this_band.includes('因为重复'));
assert.ok(kept.comments.FC.why_this_band.includes('she finally succeded up'));
assert.ok(engine.containsStudentQuote(kept.comments.LR.why_this_band, JAPANESE_TEACHER));
assert.ok(engine.containsStudentQuote(kept.comments.GRA.why_this_band, JAPANESE_TEACHER));
assert.strictEqual(engine.buildTopicImprovement, undefined);

const appSrc = require('fs').readFileSync(
  path.join(__dirname, '..', 'sources', 'kouyulianxi', 'app.js'),
  'utf8'
);
assert.ok(!appSrc.includes('buildTopicImprovement'));
assert.ok(!appSrc.includes('tipSampleMatchesTopic'));
assert.ok(appSrc.includes("|| 'Yes, absolutely'"));
assert.ok(appSrc.includes("|| 'it helps me relax'"));
assert.ok(appSrc.includes("|| 'in my spare time'"));
assert.ok(appSrc.includes("|| 'hang out with my friends'"));
assert.ok(appSrc.includes("|| 'helps me chill out'"));
assert.ok(appSrc.includes("|| 'unwind'"));
assert.ok(appSrc.includes("|| 'the other option'"));
assert.ok(appSrc.includes('listenToPracticeRecording'));
assert.ok(appSrc.includes('audioBlob: this.recordingBlob'));
assert.ok(appSrc.includes('analyzePronunciationPcm') || appSrc.includes('originalAudio'));
assert.ok(!appSrc.includes('只有本页自己持有录音时长'));
assert.ok(!appSrc.includes("listeningConditions: 'degraded_audio'"));

const p2Src = require('fs').readFileSync(
  path.join(__dirname, '..', 'sources', 'kouyulianxi', 'p2-app.js'),
  'utf8'
);
assert.ok(p2Src.includes('audioBlob: savedAttempt.recordingBlob || this.recordingBlob'));
assert.ok(p2Src.includes('recordingBlob: this.recordingBlob'));

function pushSilence(chunks, sr, sec) {
  chunks.push(new Float32Array(Math.max(1, Math.floor(sr * sec))));
}
function pushTone(chunks, sr, sec, freqStart, freqEnd, amp) {
  const n = Math.max(2, Math.floor(sr * sec));
  const a = new Float32Array(n);
  let phase = 0;
  for (let i = 0; i < n; i++) {
    const p = i / (n - 1);
    const f = freqStart + (freqEnd - freqStart) * p;
    const edge = Math.min(1, i / (sr * 0.008), (n - i) / (sr * 0.008));
    a[i] = amp * edge * Math.sin(phase);
    phase += (2 * Math.PI * f) / sr;
  }
  chunks.push(a);
}
function concatPcm(chunks) {
  let len = 0;
  chunks.forEach((c) => { len += c.length; });
  const out = new Float32Array(len);
  let o = 0;
  chunks.forEach((c) => { out.set(c, o); o += c.length; });
  return out;
}
function clearPracticeRecording() {
  const sr = 16000;
  const chunks = [];
  pushSilence(chunks, sr, 0.35);
  [
    { start: 130, end: 210 },
    { start: 220, end: 120 },
    { start: 140, end: 200 },
    { start: 190, end: 115 }
  ].forEach((ph) => {
    for (let s = 0; s < 6; s++) {
      const stressed = s % 2 === 0;
      const f0 = ph.start + ((ph.end - ph.start) * s) / 5;
      const f1 = ph.start + ((ph.end - ph.start) * (s + 1)) / 5;
      pushTone(chunks, sr, stressed ? 0.16 : 0.11, f0, f1, stressed ? 0.42 : 0.13);
      pushSilence(chunks, sr, 0.04);
    }
    pushSilence(chunks, sr, 0.18);
  });
  pushSilence(chunks, sr, 0.3);
  return { samples: concatPcm(chunks), sampleRate: sr };
}
function recordingWithBreaksAndHuh() {
  const sr = 16000;
  const chunks = [];
  pushSilence(chunks, sr, 0.35);
  for (let n = 0; n < 4; n++) {
    pushTone(chunks, sr, 0.16, 150, 170, 0.4);
    pushSilence(chunks, sr, 0.09);
    pushTone(chunks, sr, 0.16, 168, 150, 0.38);
    pushSilence(chunks, sr, 0.05);
    pushTone(chunks, sr, 0.08, 160, 160, 0.045);
    pushSilence(chunks, sr, 0.05);
    pushTone(chunks, sr, 0.2, 140, 180, 0.4);
    pushSilence(chunks, sr, 0.2);
  }
  pushSilence(chunks, sr, 0.3);
  return { samples: concatPcm(chunks), sampleRate: sr };
}
function encodeWav(samples, sr) {
  const dataSize = samples.length * 2;
  const buf = new ArrayBuffer(44 + dataSize);
  const view = new DataView(buf);
  const write = (offset, text) => {
    for (let i = 0; i < text.length; i++) view.setUint8(offset + i, text.charCodeAt(i));
  };
  write(0, 'RIFF');
  view.setUint32(4, 36 + dataSize, true);
  write(8, 'WAVE');
  write(12, 'fmt ');
  view.setUint32(16, 16, true);
  view.setUint16(20, 1, true);
  view.setUint16(22, 1, true);
  view.setUint32(24, sr, true);
  view.setUint32(28, sr * 2, true);
  view.setUint16(32, 2, true);
  view.setUint16(34, 16, true);
  write(36, 'data');
  view.setUint32(40, dataSize, true);
  for (let i = 0; i < samples.length; i++) {
    const s = Math.max(-1, Math.min(1, samples[i]));
    view.setInt16(44 + i * 2, s < 0 ? Math.round(s * 32768) : Math.round(s * 32767), true);
  }
  return buf;
}

const clearPcm = clearPracticeRecording();
const clearAudio = engine.analyzePronunciationPcm(clearPcm.samples, clearPcm.sampleRate);
assert.strictEqual(clearAudio.reliable, true);
assert.strictEqual(clearAudio.heard, true);
assert.strictEqual(clearAudio.word_internal_breaks, 0);
assert.strictEqual(clearAudio.inserted_huh, 0);
assert.ok(clearAudio.band >= 6 && clearAudio.band <= 7);
assert.strictEqual(clearAudio.band, Math.round(clearAudio.band));

const wav = engine.decodeWavPcm(encodeWav(clearPcm.samples, clearPcm.sampleRate));
assert.ok(wav && wav.samples.length > 1000);
const fromWav = engine.analyzePronunciationPcm(wav.samples, wav.sampleRate);
assert.strictEqual(fromWav.band, clearAudio.band);
assert.strictEqual(fromWav.source, 'original_recording_pcm');

const heardReport = engine.normalizeReport(
  {
    scores: { FC: 6, LR: 6, GRA: 5, PR: 9 },
    comments: {
      PR: { why_this_band: '只看文字稿给了 9 档' }
    }
  },
  {
    listeningConditions: 'transcript_only',
    hasOriginalAudio: true,
    originalAudio: clearAudio,
    transcript: JAPANESE_TEACHER,
    material: '仅 Part 2 练习作答'
  }
);
assert.strictEqual(heardReport.pack_version, '1.6');
assert.strictEqual(heardReport.calibration_sample_count, 12);
assert.strictEqual(heardReport.score_kind, 'mock_independent');
assert.strictEqual(heardReport.teacher_review.required, true);
assert.strictEqual(heardReport.meta.listening_conditions, 'complete_audio');
assert.strictEqual(heardReport.meta.pronunciation_score_status, 'scored');
assert.strictEqual(heardReport.scores.PR, clearAudio.band);
assert.notStrictEqual(heardReport.scores.PR, 9);
assert.strictEqual(heardReport.scores.FC, 6);
assert.strictEqual(heardReport.scores.LR, 6);
assert.strictEqual(heardReport.scores.GRA, 5);
assert.strictEqual(
  heardReport.scores.average,
  Math.round(((6 + 6 + 5 + clearAudio.band) / 4) * 100) / 100
);
assert.strictEqual(heardReport.scores.overall, engine.ieltsOverallRound(heardReport.scores.average));
assert.ok(heardReport.scores.official_rounding.includes(String(heardReport.scores.overall.toFixed(1))));
const heardWhy = heardReport.comments.PR.why_this_band;
assert.ok(heardWhy.includes('可懂度'));
assert.ok(heardWhy.includes('重音'));
assert.ok(heardWhy.includes('节奏'));
assert.ok(heardWhy.includes('语调'));
assert.ok(heardWhy.includes('原音'));
assert.ok(engine.containsStudentQuote(heardWhy, JAPANESE_TEACHER));
assert.ok(!heardWhy.includes('不给出确定发音分'));
assert.ok(!heardWhy.includes('只看文字稿给了 9'));

const otherTranscript = 'I usually study in the library after class with my friends and then I go home.';
const sameBand = engine.normalizeReport(
  { scores: { FC: 6, LR: 6, GRA: 5, PR: 4 } },
  { originalAudio: clearAudio, transcript: otherTranscript }
);
assert.strictEqual(sameBand.scores.PR, heardReport.scores.PR);

const heardHtml = engine.renderReportHTML(heardReport);
assert.ok(!heardHtml.includes('暂缺（待发音复核）'));
assert.ok(heardHtml.includes('>' + String(clearAudio.band) + '<'));
assert.ok(heardHtml.includes(Number(heardReport.scores.overall).toFixed(1)));

const brokenPcm = recordingWithBreaksAndHuh();
const brokenAudio = engine.analyzePronunciationPcm(brokenPcm.samples, brokenPcm.sampleRate);
assert.ok(brokenAudio.reliable);
assert.ok(brokenAudio.word_internal_breaks >= 1);
assert.ok(brokenAudio.inserted_huh >= 1);
assert.ok(brokenAudio.band >= 4 && brokenAudio.band <= 6);
const brokenReport = engine.normalizeReport(
  { scores: { FC: 5, LR: 5, GRA: 5, PR: null } },
  { originalAudio: brokenAudio, transcript: JAPANESE_TEACHER, material: '仅 Part 2 练习作答' }
);
assert.strictEqual(brokenReport.scores.PR, brokenAudio.band);
assert.strictEqual(brokenReport.scores.overall, engine.ieltsOverallRound((5 + 5 + 5 + brokenAudio.band) / 4));
assert.notStrictEqual(brokenReport.scores.overall, null);
const brokenWhy = brokenReport.comments.PR.why_this_band;
assert.ok(brokenWhy.includes('词中断开'));
assert.ok(brokenWhy.includes('-huh-'));
assert.ok(brokenWhy.includes('可懂度') && brokenWhy.includes('重音') && brokenWhy.includes('节奏') && brokenWhy.includes('语调'));
assert.ok(engine.containsStudentQuote(brokenWhy, JAPANESE_TEACHER));
const brokenHtml = engine.renderReportHTML(brokenReport);
assert.ok(!brokenHtml.includes('暂缺（待发音复核）'));
assert.ok(brokenHtml.includes('词中断开'));
assert.ok(brokenHtml.includes('-huh-'));

const silent = engine.analyzePronunciationPcm(new Float32Array(16000 * 2), 16000);
assert.strictEqual(silent.reliable, false);
assert.strictEqual(silent.band, null);
const silentReport = engine.normalizeReport(
  { scores: { FC: 6, LR: 6, GRA: 6, PR: 7 } },
  { originalAudio: silent, listeningConditions: 'complete_audio', transcript: JAPANESE_TEACHER }
);
assert.strictEqual(silentReport.scores.PR, null);
assert.strictEqual(silentReport.scores.overall, null);
assert.strictEqual(silentReport.meta.pronunciation_score_status, 'unavailable_no_audio');
assert.ok(silentReport.comments.PR.why_this_band.includes('无可靠原音条件下不给出确定发音分'));
assert.ok(engine.renderReportHTML(silentReport).includes('暂缺（待发音复核）'));

const heardPrompt = engine.buildUserPrompt({
  originalAudio: clearAudio,
  transcript: JAPANESE_TEACHER,
  listeningConditions: 'transcript_only'
});
assert.ok(heardPrompt.includes('complete_audio'));
assert.ok(heardPrompt.includes('PR 必须为整档 ' + clearAudio.band));
assert.ok(heardPrompt.includes('禁止按文字稿'));
assert.ok(!heardPrompt.includes('scores.PR 必须为 null'));

const system = engine.getSystemPrompt();
assert.ok(system.includes('互不串项'));
assert.ok(system.includes('口号'));
assert.ok(system.includes('ASR'));

const user = engine.buildUserPrompt({
  mode: 'practice',
  listeningConditions: 'complete_audio',
  material: '仅 Part 1',
  topics: 'work',
  transcript: 'I am a student.',
  metrics: { total_words: 4 }
});
assert.ok(user.includes('禁止口号化'));
assert.ok(user.includes('LR 评语禁止'));
assert.ok(user.includes('ASR 误识别'));
assert.ok(user.includes('3/4/5'), '短答必须先核 3/4/5，避免随便两句抬到 6');

const sys = engine.getSystemPrompt();
assert.ok(sys.includes('随便说两句') || sys.includes('回答很短'));
assert.ok(sys.includes('Band 3/4/5') || sys.includes('3/4/5'));
assert.strictEqual(engine.PACK.version, '1.6');
assert.strictEqual(engine.PACK.calibrationSampleCount, 12);

const cross = engine.normalizeReport(
  {
    scores: { FC: 6, LR: 7, GRA: 6, PR: 6 },
    comments: {
      LR: {
        why_this_band: 'flexible use of structures and grammar not always accurate',
        why_not_higher: 'can maintain communication',
        evidence_summary: 'ASR heard vary instead of very'
      },
      PR: {
        why_this_band: 'ASR 把 very 识别成 vary，所以发音错误',
        why_not_higher: 'clear pronunciation missing',
        evidence_summary: 'vary/berry'
      }
    }
  },
  { listeningConditions: 'complete_audio' }
);
assert.ok(String(cross.teacher_review.reviewer_note).includes('合规复核'));
assert.ok(String(cross.teacher_review.reviewer_note).includes('LR'));

const incomplete = engine.normalizeReport(
  { scores: { FC: 6, LR: null, GRA: 5, PR: 6 } },
  { listeningConditions: 'degraded_audio' }
);
assert.strictEqual(incomplete.scores.FC, 6);
assert.strictEqual(incomplete.scores.LR, null);
assert.strictEqual(incomplete.scores.GRA, 5);
assert.strictEqual(incomplete.scores.overall, null);
assert.strictEqual(incomplete.meta.score_status, 'incomplete_missing_criteria');
assert.deepStrictEqual(incomplete.meta.missing_criteria, ['LR']);
assert.ok(String(incomplete.scores.official_rounding).includes('缺项未评分'));
assert.deepStrictEqual(
  engine.requiredMissingCriteria(incomplete, { listeningConditions: 'degraded_audio' }),
  ['LR']
);

// 评语里有 band 时收回 scores，不发明默认 5
const fromComments = engine.parseAiResponse(
  JSON.stringify({
    scores: {},
    comments: {
      FC: { band: 6, why_this_band: 'x', why_not_higher: 'y', evidence_summary: 'hello' },
      LR: { band: 5, why_this_band: 'x', why_not_higher: 'y', evidence_summary: 'hello' },
      GRA: { band: 5, why_this_band: 'x', why_not_higher: 'y', evidence_summary: 'hello' },
      PR: { band: 6, why_this_band: 'x', why_not_higher: 'y', evidence_summary: 'hello' }
    }
  }),
  { listeningConditions: 'degraded_audio' }
);
assert.strictEqual(fromComments.scores.FC, 6);
assert.strictEqual(fromComments.scores.LR, 5);
assert.strictEqual(fromComments.scores.GRA, 5);
assert.strictEqual(fromComments.scores.PR, 6);
assert.strictEqual(fromComments.scores.overall, 5.5);

const repairPrompt = engine.buildScoreRepairPrompt('{"scores":{}}', ['FC', 'LR'], {
  listeningConditions: 'complete_audio',
  transcript: 'I go to school every day.'
});
assert.ok(repairPrompt.includes('缺项：FC、LR'));
assert.ok(repairPrompt.includes('必须是 1–9 整数'));

const emptyNorm = engine.normalizeReport({}, { listeningConditions: 'transcript_only' });
assert.strictEqual(emptyNorm.scores.FC, null);
assert.strictEqual(emptyNorm.scores.LR, null);
assert.strictEqual(emptyNorm.scores.GRA, null);
assert.strictEqual(emptyNorm.scores.PR, null);
assert.strictEqual(emptyNorm.scores.overall, null);
assert.ok(engine.parseAiResponse('not json', { listeningConditions: 'transcript_only' }));

// 截断 JSON：仍能捞回已写出的 scores 数字
const truncated = engine.parseAiResponse(
  '{"pack_version":"1.6","scores":{"FC":6,"LR":5,"GRA":5,"PR":6,"average":5.5,"overall":5.5},"comments":{"FC":{"band":6,"why_this_band":"long text cut',
  { listeningConditions: 'degraded_audio' }
);
assert.strictEqual(truncated.scores.FC, 6);
assert.strictEqual(truncated.scores.LR, 5);
assert.strictEqual(truncated.scores.GRA, 5);
assert.strictEqual(truncated.scores.PR, 6);

console.log('test_speaking_score_engine.js ok');
