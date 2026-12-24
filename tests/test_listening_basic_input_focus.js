/**
 * 听力基础词汇：手机点输入框必须能聚焦并输入。
 * 锁住听写页的触摸聚焦、16px 字号，以及听力 iframe 的 iOS 点击修复接线。
 */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(ROOT, 'sources/tinglidanciceshi/listening_basic.html'), 'utf8');
const studentJs = fs.readFileSync(path.join(ROOT, 'sources/tinglidanciceshi/js/student.js'), 'utf8');
const css = fs.readFileSync(path.join(ROOT, 'sources/tinglidanciceshi/css/main.css'), 'utf8');
const indexHtml = fs.readFileSync(path.join(ROOT, 'sources/tinglidanciceshi/index.html'), 'utf8');

for (const id of ['dictation-input', 'spelling-input', 'retest-input', 'funnel-input']) {
  assert.match(html, new RegExp(`id="${id}"[^>]*autocapitalize="off"`), `${id} 缺少手机输入属性`);
}

assert.match(html, /function focusStudyInput\(/);
assert.match(html, /function bindStudyInputFocus\(/);
assert.match(html, /bindStudyInputFocus\(\)/);
assert.match(html, /font-size:\s*16px/);
assert.match(html, /pointerdown/);
assert.equal(html.includes("document.getElementById('dictation-input').focus()"), false);

assert.match(studentJs, /listening-iframe-open/);
assert.match(studentJs, /v:\s*'20261222input'/);
assert.match(css, /body\.listening-iframe-open/);
assert.match(css, /#listeningScreen\.active[\s\S]*position:\s*absolute/);
assert.match(indexHtml, /main\.css\?v=20261223map/);
assert.match(indexHtml, /student\.js\?v=20261224p1write/);
assert.match(indexHtml, /teacher\.js\?v=20261224write3/);

console.log('listening_basic input focus wiring ok');
