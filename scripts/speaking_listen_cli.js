/**
 * 服务端调用打分包 v1.2：听原音 PCM，或把听音结果收成报告。
 * 只读 stdin 上的 JSON，只往 stdout 写 JSON。
 */
'use strict';

const fs = require('fs');
const path = require('path');
const engine = require(path.join(__dirname, '..', 'sources', 'kouyulianxi', 'speaking-score-engine.js'));

function bufferToArrayBuffer(buf) {
  return buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);
}

function readStdin() {
  return fs.readFileSync(0, 'utf8');
}

function listen(wavPath) {
  const buf = fs.readFileSync(wavPath);
  const decoded = engine.decodeWavPcm(bufferToArrayBuffer(buf));
  if (!decoded || !decoded.samples) {
    return {
      reliable: false,
      heard: false,
      reason: 'decode_failed',
      band: null,
      source: 'original_recording_pcm'
    };
  }
  return engine.analyzePronunciationPcm(decoded.samples, decoded.sampleRate);
}

function prompt(opts) {
  return {
    system: engine.getSystemPrompt(),
    user: engine.buildUserPrompt(opts || {})
  };
}

function report(aiText, context) {
  const packed = engine.parseAiResponse(aiText || '', context || {});
  const view = engine.toPracticeView(packed, {
    transcript: (context && context.transcript) || ''
  });
  return {
    report: packed,
    view: view,
    html: engine.renderReportHTML(packed)
  };
}

function main() {
  const req = JSON.parse(readStdin() || '{}');
  let out;
  if (req.op === 'listen') out = listen(req.wav_path);
  else if (req.op === 'prompt') out = prompt(req.opts);
  else if (req.op === 'report') out = report(req.ai_text, req.context);
  else throw new Error('unknown op');
  process.stdout.write(JSON.stringify(out));
}

try {
  main();
} catch (err) {
  process.stderr.write(String(err && err.stack || err));
  process.exit(1);
}
