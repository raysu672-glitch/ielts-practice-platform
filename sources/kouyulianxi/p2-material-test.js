// P2 素材：学习页逐句说英文 + 背诵测试（成绩由服务端判分并记入闯关地图）
(function () {
    const LIMIT = 60;
    const PRACTICE_LIMIT = 40;
    const proto = P2Practice.prototype;
    const params = new URLSearchParams(window.location.search || '');
    const lockedTest = params.get('p2test') === '1';
    const multi = String(params.get('materials') || '').split(',').map((s) => s.trim()).filter(Boolean);

    const state = {
        view: lockedTest ? 'test' : 'study', // study | translate | test
        rec: null,          // 当前录音
        busy: false,
        error: '',
        practice: {},       // key -> { transcript, result, revealed }
        tests: {},          // materialId -> { transcript, result }
        pending: null,      // 判分失败时可重试
        timer: null
    };

    const orig = {
        renderMaterialCard: proto.renderMaterialCard,
        renderMaterialList: proto.renderMaterialList,
        selectMaterial: proto.selectMaterial,
        setMode: proto.setMode,
        unitScopeKind: proto.unitScopeKind,
        readTaskMaterial: proto.readTaskMaterial,
        updateProgressLabel: proto.updateProgressLabel,
        maybeReportTaskMaterialComplete: proto.maybeReportTaskMaterialComplete
    };

    function esc(p2, s) { return p2.escapeHtml(String(s == null ? '' : s)); }

    function practiceKey(p2, i) {
        return `${p2.materialId}:${p2.variantId || ''}:${i}`;
    }

    async function submit(body) {
        const res = await fetch('/api/v2/p2-material/test', {
            method: 'POST',
            credentials: 'include',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(body)
        });
        let payload = null;
        try { payload = await res.json(); } catch (_) { /* ignore */ }
        if (!res.ok || !payload || !payload.data) {
            const msg = payload && payload.error && (payload.error.message || payload.error);
            throw new Error(typeof msg === 'string' && msg ? msg : '判分失败，请重试');
        }
        return payload.data;
    }

    function cancelRecording() {
        clearInterval(state.timer);
        state.timer = null;
        const rec = state.rec;
        if (!rec) return;
        state.rec = null;
        rec.cancelled = true;
        try { if (rec.recorder.state !== 'inactive') rec.recorder.stop(); } catch (_) { /* ignore */ }
        rec.stream.getTracks().forEach((t) => t.stop());
    }

    function stopRecording() {
        const rec = state.rec;
        if (!rec || rec.stopping) return;
        rec.stopping = true;
        clearInterval(state.timer);
        state.timer = null;
        rec.duration = (Date.now() - rec.startedAt) / 1000;
        rec.recorder.stop();
    }

    async function startRecording(p2, target) {
        if (state.rec || state.busy) return;
        state.error = '';
        if (!p2.canRecord()) {
            state.error = '你的浏览器不支持录音，请使用 Chrome 或 Edge';
            p2.renderMaterialCard();
            return;
        }
        p2.stopSpeak();
        state.busy = true;
        let stream;
        try {
            stream = await navigator.mediaDevices.getUserMedia({
                audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true }
            });
        } catch (_) {
            state.busy = false;
            state.error = '无法访问麦克风，请检查浏览器权限设置';
            p2.renderMaterialCard();
            return;
        }
        state.busy = false;
        const mime = MediaRecorder.isTypeSupported('audio/webm;codecs=opus')
            ? 'audio/webm;codecs=opus'
            : (MediaRecorder.isTypeSupported('audio/webm') ? 'audio/webm' : '');
        const recorder = mime ? new MediaRecorder(stream, { mimeType: mime }) : new MediaRecorder(stream);
        const rec = { recorder, stream, chunks: [], startedAt: Date.now(), target, duration: 0 };
        state.rec = rec;
        recorder.ondataavailable = (e) => { if (e.data && e.data.size) rec.chunks.push(e.data); };
        recorder.onstop = () => {
            stream.getTracks().forEach((t) => t.stop());
            if (rec.cancelled) return;
            state.rec = null;
            const blob = new Blob(rec.chunks, { type: recorder.mimeType || 'audio/webm' });
            finishRecording(p2, rec, blob);
        };
        recorder.start(200);
        const limit = target.kind === 'test' ? LIMIT : PRACTICE_LIMIT;
        state.timer = setInterval(() => {
            const left = Math.max(0, Math.ceil(limit - (Date.now() - rec.startedAt) / 1000));
            const el = document.getElementById('p2ReciteClock');
            if (el) el.textContent = `剩余 ${left} 秒`;
            if (left <= 0) stopRecording();
        }, 200);
        if (target.kind === 'test') {
            delete state.tests[target.materialId];
            state.pending = null;
        }
        p2.renderMaterialCard();
    }

    async function finishRecording(p2, rec, blob) {
        const t = rec.target;
        state.busy = true;
        state.busyTarget = t;
        p2.renderMaterialCard();
        try {
            const p1 = p2.p1();
            if (!p1 || typeof p1.transcribeAudioBlob !== 'function') throw new Error('语音识别模块未就绪，请刷新页面');
            const { transcript } = await p1.transcribeAudioBlob(blob);
            if (!transcript) throw new Error('没有识别到内容，请重新录音');
            const body = { material_id: t.materialId, transcript };
            if (t.kind === 'test') {
                body.duration_seconds = Math.min(LIMIT, Math.round(rec.duration));
                state.pending = { body, target: t };
            } else {
                Object.assign(body, { practice: true, step_index: t.index, variant_id: t.variantId || '' });
            }
            await grade(p2, body, t);
        } catch (err) {
            state.error = (err && err.message) || '识别失败，请重试';
        } finally {
            state.busy = false;
            state.busyTarget = null;
            p2.renderMaterialList();
            p2.renderMaterialCard();
        }
    }

    async function grade(p2, body, t) {
        const result = await submit(body);
        if (t.kind === 'test') {
            state.pending = null;
            state.tests[t.materialId] = { transcript: body.transcript, result };
        } else {
            state.practice[t.key] = { transcript: body.transcript, result, revealed: true };
        }
    }

    function isRec(kind, index) {
        const r = state.rec && state.rec.target;
        return !!r && r.kind === kind && (index == null || r.index === index);
    }
    function isBusy(kind, index) {
        const b = state.busyTarget;
        return !!b && b.kind === kind && (index == null || b.index === index);
    }

    function switchView(p2, view) {
        if (state.busy) return;
        cancelRecording();
        p2.stopSpeak();
        state.view = view;
        state.error = '';
        state.pending = null;
        p2.renderMaterialCard();
    }

    function renderTabs(p2, m) {
        let bar = document.getElementById('p2MemTabs');
        if (!bar) {
            bar = document.createElement('div');
            bar.id = 'p2MemTabs';
            bar.className = 'p2-variant-bar p2-mem-tabs';
            const anchor = document.getElementById('p2VariantBar');
            anchor.parentNode.insertBefore(bar, anchor);
        }
        if (!m.isSpirit || lockedTest) {
            bar.style.display = 'none';
            bar.innerHTML = '';
            return;
        }
        bar.style.display = 'flex';
        const tabs = [['study', '1 学素材'], ['translate', '2 逐句说英文'], ['test', '3 背诵测试']];
        bar.innerHTML = tabs.map(([k, label]) =>
            `<button type="button" class="p2-variant-btn${state.view === k ? ' active' : ''}" data-mem-view="${k}"${state.busy ? ' disabled' : ''}>${label}</button>`
        ).join('');
        bar.querySelectorAll('[data-mem-view]').forEach((btn) => {
            btn.addEventListener('click', () => switchView(p2, btn.dataset.memView));
        });
    }

    function errorHtml(p2) {
        return state.error ? `<div class="p2-recite-error" role="alert">${esc(p2, state.error)}</div>` : '';
    }

    function renderTranslate(p2, m) {
        const box = document.getElementById('p2MemSteps');
        const steps = p2.activeSpiritSteps(m);
        const done = steps.filter((_, i) => {
            const r = state.practice[practiceKey(p2, i)];
            return r && r.result && r.result.steps[0].ok;
        }).length;
        document.getElementById('p2MemStepProgress').textContent = `${done} / ${steps.length} 句说对`;
        const locked = !!(state.rec || state.busy);
        let html = `<p class="p2-recite-tip">看中文，把这一步的英文说出来。说完会对照原句，练熟后再去背诵测试。</p>${errorHtml(p2)}`;
        steps.forEach((s, i) => {
            const r = state.practice[practiceKey(p2, i)] || {};
            const rec = isRec('practice', i);
            const busy = isBusy('practice', i);
            const step = r.result && r.result.steps[0];
            const label = rec ? '说完了' : busy ? '正在检查…' : (r.result ? '再说一遍' : '录音说英文');
            html += `
            <div class="step-item p2-step-item${step && step.ok ? ' passed' : ''}">
                <div class="step-header">
                    <div class="step-number">${i + 1}</div>
                    <div class="step-title">${esc(p2, s.label || `第 ${i + 1} 步`)}</div>
                </div>
                <div class="p2-translate-zh">${esc(p2, s.zh)}</div>
                ${rec ? '<div class="p2-recite-live">正在录音 · <span id="p2ReciteClock">剩余 ${PRACTICE_LIMIT} 秒</span></div>' : ''}
                ${step ? `
                <div class="p2-recite-feedback ${step.ok ? 'ok' : 'bad'}">
                    <strong>${step.ok ? '说对了' : '再练一下'}</strong>
                    <div>你说的：${esc(p2, r.transcript)}</div>
                    ${step.note ? `<div>${esc(p2, step.note)}</div>` : ''}
                </div>` : ''}
                ${r.revealed ? `<div class="p2-step-en"><span class="p2-zh-label">原句</span>${esc(p2, s.en)}</div>` : ''}
                <div class="p2-step-actions">
                    <button type="button" class="btn btn-sm ${rec ? 'p2-recite-stop' : 'btn-primary'}" data-say="${i}"${locked && !rec ? ' disabled' : ''}>${label}</button>
                    ${r.revealed
                        ? `<button type="button" class="btn btn-sm btn-secondary" data-listen="${i}"${locked ? ' disabled' : ''}>听原句</button>
                           <button type="button" class="btn btn-sm btn-secondary" data-hide="${i}"${locked ? ' disabled' : ''}>收起原句</button>`
                        : `<button type="button" class="btn btn-sm btn-secondary" data-show="${i}"${locked ? ' disabled' : ''}>看原句</button>`}
                </div>
            </div>`;
        });
        html += `<div class="p2-step-actions p2-recite-next"><button type="button" class="btn btn-primary" data-go-test${locked ? ' disabled' : ''}>去背诵测试</button></div>`;
        box.innerHTML = html;

        box.querySelectorAll('[data-say]').forEach((btn) => btn.addEventListener('click', () => {
            const i = Number(btn.dataset.say);
            if (isRec('practice', i)) return stopRecording();
            const key = practiceKey(p2, i);
            delete state.practice[key];
            startRecording(p2, { kind: 'practice', index: i, key, materialId: m.id, variantId: p2.variantId || '' });
        }));
        box.querySelectorAll('[data-show]').forEach((btn) => btn.addEventListener('click', () => {
            const key = practiceKey(p2, Number(btn.dataset.show));
            state.practice[key] = Object.assign({}, state.practice[key], { revealed: true });
            p2.renderMaterialCard();
        }));
        box.querySelectorAll('[data-hide]').forEach((btn) => btn.addEventListener('click', () => {
            delete state.practice[practiceKey(p2, Number(btn.dataset.hide))];
            p2.renderMaterialCard();
        }));
        box.querySelectorAll('[data-listen]').forEach((btn) => btn.addEventListener('click', () => {
            const i = Number(btn.dataset.listen);
            p2.speakText(steps[i].en, btn, p2.variantId ? '' : `material:${m.id}:${i}`);
        }));
        box.querySelector('[data-go-test]').addEventListener('click', () => switchView(p2, 'test'));
    }

    function renderTest(p2, m) {
        const steps = m.steps || [];
        const varBar = document.getElementById('p2VariantBar');
        varBar.style.display = 'none';
        varBar.innerHTML = '';
        document.getElementById('p2MemType').textContent = '背诵测试';
        document.getElementById('p2MemStepProgress').textContent = `限时 ${LIMIT} 秒`;
        const variantNote = (m.variants || []).length ? '（考标准版）' : '';
        document.getElementById('p2MemSummary').textContent =
            `按下面的步骤顺序，一口气用英文背完整段素材${variantNote}。每一步都要说到，不用一字不差。`;

        const box = document.getElementById('p2MemSteps');
        const saved = state.tests[m.id];
        const rec = isRec('test');
        const busy = isBusy('test');
        const result = saved && saved.result;

        let html = '';
        if (result) {
            html += `<div class="p2-recite-result ${result.passed ? 'ok' : 'bad'}">
                <div class="p2-recite-score">${Math.round(result.score)} 分 · ${result.passed ? '过关' : '未过关'}</div>
                <div>说到 ${result.correct_count} / ${result.total_count} 步${result.order_ok ? '' : ' · 步骤顺序不对'} · 过关线 ${Math.round(result.threshold)} 分</div>
                <div class="p2-recite-transcript">识别到的内容：${esc(p2, saved.transcript)}</div>
            </div>`;
        }
        html += '<ol class="p2-recite-steps">';
        steps.forEach((s, i) => {
            const r = result && result.steps[i];
            html += `<li class="p2-recite-step${r ? (r.ok ? ' ok' : ' bad') : ''}">
                <span class="step-number">${i + 1}</span>
                <div>
                    <div class="step-title">${esc(p2, s.label || `第 ${i + 1} 步`)}${r ? ` <span class="p2-recite-mark">${r.ok ? '✓' : '✗'}</span>` : ''}</div>
                    ${r ? `${r.note ? `<div class="p2-recite-note">${esc(p2, r.note)}</div>` : ''}<div class="p2-recite-ref">原句：${esc(p2, r.en)}</div>` : ''}
                </div>
            </li>`;
        });
        html += '</ol>';

        html += errorHtml(p2);
        if (rec) html += `<div class="p2-recite-live">正在录音，请开始背诵 · <span id="p2ReciteClock">剩余 ${LIMIT} 秒</span></div>`;
        if (busy) html += '<div class="p2-recite-live">正在识别和判分，请稍候…</div>';

        const nextId = multi.length && result && result.passed
            ? multi.find((id) => !(state.tests[id] && state.tests[id].result.passed))
            : '';
        html += `<div class="p2-step-actions p2-recite-next">
            <button type="button" class="btn ${rec ? 'p2-recite-stop' : 'btn-primary'}" id="p2ReciteBtn"${state.busy ? ' disabled' : ''}>
                ${rec ? '背完了，提交' : busy ? '判分中…' : result ? '再测一次' : '开始背诵'}
            </button>
            ${state.pending && !state.busy ? '<button type="button" class="btn btn-secondary" id="p2ReciteRetry">重新判分</button>' : ''}
            ${nextId ? `<button type="button" class="btn btn-secondary" id="p2ReciteNext">下一个素材</button>` : ''}
            ${!lockedTest && !rec && !state.busy ? '<button type="button" class="btn btn-secondary" id="p2ReciteBack">回去再学</button>' : ''}
        </div>`;
        box.innerHTML = html;

        document.getElementById('p2ReciteBtn').addEventListener('click', () => {
            if (isRec('test')) return stopRecording();
            startRecording(p2, { kind: 'test', materialId: m.id });
        });
        document.getElementById('p2ReciteBack')?.addEventListener('click', () => switchView(p2, 'study'));
        document.getElementById('p2ReciteNext')?.addEventListener('click', () => p2.selectMaterial(nextId));
        document.getElementById('p2ReciteRetry')?.addEventListener('click', async () => {
            const p = state.pending;
            state.error = '';
            state.busy = true;
            state.busyTarget = p.target;
            p2.renderMaterialCard();
            try { await grade(p2, p.body, p.target); } catch (err) { state.error = err.message; }
            state.busy = false;
            state.busyTarget = null;
            p2.renderMaterialList();
            p2.renderMaterialCard();
        });
    }

    proto.readTaskMaterial = function () {
        orig.readTaskMaterial.call(this);
        if (!this.taskMaterial && lockedTest) {
            const uid = String(params.get('unit_id') || '');
            if (uid.indexOf('speaking_p2_mat_') === 0 && !multi.length) this.taskMaterial = uid.slice('speaking_p2_mat_'.length);
        }
        if (multi.length) this.taskMaterial = '';
    };

    proto.unitScopeKind = function () {
        if (lockedTest) return 'p2mat';
        return orig.unitScopeKind.call(this);
    };

    proto.maybeReportTaskMaterialComplete = function (m) {
        if (lockedTest) return;
        return orig.maybeReportTaskMaterialComplete.call(this, m);
    };

    proto.updateProgressLabel = function () {
        orig.updateProgressLabel.call(this);
        if (lockedTest) {
            const el = document.getElementById('p2ProgressText');
            if (el) el.textContent = '背诵测试';
        }
    };

    proto.renderMaterialList = function () {
        orig.renderMaterialList.call(this);
        if (!lockedTest) return;
        const box = document.getElementById('p2MaterialList');
        if (!box) return;
        box.querySelectorAll('[data-material-id]').forEach((item) => {
            const id = item.dataset.materialId;
            if (multi.length && multi.indexOf(id) < 0) { item.remove(); return; }
            const count = item.querySelector('.category-count');
            const t = state.tests[id];
            if (count) count.textContent = t ? (t.result.passed ? '过关' : `${Math.round(t.result.score)}分`) : '待测';
        });
    };

    proto.selectMaterial = function (id) {
        if (state.busy) return;
        if (multi.length && multi.indexOf(id) < 0) return;
        if (id !== this.materialId) {
            cancelRecording();
            state.error = '';
            state.pending = null;
            if (!lockedTest && state.view === 'test') state.view = 'study';
        }
        orig.selectMaterial.call(this, id);
    };

    proto.setMode = function (mode) {
        if (mode !== 'memorize') cancelRecording();
        if (lockedTest && !this.taskMaterial && !this.materialId) {
            this.materialId = multi[0] || ((this.mainMaterials()[0] || {}).id) || null;
        }
        orig.setMode.call(this, mode);
    };

    proto.renderMaterialCard = function () {
        const m = this.getMaterial(this.materialId);
        if (!m) return orig.renderMaterialCard.call(this);
        const view = m.isSpirit ? state.view : 'study';
        if (view === 'test') {
            const empty = document.getElementById('p2MemEmpty');
            const card = document.getElementById('p2MemCard');
            if (empty) empty.style.display = 'none';
            if (card) card.style.display = 'block';
            document.getElementById('p2MemTitle').textContent = m.name;
            renderTabs(this, m);
            renderTest(this, m);
            return;
        }
        orig.renderMaterialCard.call(this);
        renderTabs(this, m);
        if (view === 'translate') renderTranslate(this, m);
    };

    document.addEventListener('click', (e) => {
        if (e.target.closest && e.target.closest('#p2VariantBar [data-variant]')) {
            if (state.busy) { e.stopPropagation(); return; }
            cancelRecording();
            state.error = '';
        }
    }, true);
    window.addEventListener('pagehide', cancelRecording);
})();
