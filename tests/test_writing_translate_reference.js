const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, '../sources/juzifanyixin/index.html'), 'utf8');

const dataStart = html.indexOf('[', html.indexOf('const translationData'));
const dataEnd = html.indexOf('// Group sentences by category');
const data = vm.runInNewContext(html.slice(dataStart, dataEnd).trim().replace(/;$/, ''));

const fnStart = html.indexOf('function keywordTokens');
const fnEnd = html.indexOf('function handleWrongAnswer');
const ctx = {};
vm.runInNewContext(html.slice(fnStart, fnEnd) + '\nthis.missingKeywords = missingKeywords;', ctx);
const { missingKeywords } = ctx;

const step = data[0].steps[0];
assert.equal(missingKeywords(step, 'it makes communication easier advantage').length, 0);
assert.equal(missingKeywords(step, 'the advantage is communication').length, 1);
assert.equal(missingKeywords(step, 'hello').length, step.keywords.length);

// 每一步的参考答案本身都应覆盖本步关键词，保证参考答案可以解锁
for (const sentence of data) {
    for (const s of sentence.steps) {
        assert.equal(missingKeywords(s, s.correctAnswer).length, 0, `#${sentence.id} ${s.label}`);
    }
}

assert.match(html, /id="reference-btn-\$\{stepNum\}"[^>]*disabled/);
assert.match(html, /class="reference-panel answer-nosel"[^>]*oncopy="return false"/);
assert.match(html, /\['focus', 'pointerdown', 'input', 'keydown'\]/);
assert.doesNotMatch(html, /revealAnswerKeepInput/);

console.log('test_writing_translate_reference.js ok');
