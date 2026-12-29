(() => {
    'use strict';
    // 与发布页「虚拟手办收藏馆 · 四区 281 格」同一套格位和计划稀有度。
    const zones = [
        {
            key: 'listening', name: '听力区', prefix: 'L',
            rarities: '少少少少稀少常常少常常少常稀少常常少常常常少稀常少常常少常常少稀常常少常常少常常少稀常常少常常少常常稀常常少常常常少常稀少常常少常常少常稀常少常常少常常少稀常少常常常少常常稀常常少常常少常常稀少常常少常常少常常稀少常常少常常少常稀少常常常少常常少稀常少常常少常常常稀常常少常'
        },
        {
            key: 'reading', name: '阅读区', prefix: 'R',
            rarities: '稀少少常稀常常少常常常少常稀少常常少常常少稀常少常常常少常常少常常少常'
        },
        {
            key: 'writing', name: '写作区', prefix: 'W',
            rarities: '常少常常少稀常少常常常少常常少稀常少常常少常常少常稀常少常常少常常少常稀少常常少常常常少常稀少常常少常'
        },
        {
            key: 'speaking', name: '口语区', prefix: 'S',
            rarities: '少少少少稀少少少少常常少常常稀常常少常常少常常常稀常常少常常少常常稀常常常少常常少常常稀常常少常常少常常常稀常常少常'
        }
    ];
    const rarityName = {常: '常见', 少: '少见', 稀: '稀有'};
    const slots = [];
    zones.forEach(zone => {
        zone.total = zone.rarities.length;
        zone.plan = {常: 0, 少: 0, 稀: 0};
        [...zone.rarities].forEach((rarity, index) => {
            zone.plan[rarity] += 1;
            const n = String(index + 1).padStart(3, '0');
            slots.push({
                id: `${zone.prefix}-${n}`,
                zone: zone.key,
                zoneName: zone.name,
                rarity,
                rarityName: rarityName[rarity]
            });
        });
    });
    const silhouette = `<svg class="hall-bust" viewBox="0 0 64 72" aria-hidden="true">
        <circle cx="32" cy="22" r="12" fill="currentColor"/>
        <path fill="currentColor" d="M12 66c2-18 10-26 20-26s18 8 20 26z"/>
    </svg>`;
    const ownedArt = `<svg class="hall-figure" viewBox="0 0 72 84" aria-hidden="true">
        <rect x="6" y="6" width="60" height="72" rx="8" fill="#f6efe2"/>
        <circle cx="36" cy="30" r="12" fill="#c9843a"/>
        <path fill="#8a4b22" d="M18 74c3-16 10-24 18-24s15 8 18 24z"/>
        <circle cx="31" cy="29" r="2" fill="#2b2118"/>
        <circle cx="41" cy="29" r="2" fill="#2b2118"/>
    </svg>`;

    function columns() {
        const width = typeof window === 'undefined' ? 1200 : window.innerWidth;
        if (width <= 520) return 4;
        if (width <= 900) return 6;
        return 12;
    }

    function shelfRows(list, cols) {
        const rows = [];
        for (let i = 0; i < list.length; i += cols) rows.push(list.slice(i, i + cols));
        return rows;
    }

    function slotCard(slot, owned) {
        const has = owned.has(slot.id);
        return `<article class="hall-slot${has ? ' owned' : ''}" data-rarity="${slot.rarity}" aria-label="${slot.id}，${slot.rarityName}${has ? '，已收藏' : '，未收藏'}">
            <span class="hall-rarity">${slot.rarityName}</span>
            ${has ? ownedArt : silhouette}
            <strong>${slot.id}</strong>
        </article>`;
    }

    function render(root, state) {
        const owned = state.owned || new Set();
        const zoneKey = state.zone || 'all';
        const rarity = state.rarity || 'all';
        const cols = columns();
        const ownedCount = slots.filter(slot => owned.has(slot.id)).length;
        const zoneCards = zones.map(zone => {
            const got = slots.filter(slot => slot.zone === zone.key && owned.has(slot.id)).length;
            return `<button type="button" class="hall-zone" data-action="hall-zone" data-id="${zone.key}" aria-pressed="${zoneKey === zone.key}">
                <span>${zone.name}</span>
                <b>${got} / ${zone.total}</b>
                <small>常见 ${zone.plan.常} · 少见 ${zone.plan.少} · 稀有 ${zone.plan.稀}</small>
            </button>`;
        }).join('');
        const cabinets = zones.filter(zone => zoneKey === 'all' || zone.key === zoneKey).map(zone => {
            const visible = slots.filter(slot => slot.zone === zone.key && (rarity === 'all' || slot.rarity === rarity));
            const got = slots.filter(slot => slot.zone === zone.key && owned.has(slot.id)).length;
            const body = visible.length ? shelfRows(visible, cols).map(row => `<div class="hall-shelf">
                <div class="hall-row" style="--cols:${cols}">${row.map(slot => slotCard(slot, owned)).join('')}</div>
                <i class="hall-plank" aria-hidden="true"></i>
            </div>`).join('') : '<p class="hall-none">这一柜没有符合筛选的格子。</p>';
            return `<section class="hall-cabinet" aria-label="${zone.name}展柜">
                <header>
                    <div>
                        <h3>${zone.name}展柜</h3>
                        <p>${zone.prefix}-001 至 ${zone.prefix}-${String(zone.total).padStart(3, '0')} · 本馆 ${zone.total} 格</p>
                    </div>
                    <b>${got} / ${zone.total}</b>
                </header>
                ${body}
            </section>`;
        }).join('');
        const share = slots.length ? ownedCount / slots.length : 0;
        root.innerHTML = `<div class="hall-board">
            <div class="hall-hero">
                <div>
                    <p class="hall-kicker">藕叶英语 · 训练收藏</p>
                    <h2 id="hallBoardTitle">虚拟手办收藏馆</h2>
                    <p>闯关抽取后收入展柜 · 四区共 ${slots.length} 个收藏位</p>
                </div>
                <div class="hall-meter-label">
                    <span>收集进度</span>
                    <b>${ownedCount} / ${slots.length}</b>
                </div>
                <div class="hall-meter" aria-hidden="true"><i style="width:${Math.max(share * 100, ownedCount ? 2 : 0)}%"></i></div>
            </div>
            <div class="hall-zones">${zoneCards}</div>
            <div class="hall-filters" role="group" aria-label="展柜筛选">
                <button type="button" data-action="hall-zone" data-id="all" aria-pressed="${zoneKey === 'all'}">全部馆</button>
                ${zones.map(zone => `<button type="button" data-action="hall-zone" data-id="${zone.key}" aria-pressed="${zoneKey === zone.key}">${zone.name}</button>`).join('')}
            </div>
            <div class="hall-filters hall-rarity-filters" role="group" aria-label="稀有度筛选">
                <span>稀有度</span>
                <button type="button" data-action="hall-rarity" data-id="all" aria-pressed="${rarity === 'all'}">全部</button>
                <button type="button" data-action="hall-rarity" data-id="常" aria-pressed="${rarity === '常'}">常见</button>
                <button type="button" data-action="hall-rarity" data-id="少" aria-pressed="${rarity === '少'}">少见</button>
                <button type="button" data-action="hall-rarity" data-id="稀" aria-pressed="${rarity === '稀'}">稀有</button>
            </div>
            <p class="hall-note">格位角标为计划稀有度，筛选只改变当前可见的格子，不改变已收藏记录。
                <span><i data-rarity="常"></i>常见</span>
                <span><i data-rarity="少"></i>少见</span>
                <span><i data-rarity="稀"></i>稀有</span>
            </p>
            <div class="hall-cabinets">${cabinets}</div>
        </div>`;
        return ownedCount;
    }

    const api = {zones, slots, rarityName, render, columns};
    if (typeof window !== 'undefined') window.V2FigureHall = api;
    if (typeof module !== 'undefined' && module.exports) module.exports = api;
})();
