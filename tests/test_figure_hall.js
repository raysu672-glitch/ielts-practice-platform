const assert = require('node:assert/strict');
const hall = require('../sources/v2-progress/figure_hall.js');

assert.equal(hall.slots.length, 281);
assert.deepEqual(hall.zones.map(zone => [zone.prefix, zone.total, zone.plan.常, zone.plan.少, zone.plan.稀]), [
  ['L', 137, 80, 42, 15],
  ['R', 35, 20, 11, 4],
  ['W', 51, 30, 16, 5],
  ['S', 58, 34, 18, 6]
]);
assert.equal(hall.slots[0].id, 'L-001');
assert.equal(hall.slots[0].rarityName, '少见');
assert.equal(hall.slots[4].id, 'L-005');
assert.equal(hall.slots[4].rarityName, '稀有');
assert.equal(hall.slots[136].id, 'L-137');
assert.equal(hall.slots[137].id, 'R-001');
assert.equal(hall.slots[137].rarityName, '稀有');
assert.equal(hall.slots[172].id, 'W-001');
assert.equal(hall.slots[223].id, 'S-001');
assert.equal(hall.slots[280].id, 'S-058');

const root = {innerHTML: ''};
global.window = {innerWidth: 1200};
const owned = hall.render(root, {owned: new Set(), zone: 'all', rarity: 'all'});
assert.equal(owned, 0);
assert.match(root.innerHTML, /虚拟手办收藏馆/);
assert.match(root.innerHTML, /0 \/ 281/);
assert.match(root.innerHTML, /听力区展柜/);
assert.match(root.innerHTML, /口语区展柜/);
assert.match(root.innerHTML, /L-001/);
assert.match(root.innerHTML, /S-058/);
assert.doesNotMatch(root.innerHTML, /hall-slot owned/);

hall.render(root, {owned: new Set(['R-001']), zone: 'reading', rarity: '稀'});
assert.match(root.innerHTML, /阅读区展柜/);
assert.doesNotMatch(root.innerHTML, /听力区展柜/);
assert.match(root.innerHTML, /R-001/);
assert.match(root.innerHTML, /hall-slot owned/);
assert.doesNotMatch(root.innerHTML, /R-002/);

console.log('figure hall catalog ok');
