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

console.log('test_speaking_score_engine.js ok');
