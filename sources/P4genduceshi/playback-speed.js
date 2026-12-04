// 听力跟读原文语速：固定档位，避免随意小数导致跟读节奏难对齐。
var GENDU_SPEED_OPTIONS = [0.8, 0.9, 1, 1.1, 1.2];
var GENDU_SPEED_STORAGE_KEY = 'gendu_playback_speed';

function normalizePlaybackSpeed(raw) {
    var n = Number(raw);
    if (!isFinite(n)) return 1;
    for (var i = 0; i < GENDU_SPEED_OPTIONS.length; i++) {
        if (Math.abs(GENDU_SPEED_OPTIONS[i] - n) < 0.001) {
            return GENDU_SPEED_OPTIONS[i];
        }
    }
    return 1;
}

function formatPlaybackSpeedLabel(speed) {
    var n = normalizePlaybackSpeed(speed);
    if (Math.abs(n - 1) < 0.001) return '1x';
    return n.toFixed(1) + 'x';
}

function loadSavedPlaybackSpeed() {
    try {
        return normalizePlaybackSpeed(localStorage.getItem(GENDU_SPEED_STORAGE_KEY));
    } catch (e) {
        return 1;
    }
}

function savePlaybackSpeed(speed) {
    var n = normalizePlaybackSpeed(speed);
    try {
        localStorage.setItem(GENDU_SPEED_STORAGE_KEY, String(n));
    } catch (e) {}
    return n;
}

function applyPlaybackSpeed(audio, speed) {
    var n = normalizePlaybackSpeed(speed);
    if (audio) {
        try {
            audio.playbackRate = n;
        } catch (e) {}
    }
    return n;
}

if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        GENDU_SPEED_OPTIONS: GENDU_SPEED_OPTIONS,
        normalizePlaybackSpeed: normalizePlaybackSpeed,
        formatPlaybackSpeedLabel: formatPlaybackSpeedLabel,
        loadSavedPlaybackSpeed: loadSavedPlaybackSpeed,
        savePlaybackSpeed: savePlaybackSpeed,
        applyPlaybackSpeed: applyPlaybackSpeed
    };
}
