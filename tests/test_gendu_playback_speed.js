const assert = require('node:assert/strict');
const {
    GENDU_SPEED_OPTIONS,
    normalizePlaybackSpeed,
    formatPlaybackSpeedLabel,
    applyPlaybackSpeed
} = require('../sources/P4genduceshi/playback-speed.js');

assert.deepEqual(GENDU_SPEED_OPTIONS, [0.8, 0.9, 1, 1.1, 1.2]);

assert.equal(normalizePlaybackSpeed(0.8), 0.8);
assert.equal(normalizePlaybackSpeed('1.1'), 1.1);
assert.equal(normalizePlaybackSpeed(1), 1);
assert.equal(normalizePlaybackSpeed(2), 1);
assert.equal(normalizePlaybackSpeed('abc'), 1);
assert.equal(normalizePlaybackSpeed(null), 1);

assert.equal(formatPlaybackSpeedLabel(1), '1x');
assert.equal(formatPlaybackSpeedLabel(0.9), '0.9x');
assert.equal(formatPlaybackSpeedLabel(1.2), '1.2x');

const fake = { playbackRate: 1 };
assert.equal(applyPlaybackSpeed(fake, 1.1), 1.1);
assert.equal(fake.playbackRate, 1.1);
assert.equal(applyPlaybackSpeed(null, 0.8), 0.8);
