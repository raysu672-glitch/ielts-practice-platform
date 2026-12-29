// 口语 P1 过关测试：本单元随机抽 5 题，按四步作答，通过 4 题过关
(function () {
    const params = new URLSearchParams(window.location.search || '');
    if (params.get('p1test') !== '1') return;

    const UNIT_RE = /^speaking_p1_u\d+$/;

    function resolveUnits() {
        const list = String(params.get('units') || '').split(',').filter((u) => UNIT_RE.test(u));
        if (list.length) return list;
        const uid = String(params.get('unit_id') || '');
        if (UNIT_RE.test(uid)) return [uid];
        const first = String(params.get('keys') || '').split(',')[0];
        if (first) {
            const all = [];
            P1_DATA.categories.forEach((c) => c.questions.forEach((q) => all.push(`${c.id}:${q.id}`)));
            const i = all.indexOf(first);
            if (i >= 0) return [`speaking_p1_u${String(Math.floor(i / 10) + 1).padStart(2, '0')}`];
        }
        return [];
    }

    const units = resolveUnits();
    const st = {
        unitPos: 0,
        round: null,
        phase: 'loading', // loading | ready | speak | grading | retry | result
        error: '',
        pending: null,
        result: null,
        bands: {},
        rec: null,
        timer: null,
        starting: false
    };
    let p1 = null;
    let bandQueue = Promise.resolve();

    const esc = (s) => p1.escapeHtml(String(s == null ? '' : s));
    const unitId = () => units[st.unitPos] || '';
    const nextPos = () => st.round.items.findIndex((it) => !it.answered);

    function findQuestion(key) {
        const [cid, qid] = String(key).split(':');
        const cat = P1_DATA.categories.find((c) => c.id === cid);
        return cat && cat.questions.find((q) => String(q.id) === qid);
    }

    async function api(body) {
        const res = await fetch('/api/v2/p1/test', {
            method: 'POST',
            credentials: 'include',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(Object.assign({ unit_id: unitId() }, body))
        });
        let payload = null;
        try { payload = await res.json(); } catch (_) { /* ignore */ }
        if (!res.ok || !payload || !payload.data) {
            const msg = payload && payload.error && (payload.error.message || payload.error);
            throw new Error(typeof msg === 'string' && msg ? msg : '请求失败，请重试');
        }
        return payload.data;
    }

    function clearTimer() {
        clearInterval(st.timer);
        st.timer = null;
    }

    function clock(sec) {
        const s = Math.max(0, Math.ceil(sec));
        return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
    }

    async function loadRound() {
        Object.assign(st, { phase: 'loading', error: '', pending: null, result: null, round: null, bands: {} });
        render();
        if (!unitId()) {
            st.error = '请从闯关地图的口语 P1 单元进入测试。';
            render();
            return;
        }
        try {
            st.round = await api({ action: 'start' });
            st.phase = 'ready';
        } catch (err) {
            st.error = err.message;
        }
        render();
    }

    async function startSpeak() {
        if (st.starting || st.rec) return;
        const item = st.round.items[nextPos()];
        if (!item) return;
        st.starting = true;
        st.error = '';
        try {
            if (!p1.canRecord()) throw new Error('你的浏览器不支持录音，请使用 Chrome 或 Edge');
            let stream;
            try {
                stream = await navigator.mediaDevices.getUserMedia({
                    audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true }
                });
            } catch (_) {
                throw new Error('无法访问麦克风，请检查浏览器权限设置');
            }
            const mime = MediaRecorder.isTypeSupported('audio/webm;codecs=opus')
                ? 'audio/webm;codecs=opus'
                : (MediaRecorder.isTypeSupported('audio/webm') ? 'audio/webm' : '');
            const recorder = mime ? new MediaRecorder(stream, { mimeType: mime }) : new MediaRecorder(stream);
            const rec = { recorder, stream, chunks: [], startedAt: Date.now(), seconds: 0 };
            recorder.ondataavailable = (e) => { if (e.data && e.data.size) rec.chunks.push(e.data); };
            recorder.onstop = () => {
                stream.getTracks().forEach((t) => t.stop());
                if (rec.cancelled) return;
                st.rec = null;
                st.pending = {
                    item,
                    blob: new Blob(rec.chunks, { type: recorder.mimeType || 'audio/webm' }),
                    seconds: rec.seconds,
                    body: { round_id: st.round.round_id, key: item.key, duration_seconds: Math.round(rec.seconds) }
                };
                submit();
            };
            st.rec = rec;
            recorder.start(250);
            st.phase = 'speak';
            render();
            const max = st.round.max_seconds;
            st.timer = setInterval(() => {
                const left = max - (Date.now() - rec.startedAt) / 1000;
                const el = document.getElementById('p1ExamClock');
                if (el) el.textContent = clock(left);
                if (left <= 0) stopSpeak();
            }, 250);
        } catch (err) {
            st.error = err.message;
            st.phase = 'ready';
            render();
        } finally {
            st.starting = false;
        }
    }

    function stopSpeak() {
        const rec = st.rec;
        if (!rec || rec.stopping) return;
        rec.stopping = true;
        clearTimer();
        rec.seconds = Math.min(st.round.max_seconds, (Date.now() - rec.startedAt) / 1000);
        rec.recorder.stop();
    }

    async function submit() {
        const p = st.pending;
        if (!p) return;
        st.phase = 'grading';
        st.error = '';
        render();
        try {
            if (p.body.transcript == null) {
                let out = null;
                if (p.seconds >= 1 && p.blob.size >= 1000) {
                    try { out = await p1.transcribeAudioBlob(p.blob); } catch (_) {
                        throw new Error('语音识别暂时不可用，请重试');
                    }
                }
                if (!out || !out.transcript) {
                    st.pending = null;
                    st.error = '没有识别到内容，请重新作答这道题';
                    st.phase = 'ready';
                    render();
                    return;
                }
                p.body.transcript = out.transcript;
                p.asr = out.data;
            }
            const result = await api(p.body);
            st.pending = null;
            st.result = result;
            st.round = result.round;
            st.phase = 'result';
            if (result.words >= 5) queueBand(p);
            render();
        } catch (err) {
            st.error = err.message || '提交失败，请重试';
            st.phase = 'retry';
            render();
        }
    }

    function setBand(bands, key, text) {
        bands[key] = text;
        if (bands !== st.bands) return;
        document.querySelectorAll('[data-p1-band]').forEach((el) => {
            if (el.dataset.p1Band === key) el.textContent = text;
        });
    }

    function queueBand(p) {
        const bands = st.bands;
        const key = p.item.key;
        bands[key] = '正在评估雅思参考分…';
        bandQueue = bandQueue.then(async () => {
            if (bands !== st.bands) return;
            let text = '雅思参考分暂时无法评估';
            try {
                const parsed = await p1.evaluateSpeakingAnswer({
                    part: 'p1', question: findQuestion(key), categoryName: p.item.category,
                    transcript: p.body.transcript, asrResult: p.asr, durationS: p.seconds, audioBlob: p.blob, mount: null
                });
                const n = Number(parsed && (parsed.overallNum != null ? parsed.overallNum : parsed.overall));
                if (n && !isNaN(n)) text = `雅思参考分 ${p1.formatBestScore(n)}（不影响过关）`;
            } catch (_) { /* 参考分失败不影响结果 */ }
            setBand(bands, key, text);
        });
    }

    function bandHtml(key) {
        return st.bands[key] ? `<div class="p2-recite-transcript" data-p1-band="${esc(key)}">${esc(st.bands[key])}</div>` : '';
    }

    function progressHtml() {
        const cur = nextPos();
        return `<div class="p1-exam-dots">${st.round.items.map((it, i) => {
            const cls = it.answered ? (it.passed ? 'ok' : 'bad') : (i === cur ? 'on' : '');
            return `<span class="p1-exam-dot ${cls}">${i + 1}${it.answered ? (it.passed ? ' ✓' : ' ✗') : ''}</span>`;
        }).join('')}</div>`;
    }

    function stepsHtml(item) {
        return `<ol class="p2-recite-steps p1-exam-steps">${item.steps.map((s, i) => `<li class="p2-recite-step">
            <span class="step-number">${i + 1}</span><div class="step-title">${esc(s)}</div></li>`).join('')}</ol>`;
    }

    function checksHtml(r) {
        return `<ol class="p2-recite-steps">${r.checks.map((c) => `<li class="p2-recite-step ${c.ok ? 'ok' : 'bad'}">
            <span class="p2-recite-mark">${c.ok ? '✓' : '✗'}</span>
            <div><div class="step-title">${esc(c.label)}</div>
            ${c.note ? `<div class="p2-recite-note">${esc(c.note)}</div>` : ''}
            ${c.key === 'steps' ? `<ul class="p2-exam-cues">${r.steps.map((s) => `<li class="${s.ok ? 'ok' : 'bad'}">${s.ok ? '✓' : '✗'} ${esc(s.name)}${s.note ? ` · ${esc(s.note)}` : ''}</li>`).join('')}</ul>` : ''}
            </div></li>`).join('')}</ol>`;
    }

    function summaryHtml(r) {
        const items = st.round.items;
        const rows = items.map((it, i) => {
            const res = it.result || {};
            const issues = (res.checks || []).filter((c) => !c.ok).map((c) => c.key === 'steps'
                ? '缺少：' + res.steps.filter((s) => !s.ok).map((s) => s.name).join('、')
                : c.note);
            return `<li class="p2-recite-step ${it.passed ? 'ok' : 'bad'}">
                <span class="p2-recite-mark">${it.passed ? '✓' : '✗'}</span>
                <div><div class="step-title">${i + 1}. ${esc(it.q)}</div>
                ${issues.length ? `<div class="p2-recite-note">${esc(issues.join(' '))}</div>` : ''}
                ${bandHtml(it.key)}</div></li>`;
        }).join('');
        const action = r.unit_passed && st.unitPos < units.length - 1
            ? '<button type="button" class="btn btn-primary" data-p1x="nextunit">下一个单元</button>'
            : `<button type="button" class="btn ${r.unit_passed ? 'btn-secondary' : 'btn-primary'}" data-p1x="again">${r.unit_passed ? '再测一轮' : '重新抽题再考'}</button>`;
        return `<div class="p2-recite-result ${r.unit_passed ? 'ok' : 'bad'}">
                <div class="p2-recite-score">${r.unit_passed ? '本单元过关' : '本单元未过关'}</div>
                <div>通过 ${r.correct_count} / ${items.length} 题 · ${Math.round(r.unit_score)} 分${r.unit_passed ? '' : ` · 需要通过 ${st.round.pass_count} 题`}</div>
            </div>
            <ol class="p2-recite-steps">${rows}</ol>
            <div class="p2-step-actions p2-recite-next">${action}</div>`;
    }

    function render() {
        const card = document.getElementById('p1ExamCard');
        if (!card) return;
        const unitNote = units.length > 1 ? ` · 第 ${st.unitPos + 1}/${units.length} 个单元` : '';
        const err = st.error ? `<div class="p2-recite-error" role="alert">${esc(st.error)}</div>` : '';
        let html = `<div class="question-header"><span class="question-category">P1 过关测试${unitNote}</span>`;
        if (!st.round) {
            card.innerHTML = `${html}</div>${err || '<p class="p2-recite-tip">正在抽题…</p>'}
                ${err && unitId() ? '<button type="button" class="btn btn-primary" data-p1x="again">重试</button>' : ''}`;
            return;
        }
        const items = st.round.items;
        const pos = nextPos();
        const item = items[pos];
        const answered = items.filter((it) => it.answered).length;
        const label = document.getElementById('progressText');
        if (label) label.textContent = `已答 ${answered} / ${items.length}`;

        if (st.phase === 'ready') {
            html += `<div class="question-row"><h2 class="question-title">${answered ? `继续第 ${pos + 1} 题` : `本轮 ${items.length} 题`}</h2></div>
                <p class="p2-summary">通过 ${st.round.pass_count} 题就算过关。开始后显示题目和四步名称，同时开始录音，每题最多 1 分钟，只答一次。</p></div>
                ${progressHtml()}
                <ol class="p2-recite-steps">
                    <li class="p2-recite-step"><span class="step-number">1</span><div class="step-title">内容扣题</div></li>
                    <li class="p2-recite-step"><span class="step-number">2</span><div class="step-title">四步都答到</div></li>
                    <li class="p2-recite-step"><span class="step-number">3</span><div class="step-title">至少说出 ${st.round.min_words} 个英文单词</div></li>
                </ol>${err}
                <div class="p2-step-actions p2-recite-next"><button type="button" class="btn btn-primary" data-p1x="start">${answered ? '继续' : '开始测试'}</button></div>`;
        } else if (st.phase === 'speak') {
            html += `<div class="question-row"><h2 class="question-title">${esc(item.q)}</h2>
                <span class="p2-exam-clock" id="p1ExamClock">${clock(st.round.max_seconds)}</span></div></div>
                ${progressHtml()}
                <div class="p2-recite-live">正在录音，请按下面四步作答 · 时间到会自动提交</div>
                ${stepsHtml(item)}
                <div class="p2-step-actions p2-recite-next"><button type="button" class="btn p2-recite-stop" data-p1x="stop">说完了，提交</button></div>`;
        } else if (st.phase === 'grading') {
            html += `<div class="question-row"><h2 class="question-title">${esc(item.q)}</h2></div></div>
                ${progressHtml()}<div class="p2-recite-live">正在识别和判分，请稍候…</div>`;
        } else if (st.phase === 'retry') {
            html += `<div class="question-row"><h2 class="question-title">${esc(item.q)}</h2></div></div>${err}
                <div class="p2-step-actions p2-recite-next">
                    <button type="button" class="btn btn-primary" data-p1x="retry">重新提交</button>
                    <button type="button" class="btn btn-secondary" data-p1x="again">刷新本轮</button>
                </div>`;
        } else if (st.phase === 'result') {
            const r = st.result;
            if (st.round.done) {
                html += `</div>${summaryHtml(r)}`;
            } else {
                const done = items[pos - 1];
                html += `<div class="question-row"><h2 class="question-title">${esc(done.q)}</h2></div></div>
                    ${progressHtml()}
                    <div class="p2-recite-result ${r.passed ? 'ok' : 'bad'}">
                        <div class="p2-recite-score">${r.passed ? '本题通过' : '本题未通过'}</div>
                        <div>作答 ${r.seconds} 秒 · ${r.words} 个词</div>
                        ${bandHtml(done.key)}
                    </div>
                    ${checksHtml(r)}
                    <div class="p2-step-actions p2-recite-next"><button type="button" class="btn btn-primary" data-p1x="start">下一题</button></div>`;
            }
        }
        card.innerHTML = html;
    }

    function onAction(e) {
        const btn = e.target.closest('[data-p1x]');
        if (!btn) return;
        const act = btn.dataset.p1x;
        if (act === 'start') startSpeak();
        else if (act === 'stop') stopSpeak();
        else if (act === 'retry') submit();
        else if (act === 'again') loadRound();
        else if (act === 'nextunit') { st.unitPos += 1; loadRound(); }
    }

    document.documentElement.classList.add('p1-exam-mode');
    P2Practice.prototype.unitScopeKind = () => 'p1';
    P1Practice.prototype.reportScoreToParent = () => {};
    P1Practice.prototype.maybeReportTaskUnitProgress = () => {};
    P1Practice.prototype.updateProgress = () => {};

    document.addEventListener('DOMContentLoaded', () => {
        p1 = window.p1Practice;
        const area = document.getElementById('practiceArea');
        if (!p1 || !area) return;
        const title = document.getElementById('navTitle');
        if (title) title.textContent = '口语 P1 测试';
        const card = document.createElement('div');
        card.id = 'p1ExamCard';
        card.className = 'practice-card p2-card';
        card.style.display = 'block';
        card.addEventListener('click', onAction);
        area.appendChild(card);
        loadRound();
    });

    window.addEventListener('pagehide', () => {
        clearTimer();
        if (st.rec) {
            st.rec.cancelled = true;
            st.rec.stream.getTracks().forEach((t) => t.stop());
        }
    });
})();
