/**
 * 打分包 v1.2 引擎：进位、整档、无原音时 PR/overall 为空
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
assert.strictEqual(withAudio.pack_version, '1.2');
assert.strictEqual(withAudio.calibration_sample_count, 8);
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

assert.strictEqual(teacherReport.pack_version, '1.2');
assert.strictEqual(teacherReport.calibration_sample_count, 8);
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
assert.ok(html.includes('打分包 v1.2'));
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

const improvement = engine.buildTopicImprovement({
  transcript: JAPANESE_TEACHER,
  question: teacherQuestion,
  cuePoints: ['who this person is', 'what she did', 'why she inspires you']
});
const improvementBlob = [
  improvement.text,
  (improvement.usedChunks || []).join('\n')
].join('\n').toLowerCase();
assert.ok(improvement.text && improvement.text.length > 40);
assert.ok((improvement.usedChunks || []).length >= 2);
assert.ok(!/\brelax\b|hang out|chill out|unwind|in my spare time|yes, absolutely|the other option/.test(improvementBlob));
assert.ok(!/about that/.test(improvementBlob));
assert.ok(!/who'?s never gives/.test(improvementBlob));
assert.ok(/japanese teacher|never gives up|inspiring|senior high/.test(improvementBlob));
(improvement.usedChunks || []).forEach((chunk) => {
  assert.ok(!/\brelax\b|hang out|chill out|unwind/i.test(chunk), '词块偏题：' + chunk);
});

const appSrc = require('fs').readFileSync(
  path.join(__dirname, '..', 'sources', 'kouyulianxi', 'app.js'),
  'utf8'
);
assert.ok(appSrc.includes('buildTopicImprovement'));
assert.ok(!appSrc.includes("|| 'hang out with my friends'"));
assert.ok(!appSrc.includes("|| 'helps me chill out'"));
assert.ok(!appSrc.includes("|| 'it helps me relax'"));
assert.ok(!appSrc.includes("|| 'in my spare time'"));
assert.ok(!appSrc.includes("|| 'Yes, absolutely'"));
assert.ok(!appSrc.includes("|| 'the other option'"));
assert.ok(!appSrc.includes("|| 'unwind'"));

console.log('test_speaking_score_engine.js ok');
