// 口语复合句过关测试：本单元随机抽 5 句，只给中文，限时说英文，通过 4 句过关
(function () {
    const params = new URLSearchParams(window.location.search || '');
    if (params.get('complextest') !== '1') return;

    const UNIT_RE = /^speaking_complex_(pattern|adv)_([pa]\d+)$/;

    function resolveUnits() {
        const list = String(params.get('units') || '').split(',').filter((u) => UNIT_RE.test(u));
        if (list.length) return list;
        const uid = String(params.get('unit_id') || '');
        if (UNIT_RE.test(uid)) return [uid];
        const id = String(params.get('id') || '');
        if (/^p\d+$/.test(id)) return [`speaking_complex_pattern_${id}`];
        if (/^a\d+$/.test(id)) return [`speaking_complex_adv_${id}`];
        return [];
    }

    const units = resolveUnits();
    const app = document.getElementById('app');
    const st = {
        unitPos: 0,
        round: null,
        phase: 'loading', // loading | ready | speak | grading | feedback | done
        error: '',
        pending: null,
        last: null,
        final: null,
        rec: null,
        timer: null,
        starting: false
    };

    const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => (
        { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const unitId = () => units[st.unitPos] || '';
    const bankId = () => (UNIT_RE.exec(unitId()) || [])[2] || '';
    const nextPos = () => st.round.items.findIndex((it) => !it.answered);

    async function api(body) {
        const res = await fetch('/api/v2/complex/test', {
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

    async function loadRound() {
        Object.assign(st, { phase: 'loading', error: '', pending: null, last: null, final: null, round: null });
        render();
        if (!unitId()) {
            st.error = '请从闯关地图的复合句单元进入测试。';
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
            if (!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia) || typeof MediaRecorder === 'undefined') {
                throw new Error('当前浏览器不支持录音，请使用 Chrome 或 Edge');
            }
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
                    blob: new Blob(rec.chunks, { type: recorder.mimeType || 'audio/webm' }),
                    body: { round_id: st.round.round_id, index: item.index, duration_seconds: Math.round(rec.seconds) }
                };
                submit();
            };
            st.rec = rec;
            recorder.start(200);
            st.phase = 'speak';
            render();
            st.timer = setInterval(() => {
                const left = item.limit - (Date.now() - rec.startedAt) / 1000;
                const el = document.getElementById('cxClock');
                if (el) {
                    el.textContent = String(Math.max(0, Math.ceil(left)));
                    el.classList.toggle('warn', left <= 5);
                }
                if (left <= 0) stopSpeak();
            }, 200);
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
        const item = st.round.items[nextPos()];
        rec.seconds = Math.min(item.limit, (Date.now() - rec.startedAt) / 1000);
        rec.recorder.stop();
    }

    async function transcribe(blob) {
        if (blob.size < 800) return '';
        const form = new FormData();
        form.append('file', blob, 'recording.webm');
        let res;
        try {
            res = await fetch('/api/p4/transcribe', { method: 'POST', body: form, credentials: 'include' });
        } catch (_) {
            throw new Error('语音识别暂时不可用，请重试');
        }
        let data = null;
        try { data = await res.json(); } catch (_) { /* ignore */ }
        if (!res.ok || !data || data.error) throw new Error('语音识别暂时不可用，请重试');
        return String(data.recognizedText || data.text || '').trim();
    }

    async function submit() {
        const p = st.pending;
        if (!p) return;
        st.phase = 'grading';
        st.error = '';
        render();
        try {
            if (p.body.transcript == null) {
                p.body.transcript = p.body.duration_seconds < 1 ? '' : await transcribe(p.blob);
            }
            const result = await api(p.body);
            st.pending = null;
            st.round = result.round;
            st.last = result;
            if (result.round.done) {
                st.final = result;
                st.phase = 'done';
            } else {
                st.phase = 'feedback';
            }
        } catch (err) {
            st.error = err.message || '提交失败，请重试';
            st.phase = 'retry';
        }
        render();
    }

    function dots() {
        const cur = nextPos();
        return `<div class="step-bar cx-dots">${st.round.items.map((it, i) => {
            const cls = it.answered ? (it.passed ? 'done' : 'bad') : (i === cur ? 'on' : '');
            const mark = it.answered ? (it.passed ? ' ✓' : ' ✗') : '';
            return `<span class="step-pill ${cls}">第 ${i + 1} 句${mark}</span>`;
        }).join('')}</div>`;
    }

    function render() {
        const unitNote = units.length > 1 ? ` · 第 ${st.unitPos + 1}/${units.length} 个单元` : '';
        const err = st.error ? `<div class="compare-fail" role="alert">${esc(st.error)}</div>` : '';
        let html = `<div class="panel cx-panel"><div class="toolbar"><h2>口语复合句测试${unitNote}</h2>`;
        if (!st.round) {
            html += `</div>${err || '<p class="sub">正在抽题…</p>'}`;
            if (err && unitId()) html += '<button class="btn" data-cx="again">重试</button>';
            app.innerHTML = html + '</div>';
            return;
        }
        const items = st.round.items;
        const pos = nextPos();
        const item = items[pos];
        const answered = items.filter((it) => it.answered).length;
        html += `<span class="sub">已答 ${answered} / ${items.length}</span></div>${dots()}`;

        if (st.phase === 'ready') {
            if (!answered) {
                html += `<p class="sub">本轮随机抽 ${items.length} 句，通过 ${st.round.pass_count} 句就算过关。</p>
                <div class="made">
                    <div>1. 开始后只显示中文，同时开始录音。</div>
                    <div>2. 在限定时间内说出英文，每句只能说一次。</div>
                    <div>3. 本单元的句型或词组骨架要说对，其余内容和原句大体一致。</div>
                </div>`;
            } else {
                html += `<p class="sub">继续本轮测试，下一句是第 ${pos + 1} 句。</p>`;
            }
            html += `${err}<button class="btn" data-cx="start">${answered ? '继续' : '开始测试'}</button>`;
        } else if (st.phase === 'speak') {
            html += `<div class="speak-prompt">${esc(item.cn)}</div>
                <div class="timer-wrap">
                    <div class="timer-ring" id="cxClock">${item.limit}</div>
                    <div class="timer-hint">正在录音，请用英文说出这句。<br>时间到会自动提交。</div>
                </div>
                <button class="btn red" data-cx="stop">说完了，提交</button>`;
        } else if (st.phase === 'grading') {
            html += `<div class="speak-prompt">${esc(item.cn)}</div><p class="sub center">正在识别和判分…</p>`;
        } else if (st.phase === 'retry') {
            html += `<div class="speak-prompt">${esc(item.cn)}</div>${err}
                <button class="btn" data-cx="retry">重新提交</button>
                <button class="btn ghost" data-cx="again">刷新本轮</button>`;
        } else if (st.phase === 'feedback') {
            html += `<div class="${st.last.passed ? 'compare-pass' : 'compare-fail'} cx-feedback">第 ${pos} 句${st.last.passed ? '通过 ✓' : '未通过 ✗'}</div>
                <p class="sub">全部答完后会显示每句的标准答案。</p>
                <button class="btn" data-cx="start">下一句</button>`;
        } else if (st.phase === 'done') {
            const f = st.final;
            html += `<div class="cx-result ${f.unit_passed ? 'ok' : 'no'}">${f.unit_passed ? '本单元过关' : '本单元未过关'}</div>
                <p class="sub">${esc(st.round.name)} · 通过 ${f.correct_count} / ${items.length} 句 · ${Math.round(f.unit_score)} 分${f.unit_passed ? '' : ` · 需要通过 ${st.round.pass_count} 句`}</p>
                <div class="cx-list">${items.map((it, i) => `<div class="cx-item ${it.passed ? 'pass' : 'fail'}">
                    <div class="cx-cn">${it.passed ? '✓' : '✗'} ${i + 1}. ${esc(it.cn)}</div>
                    <div><span class="stt-label">标准句</span> ${esc(it.en)}</div>
                    <div><span class="stt-label">你说的</span> ${esc(it.transcript || '（没有识别到内容）')}</div>
                    ${it.note ? `<div class="cx-note">${esc(it.note)}</div>` : ''}
                    <button class="listen" data-cx="play" data-index="${it.index}">听标准音频</button>
                </div>`).join('')}</div>`;
            if (f.unit_passed && st.unitPos < units.length - 1) {
                html += '<button class="btn" data-cx="nextunit">下一个单元</button>';
            } else {
                html += `<button class="btn ${f.unit_passed ? 'ghost' : ''}" data-cx="again">${f.unit_passed ? '再测一轮' : '重新抽题再考'}</button>`;
            }
        }
        app.innerHTML = html + '</div>';
    }

    app.addEventListener('click', (e) => {
        const btn = e.target.closest('[data-cx]');
        if (!btn) return;
        const act = btn.dataset.cx;
        if (act === 'start') startSpeak();
        else if (act === 'stop') stopSpeak();
        else if (act === 'retry') submit();
        else if (act === 'again') loadRound();
        else if (act === 'nextunit') { st.unitPos += 1; loadRound(); }
        else if (act === 'play') playItem(bankId(), Number(btn.dataset.index) + 1);
    });

    window.addEventListener('pagehide', () => {
        clearTimer();
        if (st.rec) {
            st.rec.cancelled = true;
            st.rec.stream.getTracks().forEach((t) => t.stop());
        }
    });

    document.title = '口语复合句测试';
    loadRound();
})();
