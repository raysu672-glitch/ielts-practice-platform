// 把测试页回传的明细转成错题本条目，学生端和闯关地图共用
function extractWrongItemResults(moduleType, details) {
    const list = Array.isArray(details) ? details : [];
    const out = [];
    for (let i = 0; i < list.length; i++) {
        const item = list[i] || {};
        if (moduleType === 'reading_synonym') {
            const key = String(item.item_key != null ? item.item_key : (item.srcIndex != null ? item.srcIndex : ''));
            if (!key) continue;
            out.push({
                item_key: key,
                title: item.title || ((item.words && item.words[0]) || key),
                payload: { words: item.words || [], marked: item.marked || item.wrongClicks || [] },
                is_correct: !!item.is_correct,
                skipped: !!item.skipped
            });
        } else if (moduleType === 'sentence') {
            const key = String(item.item_key != null ? item.item_key : (item.num != null ? item.num : ''));
            if (!key) continue;
            out.push({
                item_key: key,
                title: item.title || item.original || key,
                payload: { num: item.num, original: item.original || '', pattern: item.pattern || '' },
                is_correct: !!item.is_correct,
                skipped: !!item.skipped
            });
        } else if (moduleType === 'listening_synonym') {
            const key = String(item.item_key != null ? item.item_key : (item.id != null ? item.id : ''));
            if (!key) continue;
            const ok = item.is_correct != null ? !!item.is_correct : !!item.isCorrect;
            out.push({
                item_key: key,
                title: item.title || item.original || key,
                payload: { id: item.id || Number(key), original: item.original || item.title || '' },
                is_correct: ok,
                skipped: !!item.skipped
            });
        } else if (moduleType === 'writing_phrase') {
            const key = String(item.item_key || item.en || '');
            if (!key) continue;
            out.push({
                item_key: key,
                title: item.title || item.zh || key,
                payload: { zh: item.zh || item.title || '', en: item.en || key },
                is_correct: !!item.correct || !!item.is_correct,
                skipped: !!item.skipped
            });
        } else if (moduleType === 'writing_translate') {
            const key = String(item.item_key != null ? item.item_key : (item.id != null ? item.id : ''));
            if (!key) continue;
            out.push({
                item_key: key,
                title: item.title || item.en || key,
                payload: { id: item.id || Number(key), zh: item.zh || '', en: item.en || item.title || '' },
                is_correct: !!item.correct || !!item.is_correct,
                skipped: !!item.skipped
            });
        }
    }
    return out;
}

if (typeof module !== 'undefined' && module.exports) module.exports = { extractWrongItemResults };
