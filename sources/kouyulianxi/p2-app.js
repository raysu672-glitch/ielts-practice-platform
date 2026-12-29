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
        /** @type {Set<string>} 套题已展开「另外两句」key = `${questionId}:${idx}` */
        this.expandedCueKeys = new Set();
        this.hideCueEnglish = false;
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
        this.taskFrom = null;
        this.taskTo = null;
        this.taskMaterial = '';
        this.applyRecorded = new Set();
        this.readTaskQuestionRange();
        this.readTaskMaterial();
        this.loadApplyRecorded();
        this.bindShell();
        this.bindMemorize();
        this.bindApply();
        this.renderMaterialList();
        this.renderQuestionList();
        this.updateProgressLabel();
        this.loadBestScoresFromServer();
    }

    /** 锚点包（按 anchorId / pack id） */
    getAnchorPack(anchorId) {
        if (!anchorId) return null;
        const id = String(anchorId);
        return this.corePacks().find((p) => p.anchorId === id || p.id === id || p.id === `anchor-${id}`) || null;
    }

    /** 套题小问 → 示范分步；末挂精神层面补充（约30秒） */
    cueMaterialFromQuestion(q) {
        if (!q || !Array.isArray(q.cueSteps) || !q.cueSteps.length) return null;
        const cues = Array.isArray(q.cuePoints) ? q.cuePoints.filter(Boolean) : [];
        const spiritId = q.spiritNum ? `spirit-${q.spiritNum}` : '';
        const spiritPack = spiritId ? this.getMaterial(spiritId) : null;
        return {
            id: `q-${q.id}`,
            name: `题·${q.title}`,
            type: '本题·分步示范',
            summary: q.q || q.title || '',
            cuePoints: cues,
            directionName: q.directionName || '',
            directionGroup: q.directionGroup || '',
            directionReuse: q.directionReuse || '',
            studentTip: q.studentTip || '',
            spiritNum: q.spiritNum || null,
            spiritName: q.spiritName || (spiritPack && spiritPack.name) || '',
            spiritZhSteps: Array.isArray(q.spiritZhSteps) ? q.spiritZhSteps : [],
            spiritItems: Array.isArray(q.spiritItems) ? q.spiritItems : [],
            spiritZh: q.spiritZh || q.endingTip || '',
            spiritEn: q.spiritEn || '',
            spiritNote: q.spiritNote || '',
            gainEn: q.gainEn || '',
            steps: q.cueSteps.map((s, i) => {
                const p1Steps = Array.isArray(s.p1Steps) && s.p1Steps.length
                    ? s.p1Steps
                    : this.legacyP1Steps(s);
                const lineZh = (p1Steps[0] && p1Steps[0].zh) || s.lineZh || '';
                const lineEn = (p1Steps[0] && p1Steps[0].en) || s.lineEn || '';
                return {
                    cue: s.cue || cues[i] || '',
                    label: s.label || s.cue || cues[i] || '',
                    role: s.role || '',
                    lineZh,
                    lineEn,
                    p1Steps,
                    packId: spiritId,
                    packName: q.spiritName || '',
                    zhOutline: p1Steps.map((p) => (p.zh ? `${p.k}：${p.zh}` : p.k)),
                    hooks: [],
                    zh: s.zh || p1Steps.map((p) => p.k).join(' → '),
                    en: s.en || p1Steps.map((p) => p.en).filter(Boolean).join(' '),
                    expandPatterns: null
                };
            }),
            endingTip: q.spiritZh || q.endingTip || '',
            _fromQuestionId: q.id
        };
    }

    /** 旧数据回退：line + hooks → 三步 */
    legacyP1Steps(s) {
        const hook = Array.isArray(s.hooks) && s.hooks[0] ? s.hooks[0] : {};
        const out = [];
        if (s.lineZh || s.lineEn) {
            out.push({ k: '正面', en: s.lineEn || '', zh: s.lineZh || '' });
        }
        if (hook.s1 || hook.s1En) {
            out.push({ k: '举例', en: hook.s1En || '', zh: hook.s1 || '' });
        }
        if (hook.s2 || hook.s2En) {
            out.push({ k: '细节', en: hook.s2En || '', zh: hook.s2 || '' });
        }
        return out;
    }

    cueMaterials() {
        return (this.data.questions || [])
            .map((q) => this.cueMaterialFromQuestion(q))
            .filter(Boolean);
    }

    corePacks() {
        const raw = (typeof window !== 'undefined' && (window.P2_ANCHOR_BANK || window.P2_CORE_PACKS))
            ? (window.P2_ANCHOR_BANK || window.P2_CORE_PACKS)
            : null;
        const packs = raw && Array.isArray(raw.packs) ? raw.packs : [];
        return packs.map((p) => ({
            ...p,
            // 背素材：锚点/感受库，不挂 56 题小问
            cuePoints: [],
        }));
    }

    mainMaterials() {
        const packs = this.corePacks();
        if (packs.length) return packs;
        // 回退：旧九套（无短核数据时）
        return (this.data.materials || []).filter(m => !m.optional);
    }

    getMaterial(id) {
        if (!id) return null;
        if (String(id).startsWith('q-')) {
            const qid = Number(String(id).slice(2));
            const q = (this.data.questions || []).find((x) => x.id === qid);
            return this.cueMaterialFromQuestion(q);
        }
        const pack = this.corePacks().find((m) => m.id === id);
        if (pack) return pack;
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
        if (this.taskMaterial) {
            const m = this.getMaterial(this.taskMaterial);
            const need = m ? (m.steps || []).length : 0;
            const done = m ? this.materialDoneCount(m.id) : 0;
            el.textContent = `本单元素材 ${done} / ${need}`;
            return;
        }
        if (this.taskFrom != null && this.taskTo != null) {
            el.textContent = `本单元 ${this.taskTo - this.taskFrom + 1} 题`;
            return;
        }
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

    /** 套题任务：?from=&to= 限定本单元那几题（0 起算，含两端）。 */
    readTaskQuestionRange() {
        this.taskFrom = null;
        this.taskTo = null;
        try {
            const params = new URLSearchParams(window.location.search || '');
            const fromRaw = params.get('from');
            const toRaw = params.get('to');
            if (fromRaw == null && toRaw == null) return;
            const n = (this.data.questions || []).length;
            if (n <= 0) return;
            let from = Number(fromRaw);
            let to = Number(toRaw);
            if (!Number.isFinite(from)) from = 0;
            if (!Number.isFinite(to)) to = n - 1;
            from = Math.max(0, Math.min(n - 1, Math.floor(from)));
            to = Math.max(from, Math.min(n - 1, Math.floor(to)));
            this.taskFrom = from;
            this.taskTo = to;
            if (this.questionIndex < from || this.questionIndex > to) {
                this.questionIndex = from;
            }
        } catch (_) {
            this.taskFrom = null;
            this.taskTo = null;
        }
    }

    inTaskQuestionRange(idx) {
        if (this.taskFrom == null || this.taskTo == null) return true;
        return idx >= this.taskFrom && idx <= this.taskTo;
    }

    readTaskMaterial() {
        this.taskMaterial = '';
        try {
            const params = new URLSearchParams(window.location.search || '');
            this.taskMaterial = String(params.get('material') || '').trim();
        } catch (_) {
            this.taskMaterial = '';
        }
    }

    unitScopeKind() {
        try {
            const params = new URLSearchParams(window.location.search || '');
            if ((params.get('keys') || '').trim()) return 'p1';
            if (/^speaking_p1_u\d+$/i.test(String(params.get('unit_id') || '').trim())) return 'p1';
            try {
                const ref = JSON.parse(params.get('content_ref') || '');
                if (ref && Array.isArray(ref.questionKeys) && ref.questionKeys.length) return 'p1';
            } catch (_) { /* 没有题目范围 */ }
            if (params.get('p1') === 'complex' && params.get('kind') && params.get('id')) return 'complex';
            if (this.taskMaterial) return 'p2mat';
            if (this.taskFrom != null || this.taskTo != null) return 'p2apply';
        } catch (_) { /* ignore */ }
        return '';
    }

    applyUnitScopeChrome() {
        const kind = this.unitScopeKind();
        if (!kind) return;
        document.querySelectorAll('.part-tab').forEach((btn) => {
            const part = btn.dataset.part;
            const allow = (kind === 'p1' || kind === 'complex') ? part === 'p1' : part === 'p2';
            btn.style.display = allow ? '' : 'none';
        });
        if (kind === 'p2mat' || kind === 'p2apply') {
            document.querySelectorAll('.p2-mode-tab').forEach((btn) => {
                const mode = btn.dataset.p2Mode;
                const allow = kind === 'p2mat' ? mode === 'memorize' : mode === 'apply';
                btn.style.display = allow ? '' : 'none';
            });
        }
        if (kind === 'p1') {
            const entry = document.getElementById('complexSentenceEntry');
            if (entry) entry.style.display = 'none';
        }
        document.documentElement.classList.toggle('speaking-unit-complex', kind === 'complex');
        if (kind === 'complex') {
            const sidebar = document.querySelector('#part1View .sidebar');
            if (sidebar) sidebar.style.display = 'none';
            const entry = document.querySelector('#part1View .complex-entry');
            if (entry) entry.style.display = 'none';
        }
    }

    questionNavMin() {
        return this.taskFrom != null ? this.taskFrom : 0;
    }

    questionNavMax() {
        const last = Math.max(0, (this.data.questions || []).length - 1);
        return this.taskTo != null ? this.taskTo : last;
    }

    /** 任务链接用 mode=apply|memorize；学生壳若改成 mode=study，仍按 from/to 或 material 判断。 */
    preferredP2Mode() {
        try {
            const params = new URLSearchParams(window.location.search || '');
            const mode = (params.get('mode') || '').trim();
            if (mode === 'apply' || mode === 'memorize') return mode;
            if (params.get('from') != null || params.get('to') != null) return 'apply';
            if (params.get('material')) return 'memorize';
        } catch (_) { /* ignore */ }
        return this.mode || 'memorize';
    }

    showPart(part) {
        const scoped = this.unitScopeKind();
        if (scoped === 'p1' || scoped === 'complex') part = 'p1';
        if (scoped === 'p2mat' || scoped === 'p2apply') part = 'p2';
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
            this.setMode(this.preferredP2Mode());
            this.updateProgressLabel();
            this.applyUnitScopeChrome();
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
            this.applyUnitScopeChrome();
        }
    }

    setP1Mode(mode) {
        const study = this.isStudyMode();
        const scoped = this.unitScopeKind();
        if (scoped === 'p1') mode = 'questions';
        if (scoped === 'complex') mode = 'complex';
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
        qs.set('v', '20261228complex');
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
        const scoped = this.unitScopeKind();
        if (scoped === 'p2mat') mode = 'memorize';
        if (scoped === 'p2apply') mode = 'apply';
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
            if (this.taskFrom != null && !this.inTaskQuestionRange(this.questionIndex)) {
                this.questionIndex = this.taskFrom;
            }
            this.renderQuestionList();
            if (this.data.questions[this.questionIndex]) {
                this.selectQuestion(this.questionIndex);
            }
        } else {
            if (this.isRecording) this.stopRecording();
            this.renderMaterialList();
            const locked = this.taskMaterial || this.materialId;
            if (locked) this.selectMaterial(locked);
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
        if (this.taskMaterial) {
            const locked = this.getMaterial(this.taskMaterial);
            box.innerHTML = '';
            if (locked) {
                const done = this.materialDoneCount(locked.id);
                const total = (locked.steps || []).length;
                const div = document.createElement('div');
                div.className = 'category-item' + (locked.id === this.materialId ? ' active' : '');
                div.dataset.materialId = locked.id;
                div.innerHTML = `
                    <div class="category-header">
                        <span class="category-name">${this.escapeHtml(locked.name)}</span>
                        <span class="category-count">${done}/${total}</span>
                    </div>
                    <div class="p2-side-type">${this.escapeHtml(locked.type || '')}</div>
                `;
                box.appendChild(div);
            }
            return;
        }
        const mains = this.mainMaterials();
        const usingPacks = this.corePacks().length > 0;
        const optional = usingPacks ? [] : (this.data.materials || []).filter(m => m.optional);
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
                <div class="p2-side-type">${this.escapeHtml(m.type || '')}${m.optional ? ' · 补充' : ''}</div>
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
        if (this.taskMaterial && String(id) !== String(this.taskMaterial)) return;
        const m = this.getMaterial(id);
        if (!m) return;
        this.materialId = id;
        this.progress.openedMaterial = true;
        this.saveProgress();
        if (m.isSpirit) {
            // 精神库默认标准版；换词版手动点选
            if (this.variantId && !(m.variants || []).some((v) => v.id === this.variantId)) {
                this.variantId = null;
            }
        } else if (m.variants && m.variants.length && !m.variants.some(v => v.id === this.variantId)) {
            this.variantId = m.variants[0].id;
        }
        this.renderMaterialList();
        this.renderMaterialCard();
    }

    activeSpiritSteps(m) {
        if (!m) return [];
        if (m.isSpirit && this.variantId && Array.isArray(m.variants)) {
            const v = m.variants.find((x) => x.id === this.variantId);
            if (v && Array.isArray(v.steps) && v.steps.length) return v.steps;
        }
        return m.steps || [];
    }

    currentStepBody(m, stepIndex) {
        const lib = (m && m.expandPatterns) || null;
        if (m && m.isSpirit) {
            const steps = this.activeSpiritSteps(m);
            const step = steps[stepIndex];
            if (!step) return { cue: '', label: '', zh: '', en: '', zhOutline: [], hooks: [], expandPatterns: lib };
            return {
                cue: '',
                label: step.label || `第 ${stepIndex + 1} 步`,
                zh: step.zh || '',
                en: step.en || '',
                zhOutline: Array.isArray(step.zhOutline) ? step.zhOutline : (step.zh ? [step.zh] : []),
                hooks: [],
                expandPatterns: null,
                spiritMode: true
            };
        }
        const step = m.steps[stepIndex];
        if (!step) return { cue: '', label: '', zh: '', en: '', zhOutline: [], hooks: [], expandPatterns: lib };
        // yumeng step1 (主体) uses variant
        if (stepIndex === 1 && m.variants && m.variants.length) {
            const v = m.variants.find(x => x.id === this.variantId) || m.variants[0];
            return {
                cue: step.cue || '',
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
            cue: step.cue || '',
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

    /** 套题：库内另外两句（标签固定「说白了/比如」，不翻译；英文练 + 中文对照） */
    renderCueBankExpand(hook, expandPatterns) {
        if (!hook || !(hook.s1 || hook.s2 || hook.s1En || hook.s2En)) return '';
        const p = this.resolveExpandPattern(hook, expandPatterns);
        const q1 = p.q1 || '说白了？';
        const q2 = p.q2 || '比如？';
        const en1 = hook.s1En || '';
        const en2 = hook.s2En || '';
        const zh1 = hook.s1 || '';
        const zh2 = hook.s2 || '';
        return `
            <div class="p2-cue-expand-box">
                <div class="p2-expand-tags"><span class="p2-expand-tag">${this.escapeHtml(p.slogan || '说白了 → 比如')} · 锚点</span></div>
                <div class="p2-expand-pair"><span class="p2-expand-q">${this.escapeHtml(q1)}</span> ${this.escapeHtml(en1 || zh1)}</div>
                ${zh1 && en1 ? `<div class="p2-cue-expand-zh">对照：${this.escapeHtml(zh1)}</div>` : ''}
                <div class="p2-expand-pair"><span class="p2-expand-q">${this.escapeHtml(q2)}</span> ${this.escapeHtml(en2 || zh2)}</div>
                ${zh2 && en2 ? `<div class="p2-cue-expand-zh">对照：${this.escapeHtml(zh2)}</div>` : ''}
            </div>
        `;
    }

    renderExpandHooks(hooks, expandPatterns) {
        const list = Array.isArray(hooks) ? hooks.filter(h => h && h.hook) : [];
        if (!list.length) return '';
        const blocks = list.map((h, i) => {
            if (h.s1 != null || h.s2 != null || h.pattern) {
                const p = this.resolveExpandPattern(h, expandPatterns);
                const hasEn = !!(h.s1En || h.s2En);
                return `
                    <div class="p2-hook-item">
                        <div class="p2-hook-line"><span class="p2-hook-idx">${i + 1}</span>${this.escapeHtml(h.hook)}</div>
                        <div class="p2-expand-tags"><span class="p2-expand-tag">${this.escapeHtml(p.slogan)}</span></div>
                        <div class="p2-expand-pair"><span class="p2-expand-q">${this.escapeHtml(p.q1)}</span> ${this.escapeHtml(hasEn ? (h.s1En || '') : (h.s1 || ''))}</div>
                        ${hasEn && h.s1 ? `<div class="p2-cue-expand-zh">对照：${this.escapeHtml(h.s1)}</div>` : ''}
                        <div class="p2-expand-pair"><span class="p2-expand-q">${this.escapeHtml(p.q2)}</span> ${this.escapeHtml(hasEn ? (h.s2En || '') : (h.s2 || ''))}</div>
                        ${hasEn && h.s2 ? `<div class="p2-cue-expand-zh">对照：${this.escapeHtml(h.s2)}</div>` : ''}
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
        const memCueBox = document.getElementById('p2MemCueBox');
        const memCueList = document.getElementById('p2MemCues');
        const memCues = Array.isArray(m.cuePoints) && m.cuePoints.length
            ? m.cuePoints
            : (m.steps || []).map((s) => s.cue || s.label).filter(Boolean);
        if (memCueBox && memCueList) {
            if (memCues.length) {
                memCueBox.hidden = false;
                memCueList.innerHTML = memCues.map((c) => `<li>${this.escapeHtml(c)}</li>`).join('');
            } else {
                memCueBox.hidden = true;
                memCueList.innerHTML = '';
            }
        }
        const activeSteps = m.isSpirit ? this.activeSpiritSteps(m) : (m.steps || []);
        const done = this.materialDoneCount(m.id);
        document.getElementById('p2MemStepProgress').textContent = `${done} / ${activeSteps.length} 段已过`;

        const varBar = document.getElementById('p2VariantBar');
        if (m.isSpirit && m.variants && m.variants.length) {
            varBar.style.display = 'flex';
            const mainActive = !this.variantId ? ' active' : '';
            varBar.innerHTML = `
                <button type="button" class="p2-variant-btn${mainActive}" data-variant="">标准版</button>
                ${m.variants.map((v) => `
                    <button type="button" class="p2-variant-btn${v.id === this.variantId ? ' active' : ''}" data-variant="${this.escapeHtml(v.id)}">
                        ${this.escapeHtml(v.label)}
                    </button>
                `).join('')}
            `;
            varBar.querySelectorAll('[data-variant]').forEach((btn) => {
                btn.addEventListener('click', () => {
                    this.variantId = btn.dataset.variant || null;
                    this.renderMaterialCard();
                });
            });
        } else if (!m.isSpirit && m.variants && m.variants.length) {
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
        activeSteps.forEach((_, i) => {
            const body = this.currentStepBody(m, i);
            const key = this.stepKey(m.id, i);
            const hidden = !!this.hideEn[key];
            const passed = !!this.progress.doneSteps[key];
            const div = document.createElement('div');
            div.className = 'step-item p2-step-item' + (passed ? ' passed' : '');
            const stepTitle = body.cue || body.label || `第 ${i + 1} 段`;
            const zhLabel = body.spiritMode ? '中文记忆' : '完整中文（示范）';
            const enText = body.en
                ? this.escapeHtml(body.en)
                : '<span class="p2-en-placeholder">（暂无英文）</span>';
            div.innerHTML = `
                <div class="step-header">
                    <div class="step-number">${i + 1}</div>
                    <div class="step-title">${this.escapeHtml(stepTitle)}${body.variantLabel ? ` · ${this.escapeHtml(body.variantLabel)}` : ''}</div>
                </div>
                ${body.spiritMode ? '' : this.renderZhOutline(body.zhOutline)}
                ${body.spiritMode ? '' : this.renderExpandHooks(body.hooks, body.expandPatterns)}
                <div class="p2-step-zh"><span class="p2-zh-label">${zhLabel}</span>${this.escapeHtml(body.zh || '')}</div>
                <div class="p2-step-en${hidden ? ' is-hidden' : ''}" data-en-block="${i}">
                    ${hidden ? '<span class="p2-en-placeholder">英文已遮挡 · 试着自己说出来</span>' : enText}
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

    applyRecordedStorageKey() {
        try {
            const params = new URLSearchParams(window.location.search || '');
            const planItemId = params.get('plan_item_id') || '';
            if (!planItemId || this.taskFrom == null || this.taskTo == null) return '';
            return `p2_apply_recorded_${planItemId}_${this.taskFrom}_${this.taskTo}`;
        } catch (_) {
            return '';
        }
    }

    loadApplyRecorded() {
        this.applyRecorded = new Set();
        const key = this.applyRecordedStorageKey();
        if (!key) return;
        try {
            const raw = localStorage.getItem(key);
            const arr = raw ? JSON.parse(raw) : [];
            (Array.isArray(arr) ? arr : []).forEach((v) => {
                const idx = Number(v);
                if (this.inTaskQuestionRange(idx)) this.applyRecorded.add(String(idx));
            });
        } catch (_) {
            this.applyRecorded = new Set();
        }
    }

    saveApplyRecorded() {
        const key = this.applyRecordedStorageKey();
        if (!key) return;
        try {
            localStorage.setItem(key, JSON.stringify([...this.applyRecorded]));
        } catch (_) { /* ignore quota */ }
    }

    /** 套题任务：本题有录音即计入；5 题都录过才打勾。 */
    markApplyRecorded(index) {
        if (this.taskFrom == null || !this.inTaskQuestionRange(index)) return;
        if (!this.applyRecorded) this.applyRecorded = new Set();
        this.applyRecorded.add(String(index));
        this.saveApplyRecorded();
        this.maybeReportTaskApplyProgress();
    }

    maybeReportTaskApplyProgress() {
        try {
            if (!window.parent || window.parent === window) return;
            if (this.taskFrom == null || this.taskTo == null) return;
            const params = new URLSearchParams(window.location.search || '');
            const planItemId = params.get('plan_item_id');
            if (!planItemId) return;
            const total = this.taskTo - this.taskFrom + 1;
            let done = 0;
            for (let i = this.taskFrom; i <= this.taskTo; i++) {
                if (this.applyRecorded && this.applyRecorded.has(String(i))) done += 1;
            }
            if (total <= 0) return;
            const contentVersion = params.get('content_version') || '1';
            const unitId = params.get('unit_id') || '';
            window.parent.postMessage({
                type: 'taskScopeProgress',
                plan_item_id: Number(planItemId),
                unit_id: unitId,
                content_version: contentVersion,
                scope_done: done
            }, '*');
            if (done >= total && !this._taskApplyCompletePosted) {
                this._taskApplyCompletePosted = true;
                window.parent.postMessage({
                    type: 'taskUnitComplete',
                    plan_item_id: Number(planItemId),
                    unit_id: unitId,
                    content_version: contentVersion,
                    scope_done: done
                }, '*');
            }
        } catch (e) {
            console.warn('p2 apply task progress report failed', e);
        }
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
            if (this.questionIndex < this.questionNavMax()) {
                this.selectQuestion(this.questionIndex + 1);
            }
        });
        document.getElementById('p2PrevQBtn')?.addEventListener('click', () => {
            if (this.questionIndex > this.questionNavMin()) {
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
            this.recordingBlob = null;
            this.resetEvalUI({ clearResult: true });
            return;
        }
        this.transcript = saved.transcript;
        this.lastAsrResult = saved.lastAsrResult || null;
        this.lastRecordingDurationS = saved.durationS || 0;
        this.recordingBlob = saved.recordingBlob || null;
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
                if (this.recordingBlob && this.recordingBlob.size > 0 && this._recordingQIndex != null) {
                    this.markApplyRecorded(this._recordingQIndex);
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
                    recordingBlob: this.recordingBlob || null,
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
            const savedAttempt = this.evalByQuestionId[q.id] || {};
            const parsed = await p1.evaluateSpeakingAnswer({
                part: 'p2',
                question: q,
                categoryName: 'Part 2 套题',
                transcript: fullTranscript,
                asrResult: this.lastAsrResult,
                durationS: this.lastRecordingDurationS,
                audioBlob: savedAttempt.recordingBlob || this.recordingBlob || null,
                mount: { result: resultDiv, loading: loadingDiv, content: contentDiv }
            });
            const key = this.scoreKeyForQuestion(q);
            const overall = Number(parsed.overallNum != null ? parsed.overallNum : parsed.overall);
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
                recordingBlob: (this.evalByQuestionId[q.id] && this.evalByQuestionId[q.id].recordingBlob) || this.recordingBlob || null,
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
        let shown = 0;
        (this.data.questions || []).forEach((q, idx) => {
            if (!this.inTaskQuestionRange(idx)) return;
            shown += 1;
            const labelNo = this.taskFrom == null ? (idx + 1) : shown;
            const mid = this.selectedApplyMaterialId(q) || q.materialId;
            const mat = this.getMaterial(mid);
            const opts = this.applyMaterialIds(q);
            const spirit = q.spiritNum ? this.getMaterial(`spirit-${q.spiritNum}`) : null;
            const sideNote = spirit
                ? this.escapeHtml(spirit.name)
                : opts.length > 1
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
                <div class="question-item-title">${labelNo}. ${this.escapeHtml(q.title || q.q)}${bestBadge ? ' ' + bestBadge : ''}</div>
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
        if (!this.inTaskQuestionRange(index)) return;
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
        const openingOverride = q.openingById && q.openingById[selectedId];
        const openingEn = (openingOverride && openingOverride.en) || q.openingEn || '';
        const openingZh = (openingOverride && openingOverride.zh) || q.openingZh || '';

        const blocks = document.getElementById('p2ApplyBlocks');
        const cueSteps = cueMat ? (cueMat.steps || []) : [];
        const directionName = (cueMat && cueMat.directionName)
            || q.directionName
            || '';
        const directionGroup = (cueMat && cueMat.directionGroup) || q.directionGroup || '';
        const directionReuse = (cueMat && cueMat.directionReuse)
            || q.directionReuse
            || '';
        const studentTip = (cueMat && cueMat.studentTip) || q.studentTip || '';
        const spiritName = (cueMat && cueMat.spiritName) || q.spiritName || '';
        const spiritNote = (cueMat && cueMat.spiritNote) || q.spiritNote || '';
        const spiritZhSteps = (cueMat && cueMat.spiritZhSteps && cueMat.spiritZhSteps.length)
            ? cueMat.spiritZhSteps
            : (Array.isArray(q.spiritZhSteps) ? q.spiritZhSteps : []);
        const spiritEn = (cueMat && cueMat.spiritEn) || q.spiritEn || '';
        const gainEn = (cueMat && cueMat.gainEn) || q.gainEn || '';
        const enHidden = this.hideCueEnglish;

        let cueCards = '';
        if (cueSteps.length) {
            cueCards = cueSteps.map((s, i) => {
                const cue = s.cue || cues[i] || '';
                const p1 = Array.isArray(s.p1Steps) && s.p1Steps.length
                    ? s.p1Steps
                    : this.legacyP1Steps(s);
                const rows = p1.map((p, j) => {
                    const enText = enHidden
                        ? '<span class="p2-en-placeholder">英文已遮挡</span>'
                        : this.escapeHtml(p.en || '');
                    return `<div class="p2-p1-row">
                        <div class="p2-p1-k">${this.escapeHtml(p.k || `${j + 1}`)}</div>
                        <div class="p2-p1-body">
                            <div class="p2-p1-en${enHidden ? ' is-hidden' : ''}">${enText}</div>
                            ${p.zh ? `<div class="p2-p1-zh">${this.escapeHtml(p.zh)}</div>` : ''}
                        </div>
                    </div>`;
                }).join('');
                return `<section class="p2-cue-card" data-cue-idx="${i}">
                    <header class="p2-cue-card-hd">
                        <span class="p2-cue-card-num">小问 ${i + 1}</span>
                        <span class="p2-cue-card-q">${this.escapeHtml(cue)}</span>
                        ${s.label ? `<span class="p2-cue-card-tag">${this.escapeHtml(s.label)}</span>` : ''}
                    </header>
                    <div class="p2-p1-rows">${rows}</div>
                    <div class="p2-cue-actions">
                        <button type="button" class="btn btn-sm btn-secondary" data-listen-cue="${i}">听本问英文</button>
                    </div>
                </section>`;
            }).join('');
        } else {
            cueCards = '<p class="tip-empty">暂无分步答法</p>';
        }

        const spiritPack = q.spiritNum ? this.getMaterial(`spirit-${q.spiritNum}`) : null;
        const spiritEnSteps = (Array.isArray(q.spiritEnSteps) && q.spiritEnSteps.length)
            ? q.spiritEnSteps
            : ((spiritPack && Array.isArray(spiritPack.enSteps) && spiritPack.enSteps.length)
                ? spiritPack.enSteps
                : []);
        const spiritMem = spiritZhSteps.length
            ? `<ol class="p2-spirit-mem">${spiritZhSteps.map((z, i) => {
                const enLine = spiritEnSteps[i] || '';
                return `<li>
                    <div class="p2-spirit-zh">${this.escapeHtml(z)}</div>
                    ${enLine ? `<div class="p2-spirit-en${enHidden ? ' is-hidden' : ''}">${
                        enHidden
                            ? '<span class="p2-en-placeholder">英文已遮挡</span>'
                            : this.escapeHtml(enLine)
                    }</div>` : ''}
                </li>`;
            }).join('')}</ol>`
            : '';
        const spiritEnHtml = (!spiritEnSteps.length && spiritEn)
            ? `<div class="p2-spirit-en-block${enHidden ? ' is-hidden' : ''}">${
                enHidden
                    ? '<span class="p2-en-placeholder">英文已遮挡 · 按中文四步开口</span>'
                    : this.escapeHtml(spiritEn)
            }</div>`
            : '';
        const gainHtml = gainEn
            ? `<div class="p2-gain-box">
                <div class="p2-gain-label">可选收获</div>
                <div class="p2-gain-en${enHidden ? ' is-hidden' : ''}">${
                    enHidden
                        ? '<span class="p2-en-placeholder">英文已遮挡</span>'
                        : this.escapeHtml(gainEn)
                }</div>
              </div>`
            : '';

        const memorizePackId = q.spiritNum ? `spirit-${q.spiritNum}` : (gainEn ? 'spirit-gain' : '');

        blocks.innerHTML = `
            <section class="p2-dir-card">
                <div class="p2-dir-label">具体方向${directionGroup ? ` · ${this.escapeHtml(directionGroup)}` : ''}</div>
                <div class="p2-dir-name">${this.escapeHtml(directionName || '本题方向')}</div>
                ${openingEn ? `<div class="p2-dir-open-en${this.hideOpening ? ' is-hidden' : ''}">${
                    this.hideOpening
                        ? '<span class="p2-en-placeholder">开口已遮挡</span>'
                        : this.escapeHtml(openingEn)
                }</div>` : ''}
                <div class="p2-step-actions">
                    <button type="button" class="btn btn-sm btn-secondary" id="p2ListenOpening">听开口</button>
                    <button type="button" class="btn btn-sm btn-secondary" id="p2ToggleOpening">${this.hideOpening ? '显示英文' : '遮挡英文'}</button>
                    <button type="button" class="btn btn-sm btn-secondary" id="p2ToggleCueEn">${this.hideCueEnglish ? '显示小问英文' : '遮挡小问英文'}</button>
                    <button type="button" class="btn btn-sm btn-primary" id="p2GoMemorize">${memorizePackId ? '去背精神层面补充' : '去背素材'}</button>
                </div>
            </section>

            <div class="p2-cue-stack">
                <div class="p2-stack-label">题卡小问</div>
                ${cueCards}
            </div>

            <section class="p2-spirit-card">
                <div class="p2-spirit-label">精神层面补充${spiritName ? ` · ${this.escapeHtml(spiritName)}` : ''}${spiritNote ? ` · ${this.escapeHtml(spiritNote)}` : ''}</div>
                ${spiritMem}
                ${spiritEnHtml}
                ${gainHtml}
            </section>
        `;

        const sampleEn = (q.sampleEnById && q.sampleEnById[selectedId]) || q.sampleEn || '';
        const sampleZh = (q.sampleZhById && q.sampleZhById[selectedId]) || q.sampleZh || '';
        const sampleHtml = sampleEn
            ? `<details class="p2-sample-box">
                <summary>参考答案 <span class="p2-sample-badge">6分+示例</span></summary>
                <p class="p2-sample-text">${this.escapeHtml(sampleEn)}</p>
                ${sampleZh ? `<p class="p2-sample-hint">${this.escapeHtml(sampleZh)}</p>` : '<p class="p2-sample-hint">按「方向开口 → 小问 P1 三步 → 精神层面」串讲；可对照练习，不必逐字背。</p>'}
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
        document.getElementById('p2ToggleCueEn')?.addEventListener('click', () => {
            this.hideCueEnglish = !this.hideCueEnglish;
            this.renderApplyCard();
        });
        blocks.querySelectorAll('[data-listen-cue]').forEach((btn) => {
            btn.addEventListener('click', (e) => {
                const idx = Number(btn.getAttribute('data-listen-cue'));
                const step = cueSteps[idx];
                if (!step) return;
                const p1 = Array.isArray(step.p1Steps) && step.p1Steps.length
                    ? step.p1Steps
                    : this.legacyP1Steps(step);
                const text = p1.map((p) => p.en).filter(Boolean).join('. ')
                    || step.lineEn
                    || '';
                if (!text) return;
                const akey = q.id != null ? `question:${q.id}:cue:${idx}` : '';
                this.speakText(text, e.currentTarget, akey);
            });
        });
        document.getElementById('p2GoMemorize')?.addEventListener('click', () => {
            this.returnQuestionIndex = this.questionIndex;
            const mid = memorizePackId
                || (q.directionId || q.anchorId ? `anchor-${q.directionId || q.anchorId}` : '')
                || q.materialId
                || '';
            this.setMode('memorize');
            if (mid) {
                this.variantId = q.spiritVariant || null;
                this.selectMaterial(mid);
            }
        });

        const prev = document.getElementById('p2PrevQBtn');
        const next = document.getElementById('p2NextQBtn');
        if (prev) prev.disabled = this.questionIndex <= this.questionNavMin();
        if (next) next.disabled = this.questionIndex >= this.questionNavMax();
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
    const scoped = window.p2Practice.unitScopeKind();
    if (scoped === 'p2mat' || scoped === 'p2apply' || part === 'p2') {
        window.p2Practice.showPart('p2');
        window.p2Practice.maybeReportTaskApplyProgress();
    } else if (part === 'p3' && !scoped) {
        window.p2Practice.showPart('p3');
    } else {
        window.p2Practice.showPart('p1');
        if ((scoped === 'complex' || params.get('p1') === 'complex') && window.p2Practice.isStudyMode()) {
            window.p2Practice.setP1Mode('complex');
        }
    }
    window.p2Practice.applyUnitScopeChrome();
});
