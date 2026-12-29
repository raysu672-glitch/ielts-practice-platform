// P2 套题过关测试：本单元随机抽 2 题，准备 1 分钟、说 1–2 分钟，两题都通过才过关
(function () {
    const params = new URLSearchParams(window.location.search || '');
    if (params.get('p2applytest') !== '1') return;

    const PREP = 60;
    const MIN_SPEAK = 60;
    const MAX_SPEAK = 120;
    const proto = P2Practice.prototype;

    function resolveUnits() {
        const list = String(params.get('units') || '').split(',').filter((u) => /^speaking_p2_apply_u\d+$/.test(u));
        if (list.length) return list;
        const uid = String(params.get('unit_id') || '');
        if (/^speaking_p2_apply_u\d+$/.test(uid)) return [uid];
        const from = Number(params.get('from'));
        if (params.get('from') != null && Number.isFinite(from) && from >= 0) {
            return [`speaking_p2_apply_u${String(Math.floor(from / 5) + 1).padStart(2, '0')}`];
        }
        return [];
    }

    const units = resolveUnits();
    const st = {
        unitPos: 0,
        round: null,
        slot: 0,
        phase: 'loading', // loading | ready | prep | speak | grading | result
        error: '',
        result: null,
        pending: null,
        band: '',
        rec: null,
        timer: null,
        notes: ''
    };
    let p2 = null;

    const esc = (s) => p2.escapeHtml(String(s == null ? '' : s));
    const unitId = () => units[st.unitPos] || '';
    const item = () => st.round && st.round.items[st.slot];
    const question = () => item() && p2.data.questions[item().index];

    async function api(body) {
        const res = await fetch('/api/v2/p2-apply/test', {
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

    function countdown(total, onEnd) {
        clearTimer();
        const start = Date.now();
        const tick = () => {
            const spent = (Date.now() - start) / 1000;
            const el = document.getElementById('p2ExamClock');
            if (el) el.textContent = clock(total - spent);
            const hint = document.getElementById('p2ExamHint');
            if (hint && st.phase === 'speak') {
                hint.textContent = spent < MIN_SPEAK ? `还差 ${Math.ceil(MIN_SPEAK - spent)} 秒满 1 分钟` : '已满 1 分钟，说完可以提交';
            }
            if (spent >= total) { clearTimer(); onEnd(); }
        };
        st.timer = setInterval(tick, 250);
        tick();
    }

    async function loadRound() {
        st.phase = 'loading';
        st.error = '';
        st.result = null;
        st.pending = null;
        render();
        if (!unitId()) {
            st.error = '请从闯关地图的 P2 套题单元进入测试。';
            render();
            return;
        }
        try {
            st.round = await api({ action: 'start' });
            const next = st.round.items.findIndex((it) => !it.passed);
            st.slot = next < 0 ? 0 : next;
            st.phase = 'ready';
        } catch (err) {
            st.error = err.message;
        }
        render();
    }

    function startPrep() {
        st.error = '';
        st.result = null;
        st.pending = null;
        st.band = '';
        st.notes = '';
        st.phase = 'prep';
        render();
        countdown(PREP, startSpeak);
    }

    async function startSpeak() {
        if (st.phase !== 'prep' || st.starting) return;
        clearTimer();
        st.starting = true;
        try {
            if (!p2.canRecord()) throw new Error('你的浏览器不支持录音，请使用 Chrome 或 Edge');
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
                finish(new Blob(rec.chunks, { type: recorder.mimeType || 'audio/webm' }), rec.seconds);
            };
            st.rec = rec;
            recorder.start(250);
            st.phase = 'speak';
            render();
            countdown(MAX_SPEAK, stopSpeak);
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
        rec.seconds = Math.min(MAX_SPEAK, (Date.now() - rec.startedAt) / 1000);
        rec.recorder.stop();
    }

    async function finish(blob, seconds) {
        st.phase = 'grading';
        render();
        try {
            const p1 = p2.p1();
            if (!p1 || typeof p1.transcribeAudioBlob !== 'function') throw new Error('语音识别模块未就绪，请刷新页面');
            const { transcript, data } = await p1.transcribeAudioBlob(blob);
            if (!transcript) throw new Error('没有识别到内容，请重新作答');
            st.pending = {
                body: { round_id: st.round.round_id, index: item().index, transcript, duration_seconds: Math.round(seconds) },
                blob, asr: data, seconds, q: question()
            };
        } catch (err) {
            st.error = err.message || '识别失败，请重试';
            st.phase = 'ready';
            render();
            return;
        }
        await grade();
    }

    async function grade() {
        const p = st.pending;
        st.phase = 'grading';
        st.error = '';
        render();
        try {
            const result = await api(p.body);
            st.pending = null;
            st.result = result;
            st.round = result.round;
            st.phase = 'result';
            st.band = '正在评估雅思分数…';
            render();
            showBand(p, result);
        } catch (err) {
            st.error = err.message;
            st.phase = 'ready';
            render();
        }
    }

    async function showBand(p, result) {
        let text = '雅思分数暂时无法评估';
        try {
            const p1 = p2.p1();
            p1.reportScoreToParent = () => {};
            const parsed = await p1.evaluateSpeakingAnswer({
                part: 'p2', question: p.q, categoryName: 'Part 2 套题',
                transcript: p.body.transcript, asrResult: p.asr, durationS: p.seconds, audioBlob: p.blob, mount: null
            });
            const n = Number(parsed && (parsed.overallNum != null ? parsed.overallNum : parsed.overall));
            if (n && !isNaN(n)) text = `雅思参考分 ${p2.formatBestScore(n)}（不影响过关）`;
        } catch (_) { /* 参考分失败不影响结果 */ }
        if (st.result !== result) return;
        st.band = text;
        const el = document.getElementById('p2ExamBand');
        if (el) el.textContent = text;
    }

    function renderList() {
        const box = document.getElementById('p2QuestionList');
        if (!box) return;
        if (!st.round) { box.innerHTML = ''; return; }
        box.innerHTML = st.round.items.map((it, i) => {
            const q = p2.data.questions[it.index] || {};
            const status = it.passed ? '已通过' : (it.tries ? '待补考' : '待考');
            const title = it.passed || it.tries || (i === st.slot && st.phase !== 'ready') ? q.title : `第 ${i + 1} 题`;
            return `<div class="question-item p2-q-item${i === st.slot ? ' active' : ''}" data-exam-slot="${i}">
                <div class="question-item-title">${esc(title)}</div>
                <div class="p2-q-meta"><span class="p2-side-type">${status}</span></div>
            </div>`;
        }).join('');
        const label = document.getElementById('p2ProgressText');
        if (label) label.textContent = `套题测试 ${st.round.items.filter((x) => x.passed).length} / ${st.round.items.length}`;
    }

    function cueCard(q) {
        return `<p class="p2-q-en">${esc(q.q)}</p>
            <div class="p2-cue-box">
                <div class="p2-cue-label">You should say</div>
                <ul class="p2-cue-list">${(q.cuePoints || []).map((c) => `<li>${esc(c)}</li>`).join('')}</ul>
            </div>`;
    }

    function resultHtml(r) {
        const checks = r.checks.map((c) => `<li class="p2-recite-step ${c.ok ? 'ok' : 'bad'}">
            <span class="p2-recite-mark">${c.ok ? '✓' : '✗'}</span>
            <div><div class="step-title">${esc(c.label)}</div>
            ${c.note ? `<div class="p2-recite-note">${esc(c.note)}</div>` : ''}
            ${c.key === 'cues' ? `<ul class="p2-exam-cues">${r.cues.map((x) => `<li class="${x.ok ? 'ok' : 'bad'}">${x.ok ? '✓' : '✗'} ${esc(x.cue)}${x.note ? ` · ${esc(x.note)}` : ''}</li>`).join('')}</ul>` : ''}
            ${c.key === 'material' && r.material ? `<div class="p2-recite-ref">用到的素材：${esc(r.material)}</div>` : ''}
            ${c.key === 'material' && !c.ok && r.recommended ? `<div class="p2-recite-ref">本题推荐素材：${esc(r.recommended)}</div>` : ''}
            </div></li>`).join('');
        const head = r.round.done ? '本单元过关' : (r.passed ? '本题通过' : '本题未通过');
        return `<div class="p2-recite-result ${r.passed ? 'ok' : 'bad'}">
            <div class="p2-recite-score">${head}</div>
            <div>本题 ${Math.round(r.score)} 分 · 作答 ${r.seconds} 秒${r.round.done ? ` · 单元成绩 ${Math.round(r.unit_score)} 分` : ''}</div>
            <div id="p2ExamBand" class="p2-recite-transcript">${esc(st.band)}</div>
        </div>
        <ol class="p2-recite-steps">${checks}</ol>`;
    }

    function render() {
        const card = document.getElementById('p2ExamCard');
        if (!card) return;
        renderList();
        const err = st.error ? `<div class="p2-recite-error" role="alert">${esc(st.error)}</div>` : '';
        const it = item();
        const q = question();
        const unitNote = units.length > 1 ? ` · 第 ${st.unitPos + 1}/${units.length} 个单元` : '';
        let html = `<div class="question-header"><span class="question-category">P2 套题测试${unitNote}</span>`;

        if (st.phase === 'loading' || !it || !q) {
            card.innerHTML = `${html}</div>${err || '<p class="p2-recite-tip">正在抽题…</p>'}`;
            return;
        }

        if (st.phase === 'ready') {
            html += `<div class="question-row"><h2 class="question-title">第 ${st.slot + 1} 题${it.tries ? ' · 补考' : ''}</h2></div>
                <p class="p2-summary">开始后显示题卡。先准备 1 分钟，再说 1 到 2 分钟。本单元 ${st.round.items.length} 道题都通过才算过关，已通过的题会保留。</p></div>
                <ol class="p2-recite-steps">
                    <li class="p2-recite-step"><span class="step-number">1</span><div class="step-title">说满 1 分钟，内容扣题</div></li>
                    <li class="p2-recite-step"><span class="step-number">2</span><div class="step-title">题卡上的小问都答到</div></li>
                    <li class="p2-recite-step"><span class="step-number">3</span><div class="step-title">用上一个合适的素材，并接回本题</div></li>
                </ol>${err}
                <div class="p2-step-actions p2-recite-next">
                    ${st.pending ? '<button type="button" class="btn btn-primary" data-exam="regrade">重新判分</button>' : ''}
                    <button type="button" class="btn ${st.pending ? 'btn-secondary' : 'btn-primary'}" data-exam="prep">${st.pending ? '重新作答' : '开始'}</button>
                </div>`;
        } else if (st.phase === 'prep' || st.phase === 'speak') {
            const prep = st.phase === 'prep';
            html += `<div class="question-row"><h2 class="question-title">${esc(q.title)}</h2>
                <span class="p2-exam-clock" id="p2ExamClock">${clock(prep ? PREP : MAX_SPEAK)}</span></div>
                ${cueCard(q)}</div>
                <div class="p2-recite-live">${prep ? '准备时间，可以记下要点' : '正在录音，请开始作答'} · <span id="p2ExamHint">${prep ? '时间到会自动开始录音' : ''}</span></div>
                <textarea class="p2-exam-notes" id="p2ExamNotes" rows="4" placeholder="准备时可以在这里记要点"${prep ? '' : ' readonly'}>${esc(st.notes)}</textarea>
                <div class="p2-step-actions p2-recite-next">
                    ${prep
                        ? '<button type="button" class="btn btn-primary" data-exam="speak">准备好了，开始说</button>'
                        : '<button type="button" class="btn p2-recite-stop" data-exam="stop">说完了，提交</button>'}
                </div>`;
        } else if (st.phase === 'grading') {
            html += `<div class="question-row"><h2 class="question-title">${esc(q.title)}</h2></div></div>
                <div class="p2-recite-live">正在识别和判分，请稍候…</div>`;
        } else if (st.phase === 'result') {
            const next = st.round.items.findIndex((x) => !x.passed);
            let actions = '';
            if (st.round.done) {
                actions = st.unitPos < units.length - 1
                    ? '<button type="button" class="btn btn-primary" data-exam="nextunit">下一个单元</button>'
                    : '<button type="button" class="btn btn-secondary" data-exam="again">再测一轮</button>';
            } else if (st.result.passed) {
                actions = `<button type="button" class="btn btn-primary" data-exam="next" data-slot="${next}">考下一题</button>`;
            } else {
                actions = '<button type="button" class="btn btn-primary" data-exam="prep">补考这道题</button>';
                const other = st.round.items.findIndex((x, i) => !x.passed && i !== st.slot);
                if (other >= 0) actions += `<button type="button" class="btn btn-secondary" data-exam="next" data-slot="${other}">先考另一题</button>`;
            }
            html += `<div class="question-row"><h2 class="question-title">${esc(q.title)}</h2></div></div>
                ${resultHtml(st.result)}
                <div class="p2-step-actions p2-recite-next">${actions}</div>`;
        }
        card.innerHTML = html;
        const notes = document.getElementById('p2ExamNotes');
        if (notes) notes.addEventListener('input', () => { st.notes = notes.value; });
    }

    function onAction(e) {
        const btn = e.target.closest('[data-exam]');
        if (!btn) return;
        const act = btn.dataset.exam;
        if (act === 'prep') startPrep();
        else if (act === 'speak') startSpeak();
        else if (act === 'stop') stopSpeak();
        else if (act === 'regrade') grade();
        else if (act === 'next') goSlot(Number(btn.dataset.slot));
        else if (act === 'again') loadRound();
        else if (act === 'nextunit') { st.unitPos += 1; loadRound(); }
    }

    function goSlot(i) {
        if (!st.round || !st.round.items[i] || st.round.items[i].passed) return;
        if (st.phase !== 'ready' && st.phase !== 'result') return;
        st.slot = i;
        st.phase = 'ready';
        st.error = '';
        st.result = null;
        st.pending = null;
        render();
    }

    proto.unitScopeKind = () => 'p2apply';
    proto.maybeShowGuide = () => {};
    proto.maybeReportTaskApplyProgress = () => {};
    proto.markApplyRecorded = () => {};
    proto.updateProgressLabel = () => {};
    proto.selectQuestion = () => {};
    proto.renderQuestionList = () => { if (p2) renderList(); };

    document.addEventListener('DOMContentLoaded', () => {
        p2 = window.p2Practice;
        const pane = document.getElementById('p2ApplyPane');
        if (!p2 || !pane) return;
        ['p2ApplyEmpty', 'p2ApplyCard', 'p2GuideBanner'].forEach((id) => {
            const el = document.getElementById(id);
            if (el) el.style.display = 'none';
        });
        const side = pane.querySelector('.p2-side-label');
        if (side) side.textContent = '本轮题目';
        const card = document.createElement('div');
        card.id = 'p2ExamCard';
        card.className = 'practice-card p2-card';
        card.style.display = 'block';
        card.addEventListener('click', onAction);
        pane.querySelector('.practice-area').appendChild(card);
        document.getElementById('p2QuestionList').addEventListener('click', (e) => {
            const el = e.target.closest('[data-exam-slot]');
            if (el) goSlot(Number(el.dataset.examSlot));
        });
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
