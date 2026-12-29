(() => {
    'use strict';
    const Model = window.V2ProgressModel;
    const Demo = window.V2ProgressDemo;
    const params = new URLSearchParams(location.search);
    const embed = params.get('embed') === '1';
    // 学生端嵌入只显示本人真实进度，不进入示例演示页
    const demo = params.get('demo') === '1' && !embed;
    if (embed) document.body.classList.add('embed');
    const startZone = params.get('zone');
    const startModule = params.get('module');
    const $ = id => document.getElementById(id);
    const esc = value => String(value ?? '').replaceAll('&', '&amp;').replaceAll('<', '&lt;')
        .replaceAll('>', '&gt;').replaceAll('"', '&quot;').replaceAll("'", '&#39;');
    const time = new Intl.DateTimeFormat('zh-CN', {
        timeZone: 'Asia/Shanghai', hour: '2-digit', minute: '2-digit', second: '2-digit', hourCycle: 'h23'
    });
    const date = new Intl.DateTimeFormat('zh-CN', {timeZone: 'Asia/Shanghai', month: 'numeric', day: 'numeric'});
    // 查询延迟会令刚达标的估值略小于 1；80/90% 边界仍向下取整，与状态一致。
    const pct = value => value >= .995 && value < 1 ? '约 100%' : Math.floor(value * 100 + 1e-9) + '%';
    const paths = {
        listening: 'M3 16v-4a9 9 0 0 1 18 0v4M3 13h4v7H5a2 2 0 0 1-2-2zM21 13h-4v7h2a2 2 0 0 0 2-2z',
        reading: 'M12 6Q8 3 2 5v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14',
        writing: 'm4 16-1 5 5-1L21 7l-4-4zM14 6l4 4M13 21h8',
        speaking: 'M9 6a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0zM5 11a7 7 0 0 0 14 0M12 18v4M9 22h6',
        other: 'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
        map: 'm2 5 6-2 8 3 6-2v15l-6 2-8-3-6 2zM8 3v15M16 6v15',
        check: 'm5 12 5 5 9-10',
        next: 'm9 6 6 6-6 6', prev: 'm15 6-6 6 6 6', down: 'm6 9 6 6 6-6',
        review: 'M3 10a9 9 0 1 1 2 8M3 4v6h6M12 7v6l4 2',
        flag: 'M5 22V4c6-5 9 5 15 0v10c-6 5-9-5-15 0',
        arrow: 'M3 12h17m-6-6 6 6-6 6',
        bolt: 'M14 2 4 14h7l-1 8L20 9h-7z'
    };
    const icon = name => `<svg class="icon" aria-hidden="true" viewBox="0 0 24 24"><path d="${paths[name]}"/></svg>`;
    const medal = `<svg class="medal" aria-hidden="true" viewBox="0 0 40 40">
        <circle cx="20" cy="20" r="18" fill="#0b6b5c"/>
        <circle cx="20" cy="20" r="13" fill="none" stroke="#d9efe9" stroke-width="2"/>
        <path fill="#fff" d="m20 10 2.6 5.4 6 .9-4.3 4.2 1 5.9L20 23.2 14.7 26.4l1-5.9-4.3-4.2 6-.9z"/></svg>`;
    const figureMark = `<svg class="figure-mark" aria-hidden="true" viewBox="0 0 40 40">
        <circle cx="20" cy="20" r="18" fill="#8a5a12"/>
        <circle cx="20" cy="14" r="5" fill="#fff6de"/>
        <path fill="#fff6de" d="M12 30c1.2-6 4.2-9 8-9s6.8 3 8 9z"/></svg>`;
    const Hall = window.V2FigureHall;
    // 过关抽取尚未接入，收藏先为空。格位和计划稀有度按收藏馆展柜。
    const ownedFigures = () => new Set();
    const figureCount = () => ownedFigures().size;
    let hallZone = 'all';
    let hallRarity = 'all';
    function renderHall() {
        const body = $('hallBody');
        if (!body || !Hall) return;
        const owned = Hall.render(body, {owned: ownedFigures(), zone: hallZone, rarity: hallRarity});
        $('hallCount').textContent = `${owned} / ${Hall.slots.length}`;
    }
    let view, selectedId, goalId, demoRaw, demoNow, panel, poll, loading, resultTitle;
    let seen = new Set();
    let restoreScroll = false;
    const stageFor = unit => {
        const subject = view.subjects.find(s => s.moduleType === unit.moduleType);
        return {subject, stage: subject.stages.find(st => st.unitIds.includes(unit.unitId))};
    };
    const goal = () => view.unitById[goalId || view.nextMilestone?.nextUnitId];
    const selected = () => view?.unitById[selectedId];
    const inStage = st => st.unitIds.map(id => view.unitById[id]);
    const candidate = units => units.find(u => u.unitId === goal()?.unitId) ||
        units.find(u => u.route === 'open' && u.hasUnitTest) ||
        units.find(u => u.route === 'open') || units[0];
    const mastery = u => ({strong: '牢固', fading: '褪色', review: '需复测', none: '暂无估算'})[u.mastery.state];
    function label(u) {
        if (u.route === 'passed') return '已过关 · ' + mastery(u);
        if (u.route === 'pending') return '阶段测不算 · 需单测';
        const base = u.studied ? '已学未过' : '未过关';
        return u.lastScore == null ? base : `${base} · ${Math.round(u.lastScore)}%`;
    }
    const GENDU = 'listening_p4_speed';
    // 这些测试页由地图接收成绩并记到本单元
    const MAP_RECORDED = new Set(['reading_synonym', 'listening_synonym', 'sentence', 'writing_phrase', 'writing_translate']);
    function scoreText(value) {
        const n = Number(value);
        return Number.isInteger(n) ? String(n) : String(n);
    }
    function modulePassText(moduleType, threshold) {
        if (moduleType === GENDU) return `用 1 倍速及以上跟读整篇，识别率达到 ${scoreText(threshold ?? 70)}%`;
        if (moduleType === 'speaking_complex') return '本单元抽 5 句，看中文说英文，通过 4 句';
        if (moduleType === 'speaking_p1') return '本单元抽 5 题，通过 4 题；最后一组 4 题须通过 3 题';
        if (moduleType === 'speaking_p2_material') return '按步骤背完标准版，每步都说到且顺序正确';
        if (moduleType === 'speaking_p2_apply') return '本单元抽 2 题，两题都通过';
        if (threshold == null) return '以该科达标线为准（交卷时判定）';
        return `本单元测试正确率达到 ${scoreText(threshold)}%`;
    }
    function passLine(u) {
        return `过关条件：${modulePassText(u.moduleType, u.passThreshold)}`;
    }
    function subjectPassLine(sub) {
        const thr = sub.units?.[0]?.passThreshold;
        return `过关条件：${modulePassText(sub.moduleType, thr ?? null)}`;
    }
    /** 相对 tinglidanciceshi/ 或 ../xxx → 站点绝对路径 */
    function absStudyUrl(url) {
        if (!url) return '';
        if (/^https?:\/\//i.test(url) || url.startsWith('/')) return url;
        try {
            const u = new URL(url, location.origin + '/tinglidanciceshi/');
            return u.pathname + u.search + u.hash;
        } catch {
            return '/tinglidanciceshi/' + String(url).replace(/^\.\//, '');
        }
    }
    /** 把单元 content_ref 摊成测试页能认的查询参数，避免整科随机 */
    function contentRefParams(ref) {
        const out = {};
        if (!ref || typeof ref !== 'object') return out;
        if (ref.groupIndex != null && ref.groupIndex !== '') out.group = String(ref.groupIndex);
        if (ref.startId != null) out.startId = String(ref.startId);
        if (ref.endId != null) out.endId = String(ref.endId);
        if (Array.isArray(ref.questionIds) && ref.questionIds.length) {
            out.questionIds = ref.questionIds.join(',');
        }
        if (ref.setId != null) out.unit = String(ref.setId);
        if (Array.isArray(ref.sentenceNums) && ref.sentenceNums.length) {
            out.from = String(Math.min.apply(null, ref.sentenceNums));
            out.to = String(Math.max.apply(null, ref.sentenceNums));
        }
        if (ref.categoryId) out.categoryId = String(ref.categoryId);
        if (ref.from != null) out.from = String(ref.from);
        if (ref.to != null) out.to = String(ref.to);
        if (Array.isArray(ref.itemIds) && ref.itemIds.length) out.ids = ref.itemIds.join(',');
        if (ref.category) out.category = String(ref.category);
        if (ref.lessonId) out.lessonId = String(ref.lessonId);
        if (ref.part) out.part = String(ref.part);
        if (ref.kind) out.kind = String(ref.kind);
        if (ref.id) out.id = String(ref.id);
        if (Array.isArray(ref.questionKeys) && ref.questionKeys.length) {
            out.keys = ref.questionKeys.join(',');
        }
        if (ref.materialId) out.material = String(ref.materialId);
        if (Array.isArray(ref.questionIndexes) && ref.questionIndexes.length) {
            out.from = String(ref.questionIndexes[0]);
            out.to = String(ref.questionIndexes[ref.questionIndexes.length - 1]);
        }
        try { out.content_ref = JSON.stringify(ref); } catch (e) {}
        return out;
    }
    function studentOpenUrl(action, u) {
        const q = new URLSearchParams({
            v2_action: action,
            unit_id: u.unitId || '',
            module_type: u.moduleType || ''
        });
        if (action === 'study') {
            // 演示数据的 plan_item_id 不在库里；正式登录才带，便于打勾
            if (!demo && u.studyPlanItemId) q.set('plan_item_id', String(u.studyPlanItemId));
            if (u.studyUrl) q.set('study_url', u.studyUrl);
            if (u.contentRef && Object.keys(u.contentRef).length) {
                try { q.set('content_ref', JSON.stringify(u.contentRef)); } catch (e) {}
                const flat = contentRefParams(u.contentRef);
                Object.keys(flat).forEach(function(k) {
                    if (k !== 'content_ref') q.set(k, flat[k]);
                });
            }
        }
        if (action === 'test' && demo) q.set('v2demo', '1');
        if (action === 'test' && !demo && u.testPlanItemId) {
            q.set('plan_item_id', String(u.testPlanItemId));
        }
        if (action === 'test' && u.contentRef && Object.keys(u.contentRef).length) {
            try { q.set('content_ref', JSON.stringify(u.contentRef)); } catch (e) {}
            const flat = contentRefParams(u.contentRef);
            Object.keys(flat).forEach(function(k) {
                if (k !== 'content_ref') q.set(k, flat[k]);
            });
        }
        return `/tinglidanciceshi/?${q}`;
    }
    function studentModuleWrongUrl(moduleType) {
        const q = new URLSearchParams({
            v2_action: 'wrong',
            module_type: moduleType || ''
        });
        return `/tinglidanciceshi/?${q}`;
    }
    function wrongLabel(base, count) {
        const n = Number(count || 0);
        return n > 0 ? `${base} · ${n}` : base;
    }
    function accountText() {
        const s = view && view.student ? view.student : {};
        const name = String(s.name || '').trim();
        const id = String(s.id || '').trim();
        if (name && id) return `${name} · ${id}`;
        return name || id || '';
    }
    function renderAccount() {
        const el = $('account');
        if (!el) return;
        const text = accountText();
        el.hidden = !text;
        el.textContent = text ? `当前账号 ${text}` : '';
    }
    function testPageUrl(u) {
        const base = u.testUrl || view.moduleTestUrls?.[u.moduleType] || '';
        if (!base) return studentOpenUrl('test', u); // 听写等内置测走学生端
        const q = new URLSearchParams({
            unit_id: u.unitId || '',
            module_type: u.moduleType || ''
        });
        if (!demo && MAP_RECORDED.has(u.moduleType)) {
            q.set('v2unit', '1');
            if (view.student?.id) q.set('student_id', view.student.id);
            if (u.passThreshold != null) q.set('pass_threshold', String(u.passThreshold));
        }
        const flat = contentRefParams(u.contentRef || {});
        Object.keys(flat).forEach(function(k) { q.set(k, flat[k]); });
        const join = base.includes('?') ? '&' : '?';
        return `${base}${join}${q}`;
    }
    /** 学习/测试链接都带上本单元范围，避免打开整库 */
    function withUnitScope(href, u) {
        if (!href) return '';
        const abs = absStudyUrl(href);
        try {
            const url = new URL(abs, location.origin);
            const flat = contentRefParams((u && u.contentRef) || {});
            Object.keys(flat).forEach(function(k) {
                if (!url.searchParams.has(k) || k === 'content_ref') url.searchParams.set(k, flat[k]);
            });
            if (u && u.unitId && !url.searchParams.has('unit_id')) url.searchParams.set('unit_id', u.unitId);
            if (u && u.moduleType && !url.searchParams.has('module_type')) {
                url.searchParams.set('module_type', u.moduleType);
            }
            return url.pathname + url.search + url.hash;
        } catch (e) {
            return abs;
        }
    }
    function linkBtn(cls, href, label, title) {
        if (!href) {
            return `<button class="secondary" disabled title="${esc(title || '暂不可用')}">${esc(label)}</button>`;
        }
        // 当前页打开：新标签会丢掉 Cursor 端口转发，浏览器就会拒绝连接
        return `<a class="${cls}" href="${esc(href)}" data-open-content="${esc(href)}">${esc(label)}</a>`;
    }
    function openContent(href, title) {
        const viewer = $('viewer');
        const frame = $('viewerFrame');
        if (!viewer || !frame) {
            location.assign(href);
            return;
        }
        $('dialog').close();
        $('viewerTitle').textContent = title || '学习内容';
        viewerUnit = null;
        try {
            const url = new URL(href, location.origin);
            const unit = view?.unitById[url.searchParams.get('unit_id')];
            if (!demo && unit && (url.searchParams.get('v2unit') === '1' || unit.moduleType === GENDU)) viewerUnit = unit;
        } catch { /* 无法解析的链接不记录成绩 */ }
        frame.src = href;
        viewer.hidden = false;
        document.body.classList.add('viewer-open');
    }
    let viewerUnit = null;
    let savingResult = Promise.resolve();
    async function postJson(url, body) {
        const res = await fetch(url, {
            method: 'POST', credentials: 'same-origin',
            headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)
        });
        const out = await res.json().catch(() => null);
        if (!res.ok || !out?.data) throw new Error(out?.error?.message || '请求失败');
        return out.data;
    }
    function onViewerMessage(event) {
        const frame = $('viewerFrame');
        const u = viewerUnit;
        const data = event.data;
        if (!u || !data || event.origin !== location.origin || event.source !== frame?.contentWindow) return;
        const score = Number(data.scorePercent ?? data.score);
        if (u.moduleType === GENDU) {
            if (data.type === 'genduPractice' && u.studyPlanItemId) {
                savingResult = savingResult.then(() => postJson('/api/task/me/gendu-practice', {
                    plan_item_id: Number(u.studyPlanItemId), score: score || 0
                })).catch(() => {});
            }
            return;
        }
        if (data.type !== 'genericTestComplete' || data.completed !== true || data.isExit || data.testType === 'wrong_words') return;
        const total = Number(data.totalCount) || 0;
        if (!total || !Number.isFinite(score)) return;
        const title = $('viewerTitle');
        title.textContent = '测试 · 正在保存成绩…';
        savingResult = savingResult.then(async () => {
            try {
                const r = await postJson('/api/v2/unit-test', {
                    unit_id: u.unitId,
                    score,
                    correct_count: Number(data.correctCount) || 0,
                    total_count: total,
                    duration_seconds: Number(data.durationSeconds) || 0,
                    details: Array.isArray(data.details) ? data.details : [],
                    wrong_items: window.extractWrongItemResults(u.moduleType, data.details || [])
                });
                if (viewerUnit === u) title.textContent = r.passed
                    ? `测试 · 已过关（${scoreText(r.score)}%）`
                    : `测试 · 未过关（${scoreText(r.score)}%，需达到 ${scoreText(r.threshold)}%）`;
            } catch (err) {
                if (viewerUnit === u) title.textContent = `测试 · 成绩保存失败：${err.message}`;
            }
        });
    }
    function closeContent() {
        const viewer = $('viewer');
        const frame = $('viewerFrame');
        if (!viewer) return;
        viewer.hidden = true;
        viewerUnit = null;
        if (frame) frame.src = 'about:blank';
        document.body.classList.remove('viewer-open');
        savingResult.finally(() => refresh());
    }
    function openHall() {
        $('dialog').close();
        renderHall();
        $('hall').hidden = false;
        document.body.classList.add('viewer-open');
        $('hall').querySelector('[data-action="close-hall"]').focus();
    }
    function closeHall() {
        const hall = $('hall');
        if (!hall || hall.hidden) return;
        hall.hidden = true;
        if ($('viewer').hidden) document.body.classList.remove('viewer-open');
    }
    function unitActions(u) {
        // 三项都进真实页面：学习页 / 测试页 / 学生端本单元错题本（需登录）
        const studyHref = withUnitScope(
            u.studyUrl ? u.studyUrl : studentOpenUrl('study', u),
            u
        );
        if (u.moduleType === GENDU) {
            const href = demo && studyHref ? `${studyHref}${studyHref.includes('?') ? '&' : '?'}v2demo=1` : studyHref;
            return `<div class="unit-actions" role="group" aria-label="本单元可选">
            ${linkBtn('primary', href, u.route === 'passed' ? '再练一遍' : '开始跟读', '暂无跟读链接')}
        </div>
        <p class="hint">跟读没有单独的测试。练习时可以看原文、调语速，用 1 倍速及以上跟读整篇并达到过关线，这一关就会点亮。</p>`;
        }
        const speakingScoped = /^speaking_/.test(u.moduleType || '') && u.contentRef && Object.keys(u.contentRef).length > 0;
        const canOpenTest = u.hasUnitTest || speakingScoped;
        const p2Hints = {
            speaking_p1: '测试从本单元随机抽 5 题，通过 4 题就过关。每题只给题目和四步名称，要扣题、四步都答到，并说出至少 30 个词。',
            speaking_complex: '测试从本单元随机抽 5 句，只给中文，限时说出英文。骨架说对、其余内容大体一致算这句通过，5 句里通过 4 句就过关。',
            speaking_p2_material: '先学素材、逐句说英文，再做背诵测试。测试只给步骤名称，一口气背完整段英文，各步都到位才算过关。',
            speaking_p2_apply: '测试从本单元随机抽 2 道题，两道都通过才过关。每道题要说满 1 分钟、答全小问，并用上合适的素材。'
        };
        const p1Keys = (u.contentRef && u.contentRef.questionKeys) || [];
        const p2Hint = u.moduleType === 'speaking_p1' && p1Keys.length > 1 && p1Keys.length < 5
            ? `测试考本单元全部 ${p1Keys.length} 题，通过 ${p1Keys.length - 1} 题就过关。每题只给题目和四步名称，要扣题、四步都答到，并说出至少 30 个词。`
            : p2Hints[u.moduleType];
        const testHref = canOpenTest
            ? withUnitScope(!demo && u.testPlanItemId && !p2Hint && !MAP_RECORDED.has(u.moduleType) ? studentOpenUrl('test', u) : testPageUrl(u), u)
            : '';
        if (p2Hint) {
            return `<div class="unit-actions" role="group" aria-label="本单元可选">
            ${linkBtn('primary', studyHref, '学习', '暂无学习链接')}
            ${linkBtn('primary', testHref, u.route === 'passed' ? '复测' : '测试', '暂无本单元测试页')}
        </div>
        <p class="hint">${p2Hint}</p>`;
        }
        const wrongHref = studentOpenUrl('wrong', u);
        const moduleHref = studentModuleWrongUrl(u.moduleType);
        const unitWrong = wrongLabel('本关错题本', u.wrongCount);
        const moduleWrong = wrongLabel(`${u.subjectName}错题本`, (view.subjects.find(s => s.moduleType === u.moduleType) || {}).wrongCount);
        return `<div class="unit-actions" role="group" aria-label="本单元可选">
            ${linkBtn('primary', studyHref, '学习', '暂无学习链接')}
            ${linkBtn('primary', testHref, u.route === 'passed' ? '复测' : '测试', speakingScoped ? '暂无本单元测试页' : '需助教按一单元一测补上单测')}
            ${linkBtn('secondary', wrongHref, unitWrong, '')}
        </div>
        <p class="hint">先学或先测都行；测未过的题目会进本关错题本，并汇总到「${esc(u.subjectName)}」训练错题本。过关只认本单元测试达标。学习/测试在当前页打开真实内容。</p>
        <p class="hint"><a href="${esc(moduleHref)}" data-open-content="${esc(moduleHref)}">${esc(moduleWrong)}</a> · 汇总本训练各小关错题</p>`;
    }
    function stored(key, value) {
        if (demo) return;
        try {
            const name = `v2progress.${key}.${view.student.id}`;
            if (value === undefined) return localStorage.getItem(name);
            if (value === null) localStorage.removeItem(name);
            else localStorage.setItem(name, value);
        } catch { /* 禁用本地存储时仅在当前页记忆选择 */ }
    }
    function rememberFocus() {
        const u = selected();
        if (u) stored('focus', JSON.stringify({ unitId: u.unitId, moduleType: u.moduleType }));
    }
    function lastFocus() {
        try {
            const saved = JSON.parse(stored('focus') || 'null');
            if (!saved) return null;
            if (view.unitById[saved.unitId]) return saved.unitId;
            const sub = view.subjects.find(s => s.moduleType === saved.moduleType);
            return sub ? candidate(sub.units)?.unitId : null;
        } catch { return null; }
    }
    function setGoal(id) {
        goalId = id;
        stored('goal', id);
    }
    function showState(title, text, buttons = '') {
        closeHall();
        $('board').hidden = $('summary').hidden = true;
        $('state').hidden = false;
        $('state').innerHTML = `<h2>${title}</h2><p>${esc(text)}</p>${buttons}`;
    }
    function clearSession() {
        view = selectedId = goalId = resultTitle = null;
        $('dialog').close();
        closeHall();
        $('draft').hidden = $('plan').hidden = $('error').hidden = true;
        $('feedback').textContent = '';
        $('plan').textContent = '';
        if ($('account')) {
            $('account').hidden = true;
            $('account').textContent = '';
        }
    }
    const demoLink = embed ? '' : '<a href="?demo=1">交互演示 · 示例数据</a>';
    async function refresh() {
        if (loading || demo || document.hidden) return;
        clearTimeout(poll);
        loading = true;
        $('refresh').disabled = true;
        try {
            const res = await fetch('/api/v2/progress/me', {cache: 'no-store', credentials: 'same-origin'});
            if (res.status === 401) {
                clearSession();
                $('status').textContent = '平台数据库 · 未登录';
                showState('登录后，看看你的下一关', embed
                    ? '登录状态已失效，请回到学生端重新登录。'
                    : '地图会根据你的计划清单和测试记录生成。',
                    embed ? '' : `<a class="primary" target="_blank" rel="noopener" href="/tinglidanciceshi/">去学生端登录 ↗</a>${demoLink}`);
                return;
            }
            const result = await res.json();
            if (!res.ok || !result.data) throw new Error(result.error?.message || '暂时读不到进度');
            accept(result.data);
            $('error').hidden = true;
            const who = accountText();
            $('status').textContent = `${who ? who + ' · ' : ''}平台数据库 · 全部关卡、阶段测与错题本 · ${time.format(Date.now())} 更新（北京时间）· 前台每 15 秒查询`;
        } catch {
            if (!view) {
                $('status').textContent = '平台数据库 · 读取失败';
                showState('暂时读不到进度', '请检查网络连接后重试。', `<button class="primary" data-action="refresh">重试</button>${demoLink}`);
            } else {
                $('error').hidden = false;
                $('error').innerHTML = '更新失败，仍显示上次的进度。<button data-action="refresh">重试</button>';
            }
        } finally {
            loading = false;
            $('refresh').disabled = false;
            poll = setTimeout(refresh, 15000);
        }
    }

    function planNotice(change) {
        if (change) {
            const delta = [change.added.length && `新增 ${change.added.length} 关`,
                change.removed.length && `移除 ${change.removed.length} 关`].filter(Boolean).join('，');
            $('plan').textContent = `计划已调整 · ${delta}，总关数 ${change.totalBefore} → ${change.totalAfter}。按新清单重算，原达标记录保留。`;
        }
        const meta = view.planMeta;
        $('draft').hidden = !meta.draft_pending;
        $('draft').textContent = meta.draft_pending ? `新计划将于 ${meta.draft_effective_from || '生效日'} 启用，当前显示原清单。` : '';
        $('plan').hidden = !$('plan').textContent;
    }
    function accept(raw, event) {
        if (view && view.student.id !== raw.student.id) clearSession();
        const prev = view;
        view = Model.build(raw, demo ? demoNow : undefined);
        const changes = Model.diff(prev, view);
        if (!prev) {
            goalId = stored('goal');
            // 沿用旧版按学生保存的 JSON 清单，不把首次升级误报成计划变更。
            try {
                const ids = JSON.parse(stored('plan') || 'null');
                if (Array.isArray(ids) && ids.sort().join('|') !== view.planSignature) {
                    changes.plan = Model.planChange(ids, view);
                }
            } catch { /* 无有效快照时只显示当前清单 */ }
        }
        stored('plan', JSON.stringify(view.planUnitIds || []));
        planNotice(changes.plan);
        const fresh = prev ? raw.test_attempts.filter(a => !seen.has(a.id)) : [];
        seen = new Set(raw.test_attempts.map(a => a.id));
        const achievedId = changes.passed.find(id => id === goalId);
        if (goalId && view.unitById[goalId]?.route !== 'open') setGoal(null);
        renderAccount();
        if (!view.units.length) {
            selectedId = null;
            $('dialog').close();
            showState(
                '还没有计划清单',
                embed ? '助教排好单元后，这里会显示你的闯关路线。' : '助教排好单元后，这里会自动显示你的路线。',
                demoLink
            );
            return;
        }
        $('state').hidden = true;
        $('board').hidden = $('summary').hidden = false;
        // 从原学生端返回时，关掉对应单元的说明，露出地图上的过关反馈。
        if (panel === 'unit' && $('dialog').open && selected() &&
            fresh.some(a => a.unit_id === selected().unitId || a.module_type === selected().moduleType &&
                [...(selected().unitTests || []), ...(selected().stageTests || [])].some(t => t.title === a.test_title))) {
            $('dialog').close();
        }
        const just = achievedId || changes.passed[0] || changes.restored[0] || changes.pending[0];
        if (!selected() || (just && !changes.plan && !$('dialog').open)) {
            const remembered = !prev && lastFocus();
            restoreScroll = !!remembered;
            let pick = just || remembered || goal()?.unitId || view.units[0].unitId;
            if (!prev && (startModule || startZone)) {
                const fromModule = startModule && view.subjects.find(s => s.moduleType === startModule);
                const fromZone = startZone && view.zones.find(z => z.key === startZone);
                const pool = fromModule?.units || fromZone?.subjects.flatMap(s => s.units) || [];
                pick = candidate(pool)?.unitId || pick;
            }
            selectedId = pick;
        }
        if (changes.plan || changes.dropped.includes(selectedId) || fresh.length) resultTitle = null;
        if (!changes.plan && changes.passed.includes(selectedId)) {
            resultTitle = achievedId === selectedId ? '自选目标达成' : '过关成功';
        } else if (changes.restored.includes(selectedId)) resultTitle = '复测成功';
        render(changes.plan ? null : changes);
        if ($('dialog').open && (changes.plan || fresh.length)) openPanel(panel);
        feedback(changes, fresh, event, prev);
    }

    function feedback(changes, fresh, event, prev) {
        const line = $('feedback');
        const unit = id => view.unitById[id];
        let note = '';
        if (!prev?.units.length || changes.plan || event === 'time') line.textContent = '';
        if (changes.passed.length && !changes.plan) {
            const u = unit(changes.passed[0]);
            const {subject, stage} = stageFor(u);
            note = `${u.title} 过关！${subject.name} ${subject.passed}/${subject.total} · 本段 ${stage.passed}/${stage.total} · 全程 +${changes.passed.length} 关`;
            if (stage.complete) note += ` · ${stage.label}徽章已点亮`;
        } else if (changes.restored.length) {
            const u = unit(changes.restored[0]);
            note = `${u.title} 复测达标，掌握度恢复至 ${pct(u.mastery.value)}，过关数不变。`;
        } else if (changes.pending.length) {
            note = `多单元阶段测已达标，${changes.pending.length} 个单元仍须单测过关才计入路程。`;
        } else if (changes.dropped.length) {
            const u = unit(changes.dropped[0]);
            note = changes.dropped.length === 1 ? `${u.title} 掌握度降至 ${pct(u.mastery.value)}，过关数不变。`
                : `${changes.dropped.length} 个单元进入复测区，已过的关都在。`;
        } else if (fresh.length) {
            const a = fresh.at(-1);
            note = `${a.test_title} · 正确率 ${scoreText(a.score)}%，达标 ${scoreText(a.threshold)}%。` +
                (a.passed ? '已达标。' : '可以先练错题，再来试试。');
        } else if (event === 'time') note = '已模拟 10 天后的掌握度，过关数不变。';
        if (note) line.innerHTML = `${icon('bolt')}<strong>刚刚</strong><span>${esc(note)}</span>`;
        else if (!line.textContent) {
            const a = view.activity;
            line.innerHTML = `${icon('bolt')}<strong>近 7 天</strong><span>新过 ${a.newPasses} 关　·　复测通过 ${a.retestPasses} 次</span>`;
        }
    }

    function render(changes) {
        rememberFocus();
        const focus = document.activeElement?.dataset;
        const {route, badges} = view;
        const {subject, stage} = stageFor(selected());
        const zone = view.zones.find(z => z.key === subject.zoneKey);
        const share = route.total ? route.passed * 100 / route.total : 0;
        const shown = route.passed && share < 1 ? '<1' : Math.floor(share);
        $('count').textContent = route.passed;
        $('left').textContent = route.remaining;
        $('fill').style.width = `${share}%`;
        $('fill').classList.toggle('empty', !route.passed);
        $('overall').style.setProperty('--share-n', share / 100);
        $('overall').classList.toggle('lit-bar', route.passed > 0);
        $('barStart').textContent = route.passed;
        $('barEnd').textContent = route.total;
        $('overallNote').textContent = route.remaining ? `已完成 ${shown}%` : '已全部过关';
        $('overall').setAttribute('aria-label', `查看全程进度：已过关 ${route.passed} 关，还差 ${route.remaining} 关，共 ${route.total} 关`);
        $('awards').innerHTML = `${medal}<span>段徽章</span> ${badges.earned}<small>/ ${badges.total}</small>`;
        const owned = figureCount();
        $('figures').innerHTML = `${figureMark}<span>手办馆</span> ${owned}`;
        $('figures').setAttribute('aria-label', `手办收藏馆，已收藏 ${owned} 个`);
        $('hallCount').textContent = Hall ? `${owned} / ${Hall.slots.length}` : String(owned);
        if (!$('hall').hidden) renderHall();
        $('zones').innerHTML = view.zones.map(z => `<button data-action="zone" data-id="${z.key}"
            aria-pressed="${subject.zoneKey === z.key}">${icon(z.key)}${z.name}<small>${z.passed}/${z.total}</small></button>`).join('');
        $('subjects').innerHTML = zone.subjects.map(s => `<button data-action="subject" data-id="${esc(s.moduleType)}"
            aria-pressed="${s.moduleType === subject.moduleType}">
            <strong>${esc(s.name)}</strong><small>${s.passed}/${s.total}</small></button>`).join('');
        $('subject').innerHTML = `<h3>${esc(zone.name)} · ${zone.subjects.length} 个训练板块</h3>
            <p>本区 ${zone.passed}/${zone.total} 关 · 当前看 <b>${esc(subject.name)}</b>
            （${subject.passed}/${subject.total} · ${stage.label}${stage.complete ? '徽章已点亮' : `距徽章差 ${stage.total - stage.passed}`}）</p>
            <p class="module-pass">${esc(subjectPassLine(subject))}</p>`;
        $('pager').innerHTML = `<button data-action="prev" aria-label="上一段" ${stage.index ? '' : 'disabled'}>${icon('prev')}</button>
            <button data-action="modules">${stage.index + 1} / ${subject.stages.length}</button>
            <button data-action="next" aria-label="下一段" ${stage.index + 1 === subject.stages.length ? 'disabled' : ''}>${icon('next')}</button>`;
        renderDock(stage);
        renderTrail(zone, subject, stage, changes);
        if (demo) $('clock').textContent = `模拟时间：${date.format(demoNow)} ${time.format(demoNow)}（北京时间）`;
        for (const id of ['subject', 'zones', 'subjects', 'count', 'awards']) {
            $(id).classList.remove('gain');
            if (changes?.passed.length) {
                void $(id).offsetWidth;
                $(id).classList.add('gain');
            }
        }
        if (focus?.action && document.activeElement === document.body) {
            const buttons = $('board').querySelectorAll('button');
            [...buttons].find(b => b.dataset.action === focus.action && b.dataset.id === focus.id)?.focus({preventScroll:true});
        }
        const smooth = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
        const focusUnit = [...$('trail').querySelectorAll('.unit[data-id]')].find(el => el.dataset.id === selectedId);
        const board = $('trail').querySelector(`.module-board[data-module="${subject.moduleType}"]`);
        if (restoreScroll && board) {
            restoreScroll = false;
            if (board !== $('trail').firstElementChild) board.scrollIntoView({block: 'start', inline: 'nearest'});
            focusUnit?.scrollIntoView({block: 'nearest', inline: 'nearest'});
            return;
        }
        restoreScroll = false;
        (focusUnit || board)?.scrollIntoView({block: 'nearest', inline: 'nearest', behavior: smooth});
    }

    function unitCell(u, changes) {
        const target = u === goal();
        const passed = u.route === 'passed';
        const lit = changes?.passed.includes(u.unitId) || changes?.restored.includes(u.unitId);
        const studied = !passed && u.route !== 'pending' && u.studied;
        const num = u.unitNo || u.indexInSubject + 1;
        const tip = u.mastery.value === null || !passed ? label(u) : `${label(u)} · ${pct(u.mastery.value)}`;
        const shown = passed && u.mastery.value !== null ? pct(u.mastery.value)
            : (!passed && u.lastScore != null ? `${Math.round(u.lastScore)}%` : tip);
        return `<button class="unit ${u.route} ${studied ? 'studied' : ''} ${target ? 'target' : ''} ${lit ? 'lit' : ''} ${u.mastery.state}"
            data-action="unit" data-id="${esc(u.unitId)}" aria-current="${selected() === u}"
            title="${esc(u.title)} · ${tip}"
            aria-label="${esc(u.title)}，${tip}${target ? '，当前目标' : ''}">
            <span class="no">${passed ? icon('check') : num}</span>
            <span class="name">${esc(u.title)}</span>
            <span class="st">${target && u.lastScore == null && !(passed && u.mastery.value !== null) ? (goalId ? '我的目标' : '下一关') : shown}</span>
        </button>`;
    }

    // 真实单元区：区内每个训练板块一块；一格 = 一个 task_units；同阶段测成组，组尾放段徽章。
    function renderTrail(zone, focusSubject, focusStage, changes) {
        $('trail').innerHTML = zone.subjects.map(sub => {
            const active = sub === focusSubject;
            const stages = sub.stages.map(st => {
                const units = inStage(st);
                const earned = st.complete && st.unitIds.some(id => changes?.passed.includes(id));
                const cells = units.map(u => unitCell(u, changes)).join('');
                const prize = `<button class="badge-slot ${st.complete ? 'earned' : ''} ${earned ? 'lit' : ''}" data-action="stage"
                    data-id="${esc(candidate(units).unitId)}"
                    aria-label="${esc(sub.name)} ${st.label}徽章，${st.complete ? '已点亮' : `还差 ${st.total - st.passed} 关`}">
                    ${medal}<span>${st.label}<small>${st.complete ? '已点亮' : `差 ${st.total - st.passed}`}</small></span></button>`;
                return `<section class="unit-zone ${st === focusStage && active ? 'focus' : ''}" aria-label="${esc(sub.name)} ${st.label}">
                    <header><strong>${st.label}</strong>
                    <span>${st.passed}/${st.total} 单元${st.complete ? ' · 徽章已点亮' : ''}${st === focusStage && active ? ' · 当前段' : ''}</span></header>
                    <div class="unit-grid">${cells}${prize}</div>
                </section>`;
            }).join('');
            return `<article class="module-board ${active ? 'active' : ''}" data-module="${esc(sub.moduleType)}"
                aria-label="${esc(sub.name)}">
                <header class="module-head">
                    <div>
                        <h4>${esc(sub.name)}</h4>
                        <p>${sub.passed}/${sub.total} 关 · ${sub.stages.length} 段
                        ${sub.pending ? ` · 折算待定 ${sub.pending}` : ''}</p>
                        <p class="module-pass">${esc(subjectPassLine(sub))}</p>
                    </div>
                    <div class="module-actions">
                        ${sub.moduleType === GENDU || /^speaking_(p1$|p2_|complex$)/.test(sub.moduleType) ? '' : `<a href="${esc(studentModuleWrongUrl(sub.moduleType))}" data-open-content="${esc(studentModuleWrongUrl(sub.moduleType))}">${esc(wrongLabel('训练错题本', sub.wrongCount))}</a>`}
                        <button data-action="subject" data-id="${esc(sub.moduleType)}">${active ? '当前板块' : '看这个板块'}</button>
                    </div>
                </header>
                ${stages}
            </article>`;
        }).join('');
    }

    function renderDock(st) {
        const u = selected();
        const current = u === goal();
        const passed = u.route === 'passed';
        const remaining = st.total - st.passed;
        const next = goal();
        let text = `达标后点亮本格；本段还差 <b>${Math.max(remaining - (current && !passed ? 1 : 0), 0)}</b> 关可拿徽章`;
        if (remaining === 1 && current && !passed) text = '这关达标，就能点亮本段徽章';
        if (inStage(st).some(x => !x.hasUnitTest && x.route !== 'passed')) {
            text = `本段还差 <b>${remaining}</b> 关，部分单元暂无单独测试`;
        }
        if (!u.hasUnitTest) text = u.stageTests
            ? '只有多单元阶段测，不算本格过关；需要本单元自己的过关测试'
            : '暂未安排本单元过关测试，可以先学或换一关';
        if (u.route === 'pending') text = '多单元阶段测已达标，仍需本单元单测过关才计入';
        if (passed) text = (u.mastery.value === null ? '暂无掌握度估算' : `掌握度 <b>${pct(u.mastery.value)}</b> · ${mastery(u)}`) +
            (st.complete ? ' · 本段徽章已点亮' : ' · 复测不影响过关数');
        else if (u.lastScore != null) text = `上次正确率 <b>${Math.round(u.lastScore)}%</b>，未过关` +
            (u.lastThreshold == null ? '' : ` · 达标 ${scoreText(u.lastThreshold)}%`);
        let kicker = resultTitle || (current ? (goalId ? '我的目标' : '下一关') : passed ? '已过关' : '查看单元');
        if (!next && !resultTitle) {
            kicker = view.route.pending ? `还有 ${view.route.pending} 关待折算` : '已全部过关';
        }
        if (resultTitle && passed && !u.mastery.retestFailed) {
            text = st.complete ? `${st.label}徽章已点亮` : `本段 ${st.passed}/${st.total} 关`;
            text += ` · 全程 ${view.route.passed}/${view.route.total} 关`;
            if (u.mastery.value !== null) text += ` · 掌握度 ${pct(u.mastery.value)}`;
        }
        const primary = !current && next ? `<button class="primary" data-action="locate">看下一关 ${icon('arrow')}</button>` :
            `<button class="primary" data-action="unit" data-id="${esc(u.unitId)}">${passed ? '查看成绩' : u.hasUnitTest ? '挑战这一关' : '查看单元'} ${icon('arrow')}</button>`;
        $('dock').innerHTML = `<div>
            <div class="kicker">${icon(passed && resultTitle ? 'check' : 'flag')}${kicker}</div>
            <h2>${esc(u.title)}</h2>
            <p class="meta">${esc(u.subjectName)} · ${st.label} · ${text}</p>
        </div>
        <div class="actions">${primary}
            <button class="secondary" data-action="review">${icon('review')}复测 <b>${view.reviewQueue.length}</b></button>
            <button class="secondary" data-action="catalog">${icon('map')}自己选关</button>
        </div>`;
    }

    function unitRow(u) {
        const data = u.mastery.value !== null ? ' ' + pct(u.mastery.value)
            : (u.lastScore == null ? '' : ' ' + Math.round(u.lastScore) + '%');
        const n = u.unitNo || u.indexInSubject + 1;
        return `<button class="row ${u.route}" data-action="unit" data-id="${esc(u.unitId)}">
            <b>${u.route === 'passed' ? icon('check') : n}</b>
            <span>${esc(u.title)}<small>${esc(u.subjectName)} · ${label(u)}${data}</small></span>
            ${u === goal() ? '<em>目标</em>' : ''}${icon('next')}</button>`;
    }
    function catalog(subjects) {
        return subjects.map(s => `<h3>${esc(s.name)} · ${s.passed}/${s.total} 关</h3><p class="module-pass">${esc(subjectPassLine(s))}</p>` +
            s.stages.map(st => `<details ${st.unitIds.includes(selectedId) ? 'open' : ''}>
                <summary>${st.label}　${st.passed}/${st.total} 关　${st.complete ? '徽章已点亮' :
                    st.pending ? `待定 ${st.pending} 关` : `还差 ${st.total-st.passed} 关`}</summary>
                <button class="jump" data-action="jump" data-id="${esc(candidate(inStage(st)).unitId)}">在地图查看本段 ${icon('arrow')}</button>
                ${inStage(st).map(unitRow).join('')}</details>`).join('')).join('');
    }
    function unitDetail(u) {
        const {subject, stage} = stageFor(u);
        let info = `<p>${esc(subject.name)} · ${stage.label} · ${label(u)}</p>
            <p><strong>${esc(passLine(u))}</strong></p>`;
        let actions = '';
        if (u.route === 'passed') {
            const m = u.mastery;
            const last = u.evidence.attempts.filter(a => a.passed).at(-1);
            info += m.value === null ? `<p>${esc(m.note)}</p>` :
                `<h3>掌握度 ${pct(m.value)} · ${mastery(u)}</h3><p>「${esc(last.test_title)}」${date.format(m.lastPassAt)} 达标：正确率 ${scoreText(m.lastPassScore)}%，达标 ${scoreText(last.threshold)}%。${m.retestFailed ? '上次复测未达标。' : ''}复测不影响过关数。</p>`;
        } else if (u.lastScore != null) {
            info += `<p>上次测试正确率 <strong>${Math.round(u.lastScore)}%</strong>${
                u.lastThreshold == null ? '' : `，达标 ${scoreText(u.lastThreshold)}%`}，未过关。</p>`;
        }
        if (u.route === 'pending') {
            info += `<p>「${esc(u.evidence.testTitle)}」一次覆盖 ${u.evidence.coveredCount} 个单元，已经达标。但过关按「一单元一测」：多单元阶段测<strong>不算</strong>本格完成，还须做本单元自己的过关测试。</p>`;
        } else if (u.route !== 'passed' && !u.hasUnitTest) {
            const speakingScoped = /^speaking_/.test(u.moduleType || '') && u.contentRef && Object.keys(u.contentRef).length > 0;
            info += `<p>${speakingScoped
                ? (u.stageTests
                    ? '清单里只有多单元阶段测。可以先测本单元这几题；过关仍须补上本单元自己的过关测试。'
                    : '可以先测本单元这几题。过关仍须安排本单元的过关测试。')
                : (u.stageTests
                    ? '清单里只有多单元阶段测，没有本单元的过关测试。可先学习；请助教按「一单元一测」补上单测后再冲关。'
                    : '还没有安排本单元的过关测试，可以先学习，并请助教补上单测。')}</p>`;
        }
        info += unitActions(u);
        if (u.route === 'open') {
            actions += u.unitId === goalId ? '<button class="secondary" data-action="clear">换回推荐</button>' :
                `<button class="secondary" data-action="pick" data-id="${esc(u.unitId)}">设为我的目标</button>`;
        }
        if (demo && u.hasUnitTest) {
            actions += `<button class="secondary" data-action="pass" data-id="${esc(u.unitId)}">演示：地图点亮</button>`;
            actions += `<button class="secondary" data-action="fail" data-id="${esc(u.unitId)}">演示：模拟未过</button>`;
        }
        return info + (actions ? `<div class="buttons extra">${actions}</div>` : '');
    }
    function openPanel(name, unit = selected()) {
        panel = name;
        let title, html;
        if (name === 'rules') {
            title = '闯关规则';
            html = $('rules').innerHTML;
        } else if (name === 'review') {
            title = '复测巩固';
            html = view.reviewQueue.length ? '<p>按掌握度从低到高排列，任选一关重新测试。</p>' +
                view.reviewQueue.map(unitRow).join('') : '<p>目前没有褪色的单元。</p>';
        } else if (name === 'unit') {
            title = unit.title;
            html = unitDetail(unit);
        } else if (name === 'stage') {
            const {subject, stage} = stageFor(unit);
            title = `${subject.name} · ${stage.label}徽章`;
            html = `<p>${stage.complete ? '已点亮！' : '每关都通过即可点亮。'} 本段 ${stage.passed}/${stage.total} 关</p>` +
                inStage(stage).map(unitRow).join('');
        } else {
            const zone = view.zones.find(z => z.key === stageFor(unit).subject.zoneKey);
            title = name === 'awards' ? `段徽章 · ${view.badges.earned}/${view.badges.total}` :
                name === 'modules' ? zone.name : '全部关卡';
            html = `<p>全程还剩 ${view.route.remaining} 关，其中 ${view.route.pending} 关折算待定。</p>` +
                (name === 'modules' ? [zone] : view.zones).map(z =>
                    `<h2>${z.name} · ${z.passed}/${z.total}</h2>${catalog(z.subjects)}`).join('');
        }
        $('dialogTitle').textContent = title;
        $('content').innerHTML = html;
        if (!$('dialog').open) $('dialog').showModal();
        $('content').scrollTop = 0;
        $('dialog').querySelector('.close').focus();
    }

    function navigate(unit) {
        $('dialog').close();
        resultTitle = null;
        selectedId = unit.unitId;
        render();
    }
    function startDemo() {
        clearSession();
        demoNow = Date.now();
        demoRaw = Demo.create(demoNow);
        $('demo').hidden = false;
        $('refresh').hidden = true;
        $('status').textContent = '示例数据仅跟随演示操作变化，不写入平台。';
        $('brandDemo').hidden = false;
        accept(demoRaw);
    }
    function simulate(action, id) {
        if (action === 'reset') return startDemo();
        $('dialog').close();
        demoNow += action === 'time' ? 10 * Model.DAY_MS : 60000;
        if (action === 'time') demoRaw.server_time = new Date(demoNow).toISOString();
        else if (action === 'plan') Demo.addUnits(demoRaw, 'sentence', 3, demoNow);
        else Demo.addAttempt(demoRaw, id, action === 'pass', demoNow);
        accept(demoRaw, action);
    }
    document.addEventListener('click', event => {
        const openLink = event.target.closest('[data-open-content]');
        if (openLink) {
            event.preventDefault();
            openContent(openLink.getAttribute('data-open-content'), openLink.textContent.trim());
            return;
        }
        const button = event.target.closest('[data-action]');
        if (!button) return;
        const {action, id} = button.dataset;
        if (action === 'refresh') return refresh();
        if (action === 'close') return $('dialog').close();
        if (action === 'close-viewer') return closeContent();
        if (action === 'close-hall') return closeHall();
        if (action === 'rules') return openPanel(action);
        if (action === 'figures') return openHall();
        if (action === 'hall-zone') { hallZone = id; renderHall(); return; }
        if (action === 'hall-rarity') { hallRarity = id; renderHall(); return; }
        if (!view?.units.length) return;
        const u = view.unitById[id];
        const {subject, stage} = stageFor(selected());
        switch (action) {
        case 'zone': {
            const zone = view.zones.find(z => z.key === id);
            navigate(candidate(zone.subjects.flatMap(s => s.units)));
            break;
        }
        case 'subject': {
            const sub = view.subjects.find(s => s.moduleType === id);
            navigate(candidate(sub.units));
            break;
        }
        case 'prev': case 'next':
            navigate(candidate(inStage(subject.stages[stage.index + (action === 'prev' ? -1 : 1)])));
            break;
        case 'locate': navigate(goal()); break;
        case 'jump': navigate(u); break;
        case 'unit': navigate(u); openPanel('unit'); break;
        case 'pick': setGoal(id); navigate(u); break;
        case 'clear': setGoal(null); navigate(goal()); break;
        case 'stage':
            if (u) { selectedId = u.unitId; rememberFocus(); }
            openPanel(action, u || selected());
            break;
        case 'review': case 'catalog': case 'awards': case 'modules':
            openPanel(action); break;
        default: if (demo) simulate(action, id);
        }
    });

    $('catalog').innerHTML = `${icon('map')}全部关卡`;
    window.addEventListener('resize', () => { if (!$('hall').hidden) renderHall(); });
    if (demo) startDemo();
    else {
        window.addEventListener('message', onViewerMessage);
        document.addEventListener('visibilitychange', () => { if (!document.hidden) refresh(); });
        window.addEventListener('focus', refresh);
        refresh();
    }
})();
