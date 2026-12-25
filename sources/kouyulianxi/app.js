// P1 练习核心逻辑

// 复合句参考：对齐《口语复合句专练》7 句型 + 4 实战公式，按五大题型步骤挂到每题
// 句型：1A It is adj for sb to do / 1B I find it adj to do / 2 I find sth adj /
//       3 for the reason that|since|as / 4 which / 5 to do / 6 Whenever|As long as / 7 be seen as
const COMPLEX_FRAMES_BY_CAT = {
    // 事实陈述：正面回答 -> 来源或举例 -> 频次 -> 感受
    shishi: {
        1: {
            name: '句型4 which / 句型5 to do',
            pattern: 'I ______ (举例/地点), which ______. / I ______ to ______.',
            tip: '第2步：举例后用 which 补结果，或用 to do 交代目的'
        },
        2: {
            name: '句型6 Whenever / As long as',
            pattern: 'Whenever / As long as I ______, I ______.',
            tip: '第3步：时间/条件状语，交代什么时候会做'
        },
        3: {
            name: '句型1B / 句型2 I find',
            pattern: 'I find it ______ to ______. / I find this ______.',
            tip: '第4步：形式宾语或宾补，收束感受'
        }
    },
    // 喜好类 ≈ 实战练习1：Whenever + to do + I find + which
    xihao: {
        1: {
            name: '句型6 Whenever / 句型3 for the reason that',
            pattern: 'Whenever I ______, I ______. / I am keen on ______ for the reason that ______.',
            tip: '第2步：有时间用 Whenever；讲原因用 for the reason that / since（少用 because）'
        },
        2: {
            name: '句型5 to do 目的状语',
            pattern: 'I am crazy about ______ to ______.',
            tip: '第3步：行为举例时用 to do 交代目的（去哪/做什么）'
        },
        3: {
            name: '句型2 + 句型4 I find..., which',
            pattern: 'I find this activity ______, which ______.',
            tip: '第4步：宾补写感受，再用 which 补放松/收获'
        }
    },
    // 行为习惯类 ≈ 实战练习2：原因 + It is...for me to do + can be seen as
    xingwei: {
        1: {
            name: '句型3 for the reason that / since / as',
            pattern: 'For the reason that / Since ______, I ______.',
            tip: '第2步：高级原因状语，替换普通 because'
        },
        2: {
            name: '句型1A It is + adj. + for me to do',
            pattern: 'It is ______ for me to ______.',
            tip: '第3步：形式主语描述时间线里的行为'
        },
        3: {
            name: '句型7 can be seen / regarded as',
            pattern: '______ can be seen / regarded as ______.',
            tip: '第4步：被动语态收束影响，更客观'
        }
    },
    // 观点类 ≈ 实战练习3：since + to do / which + find it adj to do
    guandian: {
        1: {
            name: '句型3 since + 句型5 to do',
            pattern: 'Since ______, people / I ______ to ______.',
            tip: '第2步：since/for the reason that 给原因，to do 表目的'
        },
        2: {
            name: '句型4 which 补充说明',
            pattern: '..., which ______.',
            tip: '第3步：非限定定语从句，补作用或影响'
        },
        3: {
            name: '句型1B I find it + adj. + to do',
            pattern: 'I / they find it ______ to ______.',
            tip: '第4步：形式宾语收束感受或普遍看法'
        }
    },
    // 对比类 ≈ 实战练习4：regarded as + to do / find it adj to do
    duibi: {
        1: {
            name: '句型7 regarded as + 句型5 to do',
            pattern: 'As for A, ______ is regarded as ______ to ______.',
            tip: '第2步：选项1用被动 + 目的状语写特点与作用'
        },
        2: {
            name: '句型1B find it + adj. + to do',
            pattern: 'By contrast, regarding B, they find it ______ to ______.',
            tip: '第3步：选项2用形式宾语对比难点/偏好'
        },
        3: {
            name: '句型2 I find + 句型4 which',
            pattern: 'I find ______ more ______, which ______.',
            tip: '第4步：个人偏好 + which 补一句理由'
        }
    }
};

class P1Practice {
    constructor() {
        this.data = P1_DATA;
        this.mode = 'sequential';
        this.taskKeys = this.readTaskQuestionKeys();
        this.currentCategoryIndex = 0;
        this.currentQuestionIndex = 0;
        this.practiceHistory = [];
        this.usedQuestions = new Set();
        this.totalRecordingMs = 0;      // 仅累加录音时长
        this.recordingStartedAt = null;
        this.isRecording = false;
        this.isTranscribing = false;
        this.mediaRecorder = null;
        this.recordingStream = null;
        this.recordedChunks = [];
        this.recordingBlob = null;
        this.transcript = '';
        this.currentInterim = '';
        this.lastAsrResult = null;
        this.lastRecordingDurationS = 0;
        // 按题目缓存练习结果（切换题目时保留，再点回来可看）
        this.questionSessions = Object.create(null);
        this.bestScores = Object.create(null); // scoreKey -> best overall band
        this.topicKitChoice = Object.create(null); // questionKey -> materialId（按题选素材，切换必须换词卡/示范）
        this._loadedQuestionKey = null;
        this._recordingQuestionKey = null;
        this.aiConfigured = false;
        this.speakingOmniConfigured = false;
        this.speakingScorePath = '/api/speaking/omni-score';
        this.speakingOmniModel = '';
        this.aiModel = 'deepseek-v4-flash';
        this._sessionStartedAt = Date.now();
        this._reportedCompleted = 0;
        this._reportedRecordingMs = 0;
        this._reportedP2Done = 0;
        this._studyReportBound = false;
        // 与 P4 跟读同款识别接口（主站 local_server 会转发到 P4 ASR）
        this.transcribeUrl = this.resolveTranscribeUrl();
        this._ttsUtterance = null;
        this._ttsAudio = null;
        this._preferredVoice = null;
        this._ttsToken = 0;
        this._ttsSpeakTimer = null;
        this._ttsWatchdog = null;
        this._ttsStarted = false;
        this._ttsUserStop = false;
        
        this.init();
    }

    speakingP1KeysFromUnitId(unitId) {
        const matched = /^speaking_p1_u(\d+)$/i.exec(String(unitId || '').trim());
        if (!matched) return [];
        const unitNo = Number(matched[1]);
        if (!unitNo) return [];
        const cats = [['shishi', 89], ['xihao', 45], ['xingwei', 14], ['guandian', 15], ['duibi', 11]];
        const all = [];
        cats.forEach(function(row) {
            for (let i = 1; i <= row[1]; i++) all.push(row[0] + ':' + i);
        });
        return all.slice((unitNo - 1) * 10, unitNo * 10);
    }
    
    init() {
        this.setupEmbeddedLayout();
        this.renderCategories();
        this.bindEvents();
        this.bindMobileQuestionNav();
        this.loadFromStorage();
        this.ensureScopedCurrentQuestion();
        this.loadBestScoresFromServer();
        this.resetStudyReportBaseline();
        this.bindParentStudySave();
        this.updateProgress();
        this.updateApiStatus();
        this.loadPublicConfig();
        this.warmupVoices();
    }
    
    resolveTranscribeUrl() {
        // 优先同源 /api/p4/transcribe（主站/local_server 转发）
        // 本地纯静态服务时回退到线上 ASR
        const configured = (window.API_CONFIG && window.API_CONFIG.TRANSCRIBE_PATH) || '/api/p4/transcribe';
        if (/^https?:\/\//i.test(configured)) return configured;
        return configured;
    }
    
    // 读取主站公开配置（不含 API Key；AI 调用走 /api/ai/messages 服务端代理）
    async loadPublicConfig() {
        try {
            const res = await fetch('/api/config', { credentials: 'include' });
            if (!res.ok) return;
            const data = await res.json();
            this.aiConfigured = !!data.ai_configured;
            this.speakingOmniConfigured = !!data.speaking_omni_configured;
            this.speakingScorePath = data.speaking_score_path || '/api/speaking/omni-score';
            if (data.ai_model) this.aiModel = data.ai_model;
            if (data.speaking_omni_model) this.speakingOmniModel = data.speaking_omni_model;
            this.updateApiStatus();
        } catch (e) {
            console.log('无法从 /api/config 获取配置', e);
        }
    }
    
    // 录音能力检测（改用 MediaRecorder + 阿里云 P4 ASR）
    canRecord() {
        return !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
    }
    
    readTaskQuestionKeys() {
        try {
            const params = new URLSearchParams(window.location.search || '');
            const fromKeys = (params.get('keys') || '').split(',').map(function(s) { return s.trim(); }).filter(Boolean);
            if (fromKeys.length) return fromKeys;
            // 旧入口可能只带 content_ref 或 unit_id，不能因此摊开全部 174 题
            const rawRef = params.get('content_ref');
            if (rawRef) {
                try {
                    const ref = JSON.parse(rawRef);
                    const fromRef = ref && Array.isArray(ref.questionKeys)
                        ? ref.questionKeys.map(function(s) { return String(s || '').trim(); }).filter(Boolean)
                        : [];
                    if (fromRef.length) return fromRef;
                } catch (_) { /* 不是题目范围 */ }
            }
            return this.speakingP1KeysFromUnitId(params.get('unit_id'));
        } catch (_) {
            return [];
        }
    }

    taskKeySet() {
        return this.taskKeys && this.taskKeys.length ? new Set(this.taskKeys) : null;
    }

    ensureScopedCurrentQuestion() {
        if (!this.taskKeys || !this.taskKeys.length) return;
        const cat = this.data.categories[this.currentCategoryIndex];
        const q = cat && cat.questions[this.currentQuestionIndex];
        if (q && this.questionInTaskScope(cat, q)) return;
        const first = this.scopedQuestionPositions()[0];
        if (!first) return;
        this.currentCategoryIndex = first.catIdx;
        this.currentQuestionIndex = first.qIdx;
    }

    historyInTaskScope(item) {
        const keys = this.taskKeySet();
        if (!keys) return true;
        const title = String((item && item.title) || '');
        const questionKey = String((item && item.questionKey) || '');
        for (let catIndex = 0; catIndex < (this.data.categories || []).length; catIndex++) {
            const cat = this.data.categories[catIndex];
            const questions = (cat && cat.questions) || [];
            for (let i = 0; i < questions.length; i++) {
                const q = questions[i];
                if (!this.questionInTaskScope(cat, q)) continue;
                if (title && (title === q.title || title === q.q)) return true;
                if (questionKey && questionKey === this.scoreKeyForQuestion(q)) return true;
            }
        }
        return false;
    }

    questionTaskKey(cat, q) {
        if (!cat || !q) return '';
        return `${cat.id}:${q.id}`;
    }

    questionInTaskScope(cat, q) {
        const keys = this.taskKeySet();
        if (!keys) return true;
        return keys.has(this.questionTaskKey(cat, q));
    }

    scopedQuestionPositions() {
        const out = [];
        (this.data.categories || []).forEach((cat, catIdx) => {
            (cat.questions || []).forEach((q, qIdx) => {
                if (this.questionInTaskScope(cat, q)) out.push({ catIdx, qIdx, cat, q });
            });
        });
        return out;
    }

    // 渲染左侧类别列表
    renderCategories(expandedIds = null) {
        const container = document.getElementById('categoryList');
        if (!expandedIds) {
            expandedIds = [];
            document.querySelectorAll('.question-list.expanded').forEach((el) => {
                if (el.id) expandedIds.push(el.id);
            });
        }
        container.innerHTML = '';

        try {
            const params = new URLSearchParams(window.location.search || '');
            if (params.get('p1') === 'complex' && params.get('kind') && params.get('id')) {
                return;
            }
        } catch (_) { /* ignore */ }

        const study = this.isStudyMode();
        const scoped = !!(this.taskKeys && this.taskKeys.length);
        if (study && !scoped) {
            const entry = document.createElement('div');
            entry.className = 'category-item complex-entry';
            entry.innerHTML = `
                <div class="category-header complex-entry-header" id="complexSentenceEntry" role="button" tabindex="0">
                    <span class="category-name">📗 复合句闯关</span>
                    <span class="category-count">专练</span>
                </div>
            `;
            container.appendChild(entry);
        }
        
        const season = (this.data.meta && this.data.meta.season) || '';
        let firstScopedCat = null;
        this.data.categories.forEach((cat, catIndex) => {
            const scopedQuestions = cat.questions.filter((q) => this.questionInTaskScope(cat, q));
            if (!scopedQuestions.length) return;
            if (firstScopedCat == null) firstScopedCat = catIndex;
            const catDiv = document.createElement('div');
            catDiv.className = 'category-item';
            
            const completedCount = scopedQuestions.filter(q => 
                this.usedQuestions.has(`${catIndex}-${q.id}`)
            ).length;

            let lastTopic = null;
            const qHtml = scopedQuestions.map(q => {
                let topicHead = '';
                if (q.topicEn && q.topicEn !== lastTopic) {
                    lastTopic = q.topicEn;
                    const heat = q.recentCount != null
                        ? `热度#${q.heatRank || '-'} · ${this.formatHeatCount(q.recentCount)}人`
                        : '';
                    topicHead = `
                        <div class="p1-topic-head">
                            <span class="p1-topic-name">${this.escapeHtml(q.topicZh || q.topicEn)}</span>
                            <span class="p1-topic-meta">${this.escapeHtml(q.tag || '')}${heat ? ' · ' + heat : ''}</span>
                        </div>`;
                }
                const scoreKey = this.scoreKeyForQuestion(q);
                return `
                    ${topicHead}
                    <div class="question-item ${this.usedQuestions.has(`${catIndex}-${q.id}`) ? 'completed' : ''}"
                         data-category="${catIndex}"
                         data-question="${q.id}"
                         data-score-key="${this.escapeHtml(scoreKey)}">
                        <span class="question-item-en">${this.escapeHtml(q.title)}</span>
                        ${this.bestScoreBadgeHtml(q)}
                    </div>`;
            }).join('');
            
            catDiv.innerHTML = `
                <div class="category-header" data-category="${catIndex}">
                    <span class="category-name">${this.escapeHtml(cat.name)}</span>
                    <span class="category-count">${completedCount}/${scopedQuestions.length}</span>
                </div>
                <div class="question-list" id="questions-${catIndex}">
                    ${season && catIndex === firstScopedCat ? `<div class="p1-season-note">${this.escapeHtml(season)}在考 · 同类按热度排序</div>` : ''}
                    ${qHtml}
                </div>
            `;
            
            container.appendChild(catDiv);
        });
        
        if (expandedIds && expandedIds.length) {
            expandedIds.forEach((id) => document.getElementById(id)?.classList.add('expanded'));
        } else {
            const firstList = document.getElementById(`questions-${firstScopedCat == null ? 0 : firstScopedCat}`);
            if (firstList) firstList.classList.add('expanded');
        }
    }

    isStudyMode() {
        try {
            const params = new URLSearchParams(window.location.search);
            return (params.get('mode') || 'study') !== 'test';
        } catch (_) {
            return true;
        }
    }
    
    // 绑定事件（左侧用事件委托，避免 renderCategories 后点击失效）
    bindEvents() {
        const categoryList = document.getElementById('categoryList');
        if (categoryList && !categoryList.dataset.bound) {
            categoryList.dataset.bound = '1';
            categoryList.addEventListener('click', (e) => {
                const complexEntry = e.target.closest('#complexSentenceEntry, .complex-entry-header');
                if (complexEntry) {
                    if (window.p2Practice && typeof window.p2Practice.setP1Mode === 'function') {
                        window.p2Practice.setP1Mode('complex');
                    }
                    return;
                }
                const header = e.target.closest('.category-header');
                if (header) {
                    if (window.p2Practice && typeof window.p2Practice.setP1Mode === 'function') {
                        window.p2Practice.setP1Mode('questions');
                    }
                    const catIndex = header.dataset.category;
                    if (catIndex === undefined || catIndex === '') return;
                    const list = document.getElementById(`questions-${catIndex}`);
                    if (list) list.classList.toggle('expanded');
                    return;
                }
                const item = e.target.closest('.question-item');
                if (item) {
                    if (window.p2Practice && typeof window.p2Practice.setP1Mode === 'function') {
                        window.p2Practice.setP1Mode('questions');
                    }
                    const catIndex = parseInt(item.dataset.category, 10);
                    const qId = parseInt(item.dataset.question, 10);
                    this.selectQuestion(catIndex, qId);
                }
            });
        }
        
        // 模式切换
        document.getElementById('modeToggle')?.addEventListener('click', () => {
            this.toggleMode();
        });
        
        // 数据面板
        document.getElementById('showDataBtn')?.addEventListener('click', () => {
            document.getElementById('dataPanel').style.display = 'flex';
        });
        
        document.getElementById('closePanel')?.addEventListener('click', () => {
            document.getElementById('dataPanel').style.display = 'none';
        });

        const openHistoryFromEvent = (e) => {
            const item = e.target.closest('[data-history-id]');
            if (!item) return;
            if (e.type === 'keydown' && e.key !== 'Enter' && e.key !== ' ') return;
            if (e.type === 'keydown') e.preventDefault();
            this.openHistoryDetail(item.getAttribute('data-history-id'));
        };
        document.getElementById('historyList')?.addEventListener('click', openHistoryFromEvent);
        document.getElementById('historyList')?.addEventListener('keydown', openHistoryFromEvent);
        
        // 开始练习
        document.getElementById('startRecordBtn')?.addEventListener('click', () => {
            this.toggleRecording();
        });
        
        // 下一题
        document.getElementById('nextQuestionBtn')?.addEventListener('click', () => {
            this.nextQuestion();
        });
        
        // AI 评分
        document.getElementById('aiEvaluateBtn')?.addEventListener('click', () => {
            this.evaluateWithAI();
        });

        // 听题目
        document.getElementById('speakQuestionBtn')?.addEventListener('click', () => {
            this.toggleSpeakQuestion();
        });

        this.bindSampleAnswerGuards();
    }

    bindSampleAnswerGuards() {
        const box = document.getElementById('p1SampleBox');
        if (!box || box.dataset.copyGuard === '1') return;
        box.dataset.copyGuard = '1';
        const block = (e) => {
            e.preventDefault();
            return false;
        };
        ['copy', 'cut', 'contextmenu', 'dragstart'].forEach((evt) => {
            box.addEventListener(evt, block);
        });
        box.addEventListener('toggle', () => {
            // 录音中不允许展开参考答案
            if (this.isRecording && box.open) {
                box.open = false;
            }
        });
    }

    collapseSampleAnswer({ lockWhileRecording = false } = {}) {
        const box = document.getElementById('p1SampleBox');
        if (!box) return;
        box.open = false;
        if (lockWhileRecording) {
            box.classList.add('is-recording-locked');
        }
    }

    unlockSampleAnswer() {
        const box = document.getElementById('p1SampleBox');
        if (!box) return;
        box.classList.remove('is-recording-locked');
    }
    
    currentQuestionKey(catIndex = this.currentCategoryIndex, qIndex = this.currentQuestionIndex) {
        const cat = this.data.categories[catIndex];
        const q = cat && cat.questions[qIndex];
        if (!cat || !q) return null;
        return `${catIndex}-${q.id}`;
    }

    /** Stable key for best-score history (survives sidebar reorder). */
    scoreKeyForQuestion(q) {
        const raw = String((q && (q.q || q.title)) || '').toLowerCase();
        return raw.replace(/[^a-z0-9]+/g, '') || '';
    }

    formatBestScore(score) {
        const n = Number(score);
        if (!n || isNaN(n)) return '';
        return (Math.round(n * 2) / 2).toFixed(1);
    }

    getBestScoreForQuestion(q) {
        const key = this.scoreKeyForQuestion(q);
        if (!key) return null;
        const n = Number(this.bestScores[key]);
        return (!n || isNaN(n)) ? null : n;
    }

    recordBestScore(q, overall, part = 'p1') {
        const key = this.scoreKeyForQuestion(q);
        const n = Number(overall);
        if (!key || !n || isNaN(n)) return false;
        const prev = Number(this.bestScores[key]);
        const qText = (q && (q.q || q.title)) || '';
        // 先更新内存侧栏；真正落库走服务端
        if (!prev || isNaN(prev) || n > prev) {
            this.bestScores[key] = n;
            this.refreshSidebarBestScore(key);
        }
        this.persistBestScoreToServer(qText, n, part);
        return true;
    }

    async persistBestScoreToServer(questionText, overall, part = 'p1') {
        const qText = String(questionText || '').trim();
        const n = Number(overall);
        if (!qText || !n || isNaN(n)) return;
        try {
            const res = await fetch('/api/student/speaking-best-scores', {
                method: 'POST',
                credentials: 'include',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question: qText, score: n, part: part || 'p1' })
            });
            if (!res.ok) return;
            const payload = await res.json();
            const row = payload && payload.data;
            if (!row) return;
            const key = row.question_key || this.scoreKeyForQuestion({ q: qText });
            const best = Number(row.best_score);
            if (key && best && !isNaN(best)) {
                this.bestScores[key] = best;
                this.refreshSidebarBestScore(key);
            }
        } catch (_) {
            // 未登录时无法落库；侧栏仅显示本次会话内存分
        }
    }

    bestScoreBadgeHtml(q) {
        const best = this.getBestScoreForQuestion(q);
        if (best == null) return '';
        return `<span class="p1-best-score" title="历史最高分（账号记录）">Band ${this.escapeHtml(this.formatBestScore(best))}</span>`;
    }

    refreshSidebarBestScore(scoreKey) {
        if (!scoreKey) return;
        const score = Number(this.bestScores[scoreKey]);
        if (!score || isNaN(score)) return;
        const label = this.formatBestScore(score);
        document.querySelectorAll(`.question-item[data-score-key="${scoreKey}"]`).forEach((item) => {
            let badge = item.querySelector('.p1-best-score');
            if (!badge) {
                badge = document.createElement('span');
                badge.className = 'p1-best-score';
                badge.title = '历史最高分（账号记录）';
                item.appendChild(badge);
            }
            badge.textContent = `Band ${label}`;
        });
    }

    async loadBestScoresFromServer() {
        try {
            const res = await fetch('/api/student/speaking-best-scores', { credentials: 'include' });
            if (!res.ok) return;
            const payload = await res.json();
            const scores = (payload && payload.data && payload.data.scores) || {};
            this.bestScores = Object.create(null);
            Object.keys(scores).forEach((k) => {
                const n = Number(scores[k]);
                if (k && n && !isNaN(n)) this.bestScores[k] = n;
            });
            this.renderCategories();
            this.updateActiveQuestion();
        } catch (_) {
            // 未登录时侧栏不显示历史最高分
        }
    }

    setPracticeButtonMode(mode) {
        const btn = document.getElementById('startRecordBtn');
        if (!btn) return;
        if (mode === 'recording') {
            btn.innerHTML = '<span>⏹️</span> 停止';
            btn.style.background = '#ef4444';
            return;
        }
        btn.style.background = '';
        if (mode === 'again') {
            btn.innerHTML = '<span>🎙️</span> 再练一次';
        } else {
            btn.innerHTML = '<span>🎙️</span> 开始练习';
        }
    }

    // 把当前页上的练习结果写入缓存（切换题目前调用）
    persistLoadedQuestionSession() {
        const key = this._loadedQuestionKey;
        if (!key || this.isRecording) return;
        const transcript = String(this.transcript || '').trim();
        const aiHtml = (document.getElementById('resultContent')?.innerHTML || '').trim();
        const feedbackText = (document.getElementById('feedbackContent')?.textContent || '').trim();
        if (!transcript && !aiHtml && !feedbackText) return;

        const usedChips = Array.from(document.querySelectorAll('.word-chip.used'))
            .map(el => (el.getAttribute('data-word') || el.textContent || '').trim())
            .filter(Boolean);
        const aiResultEl = document.getElementById('aiResult');
        const feedbackEl = document.getElementById('feedbackArea');
        const statusEl = document.getElementById('recordingStatus');
        this.questionSessions[key] = {
            transcript,
            lastAsrResult: this.lastAsrResult,
            lastRecordingDurationS: this.lastRecordingDurationS || 0,
            recordingBlob: this.recordingBlob
                || (this.questionSessions[key] && this.questionSessions[key].recordingBlob)
                || null,
            usedChips,
            feedbackText,
            feedbackVisible: !!(feedbackEl && feedbackEl.style.display !== 'none' && feedbackText),
            aiHtml,
            aiVisible: !!(aiResultEl && aiResultEl.style.display !== 'none' && aiHtml),
            statusVisible: !!(statusEl && statusEl.style.display !== 'none' && transcript),
            statusText: document.getElementById('statusIndicator')?.textContent || '✅ 识别完成',
            aiEvaluateEnabled: transcript.length > 5
        };
    }

    applyQuestionSession(session) {
        if (!session) return;
        this.transcript = session.transcript || '';
        this.currentInterim = '';
        this.lastAsrResult = session.lastAsrResult || null;
        this.lastRecordingDurationS = session.lastRecordingDurationS || 0;
        this.recordingBlob = session.recordingBlob || null;

        const chipSet = new Set((session.usedChips || []).map(x => String(x).toLowerCase()));
        document.querySelectorAll('.word-chip').forEach(chip => {
            const word = (chip.getAttribute('data-word') || chip.textContent || '').trim();
            chip.classList.toggle('used', chipSet.has(word.toLowerCase()));
        });
        if (this.transcript) this.syncWordChipsWithTranscript(this.transcript);

        const statusEl = document.getElementById('recordingStatus');
        const statusInd = document.getElementById('statusIndicator');
        const preview = document.getElementById('transcriptPreview');
        if (statusEl) {
            statusEl.style.display = (session.statusVisible || !!this.transcript) ? 'block' : 'none';
        }
        if (statusInd) statusInd.textContent = session.statusText || (this.transcript ? '✅ 识别完成' : '');
        if (preview) preview.textContent = this.transcript || '';

        const aiBtn = document.getElementById('aiEvaluateBtn');
        if (aiBtn) aiBtn.disabled = !(session.aiEvaluateEnabled || this.transcript.length > 5);

        if (session.feedbackVisible || this.transcript) {
            this.showFeedback();
        } else {
            const feedbackArea = document.getElementById('feedbackArea');
            if (feedbackArea) feedbackArea.style.display = 'none';
        }

        const aiResult = document.getElementById('aiResult');
        const loadingDiv = document.getElementById('aiLoading');
        const contentDiv = document.getElementById('resultContent');
        if (aiResult && contentDiv) {
            if (session.aiHtml) {
                contentDiv.innerHTML = session.aiHtml;
                aiResult.style.display = 'block';
                if (loadingDiv) loadingDiv.style.display = 'none';
            } else {
                contentDiv.innerHTML = '';
                aiResult.style.display = 'none';
            }
        }

        this.setPracticeButtonMode(this.transcript || session.aiHtml ? 'again' : 'start');
    }

    resetPracticeUiForFreshQuestion() {
        this.transcript = '';
        this.currentInterim = '';
        this.lastAsrResult = null;
        this.lastRecordingDurationS = 0;
        this.recordingBlob = null;
        this.setPracticeButtonMode('start');
        const aiBtn = document.getElementById('aiEvaluateBtn');
        if (aiBtn) aiBtn.disabled = true;
        const feedbackArea = document.getElementById('feedbackArea');
        if (feedbackArea) feedbackArea.style.display = 'none';
        const aiResult = document.getElementById('aiResult');
        if (aiResult) aiResult.style.display = 'none';
        const contentDiv = document.getElementById('resultContent');
        if (contentDiv) contentDiv.innerHTML = '';
        const statusEl = document.getElementById('recordingStatus');
        if (statusEl) statusEl.style.display = 'none';
        const preview = document.getElementById('transcriptPreview');
        if (preview) preview.textContent = '';
    }

    // 选择题目
    selectQuestion(catIndex, qId) {
        const cat = this.data.categories[catIndex];
        if (!cat) return;
        const qIndex = cat.questions.findIndex(q => Number(q.id) === Number(qId));
        if (qIndex < 0) return;
        if (!this.questionInTaskScope(cat, cat.questions[qIndex])) return;

        if (this.isRecording) this.stopRecording();
        
        this.currentCategoryIndex = catIndex;
        this.currentQuestionIndex = qIndex;
        
        this.renderQuestion();
        this.updateActiveQuestion();
        this.setMobilePracticeLayout(true);
        this.scrollPracticeIntoViewOnMobile();
    }

    setupEmbeddedLayout() {
        try {
            if (window.parent !== window) {
                document.documentElement.classList.add('is-embedded');
            }
            if (window.matchMedia('(max-width: 768px)').matches) {
                document.documentElement.classList.add('is-mobile');
            }
        } catch (_) {}
    }

    bindMobileQuestionNav() {
        const btn = document.getElementById('mobileQuestionListBtn');
        if (!btn) return;
        btn.addEventListener('click', () => {
            if (document.documentElement.classList.contains('p1-complex-active')) {
                if (window.p2Practice && typeof window.p2Practice.setP1Mode === 'function') {
                    window.p2Practice.setP1Mode('questions');
                }
                document.documentElement.classList.remove('mobile-practice-active');
                document.documentElement.classList.add('mobile-show-sidebar');
                return;
            }
            document.documentElement.classList.remove('mobile-practice-active');
            document.documentElement.classList.add('mobile-show-sidebar');
            const list = document.getElementById('categoryList');
            if (list) list.scrollTop = 0;
        });
    }

    setMobilePracticeLayout(active) {
        if (!window.matchMedia('(max-width: 768px)').matches) return;
        document.documentElement.classList.toggle('mobile-practice-active', !!active);
        if (active) {
            document.documentElement.classList.remove('mobile-show-sidebar');
        }
    }

    scrollPracticeIntoViewOnMobile() {
        if (!window.matchMedia('(max-width: 768px)').matches) return;
        const area = document.getElementById('practiceArea');
        if (!area) return;
        requestAnimationFrame(() => {
            try {
                area.scrollIntoView({ behavior: 'smooth', block: 'start' });
            } catch (_) {
                area.scrollIntoView(true);
            }
        });
    }
    
    materialChoiceKey(q) {
        // Prefer stable per-question key so switching one Q doesn't silently affect another
        const qid = q && (q.id != null ? String(q.id) : '');
        const topic = (q && q.topicEn) || '';
        const text = (q && (q.q || q.title)) || '';
        return `p1mat:${topic}::${qid || text}`;
    }

    activeKitIdForQuestion(q) {
        const ids = (q && q.kitIds) || [];
        const key = this.materialChoiceKey(q);
        const chosen = this.topicKitChoice[key] || (q && q.kitId) || ids[0];
        if (chosen && ids.length && !ids.includes(chosen)) return ids[0];
        return chosen || '';
    }

    /** Overlay kitVariants onto a question for display (does not mutate source data). */
    viewQuestionWithKit(q) {
        if (!q) return q;
        const kitId = this.activeKitIdForQuestion(q);
        const variant = q.kitVariants && kitId ? q.kitVariants[kitId] : null;
        if (!variant) {
            return Object.assign({}, q, { kitId: kitId || q.kitId });
        }
        const tipBase = (q.tip || '').split('】')[0];
        const tipPrefix = tipBase && (q.tip || '').includes('】') ? `${tipBase}】` : '';
        // Preview style: heat prefix + this kit's clear logic only
        const nextTip = variant.logic ? `${tipPrefix}${variant.logic}` : q.tip;
        return Object.assign({}, q, {
            kitId,
            words: variant.words || q.words,
            sample: variant.sample || q.sample,
            sampleZh: variant.sampleZh || q.sampleZh || '',
            frames: variant.frames || q.frames,
            frameVariant: variant.frameVariant != null ? variant.frameVariant : q.frameVariant,
            logic: variant.logic || q.logic,
            tip: nextTip || q.tip,
            material: variant.material || q.material,
            kitHint: variant.kitHint || q.kitHint,
            kitNameZh: variant.kitNameZh || q.kitNameZh,
            kitSummary: variant.kitSummary || q.kitSummary,
            kitSlice: variant.kitSlice || q.kitSlice,
            kitRest: variant.kitRest || q.kitRest,
        });
    }

    renderP1KitSwitcher(q) {
        const box = document.getElementById('p1KitSwitcher');
        if (!box) return;
        const ids = (q && q.kitIds) || [];
        if (ids.length < 2) {
            box.style.display = 'none';
            box.innerHTML = '';
            return;
        }
        const active = this.activeKitIdForQuestion(q);
        const catalog = (typeof P1_KITS_DATA !== 'undefined' && P1_KITS_DATA.kits) || [];
        const nameOf = (id) => {
            const v = q.kitVariants && q.kitVariants[id];
            if (v && v.kitNameZh) return v.kitNameZh;
            const hit = catalog.find((k) => k.id === id);
            return (hit && hit.nameZh) || id;
        };
        const summaryOf = (id) => {
            const v = q.kitVariants && q.kitVariants[id];
            if (v && v.kitSummary) return v.kitSummary;
            const hit = catalog.find((k) => k.id === id);
            return (hit && hit.summary) || '';
        };
        box.style.display = 'block';
        box.innerHTML = `
            <div class="p1-kit-label">本题可用素材（点选后下方词卡与示范会跟着变）</div>
            <div class="p2-mat-switch" role="group" aria-label="选择生活素材">
                ${ids.map((id) => {
                    const activeCls = id === active ? ' active' : '';
                    return `<button type="button" class="p2-mat-opt${activeCls}" data-p1-kit="${this.escapeHtml(id)}" title="${this.escapeHtml(summaryOf(id))}">${this.escapeHtml(nameOf(id))}</button>`;
                }).join('')}
            </div>
            <div class="p1-kit-hint">${this.escapeHtml(q.kitHint || q.kitSummary || '')}</div>
        `;
        box.querySelectorAll('[data-p1-kit]').forEach((btn) => {
            btn.addEventListener('click', () => {
                const kid = btn.getAttribute('data-p1-kit');
                if (!kid || kid === active) return;
                this.topicKitChoice[this.materialChoiceKey(q)] = kid;
                this.renderQuestion();
            });
        });
    }

    // 渲染当前题目
    renderQuestion() {
        const cat = this.data.categories[this.currentCategoryIndex];
        const raw = cat && cat.questions[this.currentQuestionIndex];
        if (!cat || !raw) return;
        const q = this.viewQuestionWithKit(raw);

        // 切换前先保存上一题结果
        this.persistLoadedQuestionSession();
        
        document.getElementById('emptyState').style.display = 'none';
        document.getElementById('practiceCard').style.display = 'block';
        document.getElementById('aiSection').style.display = 'block';
        
        const heatBits = [];
        if (q.topicZh || q.topicEn) heatBits.push(q.topicZh || q.topicEn);
        if (q.tag) heatBits.push(q.tag);
        if (q.heatRank != null) heatBits.push(`热度#${q.heatRank}`);
        if (q.recentCount != null) heatBits.push(`近${this.formatHeatCount(q.recentCount)}人考过`);
        if (q.kitNameZh) heatBits.push(q.kitNameZh);
        document.getElementById('currentCategory').textContent =
            heatBits.length ? `${cat.name} · ${heatBits.join(' · ')}` : cat.name;
        // 只保留大字题目（完整题干）
        document.getElementById('currentTitle').textContent = q.q || q.title;
        this.stopSpeakQuestion();

        const tipBox = document.getElementById('p1TipBanner');
        if (tipBox) {
            const tipText = q.tip || q.logic || '';
            if (tipText) {
                tipBox.style.display = '';
                tipBox.innerHTML = `<strong>答题思路</strong><span>${this.escapeHtml(tipText)}</span>`;
            } else {
                tipBox.style.display = 'none';
                tipBox.innerHTML = '';
            }
        }

        this.renderP1KitSwitcher(q);
        
        // 渲染步骤
        const stepsContainer = document.getElementById('stepsContainer');
        stepsContainer.innerHTML = '';
        
        cat.steps.forEach((step, stepIndex) => {
            const words = (q.words && q.words[step]) || [];
            const frame = this.getComplexFrame(cat, stepIndex, q);
            const stepDiv = document.createElement('div');
            stepDiv.className = 'step-item';
            let frameHtml = '';
            if (frame) {
                // 第2–4步：三个复合句框架并列（primary + alts）
                const allFrames = [
                    { name: frame.name || '', pattern: frame.pattern || '', tip: frame.tip || '' },
                    ...((Array.isArray(frame.alts) ? frame.alts : []).map((alt) => ({
                        name: alt.name || '',
                        pattern: alt.pattern || '',
                        tip: alt.tip || '',
                    }))),
                ].filter((f) => f.pattern).slice(0, 3);
                while (allFrames.length < 3 && frame.pattern) {
                    allFrames.push({
                        name: frame.name || '',
                        pattern: frame.pattern || '',
                        tip: frame.tip || '',
                    });
                }
                frameHtml = `
                <div class="complex-frame">
                    <div class="complex-frame-label">复合句框架（任选其一）</div>
                    ${allFrames.map((f, i) => `
                        <div class="complex-frame-alt">
                            <span class="complex-frame-alt-tag">句型${i + 1}</span>
                            <span class="complex-frame-alt-name">${this.escapeHtml(f.name)}</span>
                            <div class="complex-frame-pattern">${this.escapeHtml(f.pattern)}</div>
                            ${f.tip ? `<div class="complex-frame-tip">${this.escapeHtml(f.tip)}</div>` : ''}
                        </div>
                    `).join('')}
                </div>`;
            }
            stepDiv.innerHTML = `
                <div class="step-header">
                    <div class="step-number">${stepIndex + 1}</div>
                    <div class="step-title">${this.escapeHtml(step)}</div>
                </div>
                <div class="step-words">
                    ${words.map(w => `
                        <span class="word-chip" data-word="${this.escapeHtml(w)}">${this.escapeHtml(w)}</span>
                    `).join('') || '<span class="tip-empty">本题此步暂无线索词块</span>'}
                </div>
                ${frameHtml}
            `;
            stepsContainer.appendChild(stepDiv);
        });
        
        // 绑定词块点击
        stepsContainer.querySelectorAll('.word-chip').forEach(chip => {
            chip.addEventListener('click', (e) => {
                e.currentTarget.classList.toggle('used');
            });
        });

        const sampleBox = document.getElementById('p1SampleBox');
        const sampleText = document.getElementById('p1SampleText');
        const sampleZh = document.getElementById('p1SampleZh');
        if (sampleBox && sampleText) {
            if (q.sample) {
                sampleBox.style.display = '';
                sampleText.textContent = q.sample;
                if (sampleZh) {
                    sampleZh.textContent = q.sampleZh || '';
                    sampleZh.style.display = q.sampleZh ? '' : 'none';
                }
                sampleBox.open = false;
                sampleBox.classList.remove('is-recording-locked');
            } else {
                sampleBox.style.display = 'none';
                sampleText.textContent = '';
                if (sampleZh) {
                    sampleZh.textContent = '';
                    sampleZh.style.display = 'none';
                }
                sampleBox.open = false;
                sampleBox.classList.remove('is-recording-locked');
            }
        }

        const key = this.currentQuestionKey();
        this._loadedQuestionKey = key;
        this.isRecording = false;

        const cached = key ? this.questionSessions[key] : null;
        if (cached && (cached.transcript || cached.aiHtml)) {
            this.applyQuestionSession(cached);
        } else {
            this.resetPracticeUiForFreshQuestion();
        }
    }

    getComplexFrame(cat, stepIndex, q) {
        // 第2–4步（index 1–3）挂《口语复合句专练》对应句型；第1步正面回答用简单句
        if (stepIndex < 1 || stepIndex > 3) return null;
        const qFrames = q && q.frames;
        if (qFrames && qFrames[String(stepIndex)]) return qFrames[String(stepIndex)];
        const byId = COMPLEX_FRAMES_BY_CAT[cat && cat.id];
        if (byId && byId[stepIndex]) return byId[stepIndex];
        // 兜底：通用三句（句型4 / 6 / 1B）
        const fallback = {
            1: {
                name: '句型4 which / 句型3 since',
                pattern: 'I ______, which ______. / Since ______, I ______.',
                tip: '第2步：延伸举例或原因'
            },
            2: {
                name: '句型6 Whenever / As long as',
                pattern: 'Whenever / As long as I ______, I ______.',
                tip: '第3步：时间或条件状语从句'
            },
            3: {
                name: '句型1B I find it + adj. + to do',
                pattern: 'I find it ______ to ______.',
                tip: '第4步：形式宾语收束感受'
            }
        };
        return fallback[stepIndex] || null;
    }
    
    // 更新题目高亮
    updateActiveQuestion() {
        document.querySelectorAll('.question-item').forEach(item => {
            item.classList.remove('active');
        });
        
        const currentQ = this.data.categories[this.currentCategoryIndex].questions[this.currentQuestionIndex];
        const activeItem = document.querySelector(
            `.question-item[data-category="${this.currentCategoryIndex}"][data-question="${currentQ.id}"]`
        );
        if (activeItem) activeItem.classList.add('active');
    }
    
    // 切换顺序/随机模式
    toggleMode() {
        this.mode = this.mode === 'sequential' ? 'random' : 'sequential';
        const icon = document.getElementById('modeIcon');
        const text = document.getElementById('modeText');
        
        if (this.mode === 'random') {
            icon.textContent = '🎲';
            text.textContent = '随机模式';
        } else {
            icon.textContent = '📋';
            text.textContent = '顺序模式';
        }
    }
    
    // 下一题
    nextQuestion() {
        if (this.isRecording) this.stopRecording();
        // 若本题已录音则已计入；未录音点下一题不计入已练
        this.saveToStorage();
        this.updateProgress();
        this.renderCategories();
        
        const scoped = this.scopedQuestionPositions();
        if (this.mode === 'sequential') {
            if (scoped.length) {
                const cur = scoped.findIndex((p) =>
                    p.catIdx === this.currentCategoryIndex && p.qIdx === this.currentQuestionIndex
                );
                const nextIdx = cur < 0 ? 0 : cur + 1;
                if (nextIdx >= scoped.length) {
                    alert(this.taskKeys && this.taskKeys.length
                        ? '本单元题目已练完一遍，可以切换随机模式复习了！'
                        : '恭喜！已完成所有题目一遍，可以切换随机模式复习了！');
                }
                const next = scoped[nextIdx % scoped.length];
                this.currentCategoryIndex = next.catIdx;
                this.currentQuestionIndex = next.qIdx;
            } else {
                this.currentQuestionIndex++;
                if (this.currentQuestionIndex >= this.data.categories[this.currentCategoryIndex].questions.length) {
                    this.currentQuestionIndex = 0;
                    this.currentCategoryIndex++;
                    if (this.currentCategoryIndex >= this.data.categories.length) {
                        this.currentCategoryIndex = 0;
                        alert('恭喜！已完成所有题目一遍，可以切换随机模式复习了！');
                    }
                }
            }
        } else {
            const unused = scoped.filter((p) => !this.usedQuestions.has(`${p.catIdx}-${p.q.id}`));
            const pool = unused.length ? unused : scoped;
            if (pool.length) {
                const randomPick = pool[Math.floor(Math.random() * pool.length)];
                this.currentCategoryIndex = randomPick.catIdx;
                this.currentQuestionIndex = randomPick.qIdx;
            }
        }
        
        this.renderQuestion();
        this.updateActiveQuestion();
    }

    // —— 题目朗读：优先本地英音；处理 cancel 竞态 / Online 音失败 / 假启动 ——
    warmupVoices() {
        if (!window.speechSynthesis) return;
        const pick = () => {
            this._preferredVoice =
                this.pickNaturalVoice({ localOnly: true }) || this.pickNaturalVoice();
        };
        pick();
        if (typeof speechSynthesis.addEventListener === 'function') {
            speechSynthesis.addEventListener('voiceschanged', pick);
        } else {
            speechSynthesis.onvoiceschanged = pick;
        }
        try { speechSynthesis.getVoices(); } catch (_) {}
        // 部分浏览器首次 getVoices 为空，稍后重试
        setTimeout(pick, 250);
        setTimeout(pick, 1000);
    }

    pickNaturalVoice(options = {}) {
        if (!window.speechSynthesis) return null;
        const localOnly = !!options.localOnly;
        let voices = [];
        try { voices = speechSynthesis.getVoices() || []; } catch (_) { voices = []; }
        if (!voices.length) return null;

        const score = (v) => {
            const name = (v.name || '').toLowerCase();
            const lang = (v.lang || '').toLowerCase();
            let s = 0;
            if (lang.startsWith('en-gb')) s += 40;
            else if (lang.startsWith('en-us')) s += 28;
            else if (lang.startsWith('en')) s += 12;
            else return -100;

            const isRemote = v.localService === false;
            if (localOnly && isRemote) return -100;

            // 本地自然音最稳；Online Natural 国内易失败，默认大幅降权
            if (/natural|neural/.test(name) && !isRemote) s += 60;
            else if (/online/.test(name) && !localOnly) s += 8;
            else if (/natural|neural/.test(name) && !localOnly) s += 10;
            if (/sonia|libby|aria|jenny|guy|ryan|hazel|susan|george|google uk|google us|emma|michelle|catherine/.test(name)) s += 18;
            if (/microsoft david|microsoft zira|microsoft mark|espeak|compact/.test(name)) s -= 45;
            if (!isRemote) s += 20;
            return s;
        };

        return voices
            .map(v => ({ v, s: score(v) }))
            .filter(x => x.s > 0)
            .sort((a, b) => b.s - a.s)[0]?.v || null;
    }

    setSpeakButtonPlaying(playing) {
        const btn = document.getElementById('speakQuestionBtn');
        if (!btn) return;
        btn.classList.toggle('playing', !!playing);
        const label = btn.querySelector('.speak-label');
        if (label) label.textContent = playing ? '停止' : '听题目';
        const icon = btn.querySelector('.speak-icon');
        if (icon) icon.textContent = playing ? '⏹' : '🔊';
    }

    _clearTtsTimers() {
        if (this._ttsSpeakTimer) {
            clearTimeout(this._ttsSpeakTimer);
            this._ttsSpeakTimer = null;
        }
        if (this._ttsWatchdog) {
            clearTimeout(this._ttsWatchdog);
            this._ttsWatchdog = null;
        }
    }

    stopSpeakQuestion() {
        this._ttsUserStop = true;
        this._clearTtsTimers();
        this._ttsToken = (this._ttsToken || 0) + 1;
        this._ttsStarted = false;
        if (window.speechSynthesis) {
            try { speechSynthesis.cancel(); } catch (_) {}
        }
        this._ttsUtterance = null;
        if (this._ttsAudio) {
            try {
                this._ttsAudio.onerror = null;
                this._ttsAudio.onended = null;
                this._ttsAudio.pause();
                this._ttsAudio.src = '';
            } catch (_) {}
            this._ttsAudio = null;
        }
        this.setSpeakButtonPlaying(false);
    }

    toggleSpeakQuestion() {
        const btn = document.getElementById('speakQuestionBtn');
        if (btn && btn.classList.contains('playing')) {
            this.stopSpeakQuestion();
            return;
        }
        this.speakCurrentQuestion();
    }

    getPrebuiltAudioUrl(cat, q) {
        if (!cat || !q) return '';
        const manifest = (typeof P1_AUDIO_MANIFEST !== 'undefined' && P1_AUDIO_MANIFEST) || {};
        // 只按题面 textKey 取音频；题库重排后 id 路径会错配，不能回退到 id/文件名
        const text = String(q.q || q.title || '').toLowerCase()
            .replace(/[\u2018\u2019\u201A\uFF07]/g, "'");
        const textKey = 'q:' + text.replace(/[^a-z0-9]+/g, '');
        const rel = manifest[textKey];
        if (!rel) return '';
        // 相对当前模块页面路径，兼容主站 iframe
        try {
            return new URL(rel, window.location.href).href;
        } catch (_) {
            return rel;
        }
    }

    speakCurrentQuestion() {
        const cat = this.data.categories[this.currentCategoryIndex];
        const q = cat && cat.questions[this.currentQuestionIndex];
        const text = (q && q.q || '').trim();
        if (!text) return;

        // 先停旧播，再开新 token（避免 cancel 竞态吞掉新 utterance）
        this.stopSpeakQuestion();
        this._ttsUserStop = false;
        this._ttsStarted = false;
        const token = this._ttsToken;

        // 优先播放预生成的神经英音（流畅、稳定）
        const prebuilt = this.getPrebuiltAudioUrl(cat, q);
        if (prebuilt) {
            this._playPrebuiltAudio(prebuilt, text, token);
            return;
        }

        this._speakWithBrowserFallback(text, token);
    }

    _playPrebuiltAudio(url, text, token) {
        if (token !== this._ttsToken) return;
        const audio = new Audio();
        audio.preload = 'auto';
        this._ttsAudio = audio;
        this.setSpeakButtonPlaying(true);

        let settled = false;
        const failToBrowser = () => {
            if (settled || token !== this._ttsToken || this._ttsUserStop) return;
            settled = true;
            this._ttsAudio = null;
            this._speakWithBrowserFallback(text, token);
        };

        audio.onended = () => {
            if (token !== this._ttsToken) return;
            this.setSpeakButtonPlaying(false);
        };
        audio.onerror = () => failToBrowser();
        audio.onloadedmetadata = () => {
            if (token !== this._ttsToken) return;
            if (!isFinite(audio.duration) || audio.duration === 0) failToBrowser();
        };
        audio.src = url;
        audio.play().then(() => {
            this._ttsStarted = true;
        }).catch(() => failToBrowser());
    }

    _speakWithBrowserFallback(text, token) {
        if (token !== this._ttsToken) return;
        if (!window.speechSynthesis) {
            this.speakViaNetworkFallback(text, token);
            return;
        }
        // cancel 后立刻 speak：Edge/Chrome 常会空失败或误报 canceled
        this._ttsSpeakTimer = setTimeout(() => {
            if (token !== this._ttsToken) return;
            const voice =
                this.pickNaturalVoice({ localOnly: true }) ||
                this._preferredVoice ||
                this.pickNaturalVoice();
            this._speakWithVoice(text, token, voice, false);
        }, 180);
    }

    _clearWatchdog() {
        if (this._ttsWatchdog) {
            clearTimeout(this._ttsWatchdog);
            this._ttsWatchdog = null;
        }
    }

    _speakWithVoice(text, token, voice, isRetry) {
        if (token !== this._ttsToken) return;
        if (!window.speechSynthesis) {
            this.speakViaNetworkFallback(text, token);
            return;
        }

        this._clearWatchdog();
        this._ttsStarted = false;
        let failingOver = false;

        // 引擎卡在 paused 时先 resume；仍卡住再清
        try {
            if (speechSynthesis.paused) speechSynthesis.resume();
        } catch (_) {}

        const utter = new SpeechSynthesisUtterance(text);
        utter.lang = (voice && voice.lang) || 'en-GB';
        if (voice) {
            try { utter.voice = voice; } catch (_) {}
        }
        utter.rate = 1.0;
        utter.pitch = 1.02;
        utter.volume = 1;

        const failOver = (forceNetwork) => {
            if (token !== this._ttsToken || this._ttsUserStop || failingOver) return;
            failingOver = true;
            this._clearWatchdog();
            try { speechSynthesis.cancel(); } catch (_) {}
            if (!forceNetwork && !isRetry) {
                const localVoice = this.pickNaturalVoice({ localOnly: true });
                if (localVoice && (!voice || localVoice.name !== voice.name || voice.localService === false)) {
                    this._ttsSpeakTimer = setTimeout(() => {
                        if (token !== this._ttsToken) return;
                        this._speakWithVoice(text, token, localVoice, true);
                    }, 220);
                    return;
                }
            }
            this.speakViaNetworkFallback(text, token);
        };

        utter.onstart = () => {
            if (token !== this._ttsToken) return;
            this._ttsStarted = true;
            this._clearWatchdog();
            this.setSpeakButtonPlaying(true);
        };
        utter.onend = () => {
            if (token !== this._ttsToken) return;
            this._clearWatchdog();
            this.setSpeakButtonPlaying(false);
        };
        utter.onerror = (e) => {
            if (token !== this._ttsToken) return;
            const err = (e && e.error) || '';

            // 用户主动停止
            if (this._ttsUserStop) {
                this._clearWatchdog();
                this.setSpeakButtonPlaying(false);
                return;
            }

            // cancel 后立刻 speak 的假错误：尚未真正开始 → 重试本地音
            if ((err === 'canceled' || err === 'interrupted') && !this._ttsStarted) {
                failOver(false);
                return;
            }
            if (err === 'canceled' || err === 'interrupted') {
                this._clearWatchdog();
                this.setSpeakButtonPlaying(false);
                return;
            }

            // network / synthesis / not-allowed 等
            failOver(err === 'not-allowed');
        };

        this._ttsUtterance = utter;
        this.setSpeakButtonPlaying(true);

        // 若一直不 onstart，判定假启动
        this._ttsWatchdog = setTimeout(() => {
            if (token !== this._ttsToken || this._ttsUserStop) return;
            if (this._ttsStarted) return;
            try { speechSynthesis.cancel(); } catch (_) {}
            failOver(false);
        }, 900);

        const doSpeak = () => {
            if (token !== this._ttsToken) return;
            try {
                speechSynthesis.speak(utter);
                // Chrome/Edge 偶发 stuck paused
                this._ttsSpeakTimer = setTimeout(() => {
                    if (token !== this._ttsToken) return;
                    if (speechSynthesis.speaking && speechSynthesis.paused) {
                        try { speechSynthesis.resume(); } catch (_) {}
                    }
                }, 280);
            } catch (_) {
                failOver(true);
            }
        };

        // 若上面刚 cancel，再留一点空隙
        this._ttsSpeakTimer = setTimeout(doSpeak, isRetry ? 200 : 40);
    }

    // 网络兜底：有道英音 → Google TTS（按句切分，避免超长 URL）
    speakViaNetworkFallback(text, token) {
        if (token != null && token !== this._ttsToken) return;
        if (window.speechSynthesis) {
            try { speechSynthesis.cancel(); } catch (_) {}
        }
        const chunks = this._splitSpeakChunks(text);
        this._playAudioQueue(chunks, 0, token != null ? token : this._ttsToken);
    }

    _splitSpeakChunks(text) {
        const maxLen = 160;
        const parts = text.split(/(?<=[.?!;:])\s+/).map(s => s.trim()).filter(Boolean);
        const chunks = [];
        let buf = '';
        for (const p of parts) {
            if ((buf + ' ' + p).trim().length <= maxLen) {
                buf = (buf + ' ' + p).trim();
            } else {
                if (buf) chunks.push(buf);
                if (p.length <= maxLen) buf = p;
                else {
                    for (let i = 0; i < p.length; i += maxLen) chunks.push(p.slice(i, i + maxLen));
                    buf = '';
                }
            }
        }
        if (buf) chunks.push(buf);
        return chunks.length ? chunks : [text.slice(0, maxLen)];
    }

    _playAudioQueue(chunks, index, token) {
        if (token !== this._ttsToken) return;
        if (index >= chunks.length) {
            this.setSpeakButtonPlaying(false);
            return;
        }
        const chunk = chunks[index];
        const sources = [
            'https://dict.youdao.com/dictvoice?type=2&audio=' + encodeURIComponent(chunk),
            'https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=en&q=' + encodeURIComponent(chunk)
        ];
        this._tryPlaySources(sources, 0, () => {
            this._playAudioQueue(chunks, index + 1, token);
        }, () => {
            this.setSpeakButtonPlaying(false);
            if (index === 0) {
                alert('朗读失败：浏览器语音不可用，且在线朗读被拦截。请检查网络，或到系统设置里启用英语语音包。');
            }
        }, token);
    }

    _tryPlaySources(sources, i, onDone, onFail, token) {
        if (token !== this._ttsToken) return;
        if (i >= sources.length) {
            onFail();
            return;
        }
        const audio = new Audio();
        audio.preload = 'auto';
        this._ttsAudio = audio;
        this.setSpeakButtonPlaying(true);
        let settled = false;
        const next = () => {
            if (settled) return;
            settled = true;
            this._tryPlaySources(sources, i + 1, onDone, onFail, token);
        };
        audio.onended = () => {
            if (token !== this._ttsToken) return;
            onDone();
        };
        audio.onerror = () => next();
        // 有些环境 play 成功但实际 0 时长 → 当失败
        audio.onloadedmetadata = () => {
            if (token !== this._ttsToken) return;
            if (audio.duration === 0) next();
        };
        audio.src = sources[i];
        audio.play().then(() => {
            // playing
        }).catch(() => next());
    }
    
    // 开始/停止录音（MediaRecorder → P4 ASR）
    async toggleRecording() {
        if (!this.canRecord()) {
            alert('你的浏览器不支持录音，请使用 Chrome 或 Edge');
            return;
        }
        if (this.isTranscribing) return;
        
        if (!this.isRecording) {
            await this.startRecording();
        } else {
            this.stopRecording();
        }
    }
    
    async startRecording() {
        this.stopSpeakQuestion();
        this.collapseSampleAnswer({ lockWhileRecording: true });
        try {
            this.recordingStream = await navigator.mediaDevices.getUserMedia({
                audio: {
                    echoCancellation: true,
                    noiseSuppression: true,
                    autoGainControl: true
                }
            });

            // 再练一次：清空当前题展示，结果会在新识别完成后覆盖缓存
            this._recordingQuestionKey = this.currentQuestionKey();
            this.recordedChunks = [];
            this.recordingBlob = null;
            this.transcript = '';
            this.currentInterim = '';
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
                    this.recordingStream.getTracks().forEach(t => t.stop());
                    this.recordingStream = null;
                }
                this.uploadAndTranscribe();
            };
            
            this.isRecording = true;
            this.recordingStartedAt = Date.now();
            this.mediaRecorder.start(200);
            
            this.setPracticeButtonMode('recording');
            document.getElementById('recordingStatus').style.display = 'block';
            document.getElementById('statusIndicator').textContent = '🎙️ 正在录音... 请说英语';
            document.getElementById('transcriptPreview').textContent = '（录音中，停止后上传 P4 识别）';
            document.getElementById('aiEvaluateBtn').disabled = true;
            document.getElementById('feedbackArea').style.display = 'none';
            document.getElementById('aiResult').style.display = 'none';
            const contentDiv = document.getElementById('resultContent');
            if (contentDiv) contentDiv.innerHTML = '';
        } catch (err) {
            console.error('录音失败:', err);
            alert('无法访问麦克风，请检查浏览器权限设置');
            this.resetRecordingUI();
        }
    }
    
    stopRecording() {
        if (!this.isRecording) return;
        this.isRecording = false;
        
        // 累加本次录音时长
        let elapsed = 0;
        if (this.recordingStartedAt) {
            elapsed = Math.max(0, Date.now() - this.recordingStartedAt);
            this.lastRecordingDurationS = elapsed / 1000;
            if (elapsed >= 1000) {
                this.totalRecordingMs += elapsed;
                this.markCurrentAsPracticed(elapsed);
                this.saveToStorage();
                this.updateProgress();
                this.renderCategories();
                this.updateActiveQuestion();
            }
            this.recordingStartedAt = null;
        }
        
        // 练完后按钮改为「再练一次」（识别中也保持此文案）
        this.setPracticeButtonMode('again');
        this.unlockSampleAnswer();
        
        document.getElementById('statusIndicator').textContent = '⏳ 录音结束，正在上传识别...';
        document.getElementById('transcriptPreview').textContent = '上传识别中，请稍候...';
        
        if (this.mediaRecorder && this.mediaRecorder.state !== 'inactive') {
            this.mediaRecorder.stop();
        } else {
            this.resetRecordingUI();
        }
    }
    
    // 录音结束后记为已练
    markCurrentAsPracticed(elapsedMs) {
        const cat = this.data.categories[this.currentCategoryIndex];
        const q = cat && cat.questions[this.currentQuestionIndex];
        if (!cat || !q) return;
        
        const key = `${this.currentCategoryIndex}-${q.id}`;
        this.usedQuestions.add(key);

        const historyId = `h_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`;
        this._pendingHistoryId = historyId;
        this.practiceHistory.unshift({
            id: historyId,
            category: cat.name,
            title: q.title || q.q || '未命名',
            questionKey: this.scoreKeyForQuestion(q),
            part: 'p1',
            durationMs: elapsedMs || 0,
            time: new Date().toISOString(),
            mode: this.mode,
            scored: false,
            overall: null,
            audioId: null,
            audioUrl: null,
            transcript: '',
            report: null,
            aiHtml: ''
        });
        // 只保留最近 50 条
        if (this.practiceHistory.length > 50) {
            this.practiceHistory = this.practiceHistory.slice(0, 50);
        }
        this.maybeReportTaskUnitProgress(cat, q);
    }

    findHistoryItem(historyId) {
        return (this.practiceHistory || []).find((h) => h && String(h.id) === String(historyId)) || null;
    }

    recordHistoryEvaluation(parsed, ctx = {}) {
        if (!parsed) return null;
        const part = ctx.part || (this._evalContext && this._evalContext.part) || 'p1';
        const q = ctx.question || (this._evalContext && this._evalContext.q) || {};
        const catName = ctx.categoryName
            || (this._evalContext && this._evalContext.cat && this._evalContext.cat.name)
            || '';
        const title = (q && (q.q || q.title)) || catName || '未命名';
        const durationMs = Math.round((Number(ctx.durationS) || Number(this._evalContext && this._evalContext.durationS) || 0) * 1000);

        let item = null;
        if (part === 'p1' && this._pendingHistoryId) {
            item = this.findHistoryItem(this._pendingHistoryId);
        }
        if (!item && part === 'p1') {
            item = (this.practiceHistory || []).find((h) =>
                h && !h.scored && (
                    h.questionKey === this.scoreKeyForQuestion(q)
                    || h.title === title
                    || h.title === (q && q.title)
                )
            ) || null;
        }
        if (!item) {
            item = {
                id: `h_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`,
                category: catName,
                title,
                questionKey: this.scoreKeyForQuestion(q),
                part,
                durationMs: durationMs || 0,
                time: new Date().toISOString(),
                mode: this.mode,
                scored: false
            };
            this.practiceHistory.unshift(item);
        }

        item.scored = true;
        item.part = part;
        item.category = catName || item.category || '';
        item.title = title || item.title || '未命名';
        item.questionKey = this.scoreKeyForQuestion(q) || item.questionKey || '';
        if (durationMs > 0) item.durationMs = durationMs;
        item.overall = parsed.overallNum != null && !isNaN(Number(parsed.overallNum))
            ? Number(parsed.overallNum)
            : (parsed.report && parsed.report.scores && parsed.report.scores.overall);
        item.audioId = parsed.audioId || item.audioId || null;
        item.audioUrl = parsed.audioUrl || item.audioUrl || null;
        item.downloadUrl = parsed.downloadUrl
            || (item.audioId ? `/api/speaking/practice-audio/${item.audioId}?download=1` : item.downloadUrl || '');
        item.attemptNo = parsed.attemptNo || this.computeAttemptNo(item);
        item.downloadFilename = parsed.downloadFilename
            || this.buildPracticeDownloadFilename(item.title || title, item.attemptNo);
        item.retentionHours = parsed.retentionHours || 48;
        item.expiresAt = parsed.expiresAt || '';
        item.retentionHint = parsed.retentionHint
            || '录音仅在服务器保留 48 小时，请尽快下载到本地。';
        item.transcript = String(parsed.transcript || '').slice(0, 4000);
        item.report = parsed.report || null;
        // 重新生成带 48 小时提示 / 正确下载名的 HTML
        item.aiHtml = this.renderScoreHTML({
            ...parsed,
            audioId: item.audioId,
            audioUrl: item.audioUrl,
            downloadUrl: item.downloadUrl,
            downloadFilename: item.downloadFilename,
            attemptNo: item.attemptNo,
            retentionHours: item.retentionHours,
            retentionHint: item.retentionHint,
            questionTitle: item.title
        });
        item.evaluatedAt = new Date().toISOString();
        item.scores = (parsed.report && parsed.report.scores) || {
            FC: parsed.fluency,
            LR: parsed.vocabulary,
            GRA: parsed.grammar,
            PR: parsed.pronunciation,
            overall: item.overall
        };

        if (part === 'p1') this._pendingHistoryId = null;
        if (this.practiceHistory.length > 50) {
            this.practiceHistory = this.practiceHistory.slice(0, 50);
        }
        // 同步刷新中间报告区的下载提示 / 文件名
        const contentDiv = document.getElementById('resultContent');
        const resultDiv = document.getElementById('aiResult');
        if (contentDiv && resultDiv && resultDiv.style.display !== 'none') {
            contentDiv.innerHTML = item.aiHtml;
        }
        this.saveToStorage();
        this.renderHistoryList();
        this.syncPracticeReportToServer(item, parsed);
        return item;
    }

    async syncPracticeReportToServer(item, parsed) {
        const audioId = item && item.audioId;
        if (!audioId) return;
        try {
            await fetch(`/api/speaking/practice-audio/${audioId}/report`, {
                method: 'POST',
                credentials: 'include',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    report: (parsed && parsed.report) || (item && item.report) || {},
                    overall: item.overall,
                    transcript: item.transcript || '',
                    meta: {
                        history_id: item.id,
                        part: item.part || 'p1',
                        question: item.title || '',
                        category: item.category || '',
                        attempt_no: item.attemptNo || null,
                        download_filename: item.downloadFilename || ''
                    }
                })
            });
        } catch (err) {
            console.warn('同步练习评测报告失败', err);
        }
    }

    openHistoryDetail(historyId) {
        const item = this.findHistoryItem(historyId);
        if (!item) return;

        this._activeHistoryId = String(item.id || historyId);
        const panel = document.getElementById('dataPanel');
        if (panel) panel.style.display = 'flex';

        // 不在这里切题：避免 renderQuestion 覆盖中间报告；右侧列表保持可连续切换
        const practiceCard = document.getElementById('practiceCard');
        const emptyState = document.getElementById('emptyState');
        if (emptyState) emptyState.style.display = 'none';
        if (practiceCard) practiceCard.style.display = 'block';

        const aiSection = document.getElementById('aiSection');
        const resultDiv = document.getElementById('aiResult');
        const loadingDiv = document.getElementById('aiLoading');
        const contentDiv = document.getElementById('resultContent');
        if (aiSection) aiSection.style.display = 'block';
        if (loadingDiv) loadingDiv.style.display = 'none';
        if (resultDiv) resultDiv.style.display = 'block';
        if (!contentDiv) return;

        const dur = item.durationMs != null ? this.formatDuration(item.durationMs) : '';
        const time = item.evaluatedAt || item.time
            ? new Date(item.evaluatedAt || item.time).toLocaleString('zh-CN', {
                month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit'
            })
            : '';
        const band = (item.overall != null && item.overall !== '' && !isNaN(Number(item.overall)))
            ? `Band ${Number(item.overall).toFixed(1)}`
            : (item.scored || item.report || item.aiHtml ? '已评' : '未评分');

        const audioOpts = {
            audioUrl: item.audioUrl,
            audioId: item.audioId,
            downloadUrl: item.downloadUrl,
            downloadFilename: item.downloadFilename
                || this.buildPracticeDownloadFilename(item.title, item.attemptNo || this.computeAttemptNo(item)),
            attemptNo: item.attemptNo || this.computeAttemptNo(item),
            retentionHours: item.retentionHours || 48,
            retentionHint: item.retentionHint || '录音仅在服务器保留 48 小时，请尽快下载到本地。',
            questionTitle: item.title
        };
        let reportHtml = '';
        if (item.report && window.SpeakingScoreEngine) {
            // 始终按最新模板重渲，避免旧缓存里的绿色说明条
            reportHtml = this.renderPracticeAudioHTML(audioOpts)
                + window.SpeakingScoreEngine.renderReportHTML(item.report, { hidePackBanner: true });
        } else if (item.aiHtml) {
            reportHtml = this.renderPracticeAudioHTML(audioOpts) + item.aiHtml;
        } else if (item.audioUrl || item.audioId) {
            reportHtml = this.renderPracticeAudioHTML(audioOpts)
                + '<p style="font-size:13px;color:#6b655c;">已保存录音，但还没有详细评测报告。完成 AI 评分后会写入这里。</p>';
        } else {
            reportHtml = this.renderPracticeAudioHTML(audioOpts)
                + '<p style="font-size:13px;color:#6b655c;">这次只有练习时长记录。重新录音并完成 AI 评分后，可在此查看录音与详细报告。</p>';
        }

        contentDiv.innerHTML = `
            <div class="history-replay-banner">
                <strong>历史回看</strong>
                · ${this.escapeHtml(item.title || '未命名')}
                · ${this.escapeHtml(band)}
                ${dur ? ' · ' + this.escapeHtml(dur) : ''}
                ${time ? ' · ' + this.escapeHtml(time) : ''}
                <div style="margin-top:4px;color:#5c5346;">右侧列表可继续切换其他练习记录</div>
            </div>
            ${item.transcript ? `<div style="margin:0 0 12px;padding:10px;background:#f7f3ea;border-radius:6px;font-size:13px;line-height:1.5;"><strong>转写</strong><div style="margin-top:6px;">${this.escapeHtml(item.transcript)}</div></div>` : ''}
            ${reportHtml}
        `;

        // 滚到中间报告区，方便立刻看到
        try {
            (resultDiv || contentDiv).scrollIntoView({ behavior: 'smooth', block: 'start' });
        } catch (_) {}
        this.renderHistoryList();
    }

    /** 任务模式：按 URL 裁剪的题量累计进度，做满才打勾 */
    maybeReportTaskUnitProgress(cat, q) {
        try {
            if (!window.parent || window.parent === window) return;
            const params = new URLSearchParams(window.location.search || '');
            const planItemId = params.get('plan_item_id');
            if (!planItemId) return;
            const keysRaw = (this.taskKeys && this.taskKeys.length)
                ? this.taskKeys.slice()
                : (params.get('keys') || '').split(',').map(function(s) { return s.trim(); }).filter(Boolean);
            let total = 0;
            let done = 0;
            if (keysRaw.length) {
                total = keysRaw.length;
                const keySet = new Set(keysRaw);
                const practiced = new Set();
                (this.data.categories || []).forEach((c, catIndex) => {
                    (c.questions || []).forEach((qq) => {
                        const k = `${c.id}:${qq.id}`;
                        if (keySet.has(k) && this.usedQuestions.has(`${catIndex}-${qq.id}`)) {
                            practiced.add(k);
                        }
                    });
                });
                done = practiced.size;
            } else if (params.get('kind') && params.get('id')) {
                total = 10;
                if (!this._taskComplexPracticed) this._taskComplexPracticed = new Set();
                const ck = `${params.get('kind')}:${params.get('id')}:${cat && cat.id}:${q && q.id}`;
                this._taskComplexPracticed.add(ck);
                done = Math.min(total, this._taskComplexPracticed.size);
            } else if (params.get('material')) {
                total = 1;
                done = 1;
            } else if (params.get('from') != null && params.get('to') != null && params.get('from') !== '') {
                const from = Number(params.get('from'));
                const to = Number(params.get('to'));
                if (!isNaN(from) && !isNaN(to) && to >= from) {
                    total = to - from + 1;
                    // apply 模式用题号区间；此处按本会话练习次数封顶
                    if (!this._taskApplyPracticed) this._taskApplyPracticed = new Set();
                    if (q && q.id != null) this._taskApplyPracticed.add(String(q.id));
                    done = Math.min(total, this._taskApplyPracticed.size);
                }
            } else {
                return;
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
            if (done >= total && !this._taskUnitCompletePosted) {
                this._taskUnitCompletePosted = true;
                window.parent.postMessage({
                    type: 'taskUnitComplete',
                    plan_item_id: Number(planItemId),
                    unit_id: unitId,
                    content_version: contentVersion,
                    scope_done: done
                }, '*');
            }
        } catch (e) {
            console.warn('task progress report failed', e);
        }
    }
    
    async uploadAndTranscribe() {
        if (!this.recordingBlob || this.recordingBlob.size < 1000) {
            document.getElementById('statusIndicator').textContent = '⚠️ 录音太短，请重试';
            setTimeout(() => {
                document.getElementById('recordingStatus').style.display = 'none';
            }, 2000);
            return;
        }
        
        this.isTranscribing = true;
        const urls = [this.transcribeUrl];
        if (this.transcribeUrl === '/api/p4/transcribe') {
            urls.push('https://p4.oyenglish.com.cn/transcribe');
        }
        
        let lastError = null;
        for (const url of urls) {
            try {
                const form = new FormData();
                form.append('file', this.recordingBlob, 'recording.webm');
                
                const res = await fetch(url, {
                    method: 'POST',
                    body: form,
                    credentials: url.startsWith('/') ? 'include' : 'omit'
                });
                if (!res.ok) {
                    const errText = await res.text();
                    throw new Error('HTTP ' + res.status + ': ' + errText.substring(0, 200));
                }
                
                const data = await res.json();
                if (data && data.error) throw new Error(data.error);
                
                const transcript = (data.recognizedText || data.text || data.transcript || '').trim();
                this.lastAsrResult = data;
                this.currentInterim = '';
                this.isTranscribing = false;

                const targetKey = this._recordingQuestionKey || this.currentQuestionKey();
                const viewingSame = targetKey && targetKey === this.currentQuestionKey();
                if (viewingSame) {
                    this.transcript = transcript;
                }

                // 无论是否已切题，都把结果写入对应题目缓存
                if (targetKey) {
                    const prev = this.questionSessions[targetKey] || {};
                    this.questionSessions[targetKey] = {
                        ...prev,
                        transcript,
                        lastAsrResult: data,
                        lastRecordingDurationS: this.lastRecordingDurationS || prev.lastRecordingDurationS || 0,
                        recordingBlob: this.recordingBlob || prev.recordingBlob || null,
                        feedbackVisible: transcript.length > 5,
                        statusVisible: true,
                        statusText: transcript.length > 5 ? '✅ 识别完成' : '⚠️ 未识别到有效内容，请重试',
                        aiEvaluateEnabled: transcript.length > 5,
                        // 再练覆盖旧评分
                        aiHtml: '',
                        aiVisible: false
                    };
                }
                
                console.log('P4 ASR 识别结果:', data);
                if (viewingSame) {
                    document.getElementById('statusIndicator').textContent =
                        transcript.length > 5 ? '✅ 识别完成' : '⚠️ 未识别到有效内容，请重试';
                    document.getElementById('transcriptPreview').textContent = transcript || '（未识别到文字）';
                    this.setPracticeButtonMode('again');
                    if (transcript.length > 5) {
                        document.getElementById('aiEvaluateBtn').disabled = false;
                        this.showFeedback();
                        this.persistLoadedQuestionSession();
                    }
                }
                return;
            } catch (err) {
                console.warn('识别失败，尝试下一个地址:', url, err);
                lastError = err;
            }
        }
        
        this.isTranscribing = false;
        const viewingSame = !this._recordingQuestionKey || this._recordingQuestionKey === this.currentQuestionKey();
        if (viewingSame) {
            document.getElementById('statusIndicator').textContent = '❌ 识别失败';
            document.getElementById('transcriptPreview').textContent = lastError
                ? String(lastError.message || lastError)
                : '请确认主站 P4 ASR 服务可用';
            this.setPracticeButtonMode('again');
        }
        alert('语音识别失败：' + (lastError && lastError.message ? lastError.message : '未知错误') +
              '\n请用主站服务打开页面（带 /api/p4/transcribe 代理），或确认 p4.oyenglish.com.cn 可访问。');
    }
    
    resetRecordingUI() {
        this.isRecording = false;
        this.isTranscribing = false;
        this.unlockSampleAnswer();
        const hasResult = !!(this.transcript && this.transcript.trim())
            || !!(this._loadedQuestionKey && this.questionSessions[this._loadedQuestionKey]
                && this.questionSessions[this._loadedQuestionKey].transcript);
        this.setPracticeButtonMode(hasResult ? 'again' : 'start');
        if (this.recordingStream) {
            this.recordingStream.getTracks().forEach(t => t.stop());
            this.recordingStream = null;
        }
    }
    
    updateTranscriptPreview() {
        const preview = document.getElementById('transcriptPreview');
        const displayText = this.transcript + (this.currentInterim || '');
        preview.textContent = displayText;
        preview.scrollTop = preview.scrollHeight;
    }
    
    normalizeChunkText(s) {
        return String(s || '')
            .toLowerCase()
            .replace(/[’']/g, "'")
            .replace(/[^a-z0-9'\s]/g, ' ')
            .replace(/\s+/g, ' ')
            .trim();
    }

    topicStopwords() {
        return new Set([
            'the', 'and', 'you', 'your', 'have', 'has', 'had', 'do', 'does', 'did', 'are', 'is', 'was', 'were',
            'be', 'been', 'to', 'of', 'in', 'on', 'at', 'for', 'with', 'from', 'this', 'that', 'what', 'when',
            'where', 'why', 'how', 'would', 'could', 'should', 'can', 'about', 'there', 'their', 'they', 'them',
            'we', 'our', 'my', 'me', 'i', 'a', 'an', 'or', 'not', 'so', 'if', 'as', 'by', 'it', 'its', 'he', 'she',
            'his', 'her', 'who', 'which', 'will', 'just', 'also', 'very', 'really', 'some', 'any', 'all', 'more',
            'most', 'other', 'into', 'over', 'such', 'no', 'yes', 'well', 'actually', 'maybe', 'think', 'feel',
            'like', 'know', 'get', 'got', 'go', 'going', 'went', 'come', 'make', 'made', 'take', 'took', 'see',
            'saw', 'say', 'said', 'tell', 'told', 'ever', 'before', 'after', 'than', 'then', 'too', 'much', 'many'
        ]);
    }

    stemTopicWord(word) {
        let w = String(word || '').toLowerCase();
        if (w.endsWith('ies') && w.length > 4) w = w.slice(0, -3) + 'y';
        else if (w.endsWith('ing') && w.length > 5) w = w.slice(0, -3);
        else if (w.endsWith('ed') && w.length > 4) w = w.slice(0, -2);
        else if (w.endsWith('es') && w.length > 4) w = w.slice(0, -2);
        else if (w.endsWith('s') && w.length > 4) w = w.slice(0, -1);
        return w.length >= 3 ? w : '';
    }

    collectTopicKeywords(question, qMeta) {
        const keywords = new Set();
        const stop = this.topicStopwords();
        const addText = (text) => {
            this.normalizeChunkText(text).split(' ').forEach((w) => {
                if (w.length <= 2 || stop.has(w)) return;
                keywords.add(w);
                const stem = this.stemTopicWord(w);
                if (stem) keywords.add(stem);
            });
        };
        addText(question);
        if (qMeta && typeof qMeta === 'object') {
            addText(qMeta.title || '');
            addText(qMeta.topicEn || '');
            if (qMeta.words && typeof qMeta.words === 'object') {
                Object.values(qMeta.words).forEach((group) => {
                    (Array.isArray(group) ? group : []).forEach((chunk) => addText(chunk));
                });
            }
        }
        const qNorm = this.normalizeChunkText(question);
        const addGroup = (words) => words.forEach((w) => keywords.add(w));
        if (/\b(study|studies|studying|subject|major|university|college|course|school)\b/.test(qNorm)) {
            addGroup(['study', 'studies', 'studying', 'subject', 'subjects', 'major', 'majoring', 'university', 'college', 'course', 'courses', 'degree', 'school', 'student', 'learn', 'learning', 'academic']);
        }
        if (/\b(work|job|career|company|employ|office|workplace)\b/.test(qNorm)) {
            addGroup(['work', 'working', 'job', 'jobs', 'career', 'company', 'office', 'employ', 'employment', 'colleague', 'boss', 'workplace', 'profession']);
        }
        if (/\b(hometown|hometown|city|area|country|place|live|living)\b/.test(qNorm)) {
            addGroup(['hometown', 'city', 'town', 'area', 'country', 'place', 'live', 'living', 'neighborhood', 'local', 'region', 'province']);
        }
        if (/\b(watch|watches|time|clock)\b/.test(qNorm)) {
            addGroup(['watch', 'watches', 'time', 'clock', 'wear', 'wearing', 'gift', 'smartwatch']);
        }
        if (/\b(food|eat|eating|cook|cooking|restaurant|meal)\b/.test(qNorm)) {
            addGroup(['food', 'eat', 'eating', 'cook', 'cooking', 'restaurant', 'meal', 'dish', 'cuisine', 'snack']);
        }
        if (/\b(friend|friends|family|parent|parents)\b/.test(qNorm)) {
            addGroup(['friend', 'friends', 'family', 'parent', 'parents', 'mother', 'father', 'brother', 'sister', 'relationship']);
        }
        return keywords;
    }

    assessTopicRelevance(question, transcript, qMeta) {
        const keywords = this.collectTopicKeywords(question, qMeta);
        const tNorm = this.normalizeChunkText(transcript);
        const tokens = tNorm.split(' ').filter((w) => w.length > 2 && !this.topicStopwords().has(w));
        const hits = new Set();
        tokens.forEach((tok) => {
            if (keywords.has(tok)) {
                hits.add(tok);
                return;
            }
            const stem = this.stemTopicWord(tok);
            if (stem && keywords.has(stem)) hits.add(tok);
        });
        const hitCount = hits.size;
        const tokenCount = tokens.length;
        const yesNoOnly = tokenCount <= 6 && /^(yes|no|yeah|nope|maybe|sure|ok|okay)\b/i.test(tNorm)
            && hitCount === 0;

        let level = 'on_topic';
        let reason = '回答与题目主题词有交集，视为切题。';
        if (tokenCount < 4) {
            level = 'partial';
            reason = '回答过短，难以判断是否真正展开题目。';
        } else if (yesNoOnly || (hitCount === 0 && tokenCount >= 6)) {
            level = 'off_topic';
            reason = '转录中几乎未出现与本题相关的主题词，属于答非所问/严重跑题。';
        } else if (hitCount <= 1 && tokenCount >= 10) {
            level = 'off_topic';
            reason = '仅命中极少主题词，整体内容与题目无关。';
        } else if (hitCount <= 1 && tokenCount >= 6) {
            level = 'weak_topic';
            reason = '与题目关联很弱，未真正回答所问内容。';
        } else if (hitCount <= 2 && tokenCount >= 18) {
            level = 'partial';
            reason = '有少量相关词，但大部分内容未扣题。';
        }

        return {
            level,
            reason,
            hitCount,
            tokenCount,
            hits: Array.from(hits).slice(0, 12)
        };
    }

    topicScoreCaps(level) {
        const caps = {
            off_topic: { fluency: 4, vocabulary: 4, grammar: 5, pronunciation: 5, overall: 4.0 },
            weak_topic: { fluency: 5, vocabulary: 5, grammar: 5, pronunciation: 6, overall: 5.0 },
            partial: { fluency: 5, vocabulary: 5, grammar: 6, pronunciation: 6, overall: 5.5 },
            on_topic: null
        };
        return caps[level] || null;
    }

    isPositiveDimensionText(text, dim) {
        const blob = String(text || '').toLowerCase();
        if (!blob || blob.length < 8) return false;
        const positive = /清晰|自然|流利|清楚|连贯|顺畅|完整|easy to understand|clear|natural|fluent|well.?connected|good flow|intelligible|coherent|smooth/i;
        const negative = /um|uh|停顿过多|长停顿|背稿|模板|复述题目|跑题|答非所问|不自然|choppy|hesitat|fragment|不连贯|中式|难懂|偏短|卡壳|stilted|monotone|over.?prepared/i;
        if (!positive.test(blob)) return false;
        if (negative.test(blob)) return false;
        if (dim === 'fluency' && /难上\s*7|维持\s*6|封顶\s*6|不超过\s*6/i.test(blob)) return false;
        if (dim === 'pronunciation' && /维持\s*6|封顶\s*6|仍\s*pron\s*6/i.test(blob)) return false;
        return true;
    }

    dimensionJustificationText(node, dim, reasonFallback) {
        const parts = [];
        if (node && typeof node === 'object') {
            if (node.justification) parts.push(String(node.justification));
            const da = node.detailed_analysis;
            if (da && da.summary) parts.push(String(da.summary));
            if (dim === 'fluency' && da) {
                if (da.fluency && da.fluency.wpm_assessment) parts.push(String(da.fluency.wpm_assessment));
                if (da.coherence && da.coherence.topic_development) parts.push(String(da.coherence.topic_development));
                if (da.naturalness && da.naturalness.assessment) parts.push(String(da.naturalness.assessment));
            }
            if (dim === 'pronunciation' && da) {
                if (da.clarity_assessment) parts.push(String(da.clarity_assessment));
                if (da.intelligibility) parts.push(String(da.intelligibility));
                if (da.summary) parts.push(String(da.summary));
            }
        }
        if (reasonFallback) parts.push(String(reasonFallback));
        return parts.filter(Boolean).join(' ');
    }

    applyStrongPerformanceUplift(scores, transcript, examSignals, metrics, detailed, reasons) {
        // 打分包 v1.3：禁止自动加减分 / 抬分；保留函数以免旧调用报错
        return scores || {};
    }

    // 词块是否出现在口述转录里（不依赖是否点选芯片）
    chunkAppearsInTranscript(chunk, transcript) {
        const t = this.normalizeChunkText(transcript);
        const c = this.normalizeChunkText(chunk);
        if (!t || !c) return false;
        if (t.includes(c)) return true;
        // “a puppy” 可匹配口述里的 puppy；多词短语要求核心词都出现
        const withoutArticle = c.replace(/^(a|an|the)\s+/, '');
        if (withoutArticle && withoutArticle !== c && t.includes(withoutArticle)) return true;
        const parts = c.split(' ').filter(w => w.length > 1 && !/^(a|an|the|to|of|in|on|at|for|my|your)$/.test(w));
        if (parts.length >= 2) {
            return parts.every(w => t.includes(w));
        }
        return false;
    }

    // 按转录匹配词块，并同步点亮芯片；返回 { matched, total, chips }
    syncWordChipsWithTranscript(transcript) {
        const chips = Array.from(document.querySelectorAll('.word-chip'));
        const matched = [];
        chips.forEach(chip => {
            const word = (chip.getAttribute('data-word') || chip.textContent || '').trim();
            const hit = this.chunkAppearsInTranscript(word, transcript);
            chip.classList.toggle('used', hit);
            if (hit) matched.push(word);
        });
        return { matched, total: chips.length, chips: matched };
    }

    // 显示基础反馈
    showFeedback() {
        const feedbackArea = document.getElementById('feedbackArea');
        const feedbackContent = document.getElementById('feedbackContent');
        
        const fullTranscript = this.transcript + (this.currentInterim || '');
        const { matched, total } = this.syncWordChipsWithTranscript(fullTranscript);
        const usedWords = matched.length;
        const totalWords = total || document.querySelectorAll('.word-chip').length;
        const coverage = totalWords > 0 ? Math.round((usedWords / totalWords) * 100) : 0;
        
        let feedback = `📝 转录文本：${fullTranscript.substring(0, 200)}${fullTranscript.length > 200 ? '...' : ''}\n\n`;
        feedback += `📊 词块使用：${usedWords}/${totalWords} (${coverage}%)\n`;
        if (matched.length) {
            feedback += `✅ 已识别词块：${matched.join('、')}\n`;
        }
        feedback += `⏱️ 文本长度：${fullTranscript.trim().split(/\s+/).filter(Boolean).length} 词\n\n`;
        
        if (coverage >= 80) {
            feedback += '✅ 很好！词块覆盖率高，继续保持。';
        } else if (coverage >= 50) {
            feedback += '⚠️ 还可以，尝试使用更多提示词块。';
        } else if (usedWords > 0) {
            feedback += '💡 已用到部分词块，可再覆盖更多步骤里的提示词。';
        } else {
            feedback += '💡 建议多使用给出的词块，逐步提高覆盖率。';
        }
        
        feedbackContent.textContent = feedback;
        feedbackArea.style.display = 'block';
    }
    
    updateApiStatus() {
        // AI Key 仅在服务端；前端通过 /api/ai/messages 代理调用
    }
    
    // DeepSeek AI 评分（经主站 /api/ai/messages 代理，需登录）
    async evaluateWithAI() {
        await this.loadPublicConfig();
        if (!this.aiConfigured && !this.speakingOmniConfigured) {
            alert('AI 未配置：请在服务器 config/ai.env 中设置 AI_API_KEY 或 SPEAKING_AI_API_KEY 后重启服务');
            return;
        }
        
        const fullTranscript = this.transcript + (this.currentInterim || '');
        if (!fullTranscript || fullTranscript.trim().length < 5) {
            alert('录音内容太短，请先完成练习');
            return;
        }
        
        const resultDiv = document.getElementById('aiResult');
        const loadingDiv = document.getElementById('aiLoading');
        const contentDiv = document.getElementById('resultContent');
        
        resultDiv.style.display = 'block';
        loadingDiv.style.display = 'block';
        contentDiv.innerHTML = '';
        
        const cat = this.data.categories[this.currentCategoryIndex];
        const q = cat.questions[this.currentQuestionIndex];
        const evalKey = this.currentQuestionKey();
        this._evalContext = { cat, q, key: evalKey, part: 'p1', durationS: Number(this.lastRecordingDurationS) || 0 };
        
        try {
            const parsed = await this.evaluateSpeakingAnswer({
                part: 'p1',
                question: q,
                categoryName: cat.name,
                transcript: fullTranscript,
                asrResult: this.lastAsrResult,
                durationS: this.lastRecordingDurationS,
                audioBlob: this.recordingBlob,
                mount: { result: resultDiv, loading: loadingDiv, content: contentDiv }
            });
            this.renderAIResultFromParsed(parsed, evalKey);
        } catch (error) {
            loadingDiv.style.display = 'none';
            if (evalKey === this.currentQuestionKey()) {
                contentDiv.innerHTML = `
                    <div class="feedback-section">
                        <h4>❌ 评分失败</h4>
                        <p class="feedback-text">${error.message}</p>
                        <p class="feedback-text">请检查 API Key 是否正确，或稍后重试。</p>
                    </div>
                `;
            }
        }
    }

    /** 上传录音到 P4 ASR，供 P1/P2 复用。返回 { transcript, data } */
    async transcribeAudioBlob(blob) {
        if (!blob || blob.size < 1000) {
            throw new Error('录音太短，请重试');
        }
        const urls = [this.transcribeUrl];
        if (this.transcribeUrl === '/api/p4/transcribe') {
            urls.push('https://p4.oyenglish.com.cn/transcribe');
        }
        let lastError = null;
        for (const url of urls) {
            try {
                const form = new FormData();
                form.append('file', blob, 'recording.webm');
                const res = await fetch(url, {
                    method: 'POST',
                    body: form,
                    credentials: url.startsWith('/') ? 'include' : 'omit'
                });
                if (!res.ok) {
                    const errText = await res.text();
                    throw new Error('HTTP ' + res.status + ': ' + errText.substring(0, 200));
                }
                const data = await res.json();
                if (data && data.error) throw new Error(data.error);
                const transcript = (data.recognizedText || data.text || data.transcript || '').trim();
                return { transcript, data };
            } catch (err) {
                lastError = err;
                console.warn('识别失败，尝试下一个地址:', url, err);
            }
        }
        throw lastError || new Error('语音识别失败');
    }

    /**
     * 通用口语评分（P1/P2）。
     * mount: { result, loading, content } DOM 节点
     * 返回 parseAIEvaluation 结果；不负责写入 P1 会话缓存。
     */
    /**
     * 把这次练习刚录的原音解成 PCM。文字稿只用于 FC/LR/GRA；
     * 解不出可听波形时返回 reliable:false，调用方不得靠文字稿编发音分。
     */
    async listenToPracticeRecording(blob) {
        const engine = window.SpeakingScoreEngine;
        if (!engine || !blob) return null;
        let bytes = null;
        try {
            if (typeof blob.arrayBuffer === 'function') bytes = await blob.arrayBuffer();
            else if (blob instanceof ArrayBuffer) bytes = blob;
        } catch (err) {
            console.warn('读取原音失败', err);
            return { reliable: false, heard: false, reason: 'decode_failed', band: null };
        }
        if (!bytes) return { reliable: false, heard: false, reason: 'decode_failed', band: null };
        const wav = typeof engine.decodeWavPcm === 'function' ? engine.decodeWavPcm(bytes) : null;
        if (wav && wav.samples) return engine.analyzePronunciationPcm(wav.samples, wav.sampleRate);
        const Ctx = window.AudioContext || window.webkitAudioContext;
        if (typeof Ctx !== 'function' || typeof engine.analyzePronunciationPcm !== 'function') {
            return { reliable: false, heard: false, reason: 'decode_failed', band: null };
        }
        const audioCtx = new Ctx();
        try {
            const copy = bytes.slice(0);
            const decoded = await audioCtx.decodeAudioData(copy);
            const channels = decoded.numberOfChannels || 1;
            const length = decoded.length || 0;
            const mono = new Float32Array(length);
            for (let c = 0; c < channels; c++) {
                const ch = decoded.getChannelData(c);
                for (let i = 0; i < length; i++) mono[i] += ch[i] / channels;
            }
            return engine.analyzePronunciationPcm(mono, decoded.sampleRate);
        } catch (err) {
            console.warn('原音解码失败', err);
            return { reliable: false, heard: false, reason: 'decode_failed', band: null };
        } finally {
            try { audioCtx.close(); } catch (_) { /* ignore */ }
        }
    }

    async evaluateSpeakingAnswer({
        part = 'p1',
        question,
        categoryName = '',
        transcript,
        asrResult = null,
        durationS = 0,
        audioBlob = null,
        mount = null
    } = {}) {
        await this.loadPublicConfig();
        if (!this.aiConfigured && !this.speakingOmniConfigured) {
            throw new Error('AI 未配置：请在服务器 config/ai.env 中设置 AI_API_KEY 或 SPEAKING_AI_API_KEY 后重启服务');
        }
        const fullTranscript = String(transcript || '').trim();
        if (fullTranscript.length < 5) {
            throw new Error('录音内容太短，请先完成练习');
        }
        const resultDiv = mount && mount.result;
        const loadingDiv = mount && mount.loading;
        const contentDiv = mount && mount.content;
        if (resultDiv) resultDiv.style.display = 'block';
        if (loadingDiv) loadingDiv.style.display = 'block';
        if (contentDiv) contentDiv.innerHTML = '';

        const cat = { name: categoryName || (part === 'p3' ? 'Part 3' : (part === 'p2' ? 'Part 2' : 'Part 1')) };
        const q = question || { q: '', title: '' };
        this._evalContext = { cat, q, part, durationS: Number(durationS) || 0 };

        const blob = audioBlob || this.recordingBlob || this.lastAudioBlob || null;
        const metrics = this.extractSpeakingMetrics(fullTranscript, asrResult, durationS);
        const attemptBlob = audioBlob || (part === 'p1' ? this.recordingBlob : null) || blob;
        const useOmni = !!(this.speakingOmniConfigured && blob);
        // Omni 会直接听原音；未配 Omni 时才走本地波形辅助 PR
        const originalAudio = useOmni ? null : await this.listenToPracticeRecording(attemptBlob);
        const prompt = this.buildEvaluationPrompt(cat, q, fullTranscript, metrics, {
            part,
            durationS: Number(durationS) || 0,
            forceListening: useOmni ? 'complete_audio' : null,
            hasOriginalAudio: !!(attemptBlob || asrResult || Number(durationS) > 0),
            originalAudio
        });

        try {
            let data = null;
            let savedAudio = null;
            const practiceAudioMeta = {
                mode: 'practice',
                part: part || 'p1',
                question: (q && (q.q || q.title)) || '',
                category: (cat && cat.name) || '',
                duration_s: Number(durationS) || 0
            };
            if (this.speakingOmniConfigured && blob) {
                const form = new FormData();
                form.append('file', blob, 'recording.webm');
                form.append('meta', JSON.stringify({
                    ...practiceAudioMeta,
                    system: this.getSpeakingSystemPrompt(),
                    user: prompt,
                    max_tokens: 8000
                }));
                const response = await fetch(this.speakingScorePath || '/api/speaking/omni-score', {
                    method: 'POST',
                    credentials: 'include',
                    body: form
                });
                if (response.status === 401) {
                    throw new Error('请先登录主站后再使用 AI 评分');
                }
                if (!response.ok) {
                    const errorText = await response.text();
                    throw new Error(`口语 Omni 评分失败 ${response.status}: ${errorText.substring(0, 200)}`);
                }
                data = await response.json();
                if (data && data.error) {
                    throw new Error((data.error && data.error.message) || data.error || '口语 Omni 评分失败');
                }
                if (data && data.listening_conditions) {
                    this._scoreContext = Object.assign({}, this._scoreContext || {}, {
                        listeningConditions: data.listening_conditions
                    });
                }
                if (data && (data.audio_id || data.audio_url)) {
                    savedAudio = {
                        id: data.audio_id,
                        url: data.audio_url || (data.audio_id ? `/api/speaking/practice-audio/${data.audio_id}` : ''),
                        downloadUrl: data.download_url
                            || (data.audio_id ? `/api/speaking/practice-audio/${data.audio_id}?download=1` : ''),
                        downloadFilename: data.download_filename || '',
                        attemptNo: data.attempt_no || null,
                        retentionHours: data.retention_hours || 48,
                        expiresAt: data.expires_at || '',
                        retentionHint: data.retention_hint || '录音仅在服务器保留 48 小时，请尽快下载到本地。'
                    };
                }
            } else {
                if (!this.aiConfigured) {
                    throw new Error('未配置 SPEAKING_AI_API_KEY，且无可用文本 AI；请先配置口语 Omni');
                }
                if (blob && blob.size >= 1000) {
                    try {
                        const audioForm = new FormData();
                        audioForm.append('file', blob, 'recording.webm');
                        audioForm.append('meta', JSON.stringify(practiceAudioMeta));
                        const saveRes = await fetch('/api/speaking/practice-audio', {
                            method: 'POST',
                            credentials: 'include',
                            body: audioForm
                        });
                        if (saveRes.ok) {
                            const saveData = await saveRes.json();
                            const row = (saveData && saveData.data) || saveData;
                            if (row && (row.id || row.audio_url)) {
                                savedAudio = {
                                    id: row.id,
                                    url: row.audio_url || (row.id ? `/api/speaking/practice-audio/${row.id}` : ''),
                                    downloadUrl: row.download_url
                                        || (row.id ? `/api/speaking/practice-audio/${row.id}?download=1` : ''),
                                    downloadFilename: row.download_filename || '',
                                    attemptNo: row.attempt_no || null,
                                    retentionHours: row.retention_hours || 48,
                                    expiresAt: row.expires_at || '',
                                    retentionHint: row.retention_hint || '录音仅在服务器保留 48 小时，请尽快下载到本地。'
                                };
                            }
                        }
                    } catch (saveErr) {
                        console.warn('练习录音保存失败（不影响评分）', saveErr);
                    }
                }
                const response = await fetch('/api/ai/messages', {
                    method: 'POST',
                    credentials: 'include',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        max_tokens: 8000,
                        messages: [{ role: 'user', content: prompt }],
                        system: this.getSpeakingSystemPrompt(),
                        temperature: 0.3
                    })
                });
                if (response.status === 401) {
                    throw new Error('请先登录主站后再使用 AI 评分');
                }
                if (!response.ok) {
                    const errorText = await response.text();
                    throw new Error(`API 错误 ${response.status}: ${errorText.substring(0, 200)}`);
                }
                data = await response.json();
            }
            let aiResponse = '';
            if (data.content && data.content[0] && data.content[0].text) {
                aiResponse = data.content[0].text;
            } else if (data.choices && data.choices[0] && data.choices[0].message && data.choices[0].message.content) {
                aiResponse = data.choices[0].message.content;
            } else if (data.output) {
                aiResponse = data.output;
            } else if (data.text) {
                aiResponse = data.text;
            } else if (data.result) {
                aiResponse = data.result;
            } else {
                aiResponse = JSON.stringify(data);
            }
            if (loadingDiv) loadingDiv.style.display = 'none';
            aiResponse = await this.ensurePackScoresComplete(aiResponse, this._scoreContext || {
                listeningConditions: useOmni ? 'complete_audio' : 'transcript_only',
                transcript: fullTranscript
            });
            const parsed = this.parseAIEvaluation(aiResponse);
            parsed.transcript = parsed.transcript || fullTranscript;
            if (savedAudio) {
                parsed.audioId = savedAudio.id;
                parsed.audioUrl = savedAudio.url;
                parsed.downloadUrl = savedAudio.downloadUrl || '';
                parsed.downloadFilename = savedAudio.downloadFilename || '';
                parsed.attemptNo = savedAudio.attemptNo || null;
                parsed.retentionHours = savedAudio.retentionHours || 48;
                parsed.expiresAt = savedAudio.expiresAt || '';
                parsed.retentionHint = savedAudio.retentionHint || '';
                this.lastSavedPracticeAudio = savedAudio;
            }
            if (contentDiv) {
                contentDiv.innerHTML = this.renderScoreHTML(parsed);
            }
            if (resultDiv) resultDiv.style.display = 'block';
            if (q && parsed.overallNum != null && !isNaN(Number(parsed.overallNum))) {
                this.recordBestScore(q, parsed.overallNum, part);
                if (part === 'p2' && window.p2Practice && window.p2Practice.bestScores) {
                    const key = this.scoreKeyForQuestion(q);
                    const n = Number(parsed.overallNum);
                    if (key && n && !isNaN(n)) {
                        const prev = Number(window.p2Practice.bestScores[key]);
                        if (!prev || n > prev) window.p2Practice.bestScores[key] = n;
                    }
                }
                if (part === 'p3' && window.p3Practice && window.p3Practice.bestScores) {
                    const key = this.scoreKeyForQuestion(q);
                    const n = Number(parsed.overallNum);
                    if (key && n && !isNaN(n)) {
                        const prev = Number(window.p3Practice.bestScores[key]);
                        if (!prev || n > prev) window.p3Practice.bestScores[key] = n;
                    }
                }
            }
            this.recordHistoryEvaluation(parsed, {
                part,
                question: q,
                categoryName: (cat && cat.name) || '',
                durationS: durationS
            });
            this.reportScoreToParent(parsed);
            return parsed;
        } catch (error) {
            if (loadingDiv) loadingDiv.style.display = 'none';
            throw error;
        }
    }

    renderAIResultFromParsed(parsed, evalKey = null) {
        const html = this.renderScoreHTML(parsed);
        const key = evalKey || this.currentQuestionKey();
        if (key) {
            const prev = this.questionSessions[key] || {};
            this.questionSessions[key] = {
                ...prev,
                transcript: parsed.transcript || prev.transcript || this.transcript || '',
                aiHtml: html,
                aiVisible: true,
                aiEvaluateEnabled: true,
                feedbackVisible: true,
                overall: parsed.overallNum != null ? Number(parsed.overallNum) : prev.overall,
                audioId: parsed.audioId || prev.audioId || null,
                audioUrl: parsed.audioUrl || prev.audioUrl || null
            };
        }
        if (key && key !== this.currentQuestionKey()) {
            return;
        }
        const contentDiv = document.getElementById('resultContent');
        const resultDiv = document.getElementById('aiResult');
        if (contentDiv) contentDiv.innerHTML = html;
        if (resultDiv) resultDiv.style.display = 'block';
        this.setPracticeButtonMode('again');
        this.persistLoadedQuestionSession();
    }
    
    getSpeakingSystemPrompt() {
        if (window.SpeakingScoreEngine) {
            return window.SpeakingScoreEngine.getSystemPrompt();
        }
        return '按雅思口语官方四项标准打分，只输出 JSON。';
    }

    // 语法结构预检（对齐 Ji Peng Hao / Zhang Xin Yu 等 GRA5 案例）
    analyzeGrammarStructureSignals(transcript) {
        const t = String(transcript || '');
        const sents = t.split(/[.!?]+/).map(s => s.trim()).filter(s => s.length > 4);
        const fakeRelativePatterns = [
            [/\b(he|she) told me that\b/i, 'He/She told me that（假关系从句）'],
            [/\bi remember clearly that\b/i, 'I remember clearly that（假关系从句）'],
            [/\bi wish that\b/i, 'I wish that（假关系从句）'],
            [/\bi (think|feel|guess) that\b/i, 'I think/feel that（套话式 that）']
        ];
        const fake_relative = [];
        fakeRelativePatterns.forEach(([re, label]) => {
            if (re.test(t)) fake_relative.push(label);
        });
        const realRelative = (t.match(/\b(which|who|whom|whose)\b/gi) || []).length;
        const realThatClause = (t.match(/\b(cake|thing|place|person|food|book|movie|city|country|friend|teacher)\s+that\b/gi) || []).length;
        const subordinators = (t.match(/\b(because|although|while|when|if|unless|since|whereas|even though)\b/gi) || []).length;
        const secondConditional = /\bif\s+i\s+were\b/i.test(t) || /\bwould\s+\w+/i.test(t);
        const modals = (t.match(/\b(can|could|would|should|might|must|may)\b/gi) || []).length;
        const andCount = (t.match(/\band\b/gi) || []).length;
        const sentCount = Math.max(1, sents.length);
        const andPerSent = andCount / sentCount;
        const svo_and_dominant = andCount >= 4 && andPerSent >= 1.0
            && subordinators + realRelative + realThatClause <= 1
            && sentCount >= 3;
        let simple_split = false;
        let simple_split_example = '';
        for (let i = 0; i < sents.length - 1; i++) {
            const a = sents[i];
            const b = sents[i + 1];
            const aw = a.split(/\s+/).length;
            const bw = b.split(/\s+/).length;
            if (aw <= 9 && bw <= 9 && !/\b(which|who|that)\b/i.test(a)) {
                if (/\b(it'?s|they|he|she|made|prepared|built|located)\b/i.test(b)
                    || /\bmade of\b/i.test(b)) {
                    simple_split = true;
                    simple_split_example = `${a}. ${b}`;
                    break;
                }
            }
        }
        return {
            fake_relative,
            fake_relative_count: fake_relative.length,
            realRelative,
            realThatClause,
            subordinators,
            secondConditional,
            modals,
            andCount,
            sentCount,
            svo_and_dominant,
            simple_split,
            simple_split_example
        };
    }

    // 从腾讯云 ASR（若有词级时间戳）或转录文本提取评分指标
    extractSpeakingMetrics(transcript, asrResult, durationS) {
        const detail = (asrResult && (asrResult.ResultDetail || asrResult.resultDetail
            || (asrResult.data && asrResult.data.ResultDetail))) || null;
        const allWords = [];
        const speechSpeeds = [];
        let textFromDetail = '';

        if (Array.isArray(detail) && detail.length) {
            for (const sentence of detail) {
                textFromDetail += (sentence.FinalSentence || sentence.finalSentence || '') + ' ';
                const spd = Number(sentence.SpeechSpeed ?? sentence.speechSpeed ?? 0);
                if (spd) speechSpeeds.push(spd);
                const words = sentence.Words || sentence.words || [];
                for (const w of words) {
                    const start = Number(w.OffsetStartMs ?? w.offsetStartMs ?? w.start_ms ?? 0);
                    const end = Number(w.OffsetEndMs ?? w.offsetEndMs ?? w.end_ms ?? 0);
                    allWords.push({
                        word: String(w.Word ?? w.word ?? ''),
                        start_ms: start,
                        end_ms: end,
                        duration_ms: Math.max(0, end - start)
                    });
                }
            }
        }

        const transcriptText = (transcript || textFromDetail || '').trim();
        const plainWords = transcriptText
            .split(/\s+/)
            .map(w => w.replace(/^[^A-Za-z']+|[^A-Za-z']+$/g, ''))
            .filter(Boolean);

        if (!allWords.length && plainWords.length) {
            for (const w of plainWords) {
                allWords.push({ word: w, start_ms: 0, end_ms: 0, duration_ms: 0 });
            }
        }

        let totalDurationS = Number(durationS) || 0;
        if (allWords.length && allWords[0].end_ms) {
            const fromTs = (allWords[allWords.length - 1].end_ms - allWords[0].start_ms) / 1000;
            if (fromTs > 0.5) totalDurationS = fromTs;
        }
        if ((!totalDurationS || totalDurationS < 0.5) && this.lastRecordingDurationS > 0.5) {
            totalDurationS = this.lastRecordingDurationS;
        }

        const totalWords = allWords.length || plainWords.length;
        const wpm = totalDurationS > 0 ? Math.round((totalWords / (totalDurationS / 60)) * 10) / 10 : 0;

        const longPauses = [];
        for (let i = 1; i < allWords.length; i++) {
            if (!allWords[i].start_ms && !allWords[i - 1].end_ms) continue;
            const gap = allWords[i].start_ms - allWords[i - 1].end_ms;
            if (gap > 1500) {
                longPauses.push({
                    after_word: allWords[i - 1].word,
                    before_word: allWords[i].word,
                    gap_ms: gap
                });
            }
        }

        const fillerSet = new Set(['um', 'uh', 'er', 'ah', 'eh', 'hmm', 'like', 'you know', 'i mean']);
        const wordsLower = allWords.map(w => String(w.word || '').toLowerCase().replace(/[.,!?]/g, ''));
        let fillerCount = 0;
        for (let i = 0; i < wordsLower.length; i++) {
            const w = wordsLower[i];
            const two = `${w} ${wordsLower[i + 1] || ''}`;
            if (fillerSet.has(w) || fillerSet.has(two.trim())) fillerCount += 1;
        }
        const fillerPerMin = totalDurationS > 0 ? Math.round((fillerCount / (totalDurationS / 60)) * 10) / 10 : 0;

        const skipRepeat = new Set(['the', 'a', 'an', 'is', 'was', 'and', 'to', 'of']);
        const repetitions = [];
        for (let i = 1; i < wordsLower.length; i++) {
            if (wordsLower[i] && wordsLower[i] === wordsLower[i - 1] && !skipRepeat.has(wordsLower[i])) {
                repetitions.push(wordsLower[i]);
            }
        }

        const wordDurationIssues = [];
        for (const w of allWords) {
            const charCount = String(w.word || '').length;
            if (!charCount || !w.duration_ms) continue;
            const msPerChar = w.duration_ms / charCount;
            if (msPerChar > 300) wordDurationIssues.push(`'${w.word}' 发音拖长(${w.duration_ms}ms)`);
            else if (msPerChar < 30 && charCount > 3) wordDurationIssues.push(`'${w.word}' 可能吞音(${w.duration_ms}ms)`);
        }

        const connectives = [
            'however', 'therefore', 'furthermore', 'moreover', 'in addition',
            'on the other hand', 'for example', 'for instance', 'in contrast',
            'as a result', 'in conclusion', 'firstly', 'secondly', 'finally',
            'although', 'despite', 'because', 'since', 'so', 'but', 'and',
            'well', 'actually', 'basically', 'honestly', 'generally'
        ];
        const lower = transcriptText.toLowerCase();
        const foundConnectives = connectives.filter(c => lower.includes(c));

        const commonHomophones = {
            their: ['there', "they're"], there: ['their', "they're"],
            think: ['sink', 'thing'], sink: ['think'],
            beach: ['bitch', 'peach'], sheet: ['shit'],
            walk: ['work'], work: ['walk'],
            bad: ['bed', 'bat'], bed: ['bad', 'bat'],
            very: ['vary', 'berry'], really: ['rarely']
        };
        const suspiciousWords = [];
        for (const w of wordsLower) {
            if (commonHomophones[w]) {
                suspiciousWords.push(`'${w}' 可能是 ${commonHomophones[w].join('/')} 的误识别`);
            }
        }

        return {
            transcript: transcriptText,
            total_words: totalWords,
            total_duration_s: Math.round(totalDurationS * 10) / 10,
            wpm,
            avg_speech_speed: speechSpeeds.length
                ? Math.round((speechSpeeds.reduce((a, b) => a + b, 0) / speechSpeeds.length) * 10) / 10
                : 0,
            long_pauses: longPauses,
            long_pause_count: longPauses.length,
            filler_count: fillerCount,
            filler_per_min: fillerPerMin,
            repetitions,
            word_duration_issues: wordDurationIssues,
            connectives_found: foundConnectives,
            connectives_count: foundConnectives.length,
            suspicious_words: suspiciousWords,
            has_word_timestamps: !!(Array.isArray(detail) && detail.length && allWords.some(w => w.duration_ms > 0))
        };
    }

    getUsedWordChips() {
        try {
            const transcript = this.transcript + (this.currentInterim || '');
            if (transcript.trim()) {
                return this.syncWordChipsWithTranscript(transcript).chips;
            }
            return Array.from(document.querySelectorAll('.word-chip.used'))
                .map(el => (el.getAttribute('data-word') || el.textContent || '').trim())
                .filter(Boolean);
        } catch (e) {
            return [];
        }
    }

    // 考官习惯信号：复述题目 / 模板感 / 中式英语 / 切题度（对齐真实考官反馈）
    buildExaminerSignals(question, transcript, qMeta) {
        const qNorm = this.normalizeChunkText(question).replace(/^(have you|do you|did you|are you|is there|what|where|when|why|how|would you|can you)\s+/i, '');
        const tNorm = this.normalizeChunkText(transcript);
        const firstSent = (String(transcript || '').split(/[.!?]+/).map(s => s.trim()).find(Boolean) || '');
        const firstNorm = this.normalizeChunkText(firstSent);
        const topic_relevance = this.assessTopicRelevance(question, transcript, qMeta);

        let question_echo = false;
        let echo_excerpt = '';
        if (qNorm.length >= 12 && firstNorm.length >= 10) {
            const qTokens = qNorm.split(' ').filter(w => w.length > 2 && !/^(the|and|you|your|have|ever|before|about|with|from|this|that|what|when|where|why|how)$/.test(w));
            const hit = qTokens.filter(w => firstNorm.includes(w)).length;
            const ratio = qTokens.length ? hit / qTokens.length : 0;
            if (ratio >= 0.55 && hit >= 3) {
                question_echo = true;
                echo_excerpt = firstSent.slice(0, 120);
            }
        }

        const formulaic_hits = [];
        const formulaPatterns = [
            [/for the reason that/i, 'for the reason that（模板感强）'],
            [/i am a big fan of/i, 'I am a big fan of'],
            [/it is cheerful and enjoyable for me to/i, 'It is cheerful and enjoyable for me to'],
            [/can be seen as the best way/i, 'can be seen as the best way'],
            [/whenever i have (some days off|spare time)/i, 'Whenever I have spare time/days off'],
            [/yes,?\s+absolutely,?\s+absolutely/i, 'Yes, absolutely 重复']
        ];
        formulaPatterns.forEach(([re, label]) => {
            if (re.test(transcript || '')) formulaic_hits.push(label);
        });
        const formulaic = formulaic_hits.length >= 2 || (question_echo && formulaic_hits.length >= 1);

        const chinglish = [];
        const chinglishPatterns = [
            [/\bhonest food\b/i, 'honest food（疑似中式直译）'],
            [/\bmake people fun\b/i, 'make people fun'],
            [/\bfeel loose\b/i, 'feel loose'],
            [/\bsome happy\b/i, 'some happy'],
            [/\bgave me some happy\b/i, 'gave me some happy'],
            [/\bopen the eyes?\b/i, 'open the eye(s)'],
            [/\blisten a\b/i, 'listen a（缺 to）'],
            [/\bwith the development of\b/i, 'with the development of（套话）'],
            [/\bfast[- ]spaced\b/i, 'fast-spaced（应为 fast-paced）'],
            [/\bfor many times\b/i, 'for many times（应为 repeatedly）'],
            [/\bhappy time\b/i, 'happy time（宜用 enjoyable time）'],
            [/\bpick my call\b/i, 'pick my call（应为 pick up）'],
            [/\bmobile driving\b/i, 'mobile driving（宜用 autonomous/self-driving）'],
            [/\bi was really appreciate\b/i, 'I was really appreciate（词形错误）'],
            [/\benough question\b/i, 'enough question（疑似 tough question）']
        ];
        chinglishPatterns.forEach(([re, label]) => {
            if (re.test(transcript || '')) chinglish.push(label);
        });

        const grammar_structure = this.analyzeGrammarStructureSignals(transcript);
        const heavyUmStart = /^(um+|uh+|er+)\b/i.test(String(transcript || '').trim())
            || (String(transcript || '').match(/\b(um|uh|er)\b/gi) || []).length >= 5;
        const wordCount = (String(transcript || '').trim().match(/[A-Za-z]+(?:'[A-Za-z]+)?/g) || []).length;
        const wellCount = (String(transcript || '').match(/\bwell\b/gi) || []).length;
        const well_overuse = wellCount >= 3 && wordCount > 0 && wellCount / Math.max(1, Math.ceil(wordCount / 12)) >= 0.45;
        // 短答/展开不足（Dong/Rong/Yan）：按词数判断；单题练习不因“只有一句”误杀中等长度回答
        const very_short_turn = wordCount > 0 && wordCount < 10;
        const short_turn = wordCount > 0 && wordCount < 16;

        // 预检只列证据线索，禁止写成「必须给某档 / 封顶某分」（打分包禁止自动加减分）
        // 对齐 v1.3 第 9 组：低档（3/4/5）把「还能说完/大体听得懂」估成 5–6 的过宽风险
        const simple_heavy = !!(grammar_structure.svo_and_dominant || grammar_structure.simple_split);
        let scoring_hint = '按官方四项描述独立对档；预检线索不能直接当加减分命令；禁止串项与口号化空话';
        if (topic_relevance.level === 'off_topic') {
            scoring_hint = '答非所问/严重跑题：重点核对 FC 话题展开与 LR 是否抓住题干核心词；勿因英语听起来流利就抬档';
        } else if (topic_relevance.level === 'weak_topic') {
            scoring_hint = '与题目关联很弱：先核对是否抓住题干关键词，再评 FC/LR；勿被偶发好词抵消';
        } else if (topic_relevance.level === 'partial') {
            scoring_hint = '仅部分扣题：核对展开是否覆盖题干核心；不足处写入 FC/LR 证据';
        } else if (very_short_turn) {
            scoring_hint = '回答过短（约十余词内）：先核 Band 3/4/5；FC「持续说下去」与 LR/GRA 证据都可能不足，禁止因大体听得懂就默认给到 6';
        } else if (short_turn && simple_heavy) {
            scoring_hint = '展开偏短且几乎只有简单主谓句：给 FC/GRA 6 前先核 3/4/5；不要用「还算流利/没有复杂错误」抬到 6';
        } else if (short_turn) {
            scoring_hint = '展开偏短：核对 FC 是否已完全符合候选档；证据不足时落到更低档，不要用偶发复杂句亮点抬别项';
        } else if (grammar_structure.svo_and_dominant || grammar_structure.fake_relative_count >= 2) {
            scoring_hint = '检测到 SVO+and 堆砌或多次假关系从句：写入 GRA 取证（结构变化/灵活性），不要写进 LR；给 GRA 6 前先确认全场确有结构变化';
        } else if (grammar_structure.fake_relative_count >= 1 || grammar_structure.simple_split) {
            scoring_hint = '疑似假关系从句或回避真定语从句：作为 GRA 证据核对；改进方向可提第二条件句/情态/真关系从句';
        } else if (question_echo && chinglish.length >= 2) {
            scoring_hint = '开场复述题目 + 多处疑似中式搭配：FC 记不自然开场；中式搭配写入 LR；PR 仍须听原音，禁止用复述题目直接封顶发音';
        } else if (question_echo) {
            scoring_hint = '开场复述题目：写入 FC 证据；PR 仍须听原音判断，禁止用 ASR/复述行为代替发音取证';
        } else if (chinglish.length >= 2) {
            scoring_hint = '多处疑似中式英语：作为 LR 搭配/准确性证据；PR 只看原音可懂度与语音特征';
        } else if (chinglish.length === 0 && !formulaic && wordCount >= 35) {
            scoring_hint = '搭配较自然、少中式表达：可核对 LR 是否已完全符合更高档；偶发好词不能单独升 7';
        } else if (formulaic && formulaic_hits.length >= 3) {
            scoring_hint = '模板/背稿感较强：主要写入 FC（连贯/即兴）证据；PR 仍听原音，勿自动压/抬';
        } else if (formulaic) {
            scoring_hint = '略有模板痕迹：写入 FC 观察即可；PR/LR/GRA 仍各自对档';
        }
        if (heavyUmStart) {
            scoring_hint += '；大量 um/uh 开场：作为 FC 犹豫/填充证据核对，勿自动加减分';
        }
        if (well_overuse) {
            scoring_hint += '；单一衔接词 Well 过度重复：作为 FC 话语标记证据点名';
        }

        return {
            question_echo,
            echo_excerpt,
            formulaic,
            formulaic_hits,
            chinglish,
            grammar_structure,
            heavy_um_start: heavyUmStart,
            well_overuse,
            short_turn,
            very_short_turn,
            topic_relevance,
            scoring_hint
        };
    }

    // 构建评分提示词（对齐 ielts-speaking-prompt.md）
    buildEvaluationPrompt(cat, q, transcript, metrics, opts = {}) {
        const engine = window.SpeakingScoreEngine;
        const part = (opts && opts.part) || 'p1';
        const m = metrics || this.extractSpeakingMetrics(transcript, this.lastAsrResult, this.lastRecordingDurationS);
        const examSignals = this.buildExaminerSignals(q.q || q.title || '', m.transcript || transcript, q);
        const tr = examSignals.topic_relevance || {};
        const cuePoints = Array.isArray(q.cuePoints) ? q.cuePoints : [];
        const partLabel = part === 'p3' ? 'Part 3' : (part === 'p2' ? 'Part 2' : 'Part 1');
        const cueBlock = part === 'p2' && cuePoints.length
            ? cuePoints.map((c, i) => `${i + 1}. ${c}`).join('\n')
            : '';
        const questionBlock = [
            `材料范围：仅 ${partLabel}（单题练习，分数代表性有限，不是完整三部分模考）`,
            `题目：${q.q || q.title || ''}`,
            q.title && q.q && q.title !== q.q ? `话题：${q.title}` : '',
            cueBlock ? `Cue points:\n${cueBlock}` : ''
        ].filter(Boolean).join('\n');
        const gs = examSignals.grammar_structure || {};
        const localSignals = [
            `切题预检: ${tr.level || 'on_topic'}（${tr.reason || '—'}）`,
            `词数预检: ${m.total_words != null ? m.total_words : '—'}（very_short=${examSignals.very_short_turn ? '是' : '否'}；short=${examSignals.short_turn ? '是' : '否'}）`,
            `结构预检: SVO+and主导=${gs.svo_and_dominant ? '是' : '否'}；简单切开=${gs.simple_split ? '是' : '否'}；假关系从句约 ${gs.fake_relative_count || 0} 处`,
            `开场复述题目: ${examSignals.question_echo ? '是' : '否'}`,
            examSignals.echo_excerpt ? `复述片段: ${examSignals.echo_excerpt}` : '',
            `模板/背稿感: ${examSignals.formulaic ? '偏强' : '不明显'}`,
            examSignals.chinglish && examSignals.chinglish.length ? `疑似中式搭配: ${examSignals.chinglish.join('；')}` : '',
            examSignals.scoring_hint ? `取证线索（非档位命令）: ${examSignals.scoring_hint}` : ''
        ].filter(Boolean).join('\n');
        const originalAudio = opts.originalAudio || null;
        const heardThisAttempt = !!(originalAudio && originalAudio.reliable && originalAudio.band != null);
        const hasAudio = !!(this.recordingBlob || this.audioBlob || this.lastAudioBlob || (this.lastRecordingDurationS > 0));
        // Omni / 强制听原音优先；否则认本地波形；再退到 degraded / transcript_only
        const listeningConditions = (opts && opts.forceListening)
            || (heardThisAttempt ? 'complete_audio' : null)
            || (opts && opts.listeningConditions)
            || (hasAudio ? 'degraded_audio' : 'transcript_only');
        this._scoreContext = {
            listeningConditions,
            hasOriginalAudio: !!(opts.hasOriginalAudio || heardThisAttempt || opts.forceListening === 'complete_audio'),
            heardAudio: heardThisAttempt || opts.forceListening === 'complete_audio',
            originalAudio: heardThisAttempt ? originalAudio : null,
            material: `仅 ${partLabel} 练习作答`,
            topics: q.q || q.title || '',
            studentLabel: '练习考生',
            transcript: m.transcript || transcript,
            part
        };
        if (!engine) {
            return `请按 FC/LR/GRA/PR 整档评分并输出 JSON。\n题目：${q.q || ''}\n回答：${transcript}`;
        }
        return engine.buildUserPrompt({
            mode: 'practice',
            listeningConditions: this._scoreContext.listeningConditions,
            hasOriginalAudio: this._scoreContext.hasOriginalAudio,
            originalAudio: heardThisAttempt ? originalAudio : null,
            material: this._scoreContext.material,
            topics: this._scoreContext.topics,
            studentLabel: '练习考生',
            transcript: m.transcript || transcript,
            metrics: m,
            questionBlock,
            localSignals
        });
    }

    // 渲染 AI 评分结果（优先 JSON）
    renderAIResult(aiResponse, evalKey = null) {
        const parsed = this.parseAIEvaluation(aiResponse);
        const html = this.renderScoreHTML(parsed);
        const key = evalKey || this.currentQuestionKey();
        if (key) {
            const prev = this.questionSessions[key] || {};
            this.questionSessions[key] = {
                ...prev,
                transcript: parsed.transcript || prev.transcript || this.transcript || '',
                aiHtml: html,
                aiVisible: true,
                aiEvaluateEnabled: true,
                feedbackVisible: true,
                overall: parsed.overallNum != null ? Number(parsed.overallNum) : prev.overall
            };
            const q = (this._evalContext && this._evalContext.q)
                || (this.data.categories[this.currentCategoryIndex]
                    && this.data.categories[this.currentCategoryIndex].questions[this.currentQuestionIndex]);
            if (q && parsed.overallNum != null && !isNaN(Number(parsed.overallNum))) {
                this.recordBestScore(q, parsed.overallNum);
            }
        }
        // 已切到别的题：只写入缓存，不覆盖当前页
        if (key && key !== this.currentQuestionKey()) {
            this.reportScoreToParent(parsed);
            return;
        }
        const contentDiv = document.getElementById('resultContent');
        const resultDiv = document.getElementById('aiResult');
        if (contentDiv) contentDiv.innerHTML = html;
        if (resultDiv) resultDiv.style.display = 'block';
        this.reportScoreToParent(parsed);
        this.setPracticeButtonMode('again');
        this.persistLoadedQuestionSession();
    }

    reportScoreToParent(parsed) {
        if (!parsed || window.parent === window) return;
        const params = new URLSearchParams(window.location.search);
        const moduleType = params.get('module_type') || 'speaking';
        // 学习/测试模式均上报 AI Band；学习时长仍由主站 iframe 关闭时统计
        const overall = Number(parsed.overallNum != null ? parsed.overallNum : parsed.overall);
        if (!overall || isNaN(overall)) return;
        const endedAt = new Date().toISOString();
        const durationSeconds = Math.max(0, Math.round((Date.now() - (this._sessionStartedAt || Date.now())) / 1000));
        window.parent.postMessage({
            type: 'genericTestComplete',
            completed: true,
            moduleType: moduleType,
            testType: 'speaking_ai_score',
            score: overall,
            scorePercent: overall,
            correctCount: 0,
            totalCount: 0,
            durationSeconds: durationSeconds,
            startedAt: new Date(Date.now() - durationSeconds * 1000).toISOString(),
            endedAt: endedAt,
            details: [{
                fluency: parsed.fluency,
                vocabulary: parsed.vocabulary,
                grammar: parsed.grammar,
                pronunciation: parsed.pronunciation,
                overall: parsed.overall,
                question: (this._evalContext && this._evalContext.q && this._evalContext.q.q) || '',
                transcript: parsed.transcript || this.transcript || ''
            }]
        }, '*');
    }
    
    // 单项分：1–9 整数；无效时返回 null（禁止默认补 5）
    pickBandScore(v, fallback = null) {
        const toInt = (x) => Math.max(1, Math.min(9, Math.round(Number(x))));
        const n = Number(v);
        if (!isNaN(n) && n > 0) return toInt(n);
        if (fallback != null && fallback !== '') {
            const f = Number(fallback);
            if (!isNaN(f) && f > 0) return toInt(f);
        }
        return null;
    }

    // 雅思 overall：四项平均后 .25 进 .5，.75 进整
    ieltsOverallRound(avg) {
        if (window.SpeakingScoreEngine) {
            return window.SpeakingScoreEngine.ieltsOverallRound(avg);
        }
        const n = Number(avg);
        if (isNaN(n)) return 0;
        const floored = Math.floor(n);
        const decimal = n - floored;
        if (decimal < 0.25) return floored;
        if (decimal < 0.75) return floored + 0.5;
        return floored + 1;
    }

    bandScoreFromNode(node) {
        if (node == null) return null;
        if (typeof node === 'number' || typeof node === 'string') return Number(node);
        if (typeof node === 'object') {
            return Number(node.band ?? node.score ?? node.value ?? NaN);
        }
        return null;
    }

    justificationFromNode(node, extraKeys = []) {
        if (!node || typeof node !== 'object') return '';
        const parts = [];
        if (node.justification) parts.push(String(node.justification));
        for (const k of extraKeys) {
            if (node[k]) parts.push(String(node[k]));
        }
        return parts.filter(Boolean).join(' ');
    }

    /**
     * 打分包要求 FC/LR/GRA（及有原音时的 PR）必须有整档。
     * 若首轮 JSON 缺项：不报错、不补默认 5，按打分包再要模型补全一次。
     */
    async ensurePackScoresComplete(aiResponse, scoreCtx) {
        const engine = window.SpeakingScoreEngine;
        if (!engine || typeof engine.parseAiResponse !== 'function') return aiResponse;
        const ctx = Object.assign({
            listeningConditions: 'transcript_only',
            transcript: this.transcript || ''
        }, scoreCtx || this._scoreContext || {});
        let text = String(aiResponse || '');
        let report = engine.parseAiResponse(text, ctx);
        let missing = engine.requiredMissingCriteria(report, ctx);
        if (!missing.length) return text;

        if (!this.aiConfigured) {
            console.warn('评分缺项且无文本 AI 可补全：', missing.join('、'));
            return text;
        }
        try {
            const repairPrompt = engine.buildScoreRepairPrompt(text, missing, ctx);
            const response = await fetch('/api/ai/messages', {
                method: 'POST',
                credentials: 'include',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    max_tokens: 8000,
                    temperature: 0.1,
                    system: this.getSpeakingSystemPrompt(),
                    messages: [{ role: 'user', content: repairPrompt }]
                })
            });
            if (!response.ok) return text;
            const data = await response.json();
            const repaired =
                (data.content && data.content[0] && data.content[0].text) ||
                (data.choices && data.choices[0] && data.choices[0].message && data.choices[0].message.content) ||
                data.text ||
                data.output ||
                '';
            if (!repaired) return text;
            const repairedReport = engine.parseAiResponse(repaired, ctx);
            const stillMissing = engine.requiredMissingCriteria(repairedReport, ctx);
            if (stillMissing.length) {
                console.warn('补全后仍缺分项：', stillMissing.join('、'));
            }
            return repaired;
        } catch (err) {
            console.warn('打分包缺项补全失败', err);
            return text;
        }
    }

    // 从 AI 返回中提取结构化评分（兼容新旧 JSON）
    parseAIEvaluation(aiResponse) {
        const engine = window.SpeakingScoreEngine;
        const ctx = this._scoreContext || {
            listeningConditions: 'transcript_only',
            material: '练习作答',
            transcript: this.transcript || ''
        };
        if (!engine) {
            throw new Error('缺少 SpeakingScoreEngine（打分包 v1.3）');
        }
        const report = engine.parseAiResponse(aiResponse, ctx);
        const tipSample = this.buildSampleFromTips(
            (this._evalContext && this._evalContext.cat) || (this.data && this.data.categories && this.data.categories[this.currentCategoryIndex]),
            (this._evalContext && this._evalContext.q) || null
        );
        const view = engine.toPracticeView(report, {
            transcript: ctx.transcript || this.transcript || '',
            sampleAnswer: (tipSample && tipSample.text) || '',
            tipMeta: tipSample || null,
            evalDurationS: (this._evalContext && this._evalContext.durationS) || this.lastRecordingDurationS || null
        });
        return view;
    }

    mergePragmaticIssues(aiPragmatic, examSignals, detailed) {
        const base = (aiPragmatic && typeof aiPragmatic === 'object') ? { ...aiPragmatic } : {};
        const nat = detailed && detailed.fluency && detailed.fluency.naturalness;
        const chFromLr = detailed && detailed.vocabulary && Array.isArray(detailed.vocabulary.chinglish_flags)
            ? detailed.vocabulary.chinglish_flags : [];

        const repeats = base.repeats_question && typeof base.repeats_question === 'object'
            ? { ...base.repeats_question } : {};
        if (examSignals.question_echo || (nat && nat.repeats_question)) {
            repeats.detected = true;
            repeats.evidence = repeats.evidence
                || (nat && nat.repetition_evidence)
                || examSignals.echo_excerpt
                || '开场疑似复述题目';
            repeats.impact = repeats.impact
                || '考官认为这极不自然；FC 可仍是 6，但会挡住 6.5+';
            repeats.fix = repeats.fix
                || '直接作答，不要把题目整句说回去。';
        } else {
            repeats.detected = !!repeats.detected;
            repeats.evidence = repeats.evidence || '';
            repeats.impact = repeats.impact || '';
            repeats.fix = repeats.fix || '';
        }

        const rehearsed = base.sounds_rehearsed && typeof base.sounds_rehearsed === 'object'
            ? { ...base.sounds_rehearsed } : {};
        if (examSignals.formulaic || (nat && nat.sounds_rehearsed)) {
            rehearsed.detected = true;
            rehearsed.evidence = rehearsed.evidence
                || (nat && nat.rehearsal_evidence)
                || (examSignals.formulaic_hits && examSignals.formulaic_hits.join('；'))
                || '模板/背稿感偏强';
            rehearsed.impact = rehearsed.impact
                || '听起来过度准备会拉低自然度，发音项难以上 6.5–7';
            rehearsed.fix = rehearsed.fix
                || '减少套句，用真实细节即兴回答；答完后练追问。';
        } else {
            rehearsed.detected = !!rehearsed.detected;
            rehearsed.evidence = rehearsed.evidence || '';
            rehearsed.impact = rehearsed.impact || '';
            rehearsed.fix = rehearsed.fix || '';
        }

        let chinglish = Array.isArray(base.chinglish_expressions) ? base.chinglish_expressions.slice() : [];
        chFromLr.forEach(f => {
            if (!f || !f.expression) return;
            if (!chinglish.some(x => String(x.expression || '').toLowerCase() === String(f.expression).toLowerCase())) {
                chinglish.push({
                    expression: f.expression,
                    intended_meaning: f.likely_intended || f.intended_meaning || '',
                    natural_alternative: f.natural_alternative || '',
                    severity: f.severity || 'medium'
                });
            }
        });
        (examSignals.chinglish || []).forEach(label => {
            const expr = String(label).split('（')[0].trim();
            if (!expr) return;
            if (!chinglish.some(x => String(x.expression || '').toLowerCase().includes(expr.toLowerCase()))) {
                chinglish.push({
                    expression: expr,
                    intended_meaning: '可能来自中文直译',
                    natural_alternative: '换成地道搭配',
                    severity: 'medium'
                });
            }
        });

        return {
            repeats_question: repeats,
            sounds_rehearsed: rehearsed,
            chinglish_expressions: chinglish,
            answers_question: examSignals.topic_relevance && examSignals.topic_relevance.level === 'off_topic'
                ? { detected: false, evidence: examSignals.topic_relevance.reason || '本地预检：答非所问' }
                : (base.answers_question || { detected: true, evidence: '' })
        };
    }

    ensureNaturalnessInFc(fcDetailed, examSignals, pragmatic) {
        const d = (fcDetailed && typeof fcDetailed === 'object') ? { ...fcDetailed } : {};
        const nat = (d.naturalness && typeof d.naturalness === 'object') ? { ...d.naturalness } : {};
        const rq = pragmatic && pragmatic.repeats_question;
        const sr = pragmatic && pragmatic.sounds_rehearsed;
        nat.repeats_question = !!(nat.repeats_question || (rq && rq.detected) || examSignals.question_echo);
        nat.repetition_evidence = nat.repetition_evidence || (rq && rq.evidence) || examSignals.echo_excerpt || '';
        nat.sounds_rehearsed = !!(nat.sounds_rehearsed || (sr && sr.detected) || examSignals.formulaic);
        nat.rehearsal_evidence = nat.rehearsal_evidence || (sr && sr.evidence)
            || ((examSignals.formulaic_hits || []).join('；')) || '';
        if (!nat.assessment) {
            if (nat.repeats_question || nat.sounds_rehearsed) {
                nat.assessment = '流利度或可到 6，但自然度不足：存在复述题目和/或模板感，冲 6.5 需先改掉。';
            } else {
                nat.assessment = '未检出明显复述题目或强模板感。';
            }
        }
        d.naturalness = nat;
        return d;
    }

    ensureChinglishInLr(lrDetailed, examSignals, pragmatic) {
        const d = (lrDetailed && typeof lrDetailed === 'object') ? { ...lrDetailed } : {};
        let flags = Array.isArray(d.chinglish_flags) ? d.chinglish_flags.slice() : [];
        const fromPrag = (pragmatic && pragmatic.chinglish_expressions) || [];
        fromPrag.forEach(c => {
            if (!c || !c.expression) return;
            if (!flags.some(f => String(f.expression || '').toLowerCase() === String(c.expression).toLowerCase())) {
                flags.push({
                    expression: c.expression,
                    likely_intended: c.intended_meaning || '',
                    natural_alternative: c.natural_alternative || '',
                    severity: c.severity || 'medium'
                });
            }
        });
        d.chinglish_flags = flags;
        return d;
    }

    appendPragmaticToFcReason(reason, pragmatic) {
        let text = String(reason || '').trim();
        const rq = pragmatic && pragmatic.repeats_question;
        const sr = pragmatic && pragmatic.sounds_rehearsed;
        const bits = [];
        if (rq && rq.detected && !/复述题目|重复问题|echo/i.test(text)) {
            bits.push('开场有复述题目，自然度不足，FC 可到 6 但难冲更高');
        }
        if (sr && sr.detected && !/背稿|模板|rehears/i.test(text)) {
            bits.push('听起来偏模板/背稿');
        }
        if (!bits.length) return text;
        return text ? (text + ' ' + bits.join('；') + '。') : (bits.join('；') + '。');
    }

    appendPragmaticToLrReason(reason, pragmatic) {
        let text = String(reason || '').trim();
        const ch = (pragmatic && pragmatic.chinglish_expressions) || [];
        if (!ch.length || /中式英语|chinglish/i.test(text)) return text;
        const bits = ch.slice(0, 3).map(c => `「${c.expression || ''}」`).filter(x => x !== '「」');
        if (!bits.length) return text;
        const note = `中式英语：${bits.join('、')}` + (ch.length >= 2 ? '（多处→LR 倾向 5）' : '');
        return text ? (text + ' ' + note) : note;
    }

    summarizeFcReason(fc) {
        const da = fc && fc.detailed_analysis;
        const parts = [];
        if (fc && fc.justification) parts.push(String(fc.justification));
        if (da && da.summary) parts.push(String(da.summary));
        else {
            if (fc && fc.fluency_evidence) parts.push(String(fc.fluency_evidence));
            if (fc && fc.coherence_evidence) parts.push(String(fc.coherence_evidence));
            if (da && da.fluency && da.fluency.wpm_assessment) parts.push(String(da.fluency.wpm_assessment));
            if (da && da.coherence && da.coherence.topic_development) parts.push(String(da.coherence.topic_development));
        }
        const nat = da && da.naturalness;
        if (nat) {
            if (nat.assessment) parts.push(String(nat.assessment));
            else if (nat.repeats_question || nat.sounds_rehearsed) {
                const bits = [];
                if (nat.repeats_question) bits.push('复述题目');
                if (nat.sounds_rehearsed) bits.push('模板/背稿感');
                parts.push('自然度：' + bits.join('、'));
            }
        }
        return parts.filter(Boolean).join(' ');
    }

    summarizeLrReason(lr) {
        const da = lr && lr.detailed_analysis;
        const parts = [];
        if (lr && lr.justification) parts.push(String(lr.justification));
        if (da && da.summary) parts.push(String(da.summary));
        if (Array.isArray(lr && lr.issues_found) && lr.issues_found.length) {
            parts.push('问题：' + lr.issues_found.slice(0, 3).join('；'));
        }
        if (da && da.collocation && Array.isArray(da.collocation.errors) && da.collocation.errors.length) {
            const bits = da.collocation.errors.slice(0, 2).map(e =>
                `「${e.wrong || ''}」→「${e.correct || ''}」`
            );
            parts.push('搭配：' + bits.join('；'));
        }
        const ch = da && Array.isArray(da.chinglish_flags) ? da.chinglish_flags : [];
        if (ch.length) {
            const bits = ch.slice(0, 3).map(f => {
                const alt = f.natural_alternative ? `→「${f.natural_alternative}」` : '';
                return `「${f.expression || ''}」${alt}`;
            });
            parts.push('中式英语：' + bits.join('；'));
        }
        return parts.filter(Boolean).join(' ');
    }

    summarizeGrammarReason(gra) {
        const da = gra && gra.detailed_analysis;
        const parts = [];
        if (gra && gra.justification) parts.push(String(gra.justification));
        if (da && da.summary) parts.push(String(da.summary));
        const errors = (da && Array.isArray(da.errors) && da.errors)
            || (Array.isArray(gra && gra.errors) && gra.errors)
            || [];
        if (errors.length) {
            parts.push(`共检出 ${errors.length} 处语法问题（见下方「语法错误」清单）`);
            const bits = errors.slice(0, 2).map(e => {
                if (!e || typeof e !== 'object') return String(e);
                return `「${e.original || ''}」→「${e.correction || ''}」`;
            });
            parts.push(bits.join('；'));
        } else {
            parts.push('未检出明显语法错误条目（若回答偏短，仍可能句式单一）。');
        }
        if (da && da.error_statistics && da.error_statistics.most_frequent_error) {
            parts.push('最常见错误：' + da.error_statistics.most_frequent_error);
        }
        if (da && da.sentence_variety && da.sentence_variety.assessment) {
            parts.push(String(da.sentence_variety.assessment));
        }
        return parts.filter(Boolean).join(' ');
    }

    countGrammarErrors(grammarDetailed) {
        if (!grammarDetailed || !Array.isArray(grammarDetailed.errors)) return 0;
        return grammarDetailed.errors.length;
    }

    stripSentencePunct(s) {
        return String(s || '').replace(/[.?!]+$/g, '').trim();
    }

    splitTranscriptSentences(text) {
        const raw = String(text || '').trim();
        if (!raw) return [];
        const parts = raw.match(/[^.?!]+[.?!]+|[^.?!]+$/g) || [raw];
        return parts.map(x => x.trim()).filter(Boolean);
    }

    // ASR 常因停顿把一句拆成 Which? / Was a gift. / From my parents.
    restitchAsrTranscript(transcript) {
        const parts = this.splitTranscriptSentences(transcript);
        if (!parts.length) return { text: '', merges: [], sentences: [] };

        const merges = [];
        const out = [];
        const strip = (s) => this.stripSentencePunct(s);
        const punct = (s) => {
            const m = String(s || '').match(/[.?!]+$/);
            return (m && m[0]) || '.';
        };
        const isRelAlone = (s) => /^(which|that|who|whom|whose)$/i.test(strip(s));
        const isCoordAlone = (s) => /^(and|but|or|so)$/i.test(strip(s));
        const startsPrep = (s) => /^(from|with|to|for|in|at|of|about|by|on)\b/i.test(strip(s));
        const startsPredicate = (s) => /^(been|being|was|were|is|are|am|have|has|had|gave|made|got|went|go|going|done|given)\b/i.test(strip(s));
        const endsOpen = (s) => /\b(i(?:'ve| have) often|used to|gave me|it was a gift|it is a gift|was a gift|is a gift)$/i.test(strip(s));
        const lowerContinue = (b) => {
            if (/^i\b|^i'/i.test(b)) return b;
            return b.charAt(0).toLowerCase() + b.slice(1);
        };

        for (let i = 0; i < parts.length; i++) {
            let cur = parts[i];
            while (i + 1 < parts.length) {
                const next = parts[i + 1];
                const a = strip(cur);
                const b = strip(next);
                let joined = null;

                if (isRelAlone(cur) && startsPredicate(next)) {
                    joined = `${a} ${lowerContinue(b)}`;
                } else if (isCoordAlone(cur) && b.split(/\s+/).length >= 2) {
                    joined = `${a} ${lowerContinue(b)}`;
                } else if (/\bi(?:'ve| have) often$/i.test(a) && /^(been|gone|going|go|went)\b/i.test(b)) {
                    joined = `${a} ${lowerContinue(b)}`;
                } else if (startsPrep(next) && b.split(/\s+/).length <= 6 && a.split(/\s+/).length >= 2) {
                    // It was a gift. From my parents. → 介词短语续接
                    joined = `${a} ${lowerContinue(b)}`;
                } else if (endsOpen(cur) && startsPredicate(next) && b.split(/\s+/).length <= 8) {
                    joined = `${a} ${lowerContinue(b)}`;
                }

                if (!joined) break;
                merges.push({ from: [cur, next], to: joined });
                cur = joined + punct(next);
                i++;
            }
            out.push(cur);
        }

        return { text: out.join(' '), merges, sentences: out };
    }

    looksLikeCompleteClause(sentence) {
        const s = this.stripSentencePunct(sentence);
        if (!s) return false;
        const words = s.split(/\s+/).filter(Boolean);
        if (words.length >= 3 && /^(i|you|he|she|it|we|they|this|that)\b/i.test(s)
            && /\b(was|were|is|are|am|have|has|had|went|go|going|used|gave|made|feel|felt|been|like|liked|love|loved|want|wanted|do|did|does)\b/i.test(s)) {
            return true;
        }
        // 回拼后的关系从句：which was a gift from my parents
        if (words.length >= 4 && /^(which|that|who)\b/i.test(s)
            && /\b(was|were|is|are|have|has|had|gave|made)\b/i.test(s)) {
            return true;
        }
        return false;
    }

    isLikelyTrueFragment(sentence) {
        const s = this.stripSentencePunct(sentence);
        if (!s || this.looksLikeCompleteClause(s)) return false;
        const words = s.split(/\s+/).filter(Boolean);
        if (words.length === 0 || words.length > 8) return false;
        if (/^(yes|yeah|yep|no|nope|sure|absolutely|exactly|okay|ok|of course|definitely)\b/i.test(s)) return false;
        // 仅句首介词/分词/光杆谓语才可能是真残缺；不再用全文匹配 To，避免误伤 went to park
        // Where's... 是完整疑问句，不算残缺
        if (/^(from|with|for|in|at|of|about|by|on|been|being)\b/i.test(s)) return true;
        if (/^(and|but|or|so)$/i.test(s)) return true;
        if (/^(was|were|is|are|am|gave|made)\b/i.test(s) && !/^(it|this|that|he|she|they|i|we|you)\b/i.test(s)) return true;
        if (/^to\b/i.test(s) && words.length <= 4) return true; // 独立短句 To park. 才算
        if (/^i(?:'ve| have) often$/i.test(s)) return true;
        // It gave me / And it gave me：交给专门规则报缺宾语，这里不整句当残缺
        return false;
    }

    filterAsrFalseFragmentErrors(errors, stitch) {
        const list = Array.isArray(errors) ? errors : [];
        const rest = String(stitch && stitch.text || '').toLowerCase().replace(/\s+/g, ' ');
        const mergeBlob = (stitch && stitch.merges || [])
            .map(m => (m.from || []).concat(m.to || '').join(' '))
            .join(' ')
            .toLowerCase();

        return list.filter(e => {
            if (!e || typeof e !== 'object') return true;
            const typ = String(e.type || '').toLowerCase();
            if (typ !== 'sentence_structure' && typ !== 'fragment') return true;
            const orig = this.stripSentencePunct(e.original).toLowerCase();
            if (!orig) return true;

            // Which? / And? 单独成“句”：几乎肯定是 ASR 停顿
            if (/^(which|that|who|whom|whose|and|but|or|so)$/.test(orig)) return false;

            // 已被回拼进完整小句的 From my parents / Was a gift 等才丢弃
            // （And it gave me 虽回拼但仍缺宾语，不能丢）
            if (mergeBlob.includes(orig) && rest.includes(orig)) {
                const parent = (stitch.sentences || []).find(sent =>
                    this.stripSentencePunct(sent).toLowerCase().includes(orig)
                );
                if (parent && this.looksLikeCompleteClause(parent)) return false;
                if (parent && /^(from|with|for|in|at|of|about|by|on|which|that|who)\b/i.test(orig)
                    && orig.split(/\s+/).length <= 5
                    && !this.isLikelyTrueFragment(parent)) {
                    return false;
                }
            }

            // 完整句里的 to park 不是残缺句（冠词问题另报）
            if (/^(to )?park$/.test(orig) || /^to park$/.test(orig)) return false;
            if (/went to park|been to park|go to park|going to park/.test(orig)
                && /残缺|半截|完整主谓|sentence fragment/i.test(String(e.explanation || ''))) {
                return false;
            }

            // 回拼后已是完整小句，不再保留对该碎片的结构错误
            if (stitch && Array.isArray(stitch.sentences)) {
                const covered = stitch.sentences.some(sent => {
                    const s = this.stripSentencePunct(sent).toLowerCase();
                    return s.includes(orig) && this.looksLikeCompleteClause(sent);
                });
                if (covered && orig.split(/\s+/).length <= 5) return false;
            }
            return true;
        });
    }

    detectLocalGrammarIssues(transcript) {
        const stitch = this.restitchAsrTranscript(transcript);
        const t = stitch.text || String(transcript || '').trim();
        if (!t) return [];
        const errors = [];
        const push = (original, correction, type, explanation, severity = 'high') => {
            if (!original) return;
            const key = original.toLowerCase();
            if (errors.some(e => String(e.original || '').toLowerCase() === key)) return;
            errors.push({ original, correction, type, explanation, severity, source: 'local' });
        };

        // 残缺句：只在回拼后仍不完整的独立短句上判定
        (stitch.sentences.length ? stitch.sentences : this.splitTranscriptSentences(t)).forEach(raw => {
            if (!this.isLikelyTrueFragment(raw)) return;
            const original = this.stripSentencePunct(raw);
            push(
                original,
                '补成完整句（含主语和谓语）',
                'sentence_structure',
                '回拼停顿断句后仍缺少完整主谓结构。',
                'high'
            );
        });

        // I've often. 单独成句（回拼后仍孤立才报）
        (stitch.sentences || []).forEach(raw => {
            const s = this.stripSentencePunct(raw);
            if (/^i(?:'ve| have) often$/i.test(s)) {
                push(
                    s,
                    "I've often been to the park",
                    'sentence_structure',
                    '频次副词后缺少主要动词和宾语，句子不完整。',
                    'high'
                );
            }
        });

        // been/go/went to park 缺冠词（完整句也要报，但类型是 article）
        if (/\b(?:been|go|went|going)\s+to park\b/i.test(t) || /\bto park\b/i.test(t)) {
            const m = t.match(/\b(?:been|go|went|going)\s+to park\b/i) || t.match(/\bto park\b/i);
            push(
                (m && m[0]) || 'to park',
                String(m && m[0] || 'to park').replace(/\bto park\b/i, 'to the park'),
                'article',
                'park 前通常需要定冠词 the；这不是残缺句。',
                'medium'
            );
        }

        // It gave me. 宾语残缺（回拼后仍无后续宾语）
        (stitch.sentences || []).forEach(raw => {
            const s = this.stripSentencePunct(raw);
            if (/\bit gave me$/i.test(s)) {
                push(
                    'It gave me',
                    'It made me feel very happy / It gave me a lot of happiness',
                    'sentence_structure',
                    'gave me 后缺少宾语，句子不完整。',
                    'high'
                );
            }
        });

        // some happy / gave me some happy
        if (/\b(some|a|an)\s+happy\b/i.test(t)) {
            const m = t.match(/\b(?:gave me )?(?:some|a|an)\s+happy\b/i);
            push(
                (m && m[0]) || 'some happy',
                'made me happy / some happiness',
                'word_form',
                'happy 是形容词，不能直接当名词宾语。',
                'high'
            );
        }

        return this.filterAsrFalseFragmentErrors(errors, stitch);
    }

    mergeGrammarDetailedAnalysis(existingDetailed, graNode, transcript) {
        const base = (existingDetailed && typeof existingDetailed === 'object')
            ? { ...existingDetailed }
            : {};
        const stitch = this.restitchAsrTranscript(transcript);
        let errors = [];
        if (Array.isArray(base.errors)) errors = errors.concat(base.errors);
        if (graNode && Array.isArray(graNode.errors)) errors = errors.concat(graNode.errors);
        // 去掉 AI 把 ASR 停顿断句误标成的残缺句
        errors = this.filterAsrFalseFragmentErrors(errors, stitch);
        const local = this.detectLocalGrammarIssues(transcript);
        local.forEach(e => {
            const key = String(e.original || '').toLowerCase();
            if (!errors.some(x => String(x.original || '').toLowerCase().includes(key) || key.includes(String(x.original || '').toLowerCase()))) {
                errors.push(e);
            }
        });
        errors = this.filterAsrFalseFragmentErrors(errors, stitch);
        // 去重
        const seen = new Set();
        errors = errors.filter(e => {
            const k = String(e && e.original || '').toLowerCase().replace(/\s+/g, ' ').trim();
            if (!k || seen.has(k)) return false;
            seen.add(k);
            return true;
        });

        const byType = {};
        errors.forEach(e => {
            const typ = String(e.type || 'other').toLowerCase();
            byType[typ] = (byType[typ] || 0) + 1;
        });
        let most = '';
        let mostN = 0;
        Object.keys(byType).forEach(k => {
            if (byType[k] > mostN) { mostN = byType[k]; most = k; }
        });
        const wordCount = Math.max(1, this.countTranscriptWords(transcript));
        const density = Math.round((errors.length / wordCount) * 1000) / 10;

        base.errors = errors;
        base.error_statistics = {
            ...(base.error_statistics || {}),
            total_errors: errors.length,
            by_type: { ...(base.error_statistics && base.error_statistics.by_type || {}), ...byType },
            most_frequent_error: most || (base.error_statistics && base.error_statistics.most_frequent_error) || '',
            error_density_per_100_words: density
        };
        if (!base.summary) {
            base.summary = errors.length
                ? `检出 ${errors.length} 处语法问题，短板主要在句型完整度/准确性；先把残缺句补全再谈复杂句。`
                : '未检出明显残缺句或基础语法硬伤；可继续增加复杂句式。';
        }
        return base;
    }

    summarizePronReason(pron) {
        const da = pron && pron.detailed_analysis;
        const parts = [];
        if (pron && pron.justification) parts.push(String(pron.justification));
        if (da && da.assessment) parts.push(String(da.assessment));
        const signals = (da && da.signals_found)
            || (Array.isArray(pron && pron.signals) && pron.signals)
            || [];
        if (Array.isArray(signals) && signals.length) {
            parts.push('信号：' + signals.slice(0, 3).join('；'));
        }
        return parts.filter(Boolean).join(' ');
    }

    grammarTypeLabel(type) {
        const map = {
            tense: '时态',
            subject_verb_agreement: '主谓一致',
            article: '冠词',
            plural: '单复数',
            preposition: '介词',
            word_form: '词性',
            sentence_structure: '句型结构',
            non_finite: '非谓语',
            subjunctive: '虚拟语气',
            comparative: '比较级',
            other: '其他'
        };
        return map[String(type || '').toLowerCase()] || (type || '其他');
    }
    
    // 从评语中抽出「引用片段」
    extractQuotedSnippets(text) {
        const s = String(text || '');
        const out = [];
        const re = /[「"“]([^」"”]{2,80})[」"”]/g;
        let m;
        while ((m = re.exec(s))) out.push(m[1].trim());
        return out;
    }
    
    // 评语是否扎根于本次转录（引用必须能在转录里找到）
    isReasonGrounded(reason, transcript, requireQuote = true) {
        const r = this.cleanReasonText(reason);
        if (!r) return false;
        if (/[{}]/.test(r) || /standard/i.test(r)) return false;
        const t = (transcript || '').toLowerCase();
        if (!t) return false;
        
        const quotes = this.extractQuotedSnippets(r);
        if (quotes.length) {
            return quotes.every(q => {
                const qq = q.toLowerCase().replace(/\s+/g, ' ').trim();
                // 允许短片段模糊：去掉省略号后检查
                const core = qq.replace(/[.…]+/g, ' ').replace(/\s+/g, ' ').trim();
                if (core.length < 2) return true;
                // 若引用里超过一半实词能在转录找到，算通过
                const words = core.split(/\s+/).filter(w => /[a-z]/i.test(w) && w.length > 2);
                if (!words.length) return t.includes(core);
                const hit = words.filter(w => t.includes(w.toLowerCase())).length;
                return hit / words.length >= 0.6;
            });
        }
        
        if (requireQuote) return false; // 有评语但没引用原话 → 不可靠，改用本地
        
        // 无引用时：禁止出现转录里没有的典型编造词
        const bannedIfAbsent = ['dog', 'dogs', 'happy', 'and i feel', 'job', 'gift from'];
        for (const w of bannedIfAbsent) {
            if (r.toLowerCase().includes(w) && !t.includes(w)) return false;
        }
        return true;
    }
    
    pickGroundedReason(dim, aiReason, transcript, score) {
        const cleaned = this.cleanReasonText(aiReason);
        if (cleaned && this.isReasonGrounded(cleaned, transcript, true)) {
            // 仍做串台检查
            const rules = this.dimensionForbidden()[dim] || [];
            if (!rules.some(re => re.test(cleaned))) return cleaned;
        }
        return this.localDimensionReason(dim, transcript || '', score);
    }
    
    filterGroundedList(arr, transcript) {
        if (!Array.isArray(arr)) return [];
        return arr
            .map(x => String(x || '').trim())
            .filter(x => x && this.isReasonGrounded(x, transcript, false))
            .slice(0, 4);
    }
    
    // 收集学生原话中的典型错误片段
    extractStudentErrorPatterns(transcript) {
        const t = String(transcript || '');
        const patterns = [];
        const checks = [
            /\breally liked my mood\b/i,
            /\bliked my mood\b/i,
            /\blike my mood\b/i,
            /\bwalked to him\b/i,
            /\bwalk to him\b/i,
            /\ba pub\b/i,
            /\bat the dogs\b/i,
            /\ba puppy at\b/i,
            /\bin my\.\s*/i,
            /\bWas [A-Z]/,
            /\bHow about\?/i
        ];
        for (const re of checks) {
            const m = t.match(re);
            if (m) patterns.push(m[0]);
        }
        // 过短残缺句（3 词以内且不像完整答句）
        t.split(/[.!?]+/).map(s => s.trim()).filter(Boolean).forEach(s => {
            const n = s.split(/\s+/).length;
            if (n > 0 && n <= 3 && !/^(yes|no|absolutely|sure|of course)\b/i.test(s)) {
                patterns.push(s);
            }
        });
        return patterns;
    }
    
    sampleStillHasErrors(sample, transcript) {
        const errors = this.extractStudentErrorPatterns(transcript);
        const s = String(sample || '').toLowerCase();
        return errors.some(err => err && s.includes(String(err).toLowerCase()));
    }
    
    isBadImprovementSample(sample, transcript) {
        if (!sample || String(sample).trim().length < 20) return true;
        if (this.isTooSimilarToTranscript(sample, transcript)) return true;
        if (this.sampleStillHasErrors(sample, transcript)) return true;
        return false;
    }
    
    // 改进示例若几乎照抄原话，则判定无效
    isTooSimilarToTranscript(sample, transcript) {
        const norm = (s) => String(s || '')
            .toLowerCase()
            .replace(/[^a-z0-9\s]/g, ' ')
            .replace(/\s+/g, ' ')
            .trim();
        const a = norm(sample);
        const b = norm(transcript);
        if (!a || !b) return true;
        if (a === b) return true;
        const wa = a.split(' ').filter(Boolean);
        const wb = new Set(b.split(' ').filter(Boolean));
        if (wa.length < 8) return a.includes(b) || b.includes(a);
        const hit = wa.filter(w => wb.has(w)).length;
        return (hit / wa.length) >= 0.72; // 更严：超过 72% 相同词就算太像
    }
    
    // 统一纠错替换（保留原意，去掉错误表达）
    applyCommonFixes(text) {
        return String(text || '')
            .replace(/\breally liked my mood\b/gi, 'it really lifted my mood')
            .replace(/\bliked my mood\b/gi, 'lifted my mood')
            .replace(/\blike my mood\b/gi, 'lifts my mood')
            .replace(/\bwalked to him to the park\b/gi, 'walked him to the park')
            .replace(/\bwalked to him\b/gi, 'walked him')
            .replace(/\bwalk to him\b/gi, 'walk him')
            .replace(/\ba pub\b/gi, 'a puppy')
            .replace(/\bat the dogs\b/gi, 'as a pet')
            .replace(/\bHow about\?/gi, '')
            .replace(/\s+/g, ' ')
            .trim();
    }
    
    buildSampleFromTranscript(transcript) {
        const cat = (this._evalContext && this._evalContext.cat) || this.data.categories[this.currentCategoryIndex];
        const q = (this._evalContext && this._evalContext.q) || cat.questions[this.currentQuestionIndex];
        return this.buildSampleFromTips(cat, q).text;
    }
    
    buildForcedImprovement(transcript) {
        return this.buildSampleFromTranscript(transcript);
    }
    
    // 用本题四步提示词块写示范；复合句按题型套《口语复合句专练》实战公式
    buildSampleFromTips(cat, q) {
        const steps = (cat && cat.steps) || [];
        const wordsMap = (q && q.words) || {};
        const chunksOf = (i) => (wordsMap[steps[i]] || []).map(w => String(w).trim()).filter(Boolean);
        const catId = (cat && cat.id) || 'shishi';

        const s0 = chunksOf(0);
        const s1 = chunksOf(1);
        const s2 = chunksOf(2);
        const s3 = chunksOf(3);

        const open = s0.find(w => /^(yes|yeah|sure|absolutely|of course|definitely|exactly|recently)/i.test(w))
            || s0[0]
            || 'Yes, absolutely';
        const usedTo = s0.find(w => /used to/i.test(w));
        const example = s1[0] || 'this';
        const reasonBit = s1.find(w => w !== example) || s1[1] || 'it helps me relax';
        const placeFromS1 = s1.find(w => /home|dorm|school|office|park|city|campus|house|mall|cinema/i.test(w) && w !== example) || '';
        const freq = s2.find(w => /every|once|twice|week|day|often|usually|sometimes|always|spare|free|weekend/i.test(w)) || s2[0] || 'in my spare time';
        const actionBit = s2.find(w => w !== freq) || s2[0] || 'hang out with my friends';
        const placeFromS2 = s2.find(w => /park|home|mall|cinema|gym|school|city/i.test(w)) || '';
        const activityPlace = placeFromS2 || placeFromS1 || '';
        const feelMain = s3.find(w => /mood|happy|enjoy|love|relax|unwind|fun|fascinating|helpful|stress|pleasant/i.test(w)) || s3[0] || 'helps me chill out';
        const feelSub = s3.find(w => w !== feelMain) || 'unwind';
        const opt2 = s2[0] || 'the other option';
        const opt2Feel = s2[1] || s3[0] || 'difficult';

        const usedChunks = [...new Set([
            open, usedTo, example, reasonBit, placeFromS1, freq, actionBit, placeFromS2, feelMain, feelSub, opt2
        ].filter(Boolean))];

        let line1 = String(open).replace(/\.$/, '');
        if (!/yes|sure|absolutely|of course|definitely|exactly|recently|usually|i\b/i.test(line1)) {
            line1 = 'Yes. ' + line1;
        }
        if (!/\.$/.test(line1)) line1 += '.';

        const where = activityPlace ? ` in ${activityPlace}` : '';
        const feelPhrase = /^(really |just )?(lifts?|lifted|makes?|made|helps?|helped|offers?)/i.test(feelMain)
            ? feelMain
            : (/unwind|relax|chill/i.test(feelMain) ? `helps me ${feelMain}` : feelMain);

        let line2 = '';
        let line3 = '';
        let line4 = '';
        let complexType = 'which';
        let complexSentence = '';

        if (catId === 'xihao') {
            // 实战1：Whenever + to do + I find..., which
            line2 = `Whenever I have spare time, I am keen on ${example}${where ? ' ' + where.trim() : ''}.`;
            line3 = `I am crazy about ${actionBit || example} to enjoy myself${where}.`;
            line4 = `I find this activity fascinating, which ${feelPhrase} and offers me a great time to ${feelSub}.`;
            complexType = 'Whenever + to do + I find/which';
            complexSentence = `${line2} ${line4}`;
        } else if (catId === 'xingwei') {
            // 实战2：for the reason that + It is...for me to do + can be seen as
            line2 = `For the reason that ${reasonBit}, I usually choose to ${example}.`;
            line3 = `It is cheerful and enjoyable for me to ${actionBit}${where}.`;
            line4 = `Doing this can be seen as the best way to relieve stress and lift my mood.`;
            complexType = 'for the reason that + It is...for me to do + can be seen as';
            complexSentence = `${line2} ${line3}`;
        } else if (catId === 'guandian') {
            // 实战3：since + to do / which + find it adj to do
            line2 = `Since ${reasonBit}, many people ${example} to ${actionBit || 'take some exercise'}.`;
            line3 = `Besides, people often do this with family or friends, which ${feelPhrase}.`;
            line4 = `They find it relaxing to ${feelSub || 'escape the hustle and bustle of the city'}.`;
            complexType = 'since + which + find it adj to do';
            complexSentence = `${line2} ${line3}`;
        } else if (catId === 'duibi') {
            // 实战4：regarded as + to do / find it adj to do
            line2 = `As for the first option, ${example} is regarded as an easy way to save time and effort.`;
            line3 = `By contrast, regarding the other side, people find it ${opt2Feel} to deal with ${opt2}.`;
            line4 = `Personally, I find ${example} more practical, which ${feelPhrase}.`;
            complexType = 'regarded as + find it adj to do';
            complexSentence = `${line2} ${line3}`;
        } else {
            // 事实陈述：举例 + which / Whenever + I find it
            if (usedTo) {
                if (/^(have|keep|raise|own|go|play|watch|visit)\b/i.test(example)) {
                    line2 = `I ${usedTo} ${example}${placeFromS1 ? ' at ' + placeFromS1 : ''}, which ${feelPhrase}.`;
                } else {
                    line2 = `I ${usedTo} have ${example}${placeFromS1 ? ' at ' + placeFromS1 : ''}, which ${feelPhrase}.`;
                }
            } else if (/^a |^an |^the /i.test(example)) {
                line2 = `For example, I have ${example}${placeFromS1 ? ' at ' + placeFromS1 : ''}, which ${feelPhrase}.`;
            } else {
                line2 = `For example, ${example}${placeFromS1 ? ' at ' + placeFromS1 : ''}, which ${feelPhrase}.`;
            }
            line3 = `Whenever I am free, I usually do this ${freq}${where}.`;
            line4 = `I find it quite enjoyable to keep this habit, which also makes my daily life more colorful.`;
            complexType = 'which + Whenever + I find it';
            complexSentence = line2;
        }

        const tidy = (s) => String(s || '').replace(/\s+/g, ' ').replace(/ at at /g, ' at ').replace(/\s+\./g, '.').trim();
        line2 = tidy(line2); if (line2 && !/\.$/.test(line2)) line2 += '.';
        line3 = tidy(line3); if (line3 && !/\.$/.test(line3)) line3 += '.';
        line4 = tidy(line4); if (line4 && !/\.$/.test(line4)) line4 += '.';

        const text = [line1, line2, line3, line4].filter(Boolean).join(' ').replace(/\s+/g, ' ').trim();

        return {
            text,
            usedChunks,
            complexType,
            complexSentence: tidy(complexSentence)
        };
    }
    
    cleanReasonText(s) {
        let t = String(s || '').trim();
        // 清掉 JSON 残片
        if (!t) return '';
        if (/[{}]/.test(t) || /"standard"/i.test(t) || t.length < 4) return '';
        t = t.replace(/^["'`]+|["'`]+$/g, '').trim();
        return t;
    }
    
    escapeHtml(s) {
        return String(s || '')
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;');
    }

    formatHeatCount(n) {
        const num = Number(n) || 0;
        if (num >= 10000) return `${(num / 10000).toFixed(num >= 100000 ? 0 : 1).replace(/\.0$/, '')}万`;
        if (num >= 1000) return `${(num / 1000).toFixed(1).replace(/\.0$/, '')}k`;
        return String(num);
    }
    
    computeAttemptNo(item) {
        if (!item) return 1;
        if (item.attemptNo != null && !isNaN(Number(item.attemptNo))) {
            return Math.max(1, Number(item.attemptNo));
        }
        const key = item.questionKey || item.title || '';
        const same = (this.practiceHistory || [])
            .filter((h) => h && ((h.questionKey || h.title || '') === key))
            .slice()
            .sort((a, b) => new Date(a.time || 0) - new Date(b.time || 0));
        const idx = same.findIndex((h) => String(h.id) === String(item.id));
        return idx >= 0 ? idx + 1 : Math.max(1, same.length);
    }

    buildPracticeDownloadFilename(title, attemptNo) {
        const stem = String(title || '口语练习')
            .replace(/[\\/:*?"<>|\r\n\t]+/g, ' ')
            .replace(/\s+/g, ' ')
            .trim()
            .slice(0, 48) || '口语练习';
        const n = Math.max(1, Number(attemptNo) || 1);
        return `${stem}_第${n}遍.webm`;
    }

    renderPracticeAudioHTML(p) {
        const last = this.lastSavedPracticeAudio || {};
        const url = (p && p.audioUrl) || last.url || '';
        const attemptNo = (p && p.attemptNo) || last.attemptNo || null;
        const filename = (p && p.downloadFilename)
            || last.downloadFilename
            || this.buildPracticeDownloadFilename(
                (p && (p.questionTitle || p.title)) || '',
                attemptNo || 1
            );
        const downloadUrl = (p && p.downloadUrl)
            || last.downloadUrl
            || ((p && p.audioId)
                ? `/api/speaking/practice-audio/${p.audioId}?download=1`
                : (url ? `${url}${url.includes('?') ? '&' : '?'}download=1` : ''));
        const hours = (p && p.retentionHours) || last.retentionHours || 48;
        const hint = (p && p.retentionHint)
            || last.retentionHint
            || `录音仅在服务器保留 ${hours} 小时，请尽快下载到本地。`;
        const attemptLabel = attemptNo ? `第${this.escapeHtml(String(attemptNo))}遍` : '';
        // 即使暂时还没有可播 URL，也先显示 48 小时提示，避免学生看不到
        const tipBlock = `<div class="practice-audio-retain-tip" style="margin:0 0 12px;padding:12px 14px;background:#fff4e5;border:1px solid #f0c48a;border-left:4px solid #d97706;border-radius:8px;font-size:14px;color:#7c2d12;line-height:1.55;">
            <div style="font-weight:700;margin-bottom:4px;">请尽快下载录音</div>
            <div>${this.escapeHtml(hint)}</div>
            <div style="margin-top:6px;">下载文件名：<code style="background:#fde68a;padding:2px 6px;border-radius:3px;">${this.escapeHtml(filename)}</code>${attemptLabel ? `（${attemptLabel}）` : ''}</div>
            ${downloadUrl ? `<div style="margin-top:10px;"><a class="practice-audio-download-btn" href="${this.escapeHtml(downloadUrl)}" download="${this.escapeHtml(filename)}" style="display:inline-block;padding:8px 14px;background:#b45309;color:#fff;border-radius:6px;text-decoration:none;font-weight:700;">下载录音到本地</a></div>` : ''}
        </div>`;
        if (!url) return tipBlock;
        return `${tipBlock}<div class="practice-audio-box" style="margin:0 0 12px;padding:12px;border:1px solid #d7e0d9;background:#f4f8f5;border-radius:6px;">
            <div style="font-size:13px;color:#3a433d;margin-bottom:8px;">原音回放${attemptLabel ? ` · ${attemptLabel}` : ''}</div>
            <audio controls preload="metadata" src="${this.escapeHtml(url)}" style="width:100%;max-width:420px;"></audio>
        </div>`;
    }

    renderScoreHTML(p) {
        const engine = window.SpeakingScoreEngine;
        const audioHtml = this.renderPracticeAudioHTML(p);
        if (engine && p && p.report) {
            // 练习页不展示「模考独立评分」绿条
            let html = engine.renderReportHTML(p.report, {
                hidePackBanner: true
            });
            const tipChunks = p.tipMeta ? `
                <div class="sample-answer">
                    <h4>改进示例（本题词块）</h4>
                    <div style="margin-bottom:8px;font-size:13px;color:#6b655c;">
                        使用词块：${(p.tipMeta.usedChunks || []).map(c => `<code style="background:#f6efd2;padding:1px 6px;border-radius:2px;margin-right:4px;">${this.escapeHtml(c)}</code>`).join('') || '—'}
                    </div>
                    <div class="sample-text">${this.escapeHtml(p.sampleAnswer || '')}</div>
                </div>` : (p.sampleAnswer ? `
                <div class="sample-answer">
                    <h4>改进示例</h4>
                    <div class="sample-text">${this.escapeHtml(p.sampleAnswer || '')}</div>
                </div>` : '');
            return audioHtml + html + tipChunks;
        }
        // 无 pack 报告时的极简回退
        return `${audioHtml}<div class="overall-score"><div class="overall-label">总体 Band</div><div class="overall-value">${this.escapeHtml(p && p.overall)}</div></div>
            <div class="score-card">
                <div class="score-item"><div class="score-label">FC</div><div class="score-value">${this.escapeHtml(p && p.fluency)}</div></div>
                <div class="score-item"><div class="score-label">LR</div><div class="score-value">${this.escapeHtml(p && p.vocabulary)}</div></div>
                <div class="score-item"><div class="score-label">GRA</div><div class="score-value">${this.escapeHtml(p && p.grammar)}</div></div>
                <div class="score-item"><div class="score-label">PR</div><div class="score-value">${this.escapeHtml(p && p.pronunciation)}</div></div>
            </div>`;
    }

    renderPragmaticIssuesHTML(pragmatic) {
        if (!pragmatic || typeof pragmatic !== 'object') return '';
        const rq = pragmatic.repeats_question || {};
        const sr = pragmatic.sounds_rehearsed || {};
        const ch = Array.isArray(pragmatic.chinglish_expressions) ? pragmatic.chinglish_expressions : [];
        const hasRq = !!rq.detected;
        const hasSr = !!sr.detected;
        const hasCh = ch.length > 0;
        if (!hasRq && !hasSr && !hasCh) return '';

        let html = `<div class="feedback-section" style="border:1px solid #c5d4c8;background:#f3f7f4;border-radius:6px;padding:12px;">
            <h4 style="margin:0 0 8px;">🧭 语用问题（冲 6.5 关键卡点）</h4>
            <p style="margin:0 0 10px;font-size:13px;color:#3a433d;">流利度到 6 仍可能因复述题目、模板感或中式英语卡住更高分。</p>`;

        const card = (title, node) => {
            if (!node || !node.detected) return '';
            return `<div style="margin-bottom:10px;padding:8px 10px;background:#fff;border-radius:4px;border-left:3px solid #5a7d6a;">
                <strong style="font-size:14px;">${title}</strong>
                ${node.evidence ? `<div style="margin-top:4px;font-size:13px;">证据：${this.escapeHtml(node.evidence)}</div>` : ''}
                ${node.impact ? `<div style="font-size:13px;">影响：${this.escapeHtml(node.impact)}</div>` : ''}
                ${node.fix ? `<div style="font-size:13px;">怎么改：${this.escapeHtml(node.fix)}</div>` : ''}
            </div>`;
        };
        html += card('复述题目', rq);
        html += card('听起来像背稿/模板', sr);

        if (hasCh) {
            html += `<div style="margin-top:4px;"><strong style="font-size:14px;">中式英语表达</strong>
                <ul style="margin:6px 0 0;padding-left:18px;font-size:13px;">`;
            ch.slice(0, 6).forEach(c => {
                if (!c || typeof c !== 'object') return;
                const meaning = c.intended_meaning ? `（想说：${this.escapeHtml(c.intended_meaning)}）` : '';
                const alt = c.natural_alternative
                    ? ` → 「${this.escapeHtml(c.natural_alternative)}」`
                    : '';
                html += `<li>「${this.escapeHtml(c.expression || '')}」${meaning}${alt}</li>`;
            });
            html += `</ul></div>`;
        }
        html += `</div>`;
        return html;
    }

    renderGrammarErrorsHTML(grammarDetailed) {
        const g = grammarDetailed;
        if (!g || typeof g !== 'object') return '';
        const errors = Array.isArray(g.errors) ? g.errors : [];
        const stats = g.error_statistics || {};
        let html = `<div class="feedback-section" style="border:1px solid #e8c4a8;background:#fff8f2;border-radius:6px;padding:12px;">
            <h4 style="margin:0 0 8px;">📝 语法错误</h4>`;
        if (g.summary) {
            html += `<p style="margin:0 0 10px;font-size:14px;">${this.escapeHtml(g.summary)}</p>`;
        }
        html += `<div style="font-size:13px;margin-bottom:10px;color:#3a433d;">
            共 ${this.escapeHtml(String(stats.total_errors ?? errors.length))} 处
            ${stats.most_frequent_error ? `；最常见：${this.escapeHtml(this.grammarTypeLabel(stats.most_frequent_error))}` : ''}
            ${stats.error_density_per_100_words != null ? `；密度：${this.escapeHtml(String(stats.error_density_per_100_words))}/100词` : ''}
        </div>`;
        if (!errors.length) {
            html += `<p style="margin:0;font-size:13px;color:#5a635c;">未列出具体错误条目。</p></div>`;
            return html;
        }
        html += `<div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;font-size:13px;">
            <tr style="background:#f8ebe0;text-align:left;">
                <th style="padding:6px;border-bottom:1px solid #e0d6c6;width:88px;">类型</th>
                <th style="padding:6px;border-bottom:1px solid #e0d6c6;">原文 → 正确</th>
                <th style="padding:6px;border-bottom:1px solid #e0d6c6;">解释</th>
            </tr>`;
        errors.slice(0, 15).forEach(e => {
            if (!e || typeof e !== 'object') return;
            const sev = e.severity ? ` <span style="color:#8a6d3b;">(${this.escapeHtml(e.severity)})</span>` : '';
            html += `<tr>
                <td style="padding:6px;border-bottom:1px solid #f0e4d8;white-space:nowrap;">${this.escapeHtml(this.grammarTypeLabel(e.type))}${sev}</td>
                <td style="padding:6px;border-bottom:1px solid #f0e4d8;">「${this.escapeHtml(e.original || '')}」→「${this.escapeHtml(e.correction || '')}」</td>
                <td style="padding:6px;border-bottom:1px solid #f0e4d8;">${this.escapeHtml(e.explanation || '')}</td>
            </tr>`;
        });
        html += `</table></div></div>`;
        return html;
    }

    renderDetailedAnalysisHTML(detailed, options = {}) {
        if (!detailed || typeof detailed !== 'object') return '';
        let html = '';
        const g = detailed.grammar;
        if (g && typeof g === 'object') {
            const variety = g.sentence_variety || {};
            if (!options.skipGrammarErrors) {
                html += this.renderGrammarErrorsHTML(g);
            }
            if (variety.assessment || variety.complex_sentence_ratio != null) {
                html += `<div class="feedback-section"><h4>🔎 语法·句式多样性</h4>
                <div style="font-size:13px;padding:8px 10px;background:#f7f3ea;border-radius:4px;">
                    ${variety.simple_sentences != null ? `简单句 ${this.escapeHtml(String(variety.simple_sentences))}，` : ''}
                    ${variety.compound_sentences != null ? `并列句 ${this.escapeHtml(String(variety.compound_sentences))}，` : ''}
                    ${variety.complex_sentences != null ? `复合句 ${this.escapeHtml(String(variety.complex_sentences))}；` : ''}
                    ${variety.complex_sentence_ratio != null ? `复合句比例 ${this.escapeHtml(String(variety.complex_sentence_ratio))}；` : ''}
                    ${variety.avg_sentence_length_words != null ? `均长 ${this.escapeHtml(String(variety.avg_sentence_length_words))} 词。` : ''}
                    ${variety.assessment ? `<div style="margin-top:4px;">${this.escapeHtml(variety.assessment)}</div>` : ''}
                    ${Array.isArray(variety.structures_missing) && variety.structures_missing.length
                        ? `<div style="margin-top:4px;">可补充结构：${variety.structures_missing.map(x => this.escapeHtml(String(x))).join('、')}</div>`
                        : ''}
                </div></div>`;
            }
        }

        const fc = detailed.fluency;
        if (fc && typeof fc === 'object' && (fc.summary || fc.fluency || fc.coherence || fc.naturalness)) {
            html += `<div class="feedback-section"><h4>🔎 流利度与连贯详细解析</h4>`;
            if (fc.summary) html += `<p style="margin:0 0 8px;font-size:14px;">${this.escapeHtml(fc.summary)}</p>`;
            const f = fc.fluency || {};
            const c = fc.coherence || {};
            const lines = [
                f.wpm_assessment, f.pause_assessment, f.filler_assessment, f.repetition_assessment,
                c.connectives_assessment, c.topic_development
            ].filter(Boolean);
            if (lines.length) {
                html += `<ul style="margin:0;padding-left:18px;font-size:13px;">${lines.map(x => `<li>${this.escapeHtml(String(x))}</li>`).join('')}</ul>`;
            }
            const nat = fc.naturalness;
            if (nat && typeof nat === 'object' && (nat.assessment || nat.repeats_question || nat.sounds_rehearsed)) {
                html += `<div style="margin-top:10px;padding:8px 10px;background:#eef4f0;border-radius:4px;font-size:13px;">
                    <strong>自然度</strong>
                    ${nat.assessment ? `<div style="margin-top:4px;">${this.escapeHtml(String(nat.assessment))}</div>` : ''}
                    ${nat.repeats_question ? `<div>复述题目：${this.escapeHtml(nat.repetition_evidence || '是')}</div>` : ''}
                    ${nat.sounds_rehearsed ? `<div>背稿/模板感：${this.escapeHtml(nat.rehearsal_evidence || '是')}</div>` : ''}
                </div>`;
            }
            html += `</div>`;
        }

        const lr = detailed.vocabulary;
        if (lr && typeof lr === 'object' && (lr.summary || lr.collocation || lr.vocabulary_diversity || (lr.chinglish_flags && lr.chinglish_flags.length))) {
            html += `<div class="feedback-section"><h4>🔎 词汇详细解析</h4>`;
            if (lr.summary) html += `<p style="margin:0 0 8px;font-size:14px;">${this.escapeHtml(lr.summary)}</p>`;
            const collErr = lr.collocation && Array.isArray(lr.collocation.errors) ? lr.collocation.errors : [];
            if (collErr.length) {
                html += `<ul style="margin:0;padding-left:18px;font-size:13px;">${collErr.slice(0, 6).map(e =>
                    `<li>「${this.escapeHtml(e.wrong || '')}」→「${this.escapeHtml(e.correct || '')}」${e.explanation ? '：' + this.escapeHtml(e.explanation) : ''}</li>`
                ).join('')}</ul>`;
            } else if (lr.vocabulary_diversity && lr.vocabulary_diversity.assessment) {
                html += `<p style="margin:0;font-size:13px;">${this.escapeHtml(lr.vocabulary_diversity.assessment)}</p>`;
            }
            const chFlags = Array.isArray(lr.chinglish_flags) ? lr.chinglish_flags : [];
            if (chFlags.length) {
                html += `<div style="margin-top:10px;font-size:13px;"><strong>中式英语标记</strong>
                    <ul style="margin:6px 0 0;padding-left:18px;">${chFlags.slice(0, 6).map(f =>
                        `<li>「${this.escapeHtml(f.expression || '')}」${f.natural_alternative ? '→「' + this.escapeHtml(f.natural_alternative) + '」' : ''}${f.likely_intended ? '（' + this.escapeHtml(f.likely_intended) + '）' : ''}</li>`
                    ).join('')}</ul></div>`;
            }
            html += `</div>`;
        }

        const pr = detailed.pronunciation;
        if (pr && typeof pr === 'object' && (pr.assessment || (pr.signals_found && pr.signals_found.length))) {
            html += `<div class="feedback-section"><h4>🔎 发音详细解析</h4>`;
            if (pr.assessment) html += `<p style="margin:0 0 8px;font-size:14px;">${this.escapeHtml(pr.assessment)}</p>`;
            const sig = [].concat(pr.signals_found || [], pr.word_duration_issues || [], pr.asr_anomalies || []).filter(Boolean);
            if (sig.length) {
                html += `<ul style="margin:0;padding-left:18px;font-size:13px;">${sig.slice(0, 6).map(x => `<li>${this.escapeHtml(String(x))}</li>`).join('')}</ul>`;
            }
            html += `</div>`;
        }

        return html;
    }
    
    // 各维度禁止串台（仅强串台才丢弃；语法评语允许提「错误用词形式」）
    dimensionForbidden() {
        return {
            fluency: [/词汇资源/, /lexical resource/i, /pronunciation/i, /发音清晰/, /发音问题/],
            lexical: [/流利度与连贯/, /fluency & coherence/i, /pronunciation/i, /发音清晰/, /长停顿/],
            grammar: [/流利度与连贯/, /fluency & coherence/i, /pronunciation/i, /发音清晰/, /语速 WPM/i],
            pronunciation: [/时态不一致/, /主谓一致/, /lexical resource/i, /词汇资源/, /复杂句型/]
        };
    }

    resolveDimensionReason(dim, aiReason, transcript, score) {
        const cleaned = this.cleanReasonText(aiReason);
        if (cleaned && cleaned.length >= 12) {
            const rules = this.dimensionForbidden()[dim] || [];
            const heavilyCross = rules.filter(re => re.test(cleaned)).length >= 2;
            if (!heavilyCross) return cleaned;
        }
        // 有实质内容但略串台：仍优先 AI，去掉明显他维标签后返回
        if (cleaned && cleaned.length >= 20) {
            return cleaned
                .replace(/\b(Fluency|Vocabulary|Lexical|Grammar|Pronunciation)\b[:：]?\s*/gi, '')
                .trim();
        }
        return this.localDimensionReason(dim, transcript || '', score);
    }
    
    sanitizeDimensionReason(dim, reason, transcript, score) {
        return this.resolveDimensionReason(dim, reason, transcript, score);
    }

    // 跳过 Yes/Absolutely 这类开场，找更适合点评的句子
    pickContentSentence(transcript) {
        const sentences = String(transcript || '')
            .split(/[.!?]+/)
            .map(x => x.trim())
            .filter(x => x.length > 2);
        const opener = /^(yes|yeah|sure|absolutely|of course|definitely|exactly|ok|okay)\b/i;
        const content = sentences.find(s => {
            const words = s.split(/\s+/).filter(Boolean);
            if (words.length < 3) return false;
            if (opener.test(s) && words.length <= 4) return false;
            return true;
        });
        return content || sentences.find(s => s.split(/\s+/).length >= 3) || sentences[0] || '';
    }
    
    localDimensionReason(dim, transcript, score) {
        const t = (transcript || '').trim();
        const lower = t.toLowerCase();
        const s = Number(score);
        const clip = (re) => {
            const m = t.match(re);
            return m ? m[0].trim() : '';
        };
        const has = (re) => re.test(lower);
        const sentences = t.split(/[.!?]+/).map(x => x.trim()).filter(x => x.length > 3);
        const firstSent = sentences[0] || '';
        const lastSent = sentences[sentences.length - 1] || '';
        const contentSent = this.pickContentSentence(t) || firstSent || lastSent;
        
        if (dim === 'fluency') {
            if (sentences.length >= 3 && sentences.every(x => x.split(/\s+/).length <= 8)) {
                return '句子偏短、推进一般。你说了「' + (contentSent || firstSent) + '」和「' + lastSent + '」→ 更好：合成一句，用 and / so 连接。';
            }
            const hardAnd = clip(/\bAnd\b[^.!?]{5,60}/);
            if (hardAnd) {
                return '衔接偏硬。你说「' + hardAnd + '」→ 更好：并入前句，如 “..., and ...”。';
            }
            if (s <= 5) {
                const snippet = t.length > 90 ? t.slice(0, 90) + '...' : t;
                return '整体能听懂，但连贯一般。你的原话：「' + snippet + '」。可把短句连起来。';
            }
            return '根据你的识别文本，表达基本连贯。可继续用 and / because / which 把想法连起来。';
        }
        
        if (dim === 'lexical') {
            const likedMood = clip(/\breally liked my mood\b|\bliked my mood\b|\blike my mood\b/i);
            if (likedMood) {
                return '搭配不够自然。你说了「' + likedMood + '」→ 更好：「it really lifted my mood」。你已用 mood，问题在搭配。';
            }
            const someHappy = clip(/\bsome happy\b|\bgave me some happy\b|\bmake me happy is\b/i);
            if (someHappy) {
                return '词性/搭配不对。你说了「' + someHappy + '」→ 更好：「made me happy」或「gave me some happiness」。';
            }
            const walkedToHim = clip(/\bwalked to him\b|\bwalk(?:ed)?(?:\s+\w+){0,3}\s+to him\b/i);
            if (walkedToHim) {
                return '搭配不当。你说了「' + walkedToHim + '」→ 更好：「walked him to the park」。';
            }
            const bad = clip(/\bat the dogs\b|\ba puppy at\b|\ba pub\b|\bin my\.\b/i);
            if (bad) {
                return '有用词不当。你说了「' + bad + '」→ 换成更准确的词。';
            }
            if (has(/\bpuppy\b/) && has(/\bmood\b/)) {
                return '你已经用了 puppy 和 mood，用词方向对。主要检查搭配是否自然（例如 liked my mood → lifted my mood）。';
            }
            if (contentSent) {
                return '用词基本能表意。针对「' + contentSent + '」，可把其中一处搭配说得更地道（不要只重复 Yes/Absolutely）。';
            }
            return '用词基本能表意；可把一处搭配说得更地道。';
        }
        
        if (dim === 'grammar') {
            const adjAsNoun = clip(/\b(some|a|an|much|more)\s+(happy|sad|exciting|interesting|relaxing)\b/i);
            if (adjAsNoun) {
                return '词性当语法用错了。你说「' + adjAsNoun + '」→ 形容词不能直接当名词：改成 “made me happy” 或 “some happiness”。';
            }
            const gaveHappy = clip(/\bgave me (some )?happy\b|\bmade? me some happy\b/i);
            if (gaveHappy) {
                return '结构不成立。你说「' + gaveHappy + '」→ 更好：「It made me happy」或「It gave me a lot of happiness」。';
            }
            const frag = clip(/\bIn my [^.?!]{0,40}\./i) || clip(/\bWas [^.?!]{0,40}\./);
            if (frag) {
                return '结构不完整。你说了「' + frag + '」→ 更好：补全主语和动词，写成完整句。';
            }
            if (has(/\bused to\b/) && has(/\bi (walk|feel|go|run|like)\b/)) {
                const bit = clip(/\bI (walk|feel|go|run|like)\b[^.?]*/i) || contentSent;
                return '时态可能不一致。你前面用了 used to，后面有「' + bit + '」→ 讲过去时更稳：walked / felt / liked。';
            }
            const missingPast = clip(/\bI (go|have|feel|walk|play) (?:to |a |the )?[^.!?]{0,40}/i);
            if (missingPast && has(/\b(yesterday|last|ago|used to|when i was)\b/)) {
                return '过去时间线里动词可能没变位。你说「' + missingPast + '」→ 检查是否该用过去式（went / had / felt / walked）。';
            }
            if (contentSent && contentSent.split(/\s+/).length >= 4) {
                if (s >= 6) {
                    return '语法整体可控。以「' + contentSent + '」为例，可再加一个从句（because / which / when）提升句式范围。';
                }
                return '语法大体可读，但句式偏简单。以「' + contentSent + '」为例：保留原意，补全时态/主谓，或改成带 because/which 的复杂句。';
            }
            return '语法整体可控；请结合完整叙述句检查时态、主谓和词性，不要只盯着开场的 Yes/Absolutely。';
        }
        
        const words = t.split(/\s+/).filter(Boolean).length;
        const avgLen = sentences.length ? words / sentences.length : words;
        const snip = t.length > 80 ? t.slice(0, 80) + '...' : t;
        if (avgLen < 3 || words < 10) {
            return '本次识别偏碎（约 ' + words + ' 词），推测清晰度一般。识别结果：「' + snip + '」。';
        }
        if (s <= 5) return '本次识别基本完整。识别文本：「' + snip + '」。';
        if (s >= 7) return '本次识别完整、连贯，发音清晰自然（识别文本：「' + snip + '」）。';
        if (words >= 18 && avgLen >= 4) {
            return '本次识别较完整，发音/清晰度良好；若语调更自然、少模板感，可冲 Pron7。识别文本：「' + snip + '」。';
        }
        return '本次识别较完整，推测发音清晰。识别文本：「' + snip + '」。';
    }

    // 生成「为什么是这个分数」解读（严格按维度）
    buildScoreAnalysis(s) {
        const lines = [];
        lines.push('总体 Band ' + s.overallBand + '：四项平均后按 0.5 取整（简单但清楚有效通常应在 5.5-6.5，不应轻易给 4.5）。');
        lines.push('Fluency ' + s.fluency + '：' + s.fluencyReason);
        lines.push('Vocabulary ' + s.lexical + '：' + s.lexicalReason);
        lines.push('Grammar ' + s.grammar + '：' + s.grammarReason);
        lines.push('Pronunciation ' + s.pronunciation + '：' + s.pronunciationReason);
        lines.push('参考：像 “I used to have a puppy. Every day I walked him to the park, and it really lifted my mood.” 这种清楚完整的回答，FC/Pron 可到 7，总体常见 6.0–6.5。');
        return lines.map(l => '- ' + l).join('\n');
    }

    countTranscriptWords(transcript) {
        return String(transcript || '').trim().split(/\s+/).filter(w => /[A-Za-z]/.test(w)).length;
    }

    estimateLengthFallbackScore(transcript) {
        const n = this.countTranscriptWords(transcript);
        if (n < 5) return 3;
        if (n < 10) return 4;
        if (n < 16) return 5;
        if (n < 25) return 5;
        return 6;
    }

    maxOverallForTranscript(transcript, topicLevel) {
        const n = this.countTranscriptWords(transcript);
        let cap = 9.0;
        if (n < 5) cap = 3.0;
        else if (n < 8) cap = 3.5;
        else if (n < 12) cap = 4.0;
        else if (n < 16) cap = 4.5;
        else if (n < 22) cap = 5.0;
        if (topicLevel === 'off_topic') cap = Math.min(cap, 4.0);
        else if (topicLevel === 'weak_topic') cap = Math.min(cap, 5.0);
        else if (topicLevel === 'partial') cap = Math.min(cap, 5.5);
        return cap;
    }

    clampScoresForShortAnswer(transcript, scores) {
        const maxOverall = this.maxOverallForTranscript(transcript);
        const maxDim = Math.max(1, Math.min(9, Math.round(maxOverall)));
        const clamp = (v) => {
            const n = this.pickBandScore(v, null);
            if (n == null) return null;
            return Math.min(maxDim, n);
        };
        return {
            fluency: clamp(scores.fluency),
            vocabulary: clamp(scores.vocabulary),
            grammar: clamp(scores.grammar),
            pronunciation: clamp(scores.pronunciation)
        };
    }

    // 发音兜底：无明显硬伤默认 6；清晰自然时 AI 可给 7（模考锚定 Pron7）
    estimatePronunciationScore(transcript) {
        const t = (transcript || '').trim();
        if (!t) return 3;
        const words = t.split(/\s+/).filter(w => w.length > 0);
        const wordCount = words.length;
        const sentenceCount = Math.max(1, t.split(/[.!?]+/).filter(s => s.trim().length > 0).length);
        const avgSentenceLength = wordCount / sentenceCount;
        if (wordCount < 8) return 4;
        if (avgSentenceLength < 3 || wordCount < 10) return 5;
        return 6;
    }

    mergeExaminerProblems(problems, examSignals, transcript) {
        const list = Array.isArray(problems) ? problems.slice() : [];
        const hasTopic = (re) => list.some(p => re.test(String((p && (p.issue || p.how_to_fix)) || '')));
        const push = (item) => {
            if (list.length >= 5) return;
            list.push(item);
        };
        if (examSignals.topic_relevance && examSignals.topic_relevance.level === 'off_topic'
            && !hasTopic(/跑题|答非所问|off.?topic|未回答|无关/i)) {
            push({
                rank: 1,
                category: 'fluency',
                issue: '回答与题目无关（答非所问）',
                why_it_matters: '考官首先看是否回答了所问内容；跑题再流利也不能给 6 分。',
                how_to_fix: '先听清/看清题目关键词，直接回答所问（如专业、工作、原因），不要讲无关话题。',
                example: examSignals.topic_relevance.reason || '请围绕题目主题词展开，而不是随便说几句英语。'
            });
        }
        if (examSignals.question_echo && !hasTopic(/复述题目|重复.*题目|repeat the question/i)) {
            push({
                rank: 1,
                category: 'fluency',
                issue: '开场复述题目，听起来极不自然',
                why_it_matters: '真实考官认为这是 Band 4 学生没话说时的习惯；即使流利度勉强到 6，也会挡住 6.5+',
                how_to_fix: '直接回答，不要把题目整句说回去。用 Yes/Well/Actually 一带而过即可。',
                example: examSignals.echo_excerpt
                    ? `不要说「${examSignals.echo_excerpt}」；直接说自己的观点/经历。`
                    : 'Q: Have you ever had a pet? → “Yes, I used to have a puppy when I was little.”'
            });
        }
        if (examSignals.chinglish.length >= 1 && !hasTopic(/中式|直译|Chinglish|搭配怪/i)) {
            push({
                rank: list.length + 1,
                category: 'vocabulary',
                issue: '出现疑似中式英语或怪搭配：' + examSignals.chinglish.slice(0, 3).join('；'),
                why_it_matters: '考官反馈：2–3 处难懂表达词汇会掉到 5；搭配自然、少 Chinglish 才最接近 LR7（Zhang Xin Yu）。',
                how_to_fix: '先想地道英文搭配，不要从中文逐字翻译；说不清就换简单但准确的词。',
                example: '不要 “honest food”；改说 “homemade / fresh / authentic food”。'
            });
        }
        const gs = examSignals.grammar_structure || {};
        if (gs.fake_relative_count >= 1 && !hasTopic(/假关系|fake relative|told me that|remember clearly/i)) {
            push({
                rank: list.length + 1,
                category: 'grammar',
                issue: '使用假关系从句套话：' + gs.fake_relative.slice(0, 2).join('；'),
                why_it_matters: '考官会识破 He told me that / I remember clearly that 等“装复杂”的写法，仍按 Band5 语法处理（Ji Peng Hao 模考 GRA5）。',
                how_to_fix: '改用真关系从句（which/who/that 修饰名词）或第二条件句、情态动词展示语法范围。',
                example: '不说 “I remember clearly that it was nice”；改说 “The cake, which was made of ice cream, was amazing.”'
            });
        }
        if (gs.svo_and_dominant && !hasTopic(/SVO|and 连接|简单句堆砌/i)) {
            push({
                rank: list.length + 1,
                category: 'grammar',
                issue: '大量 SVO 句用 and 连接，缺少 that/which/who 等从句',
                why_it_matters: '错误少不代表语法好：几乎全是 and 连接简单句会被判 GRA5（Zhang Xin Yu 模考）。',
                how_to_fix: '每 2–3 句至少加入一个 that/which/who 从句，或第二条件句（If I were…, I would…）。',
                example: '“I like it and it is fun and I go there and…” → “I like it because it’s relaxing, which is why I go there often.”'
            });
        }
        if (gs.simple_split && gs.simple_split_example && !hasTopic(/定语从句|两句简单句/i)) {
            push({
                rank: list.length + 1,
                category: 'grammar',
                issue: '本可合并为定语从句，却拆成两句简单句',
                why_it_matters: 'Part2 有机会展示复杂结构时只用简单句，会被视为典型 Band5 语法（Ji Peng Hao）。',
                how_to_fix: '把后句改成 which/that 定语从句接在前句名词后。',
                example: gs.simple_split_example + ' → 合并为 “…a cake which was made of ice cream.”'
            });
        }
        if ((examSignals.formulaic && (examSignals.formulaic_hits || []).length >= 3) || examSignals.question_echo) {
            if (!hasTopic(/背稿|模板|不自然|over-prepared|套话|复述题目/i)) {
                push({
                    rank: list.length + 1,
                    category: 'pronunciation',
                    issue: examSignals.question_echo
                        ? '开场复述题目，听起来不自然'
                        : '回答听起来偏模板/准备过，缺少临场思考感',
                    why_it_matters: '考官：发音可以是强项到 7；但复述题目或明显背稿会把自然度压回 6，并挡住冲高。',
                    how_to_fix: '不准备稿子也能答：仔细听/读题，用真实细节即兴说；用轻微语调起伏把较长信息串起来。',
                    example: '少用整段套句；答完让人追问细节，练自然反应。'
                });
            }
        }
        // 重新编号
        return list.slice(0, 5).map((p, i) => ({ ...p, rank: i + 1 }));
    }
    
    // 简单 Markdown 解析
    parseMarkdown(text) {
        if (typeof text !== 'string') {
            text = String(text || '');
        }
        
        const extractScore = (patterns) => {
            for (const p of patterns) {
                const m = text.match(p);
                if (m) {
                    const n = parseFloat(m[1]);
                    if (!isNaN(n) && n >= 1 && n <= 9) return n;
                }
            }
            return null;
        };
        
        let overallBand = extractScore([
            /总体\s*Band\s*分数[^\d]*([\d.]+)/i,
            /Overall\s*Band[^\d]*([\d.]+)/i,
            /##\s*总体[^\n]*\n+\s*([\d.]+)/i
        ]);
        
        let fluency = extractScore([
            /Fluency(?:\s*&\s*Coherence)?\**\s*[:：]\s*\**\s*([\d.]+)/i,
            /流利度[^\d]*([\d.]+)/i
        ]);
        let lexical = extractScore([
            /Lexical(?:\s*Resource)?\**\s*[:：]\s*\**\s*([\d.]+)/i,
            /Vocabulary\**\s*[:：]\s*\**\s*([\d.]+)/i,
            /词汇[^\d]*([\d.]+)/i
        ]);
        let grammar = extractScore([
            /Grammatical(?:\s*Range(?:\s*&\s*Accuracy)?)?\**\s*[:：]\s*\**\s*([\d.]+)/i,
            /Grammar\**\s*[:：]\s*\**\s*([\d.]+)/i,
            /语法[^\d]*([\d.]+)/i
        ]);
        let pronunciation = extractScore([
            /Pronunciation\**\s*[:：]\s*\**\s*([\d.]+)/i,
            /发音[^\d]*([\d.]+)/i
        ]);
        
        if (pronunciation == null) {
            pronunciation = this.estimatePronunciationScore(this.transcript || '');
        }
        
        const toInt = (v) => (v == null || isNaN(v) ? '-' : Math.round(v).toString());
        fluency = toInt(fluency);
        lexical = toInt(lexical);
        grammar = toInt(grammar);
        pronunciation = toInt(pronunciation);
        
        // 总体分：优先用四项平均（官方逻辑），AI 文本仅作备用
        const scoreNums = [fluency, lexical, grammar, pronunciation].map(Number).filter(n => !isNaN(n));
        if (scoreNums.length === 4) {
            const avg = scoreNums.reduce((a, b) => a + b, 0) / 4;
            overallBand = (Math.round(avg * 2) / 2).toFixed(1);
        } else if (overallBand != null && !isNaN(Number(overallBand))) {
            overallBand = Number(overallBand).toFixed(1);
        } else {
            overallBand = '-';
        }
        
        // 提取分项评语
        const extractReason = (labelPatterns) => {
            for (const p of labelPatterns) {
                const m = text.match(p);
                if (m && m[1]) return m[1].trim().replace(/^[\-—–]\s*/, '');
            }
            return '';
        };
        let fluencyReason = extractReason([
            /Fluency(?:\s*&\s*Coherence)?\**\s*[:：]\s*\**\s*[\d.]+\s*[-—–:]\s*([^\n]+)/i,
            /流利度[^\n]*[-—–:]\s*([^\n]+)/i
        ]);
        let lexicalReason = extractReason([
            /Lexical(?:\s*Resource)?\**\s*[:：]\s*\**\s*[\d.]+\s*[-—–:]\s*([^\n]+)/i,
            /Vocabulary\**\s*[:：]\s*\**\s*[\d.]+\s*[-—–:]\s*([^\n]+)/i,
            /词汇[^\n]*[-—–:]\s*([^\n]+)/i
        ]);
        let grammarReason = extractReason([
            /Grammatical(?:\s*Range(?:\s*&\s*Accuracy)?)?\**\s*[:：]\s*\**\s*[\d.]+\s*[-—–:]\s*([^\n]+)/i,
            /Grammar\**\s*[:：]\s*\**\s*[\d.]+\s*[-—–:]\s*([^\n]+)/i,
            /语法[^\n]*[-—–:]\s*([^\n]+)/i
        ]);
        let pronunciationReason = extractReason([
            /Pronunciation\**\s*[:：]\s*\**\s*[\d.]+\s*[-—–:]\s*([^\n]+)/i,
            /发音[^\n]*[-—–:]\s*([^\n]+)/i
        ]);
        
        // 从「分数解读」里按维度再抽一遍
        const extractLabeledReason = (label) => {
            const re = new RegExp('(?:^|\n)\s*[-*]?\s*' + label + '\s*[:：]\s*([^\n]+)', 'i');
            const m = text.match(re);
            return m ? m[1].trim() : '';
        };
        fluencyReason = this.sanitizeDimensionReason(
            'fluency',
            fluencyReason || extractLabeledReason('Fluency(?:\s*&\s*Coherence)?'),
            this.transcript,
            fluency
        );
        lexicalReason = this.sanitizeDimensionReason(
            'lexical',
            lexicalReason || extractLabeledReason('(?:Vocabulary|Lexical(?:\s*Resource)?)'),
            this.transcript,
            lexical
        );
        grammarReason = this.sanitizeDimensionReason(
            'grammar',
            grammarReason || extractLabeledReason('(?:Grammar|Grammatical(?:\s*Range(?:\s*&\s*Accuracy)?)?)'),
            this.transcript,
            grammar
        );
        pronunciationReason = this.sanitizeDimensionReason(
            'pronunciation',
            pronunciationReason || extractLabeledReason('Pronunciation'),
            this.transcript,
            pronunciation
        );
        
        // 始终按四维度生成解读，避免串台段落直接展示
        const scoreAnalysis = this.buildScoreAnalysis({
            fluency, lexical, grammar, pronunciation, overallBand,
            fluencyReason, lexicalReason, grammarReason, pronunciationReason,
            transcript: this.transcript || ''
        });
        
        const extractSection = (title) => {
            const regex = new RegExp('### ' + title + '\\s*\\n+([\\s\\S]*?)(?=###|##|$)', 'i');
            const match = text.match(regex);
            return match ? match[1].trim() : '';
        };
        
        const strengths = extractSection('优点');
        const weaknesses = extractSection('需要改进');
        const suggestions = extractSection('改进建议');
        
        const sampleMatch = text.match(/##\s*(?:改进示例|示范回答)\s*\n+([\s\S]*?)(?=##|$)/);
        const sampleAnswer = sampleMatch ? sampleMatch[1].trim() : '';
        
        const getBandClass = (score) => {
            const s = parseFloat(score);
            if (isNaN(s)) return 'band-4';
            if (s >= 6.5) return 'band-6';
            if (s >= 5.5) return 'band-5';
            return 'band-4';
        };
        
        let html = `
            <div class="overall-score">
                <div class="overall-label">总体 Band 分数</div>
                <div class="overall-value">${overallBand}</div>
            </div>
            
            <div class="score-card">
                <div class="score-item">
                    <div class="score-label">Fluency</div>
                    <div class="score-value ${getBandClass(fluency)}">${fluency}</div>
                </div>
                <div class="score-item">
                    <div class="score-label">Vocabulary</div>
                    <div class="score-value ${getBandClass(lexical)}">${lexical}</div>
                </div>
                <div class="score-item">
                    <div class="score-label">Grammar</div>
                    <div class="score-value ${getBandClass(grammar)}">${grammar}</div>
                </div>
                <div class="score-item">
                    <div class="score-label">Pronunciation</div>
                    <div class="score-value ${getBandClass(pronunciation)}">${pronunciation}</div>
                </div>
            </div>
            
            <div class="band-note" style="margin-top: 12px; padding: 12px; background: #e7efe9; border-radius: 4px; font-size: 14px; color: #243029;">
                <strong>评分说明：</strong>四个单项分为整数（1-9），总体 Band = 四项平均后按 0.5 取整。Pronunciation 依据语音识别完整度估算。
            </div>
            
            <div class="feedback-section" style="margin-top: 14px;">
                <h4>📌 为什么是这个分数</h4>
                <div class="score-analysis-table" style="overflow-x:auto;">
                    <table style="width:100%; border-collapse:collapse; font-size:14px;">
                        <tr style="background:#f3eee4; text-align:left;">
                            <th style="padding:8px; border-bottom:1px solid #e0d6c6; width:110px;">维度</th>
                            <th style="padding:8px; border-bottom:1px solid #e0d6c6; width:50px;">分数</th>
                            <th style="padding:8px; border-bottom:1px solid #e0d6c6;">原因</th>
                        </tr>
                        <tr>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;">Fluency</td>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;"><strong>${fluency}</strong></td>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;">${fluencyReason || '见下方解读'}</td>
                        </tr>
                        <tr>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;">Vocabulary</td>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;"><strong>${lexical}</strong></td>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;">${lexicalReason || '见下方解读'}</td>
                        </tr>
                        <tr>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;">Grammar</td>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;"><strong>${grammar}</strong></td>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;">${grammarReason || '见下方解读'}</td>
                        </tr>
                        <tr>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;">Pronunciation</td>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;"><strong>${pronunciation}</strong></td>
                            <td style="padding:8px; border-bottom:1px solid #e0d6c6;">${pronunciationReason || '依据识别完整度估算'}</td>
                        </tr>
                        <tr>
                            <td style="padding:8px;">总体 Band</td>
                            <td style="padding:8px;"><strong>${overallBand}</strong></td>
                            <td style="padding:8px;">四项平均后按 0.5 取整</td>
                        </tr>
                    </table>
                </div>
                <div class="feedback-text" style="margin-top:10px;">${this.formatList(scoreAnalysis)}</div>
            </div>
        `;
        
        if (strengths) {
            html += `
                <div class="feedback-section">
                    <h4>✅ 优点</h4>
                    <div class="feedback-text">${this.formatList(strengths)}</div>
                </div>
            `;
        }
        
        if (weaknesses) {
            html += `
                <div class="feedback-section">
                    <h4>⚠️ 需要改进</h4>
                    <div class="feedback-text">${this.formatList(weaknesses)}</div>
                </div>
            `;
        }
        
        if (suggestions) {
            html += `
                <div class="feedback-section">
                    <h4>💡 改进建议</h4>
                    <div class="feedback-text">${this.formatList(suggestions)}</div>
                </div>
            `;
        }
        
        if (sampleAnswer) {
            html += `
                <div class="sample-answer">
                    <h4>🎯 改进示例（约 Band 6）</h4>
                    <p>${sampleAnswer.replace(/\n/g, '<br>')}</p>
                </div>
            `;
        }
        
        return html;
    }
    
    formatList(text) {
        const lines = text.split('\n').filter(l => l.trim());
        if (lines.length <= 1) return `<p>${text}</p>`;
        return `<ul>${lines.map(l => `<li>${l.replace(/^[-•*]\s*/, '')}</li>`).join('')}</ul>`;
    }
    
    // 更新进度与右侧练习数据
    updateProgress() {
        let total = 0;
        let completed = 0;
        
        this.data.categories.forEach((cat, catIdx) => {
            cat.questions.forEach((q) => {
                if (!this.questionInTaskScope(cat, q)) return;
                total += 1;
                if (this.usedQuestions.has(`${catIdx}-${q.id}`)) completed += 1;
            });
        });
        
        const progressEl = document.getElementById('progressText');
        if (progressEl) progressEl.textContent = `${completed} / ${total} 题`;
        
        const completedEl = document.getElementById('statCompleted');
        if (completedEl) completedEl.textContent = `${completed} / ${total}`;
        
        const timeEl = document.getElementById('statTime');
        if (timeEl) timeEl.textContent = this.formatDuration(this.totalRecordingMs);
        
        this.renderHistoryList();
    }
    
    formatDuration(ms) {
        const totalSec = Math.floor(Math.max(0, ms) / 1000);
        const h = Math.floor(totalSec / 3600);
        const m = Math.floor((totalSec % 3600) / 60);
        const s = totalSec % 60;
        if (h > 0) return `${h}小时${m}分${s}秒`;
        if (m > 0) return `${m}分${s}秒`;
        return `${s}秒`;
    }
    
    renderHistoryList() {
        const list = document.getElementById('historyList');
        if (!list) return;

        if (!this.practiceHistory.length) {
            list.innerHTML = '<div class="empty-history" style="color:#94a3b8;font-size:13px;padding:8px 0;">暂无练习记录（完成录音并 AI 评分后，可点选查看录音与报告）</div>';
            return;
        }
        
        let assignedLegacyId = false;
        const activeId = this._activeHistoryId ? String(this._activeHistoryId) : '';
        const visibleHistory = this.practiceHistory.filter((item) => this.historyInTaskScope(item));
        if (!visibleHistory.length) {
            list.innerHTML = '<div class="empty-history" style="color:#94a3b8;font-size:13px;padding:8px 0;">暂无练习记录（完成录音并 AI 评分后，可点选查看录音与报告）</div>';
            return;
        }
        list.innerHTML = visibleHistory.slice(0, 20).map((item, idx) => {
            const id = item.id || `legacy_${idx}_${String(item.time || idx).replace(/\W/g, '')}`;
            if (!item.id) {
                item.id = id;
                assignedLegacyId = true;
            }
            const dur = item.durationMs != null ? this.formatDuration(item.durationMs) : '';
            const time = item.time ? new Date(item.time).toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' }) : '';
            const scored = !!(item.scored || item.report || item.aiHtml || item.audioUrl);
            const bandText = (item.overall != null && item.overall !== '' && !isNaN(Number(item.overall)))
                ? `Band ${Number(item.overall).toFixed(1)}`
                : (scored ? '已评' : '未评分');
            const bandClass = (item.overall != null && item.overall !== '' && !isNaN(Number(item.overall)))
                ? 'history-band'
                : 'history-band pending';
            const activeCls = activeId && String(id) === activeId ? ' active' : '';
            const hint = scored ? '点击后在中间查看录音与详细报告' : '点击后在中间查看（完成评分后可看录音与报告）';
            return `<div class="history-item${activeCls}" role="button" tabindex="0" data-history-id="${this.escapeHtml(String(id))}" title="${hint}">
                <div class="history-title">
                    <span>${this.escapeHtml(item.title || '未命名')}</span>
                    <span class="${bandClass}">${this.escapeHtml(bandText)}</span>
                </div>
                <div class="history-time">${this.escapeHtml(item.category || '')}${dur ? ' · ' + this.escapeHtml(dur) : ''}${time ? ' · ' + this.escapeHtml(time) : ''}</div>
            </div>`;
        }).join('');
        if (assignedLegacyId) {
            try { this.saveToStorage(); } catch (_) {}
        }
    }
    
    getP2MaterialsDone() {
        try {
            if (window.p2Practice && typeof window.p2Practice.totalMaterialsDone === 'function') {
                return Number(window.p2Practice.totalMaterialsDone()) || 0;
            }
            const raw = localStorage.getItem('p2_practice_progress');
            if (!raw) return 0;
            const progress = JSON.parse(raw);
            const doneSteps = (progress && progress.doneSteps) || {};
            const materials = (typeof P2_DATA !== 'undefined' && P2_DATA.materials) ? P2_DATA.materials : [];
            let n = 0;
            materials.filter(m => !m.optional).forEach(m => {
                const need = (m.steps || []).length;
                let got = 0;
                for (let i = 0; i < need; i++) {
                    if (doneSteps[`${m.id}:${i}`]) got++;
                }
                if (need > 0 && got >= need) n++;
            });
            return n;
        } catch (e) {
            return 0;
        }
    }

    getTotalQuestionCount() {
        if (this.taskKeys && this.taskKeys.length) return this.scopedQuestionPositions().length;
        const p1 = (this.data.categories || []).reduce((sum, cat) => sum + (cat.questions || []).length, 0);
        return p1;
    }

    resetStudyReportBaseline() {
        this._reportedCompleted = this.usedQuestions.size;
        this._reportedRecordingMs = this.totalRecordingMs;
        this._reportedP2Done = this.getP2MaterialsDone();
        this._sessionStartedAt = Date.now();
    }

    bindParentStudySave() {
        if (this._studyReportBound) return;
        this._studyReportBound = true;
        window.addEventListener('message', (event) => {
            if (event.data && event.data.type === 'requestSave') {
                this.reportStudyToParent(true);
            }
        });
        window.addEventListener('beforeunload', () => {
            this.reportStudyToParent(true);
        });
    }

    reportStudyToParent(force) {
        if (window.parent === window) return false;
        const p2Done = this.getP2MaterialsDone();
        const completedDelta = Math.max(0, this.usedQuestions.size - (this._reportedCompleted || 0));
        const p2Delta = Math.max(0, p2Done - (this._reportedP2Done || 0));
        const practicedDelta = completedDelta + p2Delta;
        const recordingDeltaMs = Math.max(0, this.totalRecordingMs - (this._reportedRecordingMs || 0));
        const durationSeconds = Math.max(0, Math.round(recordingDeltaMs / 1000));
        if (!force && practicedDelta <= 0 && durationSeconds <= 0) return false;

        const endedAt = new Date().toISOString();
        const startedAt = new Date(Date.now() - Math.max(durationSeconds, 1) * 1000).toISOString();
        window.parent.postMessage({
            type: 'genericStudyComplete',
            moduleType: 'speaking',
            totalWords: practicedDelta,
            wordsTested: practicedDelta,
            totalCorrect: practicedDelta,
            correctCount: practicedDelta,
            wrongCount: 0,
            durationSeconds: durationSeconds,
            startedAt: startedAt,
            endedAt: endedAt,
            details: [{
                kind: 'speaking_practice',
                p1Completed: this.usedQuestions.size,
                p2MaterialsDone: p2Done,
                practicedDelta: practicedDelta,
                totalQuestions: this.getTotalQuestionCount(),
                cumulativeRecordingMs: this.totalRecordingMs,
                recordingDeltaMs: recordingDeltaMs
            }]
        }, '*');

        this._reportedCompleted = this.usedQuestions.size;
        this._reportedRecordingMs = this.totalRecordingMs;
        this._reportedP2Done = p2Done;
        return true;
    }

    // 本地存储（练习进度；最高分只存数据库）
    saveToStorage() {
        const data = {
            usedQuestions: Array.from(this.usedQuestions),
            history: this.practiceHistory,
            mode: this.mode,
            totalRecordingMs: this.totalRecordingMs
        };
        localStorage.setItem('p1_practice_data', JSON.stringify(data));
        this.reportStudyToParent(false);
    }
    
    loadFromStorage() {
        const saved = localStorage.getItem('p1_practice_data');
        if (saved) {
            const data = JSON.parse(saved);
            this.usedQuestions = new Set(data.usedQuestions || []);
            this.practiceHistory = data.history || [];
            this.mode = data.mode || 'sequential';
            this.totalRecordingMs = Number(data.totalRecordingMs) || 0;
            // 清理旧版误写入的前端最高分
            if (data.bestScores) {
                try {
                    const cleaned = {
                        usedQuestions: Array.from(this.usedQuestions),
                        history: this.practiceHistory,
                        mode: this.mode,
                        totalRecordingMs: this.totalRecordingMs
                    };
                    localStorage.setItem('p1_practice_data', JSON.stringify(cleaned));
                } catch (_) {}
            }
            
            const icon = document.getElementById('modeIcon');
            const text = document.getElementById('modeText');
            if (this.mode === 'random') {
                if (icon) icon.textContent = '🎲';
                if (text) text.textContent = '随机模式';
            }
            
            this.renderCategories();
        }
    }
}

// 启动
document.addEventListener('DOMContentLoaded', () => {
    window.p1Practice = new P1Practice();
});