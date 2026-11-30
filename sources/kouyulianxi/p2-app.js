// P2：背素材 + 套题练习（套题含录音与 AI 评分；背素材不打分）
class P2Practice {
    constructor() {
        this.data = typeof P2_DATA !== 'undefined' ? P2_DATA : { materials: [], questions: [] };
        this.mode = 'memorize'; // memorize | apply
        this.p1Mode = 'questions'; // questions | complex
        this._complexFrameLoaded = false;
        this._complexFrameSrc = '';
        this._bindComplexTaskBridge();
        this.materialId = null;
        this.variantId = 'a';
        this.questionIndex = 0;
        this.applyMaterialChoice = {}; // questionId -> materialId（小熊/篮球等）
        this.hideEn = {}; // `${materialId}:${stepIndex}` -> true
        this.hideOpening = false;
        this.expandedMaterial = false;
        this.returnQuestionIndex = null;
        this._ttsToken = 0;
        this._ttsAudio = null;
        this._ttsUtter = null;

        // 套题录音 / 评分（独立于 P1 DOM）
        this.isRecording = false;
        this.isTranscribing = false;
        this.mediaRecorder = null;
        this.recordingStream = null;
        this.recordedChunks = [];
        this.recordingBlob = null;
        this.recordingStartedAt = null;
        this.lastRecordingDurationS = 0;
        this.transcript = '';
        this.lastAsrResult = null;
        this._recordingQIndex = null;
        this.evalByQuestionId = {}; // id -> { transcript, aiHtml, overall }
        this.bestScores = {}; // scoreKey -> band

        this.progress = this.loadProgress();
        this.bindShell();
        this.bindMemorize();
        this.bindApply();
        this.renderMaterialList();
        this.renderQuestionList();
        this.updateProgressLabel();
        this.loadBestScoresFromServer();
    }

    /** 本题按小问编写的可背素材（优先于旧九套） */
    cueMaterialFromQuestion(q) {
        if (!q || !Array.isArray(q.cueSteps) || !q.cueSteps.length) return null;
        return {
            id: `q-${q.id}`,
            name: `题·${q.title}`,
            type: '本题素材',
            summary: q.q || q.title || '',
            steps: q.cueSteps.map((s) => ({
                label: s.label || s.cue || '',
                zhOutline: s.zhOutline || [],
                hooks: s.hooks || [],
                zh: s.zh || '',
                en: s.en || '',
                expandPatterns: s.expandPatterns || null
            })),
            endingTip: q.endingTip || '',
            _fromQuestionId: q.id
        };
    }

    cueMaterials() {
        return (this.data.questions || [])
            .map((q) => this.cueMaterialFromQuestion(q))
            .filter(Boolean);
    }

    mainMaterials() {
        const cue = this.cueMaterials();
        if (cue.length) return cue;
        return (this.data.materials || []).filter(m => !m.optional);
    }

    getMaterial(id) {
        if (!id) return null;
        if (String(id).startsWith('q-')) {
            const qid = Number(String(id).slice(2));
            const q = (this.data.questions || []).find((x) => x.id === qid);
            return this.cueMaterialFromQuestion(q);
        }
        return (this.data.materials || []).find(m => m.id === id) || null;
    }

    loadProgress() {
        try {
            const raw = localStorage.getItem('p2_practice_progress');
            if (!raw) return { doneSteps: {}, openedMaterial: false, guideDismissed: false };
            return Object.assign({ doneSteps: {}, openedMaterial: false, guideDismissed: false }, JSON.parse(raw));
        } catch (_) {
            return { doneSteps: {}, openedMaterial: false, guideDismissed: false };
        }
    }

    saveProgress() {
        localStorage.setItem('p2_practice_progress', JSON.stringify(this.progress));
        try {
            if (window.p1Practice && typeof window.p1Practice.reportStudyToParent === 'function') {
                window.p1Practice.reportStudyToParent(false);
            }
        } catch (e) {}
    }

    stepKey(mid, stepIndex) {
        return `${mid}:${stepIndex}`;
    }

    materialDoneCount(mid) {
        const m = this.getMaterial(mid);
        if (!m) return 0;
        let n = 0;
        for (let i = 0; i < (m.steps || []).length; i++) {
            if (this.progress.doneSteps[this.stepKey(mid, i)]) n++;
        }
        return n;
    }

    totalMaterialsDone() {
        return this.mainMaterials().filter(m => this.materialDoneCount(m.id) >= (m.steps || []).length).length;
    }

    updateProgressLabel() {
        const el = document.getElementById('p2ProgressText');
        if (!el) return;
        const total = this.mainMaterials().length;
        el.textContent = `素材 ${this.totalMaterialsDone()} / ${total}`;
    }

    // —— Part / Mode shell ——
    bindShell() {
        document.getElementById('partTabP1')?.addEventListener('click', () => this.showPart('p1'));
        document.getElementById('partTabP2')?.addEventListener('click', () => this.showPart('p2'));
        document.getElementById('partTabP3')?.addEventListener('click', () => this.showPart('p3'));
        document.getElementById('p2ModeMemorize')?.addEventListener('click', () => this.setMode('memorize'));
        document.getElementById('p2ModeApply')?.addEventListener('click', () => this.setMode('apply'));
        document.getElementById('p2GuideClose')?.addEventListener('click', () => {
            this.progress.guideDismissed = true;
            this.saveProgress();
            const b = document.getElementById('p2GuideBanner');
            if (b) b.style.display = 'none';
        });
    }

    isStudyMode() {
        try {
            const params = new URLSearchParams(window.location.search);
            return (params.get('mode') || 'study') !== 'test';
        } catch (_) {
            return true;
        }
    }

    showPart(part) {
        const p1 = document.getElementById('part1View');
        const p2 = document.getElementById('part2View');
        const p3 = document.getElementById('part3View');
        const p1Nav = document.getElementById('p1NavRight');
        const p2Nav = document.getElementById('p2NavRight');
        const p3Nav = document.getElementById('p3NavRight');
        const title = document.getElementById('navTitle');
        const progress = document.getElementById('progressText');

        document.querySelectorAll('.part-tab').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.part === part);
        });

        if (part === 'p3') {
            if (p1) p1.style.display = 'none';
            if (p2) p2.style.display = 'none';
            if (p3) p3.style.display = 'flex';
            if (p1Nav) p1Nav.style.display = 'none';
            if (p2Nav) p2Nav.style.display = 'none';
            if (p3Nav) p3Nav.style.display = 'flex';
            if (title) title.textContent = '口语 P3 练习';
            if (progress) progress.style.display = 'none';
            this.stopSpeak();
            if (window.p3Practice && typeof window.p3Practice.onShow === 'function') {
                window.p3Practice.onShow();
            }
        } else if (part === 'p2') {
            if (p1) p1.style.display = 'none';
            if (p2) p2.style.display = 'flex';
            if (p3) p3.style.display = 'none';
            if (p1Nav) p1Nav.style.display = 'none';
            if (p2Nav) p2Nav.style.display = 'flex';
            if (p3Nav) p3Nav.style.display = 'none';
            if (title) title.textContent = '口语 P2 练习';
            if (progress) progress.style.display = 'none';
            this.setMode(this.mode || 'memorize');
            this.updateProgressLabel();
        } else {
            if (p1) p1.style.display = 'flex';
            if (p2) p2.style.display = 'none';
            if (p3) p3.style.display = 'none';
            if (p1Nav) p1Nav.style.display = 'flex';
            if (p2Nav) p2Nav.style.display = 'none';
            if (p3Nav) p3Nav.style.display = 'none';
            if (title) title.textContent = '口语 P1 练习';
            if (progress) progress.style.display = '';
            this.stopSpeak();
            const study = this.isStudyMode();
            this.setP1Mode(study ? (this.p1Mode || 'questions') : 'questions');
        }
    }

    setP1Mode(mode) {
        const study = this.isStudyMode();
        this.p1Mode = study && mode === 'complex' ? 'complex' : 'questions';
        const practiceArea = document.getElementById('practiceArea');
        const dataPanel = document.getElementById('dataPanel');
        const complex = document.getElementById('p1ComplexPane');
        const p1Nav = document.getElementById('p1NavRight');
        const progress = document.getElementById('progressText');
        const complexEntry = document.getElementById('complexSentenceEntry');
        const mobileListBtn = document.getElementById('mobileQuestionListBtn');
        const isMobile = window.matchMedia('(max-width: 768px)').matches;

        if (practiceArea) practiceArea.style.display = this.p1Mode === 'questions' ? '' : 'none';
        if (dataPanel) dataPanel.style.display = this.p1Mode === 'questions' ? '' : 'none';
        if (complex) complex.style.display = this.p1Mode === 'complex' ? 'flex' : 'none';
        if (p1Nav) {
            if (this.p1Mode === 'questions') {
                p1Nav.style.display = 'flex';
            } else if (isMobile) {
                p1Nav.style.display = 'flex';
            } else {
                p1Nav.style.display = 'none';
            }
        }
        if (progress) progress.style.display = this.p1Mode === 'questions' ? '' : 'none';
        if (complexEntry) complexEntry.classList.toggle('active', this.p1Mode === 'complex');
        if (mobileListBtn) {
            mobileListBtn.textContent = this.p1Mode === 'complex' ? '返回' : '题目';
            mobileListBtn.setAttribute(
                'aria-label',
                this.p1Mode === 'complex' ? '返回题目练习' : '打开题目列表'
            );
        }

        document.documentElement.classList.toggle('p1-complex-active', this.p1Mode === 'complex');
        if (this.p1Mode === 'complex') {
            document.documentElement.classList.remove('mobile-show-sidebar', 'mobile-practice-active');
            if (window.p1Practice && typeof window.p1Practice.setMobilePracticeLayout === 'function') {
                window.p1Practice.setMobilePracticeLayout(false);
            }
        }

        if (this.p1Mode === 'complex') {
            if (window.p1Practice && typeof window.p1Practice.stopSpeakQuestion === 'function') {
                try { window.p1Practice.stopSpeakQuestion(); } catch (_) {}
            }
            this.loadComplexFrame();
        }
    }

    /** 把外层任务参数带进复合句 iframe；参数变化时重新加载 */
    loadComplexFrame() {
        const frame = document.getElementById('p1ComplexFrame');
        if (!frame) return;
        const params = new URLSearchParams(window.location.search || '');
        const qs = new URLSearchParams();
        qs.set('v', '20261011complex');
        ['kind', 'id', 'plan_item_id', 'unit_id', 'content_version', 'scope_total'].forEach((k) => {
            const val = params.get(k);
            if (val != null && val !== '') qs.set(k, val);
        });
        const next = 'complex-sentences.html?' + qs.toString();
        if (!this._complexFrameLoaded || this._complexFrameSrc !== next || frame.src === 'about:blank') {
            frame.src = next;
            this._complexFrameLoaded = true;
            this._complexFrameSrc = next;
        }
    }

    /** 复合句在嵌套 iframe 里，完成信号需转发到主站 student.js */
    _bindComplexTaskBridge() {
        if (this._complexTaskBridgeBound) return;
        this._complexTaskBridgeBound = true;
        window.addEventListener('message', (event) => {
            try {
                if (event.origin && event.origin !== window.location.origin) return;
                const frame = document.getElementById('p1ComplexFrame');
                if (!frame || !frame.contentWindow || event.source !== frame.contentWindow) return;
                const data = event.data;
                if (!data || !data.type) return;
                if (
                    data.type !== 'taskScopeProgress' &&
                    data.type !== 'taskUnitComplete' &&
                    data.type !== 'activityEvent'
                ) {
                    return;
                }
                if (window.parent && window.parent !== window) {
                    window.parent.postMessage(data, '*');
                }
            } catch (e) {
                console.warn('complex task bridge failed', e);
            }
        });
    }

    setMode(mode) {
        this.mode = mode;
        document.querySelectorAll('.p2-mode-tab').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.p2Mode === mode);
        });
        const mem = document.getElementById('p2MemorizePane');
        const apply = document.getElementById('p2ApplyPane');
        if (mem) mem.style.display = mode === 'memorize' ? 'flex' : 'none';
        if (apply) apply.style.display = mode === 'apply' ? 'flex' : 'none';

        if (mode === 'apply') {
            this.maybeShowGuide();
            if (this.data.questions.length && !document.getElementById('p2ApplyCard')?.style.display) {
                // keep current if already open
            }
            this.renderQuestionList();
            if (this.data.questions[this.questionIndex]) {
                this.selectQuestion(this.questionIndex);
            }
        } else {
            if (this.isRecording) this.stopRecording();
            this.renderMaterialList();
            if (this.materialId) this.selectMaterial(this.materialId);
        }
    }

    maybeShowGuide() {
        const banner = document.getElementById('p2GuideBanner');
        if (!banner) return;
        const show = !this.progress.openedMaterial && !this.progress.guideDismissed;
        banner.style.display = show ? 'flex' : 'none';
    }

    // —— TTS ——
    stopSpeak() {
        this._ttsToken += 1;
        if (window.speechSynthesis) {
            try { speechSynthesis.cancel(); } catch (_) {}
        }
        this._ttsUtter = null;
        if (this._ttsAudio) {
            try { this._ttsAudio.pause(); this._ttsAudio.src = ''; } catch (_) {}
            this._ttsAudio = null;
        }
        document.querySelectorAll('#part2View .btn-speak.playing').forEach(btn => {
            btn.classList.remove('playing');
            const label = btn.querySelector('.speak-label');
            if (label) label.textContent = label.dataset.defaultLabel || '听';
        });
    }

    getP2AudioUrl(key) {
        const manifest = (typeof P2_AUDIO_MANIFEST !== 'undefined' && P2_AUDIO_MANIFEST)
            || (window.P2_AUDIO_MANIFEST || {});
        const rel = manifest[key];
        if (!rel) return '';
        try { return new URL(rel, window.location.href).href; } catch (_) { return rel; }
    }

    speakText(text, btn, audioKey) {
        const t = (text || '').trim();
        if (!t) return;
        if (btn && btn.classList.contains('playing')) {
            this.stopSpeak();
            return;
        }
        this.stopSpeak();
        const token = this._ttsToken;
        if (btn) {
            btn.classList.add('playing');
            const label = btn.querySelector('.speak-label');
            if (label) {
                label.dataset.defaultLabel = label.dataset.defaultLabel || label.textContent;
                label.textContent = '停止';
            }
        }
        const prebuilt = audioKey ? this.getP2AudioUrl(audioKey) : '';
        if (prebuilt) {
            this._playPrebuiltP2(prebuilt, t, btn, token);
            return;
        }
        this._speakBrowserP2(t, btn, token);
    }

    _clearSpeakBtn(btn, token) {
        if (token !== this._ttsToken) return;
        if (!btn) return;
        btn.classList.remove('playing');
        const label = btn.querySelector('.speak-label');
        if (label) label.textContent = label.dataset.defaultLabel || '听';
    }

    _playPrebuiltP2(url, text, btn, token) {
        const audio = new Audio();
        audio.preload = 'auto';
        this._ttsAudio = audio;
        let settled = false;
        const fail = () => {
            if (settled || token !== this._ttsToken) return;
            settled = true;
            this._ttsAudio = null;
            this._speakBrowserP2(text, btn, token);
        };
        audio.onended = () => this._clearSpeakBtn(btn, token);
        audio.onerror = () => fail();
        audio.src = url;
        audio.play().catch(() => fail());
    }

    _speakBrowserP2(t, btn, token) {
        if (!window.speechSynthesis) {
            this._clearSpeakBtn(btn, token);
            return;
        }
        const utter = new SpeechSynthesisUtterance(t);
        utter.lang = 'en-GB';
        utter.rate = 1.0;
        const voices = speechSynthesis.getVoices() || [];
        // Prefer male British when available
        const v = voices.find(x => /en-GB/i.test(x.lang) && /male|ryan|thomas|daniel/i.test(x.name))
            || voices.find(x => /en-GB/i.test(x.lang))
            || voices.find(x => /^en/i.test(x.lang));
        if (v) utter.voice = v;
        utter.onend = () => this._clearSpeakBtn(btn, token);
        utter.onerror = () => this._clearSpeakBtn(btn, token);
        this._ttsUtter = utter;
        try { speechSynthesis.resume(); } catch (_) {}
        setTimeout(() => {
            if (token !== this._ttsToken) return;
            try { speechSynthesis.speak(utter); } catch (_) {}
        }, 120);
    }

    escapeHtml(s) {
        return String(s || '')
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;');
    }

    // —— 背素材 ——
    bindMemorize() {
        document.getElementById('p2MaterialList')?.addEventListener('click', (e) => {
            const item = e.target.closest('[data-material-id]');
            if (!item) return;
            this.selectMaterial(item.dataset.materialId);
        });
    }

    renderMaterialList() {
        const box = document.getElementById('p2MaterialList');
        if (!box) return;
        const mains = this.mainMaterials();
        const usingCue = this.cueMaterials().length > 0;
        const optional = usingCue ? [] : (this.data.materials || []).filter(m => m.optional);
        box.innerHTML = '';

        const renderItem = (m) => {
            const done = this.materialDoneCount(m.id);
            const total = (m.steps || []).length;
            const div = document.createElement('div');
            div.className = 'category-item' + (m.id === this.materialId ? ' active' : '');
            div.dataset.materialId = m.id;
            div.innerHTML = `
                <div class="category-header">
                    <span class="category-name">${this.escapeHtml(m.name)}</span>
                    <span class="category-count">${done}/${total}</span>
                </div>
                <div class="p2-side-type">${this.escapeHtml(m.type || '')}${m.audience === 'boy' ? ' · 男生向' : m.audience === 'girl' ? ' · 女生向' : ''}${m.optional ? ' · 补充' : ''}</div>
            `;
            return div;
        };

        mains.forEach(m => box.appendChild(renderItem(m)));
        if (optional.length) {
            const sep = document.createElement('div');
            sep.className = 'p2-side-label';
            sep.style.marginTop = '12px';
            sep.textContent = '补充素材';
            box.appendChild(sep);
            optional.forEach(m => box.appendChild(renderItem(m)));
        }
    }

    selectMaterial(id) {
        const m = this.getMaterial(id);
        if (!m) return;
        this.materialId = id;
        this.progress.openedMaterial = true;
        this.saveProgress();
        if (m.variants && m.variants.length && !m.variants.some(v => v.id === this.variantId)) {
            this.variantId = m.variants[0].id;
        }
        this.renderMaterialList();
        this.renderMaterialCard();
    }

    currentStepBody(m, stepIndex) {
        const step = m.steps[stepIndex];
        const lib = (m && m.expandPatterns) || null;
        if (!step) return { label: '', zh: '', en: '', zhOutline: [], hooks: [], expandPatterns: lib };
        // yumeng step1 (主体) uses variant
        if (stepIndex === 1 && m.variants && m.variants.length) {
            const v = m.variants.find(x => x.id === this.variantId) || m.variants[0];
            return {
                label: step.label,
                zh: v.zh,
                en: v.en,
                zhOutline: Array.isArray(v.zhOutline) ? v.zhOutline : (step.zhOutline || []),
                hooks: Array.isArray(v.hooks) ? v.hooks : (step.hooks || []),
                expandPatterns: lib,
                variantLabel: v.label
            };
        }
        return {
            label: step.label,
            zh: step.zh,
            en: step.en,
            zhOutline: Array.isArray(step.zhOutline) ? step.zhOutline : [],
            hooks: Array.isArray(step.hooks) ? step.hooks : [],
            expandPatterns: lib
        };
    }

    resolveExpandPattern(hook, expandPatterns) {
        const lib = expandPatterns || {};
        const id = (hook && hook.pattern) || 'explain';
        if (lib[id]) return lib[id];
        const fallbacks = {
            explain: { id: 'explain', slogan: '说白了 → 比如', q1: '说白了？', q2: '比如？' },
            cause: { id: 'cause', slogan: '因为 → 所以', q1: '因为？', q2: '所以？' },
            feel: { id: 'feel', slogan: '看见/听到 → 想到', q1: '看见/听到什么？', q2: '想到什么？' }
        };
        return fallbacks[id] || fallbacks.explain;
    }

    renderZhOutline(outline) {
        const list = Array.isArray(outline) ? outline.filter(Boolean) : [];
        if (!list.length) return '';
        const items = list.map(line => `<li>${this.escapeHtml(line)}</li>`).join('');
        return `<div class="p2-zh-outline"><div class="p2-zh-outline-title">中文思路（先背这条线）</div><ol>${items}</ol></div>`;
    }

    renderExpandHooks(hooks, expandPatterns) {
        const list = Array.isArray(hooks) ? hooks.filter(h => h && h.hook) : [];
        if (!list.length) return '';
        const blocks = list.map((h, i) => {
            if (h.s1 != null || h.s2 != null || h.pattern) {
                const p = this.resolveExpandPattern(h, expandPatterns);
                return `
                    <div class="p2-hook-item">
                        <div class="p2-hook-line"><span class="p2-hook-idx">${i + 1}</span>${this.escapeHtml(h.hook)}</div>
                        <div class="p2-expand-tags"><span class="p2-expand-tag">${this.escapeHtml(p.slogan)}</span></div>
                        <div class="p2-expand-pair"><span class="p2-expand-q">${this.escapeHtml(p.q1)}</span> ${this.escapeHtml(h.s1 || '')}</div>
                        <div class="p2-expand-pair"><span class="p2-expand-q">${this.escapeHtml(p.q2)}</span> ${this.escapeHtml(h.s2 || '')}</div>
                    </div>
                `;
            }
            if (h.concrete || h.then) {
                const p = (expandPatterns && expandPatterns.q1)
                    ? expandPatterns
                    : { q1: '①', q2: '②' };
                return `
                    <div class="p2-hook-item">
                        <div class="p2-hook-line"><span class="p2-hook-idx">${i + 1}</span>${this.escapeHtml(h.hook)}</div>
                        <div class="p2-expand-pair"><span class="p2-expand-q">${this.escapeHtml(p.q1)}</span> ${this.escapeHtml(h.concrete || '')}</div>
                        <div class="p2-expand-pair"><span class="p2-expand-q">${this.escapeHtml(p.q2)}</span> ${this.escapeHtml(h.then || '')}</div>
                    </div>
                `;
            }
            return `
                <div class="p2-hook-item">
                    <div class="p2-hook-line"><span class="p2-hook-idx">${i + 1}</span>${this.escapeHtml(h.hook)}</div>
                </div>
            `;
        }).join('');
        return `
            <div class="p2-expand-box">
                <div class="p2-zh-outline-title">扩句：解释这句钩子</div>
                <div class="p2-expand-note">每条钩子只拆两句：说白了？→ 比如？都是在把这句钩子讲清楚。</div>
                ${blocks}
            </div>
        `;
    }

    expandByLabel(key) {
        const map = {
            contrast: '两边对比',
            scene: '时间地点',
            feeling: '身体/情绪',
            other_action: '对方动作',
            quote_gist: '原话大意',
            result: '结果动作',
            now_view: '现在看法'
        };
        return map[key] || key;
    }

    renderMaterialCard() {
        const m = this.getMaterial(this.materialId);
        const empty = document.getElementById('p2MemEmpty');
        const card = document.getElementById('p2MemCard');
        if (!m) {
            if (empty) empty.style.display = '';
            if (card) card.style.display = 'none';
            return;
        }
        if (empty) empty.style.display = 'none';
        if (card) card.style.display = 'block';

        document.getElementById('p2MemType').textContent = m.type || '素材';
        document.getElementById('p2MemTitle').textContent = m.name;
        const summaryEl = document.getElementById('p2MemSummary');
        const returnHint = this.returnQuestionIndex != null
            ? `<button type="button" class="btn btn-sm btn-primary" id="p2ReturnApply">返回套题</button>`
            : '';
        summaryEl.innerHTML = `${this.escapeHtml(m.summary || '')}${returnHint ? ` ${returnHint}` : ''}`;
        document.getElementById('p2ReturnApply')?.addEventListener('click', () => {
            const idx = this.returnQuestionIndex;
            this.returnQuestionIndex = null;
            this.setMode('apply');
            if (idx != null) this.selectQuestion(idx);
        });
        const done = this.materialDoneCount(m.id);
        document.getElementById('p2MemStepProgress').textContent = `${done} / ${(m.steps || []).length} 段已过`;

        const varBar = document.getElementById('p2VariantBar');
        if (m.variants && m.variants.length) {
            varBar.style.display = 'flex';
            varBar.innerHTML = m.variants.map(v => `
                <button type="button" class="p2-variant-btn${v.id === this.variantId ? ' active' : ''}" data-variant="${this.escapeHtml(v.id)}">
                    ${this.escapeHtml(v.label)}
                </button>
            `).join('');
            varBar.querySelectorAll('[data-variant]').forEach(btn => {
                btn.addEventListener('click', () => {
                    this.variantId = btn.dataset.variant;
                    this.renderMaterialCard();
                });
            });
        } else {
            varBar.style.display = 'none';
            varBar.innerHTML = '';
        }

        const stepsBox = document.getElementById('p2MemSteps');
        stepsBox.innerHTML = '';
        (m.steps || []).forEach((_, i) => {
            const body = this.currentStepBody(m, i);
            const key = this.stepKey(m.id, i);
            const hidden = !!this.hideEn[key];
            const passed = !!this.progress.doneSteps[key];
            const div = document.createElement('div');
            div.className = 'step-item p2-step-item' + (passed ? ' passed' : '');
            div.innerHTML = `
                <div class="step-header">
                    <div class="step-number">${i + 1}</div>
                    <div class="step-title">${this.escapeHtml(body.label)}${body.variantLabel ? ` · ${this.escapeHtml(body.variantLabel)}` : ''}</div>
                </div>
                ${this.renderZhOutline(body.zhOutline)}
                ${this.renderExpandHooks(body.hooks, body.expandPatterns)}
                <div class="p2-step-zh"><span class="p2-zh-label">完整中文（示范）</span>${this.escapeHtml(body.zh)}</div>
                <div class="p2-step-en${hidden ? ' is-hidden' : ''}" data-en-block="${i}">
                    ${hidden ? '<span class="p2-en-placeholder">英文已遮挡 · 试着自己说出来</span>' : this.escapeHtml(body.en)}
                </div>
                <div class="p2-step-actions">
                    <button type="button" class="btn btn-sm btn-secondary p2-listen-step" data-step="${i}">听本段</button>
                    <button type="button" class="btn btn-sm btn-secondary p2-toggle-en" data-step="${i}">${hidden ? '显示英文' : '遮挡英文'}</button>
                    <button type="button" class="btn btn-sm ${passed ? 'btn-secondary' : 'btn-primary'} p2-mark-done" data-step="${i}">
                        ${passed ? '已过 ✓' : '已过'}
                    </button>
                </div>
            `;
            stepsBox.appendChild(div);
        });

        stepsBox.querySelectorAll('.p2-listen-step').forEach(btn => {
            btn.addEventListener('click', () => {
                const i = Number(btn.dataset.step);
                const body = this.currentStepBody(m, i);
                const mid = this.materialId;
                let akey = mid != null ? `material:${mid}:${i}` : '';
                // yumeng step1 may use variant
                if (mid && i === 1 && this.variantId) {
                    const vkey = `material:${mid}:1:${this.variantId}`;
                    if (this.getP2AudioUrl(vkey)) akey = vkey;
                }
                this.speakText(body.en, btn, akey);
            });
        });
        stepsBox.querySelectorAll('.p2-toggle-en').forEach(btn => {
            btn.addEventListener('click', () => {
                const i = Number(btn.dataset.step);
                const key = this.stepKey(m.id, i);
                this.hideEn[key] = !this.hideEn[key];
                this.renderMaterialCard();
            });
        });
        stepsBox.querySelectorAll('.p2-mark-done').forEach(btn => {
            btn.addEventListener('click', () => {
                const i = Number(btn.dataset.step);
                const key = this.stepKey(m.id, i);
                if (this.progress.doneSteps[key]) delete this.progress.doneSteps[key];
                else this.progress.doneSteps[key] = true;
                this.saveProgress();
                this.updateProgressLabel();
                this.renderMaterialList();
                this.renderMaterialCard();
                this.maybeReportTaskMaterialComplete(m);
            });
        });
    }

    maybeReportTaskMaterialComplete(m) {
        try {
            if (!m || !window.parent || window.parent === window) return;
            const params = new URLSearchParams(window.location.search || '');
            const planItemId = params.get('plan_item_id');
            const material = params.get('material');
            if (!planItemId || !material) return;
            if (String(m.id) !== String(material)) return;
            const need = (m.steps || []).length;
            if (need <= 0 || this.materialDoneCount(m.id) < need) return;
            if (this._taskUnitCompletePosted) return;
            this._taskUnitCompletePosted = true;
            const contentVersion = params.get('content_version') || '1';
            const unitId = params.get('unit_id') || '';
            window.parent.postMessage({
                type: 'taskScopeProgress',
                plan_item_id: Number(planItemId),
                unit_id: unitId,
                content_version: contentVersion,
                scope_done: 1
            }, '*');
            window.parent.postMessage({
                type: 'taskUnitComplete',
                plan_item_id: Number(planItemId),
                unit_id: unitId,
                content_version: contentVersion,
                scope_done: 1
            }, '*');
        } catch (e) {
            console.warn('p2 task complete report failed', e);
        }
    }

    // —— 套题 ——
    bindApply() {
        document.getElementById('p2QuestionList')?.addEventListener('click', (e) => {
            const item = e.target.closest('[data-q-index]');
            if (!item) return;
            this.selectQuestion(Number(item.dataset.qIndex));
        });
        document.getElementById('p2NextQBtn')?.addEventListener('click', () => {
            if (this.questionIndex < this.data.questions.length - 1) {
                this.selectQuestion(this.questionIndex + 1);
            }
        });
        document.getElementById('p2PrevQBtn')?.addEventListener('click', () => {
            if (this.questionIndex > 0) {
                this.selectQuestion(this.questionIndex - 1);
            }
        });
        document.getElementById('p2SpeakQBtn')?.addEventListener('click', () => {
            const q = this.data.questions[this.questionIndex];
            const qid = q && q.id;
            this.speakText(q?.q || q?.title, document.getElementById('p2SpeakQBtn'), qid != null ? `question:${qid}:q` : '');
        });
        document.getElementById('p2StartRecordBtn')?.addEventListener('click', () => {
            this.toggleRecording();
        });
        document.getElementById('p2AiEvaluateBtn')?.addEventListener('click', () => {
            this.evaluateWithAI();
        });
    }

    p1() {
        return window.p1Practice || null;
    }

    canRecord() {
        const p1 = this.p1();
        if (p1 && typeof p1.canRecord === 'function') return p1.canRecord();
        return !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
    }

    scoreKeyForQuestion(q) {
        const p1 = this.p1();
        if (p1 && typeof p1.scoreKeyForQuestion === 'function') return p1.scoreKeyForQuestion(q);
        const raw = String((q && (q.q || q.title)) || '').toLowerCase();
        return raw.replace(/[^a-z0-9]+/g, '') || '';
    }

    formatBestScore(score) {
        const p1 = this.p1();
        if (p1 && typeof p1.formatBestScore === 'function') return p1.formatBestScore(score);
        const n = Number(score);
        if (!n || isNaN(n)) return '';
        return (Math.round(n * 2) / 2).toFixed(1);
    }

    async loadBestScoresFromServer() {
        try {
            const res = await fetch('/api/student/speaking-best-scores', { credentials: 'include' });
            if (!res.ok) return;
            const payload = await res.json();
            const scores = (payload && payload.data && payload.data.scores) || {};
            Object.keys(scores).forEach((k) => {
                const n = Number(scores[k]);
                if (k && n && !isNaN(n)) this.bestScores[k] = n;
            });
            // 合并 P1 内存分（同账号）
            const p1 = this.p1();
            if (p1 && p1.bestScores) {
                Object.keys(p1.bestScores).forEach((k) => {
                    const n = Number(p1.bestScores[k]);
                    if (!k || !n || isNaN(n)) return;
                    const prev = Number(this.bestScores[k]);
                    if (!prev || n > prev) this.bestScores[k] = n;
                });
            }
            this.renderQuestionList();
        } catch (_) { /* 未登录 */ }
    }

    bestScoreBadgeHtml(q) {
        const key = this.scoreKeyForQuestion(q);
        const best = Number(this.bestScores[key]);
        if (!key || !best || isNaN(best)) return '';
        return `<span class="p1-best-score" title="历史最高分（账号记录）">Band ${this.escapeHtml(this.formatBestScore(best))}</span>`;
    }

    setRecordButtonMode(mode) {
        const label = document.getElementById('p2RecordBtnLabel');
        const btn = document.getElementById('p2StartRecordBtn');
        if (!btn) return;
        if (mode === 'recording') {
            if (label) label.textContent = '停止录音';
            btn.classList.add('is-recording');
            btn.style.background = '#ef4444';
        } else if (mode === 'again') {
            if (label) label.textContent = '再练一次';
            btn.classList.remove('is-recording');
            btn.style.background = '';
        } else {
            if (label) label.textContent = '开始练习';
            btn.classList.remove('is-recording');
            btn.style.background = '';
        }
    }

    resetEvalUI({ clearResult = true } = {}) {
        const status = document.getElementById('p2RecordingStatus');
        const evalBtn = document.getElementById('p2AiEvaluateBtn');
        const result = document.getElementById('p2AiResult');
        const content = document.getElementById('p2ResultContent');
        const preview = document.getElementById('p2TranscriptPreview');
        const indicator = document.getElementById('p2StatusIndicator');
        if (status) status.style.display = 'none';
        if (evalBtn) evalBtn.disabled = true;
        if (clearResult) {
            if (result) result.style.display = 'none';
            if (content) content.innerHTML = '';
        }
        if (preview) preview.textContent = '';
        if (indicator) indicator.textContent = '🎙️ 正在录音...';
        this.setRecordButtonMode('start');
    }

    restoreEvalForQuestion(q) {
        const saved = q && this.evalByQuestionId[q.id];
        const status = document.getElementById('p2RecordingStatus');
        const preview = document.getElementById('p2TranscriptPreview');
        const indicator = document.getElementById('p2StatusIndicator');
        const evalBtn = document.getElementById('p2AiEvaluateBtn');
        const result = document.getElementById('p2AiResult');
        const content = document.getElementById('p2ResultContent');
        if (!saved || !saved.transcript) {
            this.transcript = '';
            this.lastAsrResult = null;
            this.resetEvalUI({ clearResult: true });
            return;
        }
        this.transcript = saved.transcript;
        this.lastAsrResult = saved.lastAsrResult || null;
        this.lastRecordingDurationS = saved.durationS || 0;
        if (status) status.style.display = 'block';
        if (indicator) indicator.textContent = '✅ 识别完成';
        if (preview) preview.textContent = saved.transcript;
        if (evalBtn) evalBtn.disabled = saved.transcript.length <= 5;
        this.setRecordButtonMode('again');
        if (saved.aiHtml && content && result) {
            content.innerHTML = saved.aiHtml;
            result.style.display = 'block';
        } else if (result) {
            result.style.display = 'none';
            if (content) content.innerHTML = '';
        }
    }

    async toggleRecording() {
        if (!this.canRecord()) {
            alert('你的浏览器不支持录音，请使用 Chrome 或 Edge');
            return;
        }
        if (this.isTranscribing) return;
        if (!this.isRecording) await this.startRecording();
        else this.stopRecording();
    }

    async startRecording() {
        this.stopSpeak();
        try {
            this.recordingStream = await navigator.mediaDevices.getUserMedia({
                audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true }
            });
            this._recordingQIndex = this.questionIndex;
            this.recordedChunks = [];
            this.recordingBlob = null;
            this.transcript = '';
            this.lastAsrResult = null;

            const mimeType = MediaRecorder.isTypeSupported('audio/webm;codecs=opus')
                ? 'audio/webm;codecs=opus'
                : (MediaRecorder.isTypeSupported('audio/webm') ? 'audio/webm' : '');
            this.mediaRecorder = mimeType
                ? new MediaRecorder(this.recordingStream, { mimeType })
                : new MediaRecorder(this.recordingStream);
            this.mediaRecorder.ondataavailable = (e) => {
                if (e.data && e.data.size > 0) this.recordedChunks.push(e.data);
            };
            this.mediaRecorder.onstop = () => {
                const type = (this.mediaRecorder && this.mediaRecorder.mimeType) || 'audio/webm';
                this.recordingBlob = new Blob(this.recordedChunks, { type });
                if (this.recordingStream) {
                    this.recordingStream.getTracks().forEach((t) => t.stop());
                    this.recordingStream = null;
                }
                this.uploadAndTranscribe();
            };

            this.isRecording = true;
            this.recordingStartedAt = Date.now();
            this.mediaRecorder.start(200);
            this.setRecordButtonMode('recording');
            const status = document.getElementById('p2RecordingStatus');
            const indicator = document.getElementById('p2StatusIndicator');
            const preview = document.getElementById('p2TranscriptPreview');
            const evalBtn = document.getElementById('p2AiEvaluateBtn');
            const result = document.getElementById('p2AiResult');
            const content = document.getElementById('p2ResultContent');
            if (status) status.style.display = 'block';
            if (indicator) indicator.textContent = '🎙️ 正在录音... 请说英语（Part 2 建议说满 1–2 分钟）';
            if (preview) preview.textContent = '（录音中，停止后上传识别）';
            if (evalBtn) evalBtn.disabled = true;
            if (result) result.style.display = 'none';
            if (content) content.innerHTML = '';
        } catch (err) {
            console.error('P2 录音失败:', err);
            alert('无法访问麦克风，请检查浏览器权限设置');
            this.isRecording = false;
            this.resetEvalUI();
        }
    }

    stopRecording() {
        if (!this.isRecording) return;
        this.isRecording = false;
        if (this.recordingStartedAt) {
            this.lastRecordingDurationS = Math.max(0, (Date.now() - this.recordingStartedAt) / 1000);
            this.recordingStartedAt = null;
        }
        this.setRecordButtonMode('again');
        const indicator = document.getElementById('p2StatusIndicator');
        const preview = document.getElementById('p2TranscriptPreview');
        if (indicator) indicator.textContent = '⏳ 录音结束，正在上传识别...';
        if (preview) preview.textContent = '上传到 P4 ASR，请稍候...';
        if (this.mediaRecorder && this.mediaRecorder.state !== 'inactive') {
            this.mediaRecorder.stop();
        }
    }

    async uploadAndTranscribe() {
        const indicator = document.getElementById('p2StatusIndicator');
        const preview = document.getElementById('p2TranscriptPreview');
        const evalBtn = document.getElementById('p2AiEvaluateBtn');
        const p1 = this.p1();
        if (!p1 || typeof p1.transcribeAudioBlob !== 'function') {
            if (indicator) indicator.textContent = '⚠️ 评分模块未就绪，请刷新页面';
            return;
        }
        this.isTranscribing = true;
        try {
            const { transcript, data } = await p1.transcribeAudioBlob(this.recordingBlob);
            this.isTranscribing = false;
            this.lastAsrResult = data;
            const sameQ = this._recordingQIndex === this.questionIndex;
            const q = this.data.questions[this._recordingQIndex];
            if (q) {
                this.evalByQuestionId[q.id] = {
                    ...(this.evalByQuestionId[q.id] || {}),
                    transcript,
                    lastAsrResult: data,
                    durationS: this.lastRecordingDurationS,
                    aiHtml: '',
                    overall: null
                };
            }
            if (sameQ) {
                this.transcript = transcript;
                if (indicator) {
                    indicator.textContent = transcript.length > 5 ? '✅ 识别完成' : '⚠️ 未识别到有效内容，请重试';
                }
                if (preview) preview.textContent = transcript || '（未识别到文字）';
                if (evalBtn) evalBtn.disabled = transcript.length <= 5;
                this.setRecordButtonMode('again');
            }
        } catch (err) {
            this.isTranscribing = false;
            console.error(err);
            if (indicator) indicator.textContent = '⚠️ 识别失败：' + (err.message || '请重试');
            if (preview) preview.textContent = '';
            if (evalBtn) evalBtn.disabled = true;
        }
    }

    async evaluateWithAI() {
        const p1 = this.p1();
        if (!p1 || typeof p1.evaluateSpeakingAnswer !== 'function') {
            alert('评分模块未就绪，请刷新页面');
            return;
        }
        const q = this.data.questions[this.questionIndex];
        if (!q) return;
        const fullTranscript = String(this.transcript || '').trim();
        if (fullTranscript.length < 5) {
            alert('录音内容太短，请先完成练习');
            return;
        }
        const resultDiv = document.getElementById('p2AiResult');
        const loadingDiv = document.getElementById('p2AiLoading');
        const contentDiv = document.getElementById('p2ResultContent');
        try {
            const parsed = await p1.evaluateSpeakingAnswer({
                part: 'p2',
                question: q,
                categoryName: 'Part 2 套题',
                transcript: fullTranscript,
                asrResult: this.lastAsrResult,
                durationS: this.lastRecordingDurationS,
                mount: { result: resultDiv, loading: loadingDiv, content: contentDiv }
            });
            const key = this.scoreKeyForQuestion(q);
            const overall = Number(parsed.overall);
            if (key && overall && !isNaN(overall)) {
                const prev = Number(this.bestScores[key]);
                if (!prev || overall > prev) {
                    this.bestScores[key] = overall;
                    this.renderQuestionList();
                }
            }
            this.evalByQuestionId[q.id] = {
                ...(this.evalByQuestionId[q.id] || {}),
                transcript: fullTranscript,
                lastAsrResult: this.lastAsrResult,
                durationS: this.lastRecordingDurationS,
                aiHtml: contentDiv ? contentDiv.innerHTML : '',
                overall: overall || null
            };
            this.setRecordButtonMode('again');
        } catch (error) {
            if (loadingDiv) loadingDiv.style.display = 'none';
            if (contentDiv) {
                contentDiv.innerHTML = `
                    <div class="feedback-section">
                        <h4>评分失败</h4>
                        <p class="feedback-text">${this.escapeHtml(error.message || '请稍后重试')}</p>
                    </div>`;
            }
            if (resultDiv) resultDiv.style.display = 'block';
        }
    }

    applyMaterialIds(q) {
        if (!q) return [];
        if (q.materialOptions && q.materialOptions.length) return q.materialOptions;
        if (q.materialIds && q.materialIds.length) return q.materialIds;
        return q.materialId ? [q.materialId] : [];
    }

    selectedApplyMaterialId(q) {
        const ids = this.applyMaterialIds(q);
        if (!ids.length) return null;
        const saved = this.applyMaterialChoice[q.id];
        if (saved && ids.includes(saved)) return saved;
        return q.materialId && ids.includes(q.materialId) ? q.materialId : ids[0];
    }

    audienceLabel(m) {
        if (!m) return '';
        if (m.audience === 'boy') return '男生向';
        if (m.audience === 'girl') return '女生向';
        return '';
    }

    renderQuestionList() {
        const box = document.getElementById('p2QuestionList');
        if (!box) return;
        box.innerHTML = '';
        (this.data.questions || []).forEach((q, idx) => {
            const mid = this.selectedApplyMaterialId(q) || q.materialId;
            const mat = this.getMaterial(mid);
            const opts = this.applyMaterialIds(q);
            const sideNote = opts.length > 1
                ? `${this.escapeHtml(mat ? mat.name : mid || '')}（可换）`
                : this.escapeHtml(mat ? mat.name : q.materialId || '');
            const div = document.createElement('div');
            div.className = 'question-item' + (idx === this.questionIndex ? ' active' : '');
            div.dataset.qIndex = String(idx);
            const scoreKey = this.scoreKeyForQuestion(q);
            if (scoreKey) div.dataset.scoreKey = scoreKey;
            const heat = [];
            if (q.tag) heat.push(q.tag);
            if (q.heatRank != null) heat.push(`#${q.heatRank}`);
            if (q.recentCount) {
                const n = q.recentCount;
                const label = n >= 10000 ? `${Math.round(n / 1000)}k` : String(n);
                heat.push(`${label}人`);
            }
            const heatLine = heat.length
                ? `<span class="p2-side-heat">${this.escapeHtml(heat.join(' · '))}</span>`
                : '';
            div.classList.add('p2-q-item');
            const bestBadge = this.bestScoreBadgeHtml(q);
            div.innerHTML = `
                <div class="question-item-title">${idx + 1}. ${this.escapeHtml(q.title || q.q)}${bestBadge ? ' ' + bestBadge : ''}</div>
                <div class="p2-q-meta">
                    <span class="p2-side-type">${sideNote}</span>
                    ${heatLine}
                </div>
            `;
            box.appendChild(div);
        });
    }

    selectQuestion(index) {
        if (index < 0 || index >= (this.data.questions || []).length) return;
        if (this.isRecording) {
            this.stopRecording();
        }
        this.questionIndex = index;
        this.hideOpening = false;
        this.expandedMaterial = false;
        this.renderQuestionList();
        this.renderApplyCard();
        this.restoreEvalForQuestion(this.data.questions[index]);
    }

    renderApplyCard() {
        const q = this.data.questions[this.questionIndex];
        const empty = document.getElementById('p2ApplyEmpty');
        const card = document.getElementById('p2ApplyCard');
        if (!q) {
            if (empty) empty.style.display = '';
            if (card) card.style.display = 'none';
            return;
        }
        if (empty) empty.style.display = 'none';
        if (card) card.style.display = 'block';

        document.getElementById('p2ApplyTitle').textContent = q.title || q.q;
        document.getElementById('p2ApplyQ').textContent = q.q || '';
        const cueBox = document.getElementById('p2ApplyCueBox');
        const cueList = document.getElementById('p2ApplyCues');
        const cues = Array.isArray(q.cuePoints) ? q.cuePoints.filter(Boolean) : [];
        if (cueBox && cueList) {
            if (cues.length) {
                cueBox.hidden = false;
                cueList.innerHTML = cues.map((c) => `<li>${this.escapeHtml(c)}</li>`).join('');
            } else {
                cueBox.hidden = true;
                cueList.innerHTML = '';
            }
        }
        const catEl = document.querySelector('#p2ApplyCard .question-category');
        if (catEl) {
            const bits = ['套题练习'];
            if (q.tag) bits.push(q.tag);
            if (q.heatRank != null) bits.push(`热度#${q.heatRank}`);
            if (q.recentCount) bits.push(`近${q.recentCount}人`);
            catEl.textContent = bits.join(' · ');
        }

        const cueMat = this.cueMaterialFromQuestion(q);
        const matIds = cueMat ? [] : this.applyMaterialIds(q);
        const selectedId = cueMat ? cueMat.id : this.selectedApplyMaterialId(q);
        const primary = cueMat || this.getMaterial(selectedId);
        const ending = q.endingTip || (primary && primary.endingTip) || '扣回本题感受收尾';
        const hint = cueMat
            ? (q.materialHint || '按上面题卡小问逐条说；展开即本题要背的内容。')
            : ((q.materialHintById && q.materialHintById[selectedId]) || q.materialHint || '');
        const openingOverride = q.openingById && q.openingById[selectedId];
        const openingEn = (openingOverride && openingOverride.en) || q.openingEn || '';
        const openingZh = (openingOverride && openingOverride.zh) || q.openingZh || '';

        const blocks = document.getElementById('p2ApplyBlocks');
        const switcher = (!cueMat && matIds.length > 1)
            ? `<div class="p2-mat-switch" role="group" aria-label="选择物品素材版本">
                ${matIds.map(id => {
                    const m = this.getMaterial(id);
                    const label = this.audienceLabel(m) || (m ? m.name : id);
                    const short = m ? (m.id === 'basketball' ? '篮球' : m.id === 'bear' ? '小熊' : m.name) : id;
                    const active = id === selectedId ? ' active' : '';
                    return `<button type="button" class="p2-mat-opt${active}" data-apply-mat="${this.escapeHtml(id)}">${this.escapeHtml(label)} · ${this.escapeHtml(short)}</button>`;
                }).join('')}
               </div>`
            : '';

        const matTag = cueMat ? `本题·${q.title}` : (primary ? primary.name : (selectedId || ''));
        const angleKey = cueMat ? '' : String(q.applyMaterialAngle || '').trim();
        const angledSteps = cueMat ? [] : this.applyAngledSteps(primary, angleKey, selectedId);

        // 本题答题线 / cueSteps 提纲
        const applyOutline = Array.isArray(q.applyOutline) && q.applyOutline.length
            ? q.applyOutline
            : (cueMat ? cueMat.steps.map((s) => ({
                label: s.label,
                line: (s.zhOutline || []).join('；')
            })) : null);
        let stepSummaries = '';
        let outlineLabel = '素材提纲（可直接串）';
        if (applyOutline && applyOutline.length) {
            outlineLabel = cueMat
                ? '本题答题线（逐条对应上面题卡小问；展开=要背正文）'
                : '答题线（逐条对应上面题卡小问）';
            stepSummaries = applyOutline.map((item, i) => {
                const cue = cues[i] || '';
                const cueHtml = cue
                    ? `<div class="p2-outline-cue">${this.escapeHtml(cue)}</div>`
                    : '';
                if (typeof item === 'string') {
                    return `<li>${cueHtml}${this.escapeHtml(item)}</li>`;
                }
                const label = item.label || item.k || '';
                const line = item.line || item.v || item.text || '';
                if (label && line) {
                    return `<li>${cueHtml}<strong>${this.escapeHtml(label)}</strong>：${this.escapeHtml(line)}</li>`;
                }
                return `<li>${cueHtml}${this.escapeHtml(label || line)}</li>`;
            }).join('');
        } else {
            stepSummaries = (primary?.steps || []).map((s, i) => {
                const body = primary ? this.currentStepBodyForApply(primary, i) : s;
                if (body.zhOutline && body.zhOutline.length) {
                    return `<li><strong>${this.escapeHtml(s.label)}</strong>：${this.escapeHtml(body.zhOutline.join(' → '))}</li>`;
                }
                const short = (body.zh || '').slice(0, 36);
                return `<li><strong>${this.escapeHtml(s.label)}</strong>：${this.escapeHtml(short)}${(body.zh || '').length > 36 ? '…' : ''}</li>`;
            }).join('');
        }
        const endingNote = cueMat
            ? '收尾扣回本题感受；中间按小问说满，不要跳去别的旧故事。'
            : (applyOutline && applyOutline.length
                ? '收尾扣回本题感受即可。'
                : '用素材感受自然收住即可。');
        const matTagLabel = cueMat ? '背诵内容' : (applyOutline && applyOutline.length
            ? (angledSteps.length ? '本题对应角度' : '可借用细节')
            : '套用素材');
        const matTagText = cueMat
            ? matTag
            : (applyOutline && applyOutline.length && angledSteps.length
                ? `${matTag} · ${angledSteps.map((s) => s.label).join(' / ')}`
                : matTag);

        const stepsForExpand = cueMat
            ? (cueMat.steps || [])
            : ((applyOutline && angledSteps.length) ? angledSteps : (primary?.steps || []));
        const fullSteps = stepsForExpand.map((s, idx) => {
            const body = cueMat
                ? {
                    zh: s.zh || '',
                    en: s.en || '',
                    zhOutline: s.zhOutline || [],
                    hooks: s.hooks || [],
                    expandPatterns: s.expandPatterns || primary?.expandPatterns || null
                }
                : this.currentStepBodyForApply(primary, (primary?.steps || []).indexOf(s) >= 0
                    ? (primary.steps.indexOf(s))
                    : idx);
            const cueLine = s.cue || cues[idx] || '';
            return `
                <div class="p2-full-step">
                    <div class="p2-full-label">${idx + 1}. ${this.escapeHtml(s.label || '')}${cueLine ? ` <span class="p2-outline-cue">（${this.escapeHtml(cueLine)}）</span>` : ''}</div>
                    ${this.renderZhOutline(body.zhOutline)}
                    ${this.renderExpandHooks(body.hooks, body.expandPatterns)}
                    <div class="p2-step-zh"><span class="p2-zh-label">完整中文（示范）</span>${this.escapeHtml(body.zh)}</div>
                    <div class="p2-step-en">${this.escapeHtml(body.en)}</div>
                </div>
            `;
        }).join('');

        blocks.innerHTML = `
            <div class="step-item p2-apply-block">
                <div class="step-header">
                    <div class="step-number">1</div>
                    <div class="step-title">开头 · 扣题过渡（约 15 秒）</div>
                </div>
                ${openingZh ? `<div class="p2-step-zh">${this.escapeHtml(openingZh)}</div>` : ''}
                <div class="p2-step-en${this.hideOpening ? ' is-hidden' : ''}">
                    ${this.hideOpening ? '<span class="p2-en-placeholder">过渡句已遮挡 · 试着自己说</span>' : this.escapeHtml(openingEn)}
                </div>
                <div class="p2-step-actions">
                    <button type="button" class="btn btn-sm btn-secondary" id="p2ListenOpening">听过渡句</button>
                    <button type="button" class="btn btn-sm btn-secondary" id="p2ToggleOpening">${this.hideOpening ? '显示英文' : '遮挡英文'}</button>
                </div>
            </div>

            <div class="step-item p2-apply-block">
                <div class="step-header">
                    <div class="step-number">2</div>
                    <div class="step-title">${applyOutline && applyOutline.length ? '中间 · 答本题（约 1 分 30 秒）' : '中间 · 套素材（约 1 分 30 秒）'}</div>
                </div>
                ${switcher}
                <div class="p2-material-tag">${matTagLabel}：【${this.escapeHtml(matTagText)}】</div>
                <div class="p2-material-hint">${this.escapeHtml(hint)}</div>
                <div class="p2-outline-label">${this.escapeHtml(outlineLabel)}</div>
                <ul class="p2-step-summary-list">${stepSummaries}</ul>
                <div class="p2-step-actions">
                    <button type="button" class="btn btn-sm btn-secondary" id="p2ExpandMat">${this.expandedMaterial ? '收起本题素材' : (cueMat ? '展开本题要背正文' : (angledSteps.length ? '展开对应角度正文' : '展开相关素材（可选）'))}</button>
                    <button type="button" class="btn btn-sm btn-primary" id="p2GoMemorize">${cueMat ? '去背本题' : '去背这篇'}</button>
                </div>
                <div class="p2-full-material" id="p2FullMaterial" style="display:${this.expandedMaterial ? 'block' : 'none'}">
                    ${cueMat ? '<p class="tip-empty" style="margin-bottom:8px;">下面按题卡小问分段；这就是要背的内容，说白了→比如展开即可。</p>' : (angledSteps.length && applyOutline ? '<p class="tip-empty" style="margin-bottom:8px;">下面只显示本题要用的角度。</p>' : '')}
                    ${fullSteps || '<p class="tip-empty">暂无本题素材（稍后按小问补齐）</p>'}
                </div>
            </div>

            <div class="step-item p2-apply-block">
                <div class="step-header">
                    <div class="step-number">3</div>
                    <div class="step-title">结尾 · 感受收尾（约 15 秒）</div>
                </div>
                <div class="p2-ending-tip">${this.escapeHtml(ending)}</div>
                <p class="p2-ending-note">${this.escapeHtml(endingNote)}</p>
            </div>
        `;

        const sampleEn = (q.sampleEnById && q.sampleEnById[selectedId]) || q.sampleEn || '';
        const sampleZh = (q.sampleZhById && q.sampleZhById[selectedId]) || q.sampleZh || '';
        const sampleHtml = sampleEn
            ? `<details class="p2-sample-box">
                <summary>参考答案 <span class="p2-sample-badge">6分+示例</span></summary>
                <p class="p2-sample-text">${this.escapeHtml(sampleEn)}</p>
                ${sampleZh ? `<p class="p2-sample-hint">${this.escapeHtml(sampleZh)}</p>` : '<p class="p2-sample-hint">按本题开头 + 素材细节 + 感受收尾组织；可对照练习，不必逐字背诵。</p>'}
               </details>`
            : '';
        if (sampleHtml) {
            blocks.insertAdjacentHTML('beforeend', sampleHtml);
            const sampleBox = blocks.querySelector('.p2-sample-box');
            if (sampleBox) {
                sampleBox.open = false;
                const block = (e) => {
                    e.preventDefault();
                    return false;
                };
                ['copy', 'cut', 'contextmenu', 'dragstart'].forEach((evt) => {
                    sampleBox.addEventListener(evt, block);
                });
            }
        }

        document.getElementById('p2ListenOpening')?.addEventListener('click', (e) => {
            const q = this.data.questions[this.questionIndex];
            const qid = q && q.id;
            let okey = qid != null ? `question:${qid}:opening` : '';
            const choice = qid != null ? this.applyMaterialChoice[qid] : null;
            if (choice) {
                const ckey = `question:${qid}:opening:${choice}`;
                if (this.getP2AudioUrl(ckey)) okey = ckey;
            }
            this.speakText(openingEn, e.currentTarget, okey);
        });
        document.getElementById('p2ToggleOpening')?.addEventListener('click', () => {
            this.hideOpening = !this.hideOpening;
            this.renderApplyCard();
        });
        document.getElementById('p2ExpandMat')?.addEventListener('click', () => {
            this.expandedMaterial = !this.expandedMaterial;
            this.renderApplyCard();
        });
        blocks.querySelectorAll('[data-apply-mat]').forEach(btn => {
            btn.addEventListener('click', () => {
                const mid = btn.getAttribute('data-apply-mat');
                if (!mid || mid === selectedId) return;
                this.applyMaterialChoice[q.id] = mid;
                this.hideOpening = false;
                this.expandedMaterial = false;
                this.renderQuestionList();
                this.renderApplyCard();
            });
        });
        document.getElementById('p2GoMemorize')?.addEventListener('click', () => {
            this.returnQuestionIndex = this.questionIndex;
            const mid = cueMat ? cueMat.id : (selectedId || q.materialId || matIds[0]);
            if (!cueMat && angleKey) {
                try {
                    sessionStorage.setItem('p2FocusAngle', angleKey);
                    sessionStorage.setItem('p2FocusMaterial', mid);
                } catch (_) { /* ignore */ }
            }
            this.setMode('memorize');
            this.selectMaterial(mid);
        });

        const prev = document.getElementById('p2PrevQBtn');
        const next = document.getElementById('p2NextQBtn');
        if (prev) prev.disabled = this.questionIndex <= 0;
        if (next) next.disabled = this.questionIndex >= this.data.questions.length - 1;
    }

    /** Pick material steps that match applyMaterialAngle (e.g. 「店」→ 姨妈的店 / 叔叔的店). */
    applyAngledSteps(material, angleKey, selectedId) {
        const steps = (material && material.steps) || [];
        if (!angleKey || !steps.length) return [];
        const key = angleKey.toLowerCase();
        let matched = steps.filter((s) => String(s.label || '').toLowerCase().includes(key));
        if (!matched.length && selectedId === 'bear') {
            matched = steps.filter((s) => String(s.label || '').includes('姨妈'));
        }
        if (!matched.length && selectedId === 'basketball') {
            matched = steps.filter((s) => String(s.label || '').includes('叔叔'));
        }
        return matched;
    }

    currentStepBodyForApply(m, stepIndex) {
        // In apply mode, always show default step (variant A for yumeng)
        const step = m.steps[stepIndex];
        const lib = (m && m.expandPatterns) || null;
        if (!step) return { zh: '', en: '', zhOutline: [], hooks: [], expandPatterns: lib };
        if (stepIndex === 1 && m.variants && m.variants.length) {
            const v = m.variants.find(x => x.id === 'a') || m.variants[0];
            return {
                zh: v.zh,
                en: v.en,
                zhOutline: Array.isArray(v.zhOutline) ? v.zhOutline : (step.zhOutline || []),
                hooks: Array.isArray(v.hooks) ? v.hooks : (step.hooks || []),
                expandPatterns: lib
            };
        }
        return {
            zh: step.zh,
            en: step.en,
            zhOutline: Array.isArray(step.zhOutline) ? step.zhOutline : [],
            hooks: Array.isArray(step.hooks) ? step.hooks : [],
            expandPatterns: lib
        };
    }
}

document.addEventListener('DOMContentLoaded', () => {
    window.p2Practice = new P2Practice();
    // 默认仍在 P1；URL ?part=p2|p3 时打开对应 Part
    const params = new URLSearchParams(window.location.search);
    const part = params.get('part');
    if (part === 'p3') {
        window.p2Practice.showPart('p3');
    } else if (part === 'p2') {
        window.p2Practice.showPart('p2');
        window.p2Practice.setMode('memorize');
    } else {
        window.p2Practice.showPart('p1');
        if (params.get('p1') === 'complex' && window.p2Practice.isStudyMode()) {
            window.p2Practice.setP1Mode('complex');
        }
    }
});
