/**
 * 长难句：陷阱提示里出现的正确答案，不能把该答案判错。
 * 第 3 句从句主语的正确答案是 learning，提示原文也写了 learning。
 */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const html = fs.readFileSync(path.join(__dirname, '..', 'sources/changnanju/index.html'), 'utf8');
const sentences = JSON.parse(html.match(/const SENTENCES = (\[[\s\S]*?\]);/)[1]);
const keys = JSON.parse(html.match(/const ANSWER_KEYS = (\{[\s\S]*?\});/)[1]);

assert.match(html, /function abcInputHitsTrap\(/);
assert.match(html, /if \(isCorrect\) \{[\s\S]*abcInputHitsTrap/);
assert.doesNotMatch(html, /Check trap words first/);

function acceptedWords(box, boxKey) {
  const words = new Set();
  const add = (text) => {
    String(text || '').toLowerCase().match(/[a-z]+/g)?.forEach((w) => words.add(w));
  };
  (boxKey && boxKey.en ? boxKey.en : []).forEach(add);
  add(box && box.answer);
  add(boxKey && boxKey.raw);
  return words;
}

function hitsTrap(value, box, boxKey) {
  if (!box || !box.trap) return false;
  const accepted = acceptedWords(box, boxKey);
  const trapWords = box.trap.match(/[a-zA-Z]+/g) || [];
  return trapWords.some((tw) => {
    const word = tw.toLowerCase();
    return word.length > 3 && value === word && !accepted.has(word);
  });
}

const sentence = sentences.find((s) => s.num === 3);
const box = sentence.challenge1.boxes[2];
const boxKey = keys['3'][2];
assert.equal(box.answer.startsWith('learning'), true);
assert.equal(hitsTrap('learning', box, boxKey), false);
assert.equal(hitsTrap('mathematics', box, boxKey), true);
assert.equal(hitsTrap('science', box, boxKey), true);

let blockedCorrect = 0;
for (const s of sentences) {
  const boxes = (s.challenge1 && s.challenge1.boxes) || [];
  const sentenceKeys = keys[String(s.num)] || [];
  boxes.forEach((item, i) => {
    const accepted = acceptedWords(item, sentenceKeys[i] || {});
    for (const word of accepted) {
      if (word.length > 3 && hitsTrap(word, item, sentenceKeys[i] || {})) blockedCorrect += 1;
    }
  });
}
assert.equal(blockedCorrect, 0);

console.log('sentence trap answer wiring ok');
