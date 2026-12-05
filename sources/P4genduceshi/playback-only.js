// 判断麦克风里是不是只有正在播放的原文。
// 音响开得很大、学生不读时，录音是原文延迟几十到几百毫秒后的同一条波形。
// 学生自己读时音色不同，波形对不上。

var PLAYBACK_RATE = 8000;

function downsampleMono(samples, fromRate, toRate) {
    if (!samples || !samples.length) return new Float32Array(0);
    if (fromRate === toRate) return Float32Array.from(samples);
    var ratio = fromRate / toRate;
    var outLen = Math.max(0, Math.floor(samples.length / ratio));
    var out = new Float32Array(outLen);
    for (var i = 0; i < outLen; i++) {
        var pos = i * ratio;
        var i0 = Math.floor(pos);
        var frac = pos - i0;
        var a = samples[i0] || 0;
        var b = samples[Math.min(i0 + 1, samples.length - 1)] || 0;
        out[i] = a + (b - a) * frac;
    }
    return out;
}

function signalRms(samples) {
    if (!samples.length) return 0;
    var sum = 0;
    var step = Math.max(1, Math.floor(samples.length / 20000));
    var count = 0;
    for (var i = 0; i < samples.length; i += step) {
        sum += samples[i] * samples[i];
        count++;
    }
    return Math.sqrt(sum / count);
}

function nextPow2(n) {
    var p = 1;
    while (p < n) p <<= 1;
    return p;
}

function fft(re, im) {
    var n = re.length;
    for (var i = 1, j = 0; i < n; i++) {
        var bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) {
            var tr = re[i];
            re[i] = re[j];
            re[j] = tr;
            var ti = im[i];
            im[i] = im[j];
            im[j] = ti;
        }
    }
    for (var len = 2; len <= n; len <<= 1) {
        var ang = -2 * Math.PI / len;
        var wlenRe = Math.cos(ang);
        var wlenIm = Math.sin(ang);
        for (var start = 0; start < n; start += len) {
            var wRe = 1;
            var wIm = 0;
            for (var k = 0; k < len / 2; k++) {
                var even = start + k;
                var odd = even + len / 2;
                var vRe = re[odd] * wRe - im[odd] * wIm;
                var vIm = re[odd] * wIm + im[odd] * wRe;
                re[odd] = re[even] - vRe;
                im[odd] = im[even] - vIm;
                re[even] += vRe;
                im[even] += vIm;
                var nextRe = wRe * wlenRe - wIm * wlenIm;
                wIm = wRe * wlenIm + wIm * wlenRe;
                wRe = nextRe;
            }
        }
    }
}

function dotEnergy(samples) {
    var sum = 0;
    for (var i = 0; i < samples.length; i++) sum += samples[i] * samples[i];
    return sum;
}

function centered(samples) {
    var mean = 0;
    for (var i = 0; i < samples.length; i++) mean += samples[i];
    mean /= samples.length || 1;
    var out = new Float32Array(samples.length);
    for (var j = 0; j < samples.length; j++) out[j] = samples[j] - mean;
    return out;
}

// corr[lag] ≈ sum ref[i] * mic[i + lag]，lag 为正表示麦克风比原文晚。
function correlationCurve(reference, microphone) {
    var ref = centered(reference);
    var mic = centered(microphone);
    var size = nextPow2(ref.length + mic.length);
    var reA = new Float32Array(size);
    var imA = new Float32Array(size);
    var reB = new Float32Array(size);
    var imB = new Float32Array(size);
    reA.set(ref);
    reB.set(mic);
    fft(reA, imA);
    fft(reB, imB);
    for (var k = 0; k < size; k++) {
        var ar = reA[k];
        var ai = imA[k];
        var br = reB[k];
        var bi = -imB[k];
        reA[k] = ar * br - ai * bi;
        imA[k] = ar * bi + ai * br;
        imA[k] = -imA[k];
    }
    fft(reA, imA);
    var scale = Math.sqrt(dotEnergy(ref) * dotEnergy(mic));
    if (scale < 1e-8) scale = 1;
    for (var i = 0; i < size; i++) reA[i] = (reA[i] / size) / scale;
    return reA;
}

function correlationAt(curve, lag) {
    // ifft(fft(ref) * conj(fft(mic))) 的峰值在负延迟上，正 lag 表示麦克风更晚。
    var n = curve.length;
    var index = (n - lag) % n;
    if (index < 0) index += n;
    return curve[index];
}

function bestPlaybackLag(reference, microphone) {
    var curve = correlationCurve(reference, microphone);
    var minLag = -Math.round(PLAYBACK_RATE * 0.04);
    var maxLag = Math.round(PLAYBACK_RATE * 0.32);
    var bestCorr = -1;
    var bestLag = 0;
    for (var lag = minLag; lag <= maxLag; lag++) {
        var corr = correlationAt(curve, lag);
        if (corr > bestCorr) {
            bestCorr = corr;
            bestLag = lag;
        }
    }
    var farLag = Math.round(PLAYBACK_RATE * 0.75);
    return {
        corr: bestCorr,
        far: correlationAt(curve, farLag),
        lagMs: Math.round(bestLag / PLAYBACK_RATE * 1000)
    };
}

function sliceAt(samples, start, length) {
    var out = new Float32Array(length);
    var n = Math.min(length, Math.max(0, samples.length - start));
    for (var i = 0; i < n; i++) out[i] = samples[start + i];
    return out;
}

function loudWindows(reference, length) {
    var hop = PLAYBACK_RATE;
    var windows = [];
    for (var start = 0; start + length <= reference.length; start += hop) {
        windows.push({ start: start, rms: signalRms(reference.subarray(start, start + length)) });
    }
    windows.sort(function (a, b) { return b.rms - a.rms; });
    var picked = [];
    for (var i = 0; i < windows.length && picked.length < 6; i++) {
        var candidate = windows[i];
        var overlaps = picked.some(function (item) {
            return Math.abs(item.start - candidate.start) < length;
        });
        if (!overlaps && candidate.rms > 0.01) picked.push(candidate);
    }
    picked.sort(function (a, b) { return a.start - b.start; });
    return picked;
}

function playbackMessage() {
    return '录音和原文几乎重合，像是只把播放的声音录了进去，没有听到你自己的跟读。请戴上耳机，自己把原文读出来再试。';
}

function silenceMessage() {
    return '录音里几乎没有声音。请检查麦克风，靠近一点，自己把原文读出来再试。';
}

function round3(value) {
    return Math.round(value * 1000) / 1000;
}

function judgeMicAgainstReference(reference, referenceRate, microphone, microphoneRate) {
    var empty = {
        block: false,
        kind: 'skip',
        message: '',
        correlation: 0,
        farCorrelation: 0,
        lagMs: 0,
        segments: 0,
        playbackSegments: 0,
        micRms: 0
    };
    if (!reference || !microphone || !referenceRate || !microphoneRate) return empty;
    var ref = downsampleMono(reference, referenceRate, PLAYBACK_RATE);
    var mic = downsampleMono(microphone, microphoneRate, PLAYBACK_RATE);
    var n = Math.min(ref.length, mic.length);
    if (n < PLAYBACK_RATE * 2) return empty;
    ref = ref.subarray(0, n);
    mic = mic.subarray(0, n);
    var micRms = signalRms(mic);
    var refRms = signalRms(ref);
    if (refRms < 0.005) return empty;
    if (micRms < 0.004) {
        return {
            block: true,
            kind: 'silence',
            message: silenceMessage(),
            correlation: 0,
            farCorrelation: 0,
            lagMs: 0,
            segments: 0,
            playbackSegments: 0,
            micRms: round3(micRms)
        };
    }

    var win = Math.floor(PLAYBACK_RATE * 2.5);
    var windows = loudWindows(ref, win);
    if (windows.length < 3) return empty;
    var corrSum = 0;
    var farSum = 0;
    var lags = [];
    var playbackSegments = 0;
    for (var i = 0; i < windows.length; i++) {
        var start = windows[i].start;
        var scored = bestPlaybackLag(sliceAt(ref, start, win), sliceAt(mic, start, win));
        corrSum += scored.corr;
        farSum += scored.far;
        lags.push(scored.lagMs);
        if (scored.corr >= 0.68 && scored.corr - scored.far >= 0.25) playbackSegments++;
    }
    lags.sort(function (a, b) { return a - b; });
    var lagSpread = lags[lags.length - 1] - lags[0];
    var segments = windows.length;
    var playback = playbackSegments >= Math.ceil(segments * 0.67) && lagSpread <= 40;
    return {
        block: playback,
        kind: playback ? 'playback' : 'ok',
        message: playback ? playbackMessage() : '',
        correlation: round3(corrSum / segments),
        farCorrelation: round3(farSum / segments),
        lagMs: lags[Math.floor(lags.length / 2)],
        lagSpread: lagSpread,
        segments: segments,
        playbackSegments: playbackSegments,
        micRms: round3(micRms)
    };
}

var CLEAN_RATE = 16000;

function lagProduct(a, b, lag, stride) {
    var start = Math.max(0, -lag);
    var end = Math.min(a.length, b.length - lag);
    var sum = 0;
    var count = 0;
    for (var i = start; i < end; i += stride) {
        sum += a[i] * b[i + lag];
        count++;
    }
    return count ? sum : 0;
}

function solveSystem(matrix, values) {
    var n = values.length;
    var rows = [];
    for (var i = 0; i < n; i++) {
        var copy = matrix[i].slice();
        copy.push(values[i]);
        rows.push(copy);
    }
    for (var col = 0; col < n; col++) {
        var pivot = col;
        for (var r = col + 1; r < n; r++) {
            if (Math.abs(rows[r][col]) > Math.abs(rows[pivot][col])) pivot = r;
        }
        var swap = rows[col];
        rows[col] = rows[pivot];
        rows[pivot] = swap;
        var div = rows[col][col];
        if (Math.abs(div) < 1e-10) return null;
        for (var c = col; c <= n; c++) rows[col][c] /= div;
        for (var rr = 0; rr < n; rr++) {
            if (rr === col) continue;
            var factor = rows[rr][col];
            if (factor === 0) continue;
            for (var cc = col; cc <= n; cc++) rows[rr][cc] -= factor * rows[col][cc];
        }
    }
    var solution = [];
    for (var s = 0; s < n; s++) solution.push(rows[s][n]);
    return solution;
}

function echoFilter(reference, microphone, lagSamples) {
    var tapCount = 8;
    var step = Math.max(1, Math.round(CLEAN_RATE * 0.005));
    var delays = [];
    for (var t = 0; t < tapCount; t++) delays.push(lagSamples + t * step);
    var gram = [];
    var cross = [];
    var stride = 4;
    for (var i = 0; i < tapCount; i++) {
        var row = [];
        for (var j = 0; j < tapCount; j++) {
            row.push(lagProduct(reference, reference, delays[i] - delays[j], stride));
        }
        gram.push(row);
        cross.push(lagProduct(microphone, reference, -delays[i], stride));
    }
    var diag = gram[0][0] * 0.02;
    for (var d = 0; d < tapCount; d++) gram[d][d] += diag;
    var coeffs = solveSystem(gram, cross);
    if (!coeffs) return null;
    return { delays: delays, coeffs: coeffs };
}

function subtractEcho(microphone, reference, filter) {
    var out = new Float32Array(microphone.length);
    var delays = filter.delays;
    var coeffs = filter.coeffs;
    for (var i = 0; i < microphone.length; i++) {
        var echo = 0;
        for (var t = 0; t < delays.length; t++) {
            var j = i - delays[t];
            if (j >= 0 && j < reference.length) echo += coeffs[t] * reference[j];
        }
        out[i] = microphone[i] - echo;
    }
    return out;
}

function separateStudentFromPlayback(reference, referenceRate, microphone, microphoneRate) {
    var verdict = judgeMicAgainstReference(reference, referenceRate, microphone, microphoneRate);
    verdict.cleaned = null;
    verdict.cleanedRate = 0;
    verdict.subtracted = false;
    verdict.residualRatio = 1;
    if (verdict.block || verdict.kind === 'skip' || verdict.kind === 'silence') return verdict;
    if (verdict.correlation < 0.35 || verdict.lagSpread > 40) return verdict;

    var ref = downsampleMono(reference, referenceRate, CLEAN_RATE);
    var mic = downsampleMono(microphone, microphoneRate, CLEAN_RATE);
    var n = Math.min(ref.length, mic.length);
    if (n < CLEAN_RATE) return verdict;
    ref = ref.subarray(0, n);
    mic = mic.subarray(0, n);
    var lagSamples = Math.round(verdict.lagMs * CLEAN_RATE / 1000);
    var filter = echoFilter(ref, mic, lagSamples);
    if (!filter) return verdict;
    var cleaned = subtractEcho(mic, ref, filter);
    var before = signalRms(mic);
    var after = signalRms(cleaned);
    if (!(before > 0) || after > before * 1.15) return verdict;
    var ratio = after / before;
    if (ratio < 0.22) {
        verdict.block = true;
        verdict.kind = 'playback';
        verdict.message = playbackMessage();
        verdict.residualRatio = round3(ratio);
        return verdict;
    }
    verdict.kind = 'mixed';
    verdict.cleaned = cleaned;
    verdict.cleanedRate = CLEAN_RATE;
    verdict.subtracted = true;
    verdict.residualRatio = round3(ratio);
    verdict.message = '';
    return verdict;
}

function longestQuietSeconds(samples) {
    var frame = Math.floor(PLAYBACK_RATE * 0.1);
    if (frame < 1 || !samples || samples.length < frame) return 0;
    var best = 0;
    var run = 0;
    for (var i = 0; i + frame <= samples.length; i += frame) {
        if (signalRms(samples.subarray(i, i + frame)) < 0.004) {
            run += 0.1;
            if (run > best) best = run;
        } else {
            run = 0;
        }
    }
    return best;
}

// 用跟读里已有的响度窗口和互相关，看学生自己的录音里有没有后来说得像前面的一段。
// 两段之间若有跟读静音门槛以上的空隙，记成自我修正；否则记成重复。
// 相关门槛与「是不是只录到播放声」相同：corr >= 0.68 且比远处相关高出 0.25。
function describeStudentRecording(samples, sampleRate) {
    var mic = downsampleMono(samples, sampleRate, PLAYBACK_RATE);
    var events = [];
    if (!mic.length || signalRms(mic) < 0.004) return { events: events, silence: true };
    var win = Math.floor(PLAYBACK_RATE * 0.8);
    if (mic.length < win * 2) return { events: events, silence: false };
    var windows = loudWindows(mic, win);
    for (var i = 1; i < windows.length; i++) {
        for (var j = 0; j < i; j++) {
            var scored = bestPlaybackLag(
                sliceAt(mic, windows[j].start, win),
                sliceAt(mic, windows[i].start, win)
            );
            if (!(scored.corr >= 0.68 && scored.corr - scored.far >= 0.25)) continue;
            var between = sliceAt(mic, windows[j].start, Math.max(0, windows[i].start - windows[j].start));
            var quietRestart = longestQuietSeconds(between) >= 0.3;
            events.push({
                t: Math.round(windows[i].start / PLAYBACK_RATE * 1000) / 1000,
                kind: quietRestart ? 'self_correction' : 'repeat'
            });
            break;
        }
    }
    return { events: events, silence: false };
}

function encodeWav(samples, sampleRate) {
    var n = samples.length;
    var buffer = new ArrayBuffer(44 + n * 2);
    var view = new DataView(buffer);
    function writeText(offset, text) {
        for (var i = 0; i < text.length; i++) view.setUint8(offset + i, text.charCodeAt(i));
    }
    writeText(0, 'RIFF');
    view.setUint32(4, 36 + n * 2, true);
    writeText(8, 'WAVE');
    writeText(12, 'fmt ');
    view.setUint32(16, 16, true);
    view.setUint16(20, 1, true);
    view.setUint16(22, 1, true);
    view.setUint32(24, sampleRate, true);
    view.setUint32(28, sampleRate * 2, true);
    view.setUint16(32, 2, true);
    view.setUint16(34, 16, true);
    writeText(36, 'data');
    view.setUint32(40, n * 2, true);
    var offset = 44;
    for (var i = 0; i < n; i++) {
        var value = samples[i];
        if (value > 1) value = 1;
        if (value < -1) value = -1;
        view.setInt16(offset, value < 0 ? value * 0x8000 : value * 0x7fff, true);
        offset += 2;
    }
    return new Uint8Array(buffer);
}

if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        judgeMicAgainstReference: judgeMicAgainstReference,
        separateStudentFromPlayback: separateStudentFromPlayback,
        describeStudentRecording: describeStudentRecording,
        encodeWav: encodeWav,
        playbackMessage: playbackMessage,
        silenceMessage: silenceMessage
    };
}
