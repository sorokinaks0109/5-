/* global ExcelJS, Model, Store */
// Общие куски интерфейса: доклад руководителя, своды, вложения, печать.
(function (root) {
  'use strict';
  const M = () => root.Model;

  const esc = (s) => String(s === null || s === undefined ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const $ = (s, el) => (el || document).querySelector(s);
  const $$ = (s, el) => Array.from((el || document).querySelectorAll(s));

  function badge(flag) { return '<span class="badge s-' + (flag || 'none') + '">' + esc(M().statusLabel(flag)) + '</span>'; }
  function due(d, flag, today) {
    if (!d) return '<span class="muted">—</span>';
    const late = M().isOverdue(d, flag, today);
    return '<span class="' + (late ? 'late' : '') + '">' + esc(M().fmtISO(d)) + (late ? ' · срок прошёл' : '') + '</span>';
  }
  function ago(ms) {
    if (!ms) return '';
    const days = Math.floor((Date.now() - ms) / 864e5);
    if (days <= 0) return 'сегодня';
    if (days === 1) return 'вчера';
    const m = days % 10, h = days % 100;
    return days + ' ' + (m === 1 && h !== 11 ? 'день' : m >= 2 && m <= 4 && (h < 12 || h > 14) ? 'дня' : 'дней') + ' назад';
  }
  function statusSelect(name, flag, attrs) {
    return '<select class="st-select s-' + (flag || 'none') + '" name="' + esc(name) + '" ' + (attrs || '') + '>' +
      '<option value="">— выбрать —</option>' +
      M().STATUSES.map((s) => '<option value="' + s.key + '"' + (s.key === flag ? ' selected' : '') + '>' + s.label + '</option>').join('') + '</select>';
  }
  function tile(v, l, cls) { return '<div class="tile ' + (cls || '') + '"><div class="v">' + v + '</div><div class="l">' + l + '</div></div>'; }
  function countTiles(c, label) {
    return '<div class="tiles">' + tile(c.total, label || 'на контроле') + tile(c.done, 'выполнено', 's-done') + tile(c.work, 'в работе', 's-work') +
      tile(c.fail, 'не выполнено', 's-fail') + tile(c.na, 'неактуально', 's-na') + tile(c.none, 'без статуса', 's-none') + '</div>';
  }
  function freshBadge(v) {
    if (v.fresh === 'fresh') return '<span class="badge s-done">отчёт актуален на ' + esc(M().fmtISO(v.reportDate)) + '</span>';
    if (v.fresh === 'stale') return '<span class="badge s-fail" title="Дата «Отчёт актуален на» (' + esc(M().fmtISO(v.reportDate)) + ') не позже последнего совещания (' + esc(M().fmtISO(v.lastMeeting)) + ')">не обновлён с ' + esc(M().fmtISO(v.reportDate)) + '</span>';
    return '<span class="badge s-fail">отчёт не заполнялся</span>';
  }

  // ---------- одно поручение / мероприятие ----------
  function itemCard(it, today, extra) {
    const st = it.st || { flag: '', text: '' };
    const all = it.all && it.all.progress ? '<div class="muted small">Поручено ' + it.all.progress.total + ' руководителям · выполнили ' + it.all.progress.done + ' из ' + it.all.progress.total + '</div>' : '';
    return '<div class="item f-' + (st.flag || 'none') + '">' +
      '<div class="what">' + esc(it.text) + (extra || '') + all + '</div>' +
      '<div class="status">' + (st.text ? esc(st.text) : '<span class="muted">пояснения нет</span>') + notesHtml(it.notes) + '</div>' +
      '<div class="meta">' + badge(st.flag) + '<span>Срок: ' + due(it.due, st.flag, today) + '</span></div></div>';
  }

  function notesHtml(notes) {
    if (!notes || !notes.length) return '';
    return '<div class="co-notes">' + notes.map((x) => '<div><b>Соисп. ' + esc(x.fio) + ':</b> ' + esc(x.text) + '</div>').join('') + '</div>';
  }

  // ---------- фильтр по статусам (руководитель, совещание, директор) ----------
  const FILTERS = [['', 'Все'], ['late', 'Срок прошёл'], ['done', 'Выполнено'], ['work', 'В работе'], ['fail', 'Не выполнено'], ['na', 'Неактуально'], ['none', 'Без статуса']];
  function flagPass(filter, flag, d, today) {
    if (!filter) return true;
    if (filter === 'late') return M().isOverdue(d, flag, today);
    return (flag || 'none') === filter;
  }
  function filterChips(cur, attr, counts) {
    return '<div class="filters no-print">' + FILTERS.map(([k, t]) => '<button class="chip ' + ((cur || '') === k ? 'active' : '') + '" ' + attr + '="' + k + '">' + t +
      (counts && counts[k || 'all'] !== undefined ? ' · ' + counts[k || 'all'] : '') + '</button>').join('') + '</div>';
  }
  // Сколько пунктов под каждым фильтром: items — [{flag, due}]
  function filterCounts(items, today) {
    const c = { all: items.length };
    for (const [k] of FILTERS) if (k) c[k] = items.filter((x) => flagPass(k, x.flag, x.due, today)).length;
    return c;
  }

  // ---------- таблица РОС / проектов ----------
  function freeTable(rows, today, filter) {
    rows = rows.filter((r) => r.kind === 'head' || flagPass(filter, r.flag, r.due, today));
    if (!rows.some((r) => r.kind !== 'head')) return '<div class="muted small">' + (filter ? 'Под фильтр ничего не попало' : 'Не заполнено') + '</div>';
    let h = '<table class="grid"><thead><tr><th class="c-no">№</th><th class="c-task">Задача</th><th>Пояснение</th><th class="c-resp">Ответственные</th><th class="c-due">Срок</th><th class="c-st">Статус</th><th class="c-pct">%</th></tr></thead><tbody>';
    let n = 0;
    for (const r of rows) {
      if (r.kind === 'head') { h += '<tr class="sub"><td colspan="7">' + esc(r.task) + '</td></tr>'; continue; }
      n++;
      const pct = r.pct === '' || r.pct === undefined || r.pct === null ? '' : Number(r.pct);
      h += '<tr><td class="c-no">' + n + '</td><td>' + esc(r.task) + '</td><td>' + esc(r.text) + '</td><td>' + esc(r.resp) + '</td><td>' + due(r.due, r.flag, today) +
        '</td><td>' + (r.flag ? badge(r.flag) : '') + '</td><td class="num">' +
        (pct === '' || isNaN(pct) ? '' : '<div class="pct"><div class="bar"><i style="width:' + Math.max(0, Math.min(100, pct)) + '%"></i></div>' + pct + '%</div>') + '</td></tr>';
    }
    return h + '</tbody></table>';
  }

  // ---------- показатели и мероприятия УПЦ ----------
  function kpiHead(k) {
    const val = (l, v) => (v ? '<span><b>' + l + ':</b> ' + esc(v.length > 90 ? v.slice(0, 90) + '…' : v) + '</span>' : '');
    return '<div class="kpi-head"><div class="kpi-name">' + esc(M().shortKpi(k.name)) + (k.top3 ? ' <span class="badge s-work">ТОП-3</span>' : '') + (k.type ? ' <span class="muted small">' + esc(k.type) + '</span>' : '') + '</div>' +
      '<div class="kpi-vals">' + val('Цель', k.goal) + val('Напряжённая', k.stretch) + val('Факт', k.fact) + val('Прогноз', k.forecast) +
      (k.grade ? '<span><b>Оценка прогноза:</b> ' + esc(k.grade) + '</span>' : '') + (k.unit ? '<span class="muted">' + esc(k.unit) + '</span>' : '') +
      '<span class="muted">Лидер: ' + esc(k.leader) + '</span></div></div>';
  }
  function eventsTable(events, reg, today, showSpeaker, filter, ctx) {
    events = events.filter((e) => flagPass(filter, e.st.flag, e.due, today));
    if (!events.length) return '<div class="muted small">' + (filter ? 'Под фильтр ничего не попало' : 'Мероприятий нет') + '</div>';
    let h = '<table class="grid"><thead><tr><th>Мероприятие</th><th class="c-due">Срок</th><th class="c-st">Статус</th><th>Пояснение</th>' + (showSpeaker ? '<th class="c-resp">Заполняет</th>' : '') + '</tr></thead><tbody>';
    for (const e of events) {
      const sp = M().personById(reg, e.speaker);
      h += '<tr><td>' + esc(e.text) + (e.executors ? '<div class="muted small">Исп.: ' + esc(e.executors) + '</div>' : '') + (ctx ? itemExtras(reg, ctx, 'e', e.id, e.speaker || ctx.pid) : '') + '</td><td>' + due(e.due, e.st.flag, today) + '</td><td>' + badge(e.st.flag) + '</td><td>' + esc(e.st.text) + '</td>' +
        (showSpeaker ? '<td>' + esc(sp ? sp.fio : 'помощник') + '</td>' : '') + '</tr>';
    }
    return h + '</tbody></table>';
  }

  // ---------- доклад руководителя (экран совещания, директор, предпросмотр) ----------
  // opts.filter — фильтр по статусу ('late', 'done', …): показываем только такие пункты.
  function personReport(reg, data, pid, today, opts) {
    opts = opts || {};
    const f = opts.filter || '';
    const v = M().personView(reg, data, pid, today);
    if (!v.person) return '<div class="panel">Нет такого руководителя</div>';
    const pass = (x) => flagPass(f, x.st.flag, x.due, today);
    const ctx = { data, pid, opts, att: attMap(reg, data, today, pid) };
    const X = (kind, ref, who) => itemExtras(reg, ctx, kind, ref, who || pid);
    let h = '<div class="report-head"><h1>' + esc(v.person.fio) + '</h1>' + freshBadge(v) + (f ? '<span class="badge s-none">фильтр: ' + esc(FILTERS.find((x) => x[0] === f)[1]) + '</span>' : '') + '</div>';
    h += countTiles(v.counts, 'поручений');
    const memo = v.memo.filter(pass), co = v.co.filter(pass);
    const T = M().sections(reg);
    h += '<h3 class="sec">' + esc(T.memo) + '</h3>' + (memo.length ? '<div class="items">' + memo.map((m) => itemCard(m, today, X('m', m.id))).join('') + '</div>' : '<div class="muted small">' + (f && v.memo.length ? 'Под фильтр ничего не попало' : 'Открытых поручений нет') + '</div>');
    if (co.length) h += '<h3 class="sec">Соисполнитель <span class="muted">статус ведёт ответственный</span></h3><div class="items">' + co.map((m) => itemCard(m, today, '<div class="muted small">Отв.: ' + esc(M().respName(reg, m)) + '</div>')).join('') + '</div>';
    if (T.ros) h += '<h3 class="sec">' + esc(T.ros) + '</h3>' + freeTable(v.ros, today, f);
    if (T.proj) h += '<h3 class="sec">' + esc(T.proj) + '</h3>' + freeTable(v.proj, today, f);
    h += '<h3 class="sec">' + esc(T.upc) + '</h3>';
    if (!v.kpiOwn.length && !v.kpiOther.length) h += '<div class="muted small">Показателей, по которым руководитель отчитывается, нет</div>';
    for (const k of v.kpiOwn) {
      h += '<div class="kpi">' + kpiHead(k) + (k.comment ? '<div class="kpi-comment"><b>Комментарий:</b> ' + esc(k.comment) + '</div>' : '') + eventsTable(k.events, reg, today, k.events.some((e) => !e.mine), f, ctx) + '</div>';
    }
    if (v.kpiOther.length) {
      h += '<h3 class="sec">Мероприятия по показателям других лидеров</h3>';
      for (const k of v.kpiOther) h += '<div class="kpi">' + kpiHead(k) + eventsTable(k.events, reg, today, false, f, ctx) + '</div>';
    }
    if (v.kpiTeam.length) {
      h += '<details class="team"><summary>В составе команды (справочно): ' + v.kpiTeam.length + '</summary><table class="grid"><thead><tr><th>Показатель</th><th>Цель</th><th>Факт</th><th>Прогноз</th><th>Лидер</th></tr></thead><tbody>' +
        v.kpiTeam.map((k) => '<tr><td>' + esc(M().shortKpi(k.name)) + '</td><td>' + esc(k.goal) + '</td><td>' + esc(short(k.fact)) + '</td><td>' + esc(short(k.forecast)) + '</td><td>' + esc(k.leader) + '</td></tr>').join('') + '</tbody></table></details>';
    }
    if (v.attachments.length) {
      h += '<h3 class="sec">' + esc(T.att) + '</h3>' + v.attachments.map((a) => '<div class="att" data-pid="' + esc(pid) + '" data-file="' + esc(a.file) + '"><div class="att-title">' + fileIcon(a.file) + ' ' + esc(a.name) + '</div><div class="att-body muted small">Загрузка…</div></div>').join('');
    }
    return h;
  }
  function short(s) { s = String(s || ''); return s.length > 60 ? s.slice(0, 60) + '…' : s; }
  // всё, что добавляется к пункту отчёта: пометка «требует внимания», кнопка «по неделям»
  function itemExtras(reg, ctx, kind, ref, pid) {
    const a = kind === 'm' ? ctx.att['m|' + ref + '|' + pid] : kind === 'e' ? ctx.att['e|' + ref] : null;
    const hb = ctx.opts && ctx.opts.histBtn && (kind === 'm' || kind === 'e') ? '<span class="dn-tools no-print"><button class="mini dn-btn" data-hi="' + kind + '|' + esc(ref) + '|' + esc(pid) + '" title="Статус и пояснение по неделям">📈 по неделям</button></span>' : '';
    return (a ? '<div class="attn">⚠ ' + esc(a.reasons.join('; ')) + '</div>' : '') + hb;
  }
  function attMap(reg, data, today, pid) { const m = {}; for (const x of M().attention(reg, data, today, pid)) m[x.key] = x; return m; }


  // ---------- история по неделям: из еженедельных копий «Данные/архив/еженедельно/ГГГГ-ММ-ДД» ----------
  // Ничего не хранит в отчёте: недели читаются с папки только когда открыли «Историю» или «по неделям».
  function history(opts) {
    const H = { on: false, weeks: null, idx: 0, item: null, loading: '', reg: {}, ppl: {} };
    const W = (name) => [root.Store.DATA, root.Store.ARCH, 'еженедельно', name];
    const rd = async (path) => { try { return (await root.Store.readJSON(opts.dir(), path)).data; } catch (e) { return null; } };
    async function weekReg(n) { if (!(n in H.reg)) H.reg[n] = await rd(W(n).concat(root.Store.REG)); return H.reg[n]; }
    async function weekPerson(n, p) { const k = n + '/' + p.slug; if (!(k in H.ppl)) H.ppl[k] = await rd(W(n).concat(root.Store.PEOPLE, p.slug + '.json')); return H.ppl[k]; }
    async function weekAll(n) {
      const reg = await weekReg(n); if (!reg) return null;
      const data = {}; for (const p of reg.people || []) { const d = await weekPerson(n, p); if (d) data[p.id] = { data: d }; }
      return { reg, data };
    }
    async function list() { const all = await root.Store.list(opts.dir(), [root.Store.DATA, root.Store.ARCH, 'еженедельно']); return all.filter((x) => x.kind === 'directory' && /^\d{4}-\d{2}-\d{2}$/.test(x.name)).map((x) => x.name).sort(); }
    H.open = async () => {
      H.on = true; H.loading = 'Загружаю недели…'; opts.render();
      try { H.weeks = await list(); H.idx = H.weeks.length - 1; await H.go(H.idx); } catch (e) { H.loading = 'История не открылась: ' + e.message; opts.render(); }
    };
    H.close = () => { H.on = false; H.item = null; opts.render(); };
    H.go = async (i) => {
      H.idx = Math.max(0, Math.min(H.weeks.length - 1, i)); H.loading = 'Загружаю неделю…'; opts.render();
      H.cur = H.weeks.length ? await weekAll(H.weeks[H.idx]) : null; H.prev = H.idx > 0 ? await weekAll(H.weeks[H.idx - 1]) : null;
      H.loading = ''; opts.render();
    };
    // История одного пункта: по всем неделям статус, пояснение, срок
    H.showItem = async (kind, id, pid) => {
      if (!H.weeks) { H.on = true; H.weeks = await list(); H.idx = H.weeks.length - 1; }
      H.on = true; H.loading = 'Собираю историю пункта…'; opts.render();
      const rows = [];
      for (const n of H.weeks) {
        const reg = await weekReg(n); if (!reg) continue;
        rows.push({ week: n, ...(await itemAt(reg, kind, id, pid, async (p) => weekPerson(n, p))) });
      }
      H.item = { kind, id, pid, rows }; H.loading = '';
      if (!H.cur && H.weeks.length) await H.go(H.weeks.length - 1); else opts.render();
    };
    async function itemAt(reg, kind, id, pid, load) {
      const pp = (x) => M().personById(reg, x);
      if (kind === 'm') {
        const m = (reg.memo || []).find((x) => x.id === id);
        if (!m) return { state: 'not' };
        const p = pp(pid); const d = p ? await load(p) : null;
        const s = (d && d.memo && d.memo[id]) || {};
        return { state: m.closed ? 'closed' : 'open', text: m.text, flag: s.flag || '', note: s.text || '', due: m.due };
      }
      const e = (reg.events || []).find((x) => x.id === id);
      if (!e) return { state: 'not' };
      const sp = pp(e.speaker); const data = {};
      if (sp) { const d = await load(sp); if (d) data[sp.id] = { data: d }; }
      const st = M().eventStatus(reg, data, e);
      return { state: 'open', text: e.text, flag: st.flag, note: st.text, due: e.due };
    }
    const wk = (n) => n.slice(8, 10) + '.' + n.slice(5, 7) + '.' + n.slice(0, 4);
    function itemsOf(reg, data, pid, date) {
      const v = M().personView(reg, data, pid, date); const out = new Map();
      v.memo.forEach((m) => out.set('m|' + m.id, { kind: 'поручение', text: m.text, flag: m.st.flag, note: m.st.text, due: m.due }));
      [].concat(...v.kpiOwn.map((k) => k.events.filter((e) => e.mine)), ...v.kpiOther.map((k) => k.events)).forEach((e) => out.set('e|' + e.id, { kind: 'мероприятие', text: e.text, flag: e.st.flag, note: e.st.text, due: e.due }));
      return out;
    }
    function diffHtml(pid) {
      if (!H.prev || !H.cur) return '<div class="muted small">Это самая ранняя сохранённая неделя — сравнивать не с чем.</div>';
      const a = itemsOf(H.prev.reg, H.prev.data, pid, H.weeks[H.idx - 1]), b = itemsOf(H.cur.reg, H.cur.data, pid, H.weeks[H.idx]);
      const lines = []; let same = 0;
      for (const [k, x] of b) {
        const o = a.get(k);
        if (!o) { lines.push('<li><b>Новое</b> ' + x.kind + ' «' + esc(short(x.text)) + '»</li>'); continue; }
        const ch = [];
        if (o.flag !== x.flag) ch.push('статус: ' + esc(M().statusLabel(o.flag)) + ' → <b>' + esc(M().statusLabel(x.flag)) + '</b>');
        if (String(o.note).trim() !== String(x.note).trim()) ch.push('пояснение: «' + esc(short(x.note || '—')) + '»');
        if ((o.due || '') !== (x.due || '')) ch.push('срок: ' + esc(M().fmtISO(o.due)) + ' → <b>' + esc(M().fmtISO(x.due)) + '</b>');
        if (ch.length) lines.push('<li>' + x.kind + ' «' + esc(short(x.text)) + '» — ' + ch.join('; ') + '</li>'); else same++;
      }
      for (const [k, o] of a) if (!b.has(k)) lines.push('<li><b>Снято / ушло</b>: ' + o.kind + ' «' + esc(short(o.text)) + '»</li>');
      return '<div class="hist-diff"><b>Что изменилось за неделю (с ' + wk(H.weeks[H.idx - 1]) + ' по ' + wk(H.weeks[H.idx]) + '):</b>' +
        (lines.length ? '<ul>' + lines.join('') + '</ul>' : ' <span class="late">ничего</span>') + (same ? '<div class="muted small">Без изменений: ' + same + '</div>' : '') + '</div>';
    }
    function itemHtml(cur) {
      const I = H.item; if (!I) return '';
      const rows = I.rows.concat(cur ? [{ week: 'сейчас', ...cur }] : []);
      let run = 0, last = null;
      const tr = rows.map((r, i) => {
        if (r.state === 'not') return '<tr class="muted"><td>' + (r.week === 'сейчас' ? 'сейчас' : wk(r.week)) + '</td><td colspan="3">ещё не было</td></tr>';
        const same = last && last.flag === r.flag && String(last.note).trim() === String(r.note).trim();
        run = same ? run + 1 : 0; last = r;
        return '<tr' + (same ? ' class="hist-same"' : '') + '><td>' + (r.week === 'сейчас' ? '<b>сейчас</b>' : wk(r.week)) + '</td><td>' + (r.state === 'closed' ? '<span class="badge s-na">снято</span>' : badge(r.flag)) + '</td><td>' + esc(r.note || '—') + (same ? ' <span class="muted small">(так же)</span>' : '') + '</td><td>' + esc(M().fmtISO(r.due)) + '</td></tr>';
      }).join('');
      const t = (rows.filter((r) => r.text).pop() || {}).text || '';
      return '<div class="panel hist-item"><div class="row between"><h3>' + (I.kind === 'm' ? 'Поручение' : 'Мероприятие') + ' по неделям: «' + esc(short(t)) + '»</h3><button class="mini" data-act="histItemClose">✕</button></div>' +
        (run >= 2 ? '<div class="attn">⚠ Статус и пояснение не менялись ' + (run + 1) + ' недель подряд</div>' : '') +
        '<table class="grid"><thead><tr><th class="c-due">Неделя</th><th class="c-st">Статус</th><th>Пояснение</th><th class="c-due">Срок</th></tr></thead><tbody>' + tr + '</tbody></table></div>';
    }
    // pid — чья история; cur — нынешнее состояние пункта (для строки «сейчас»)
    H.html = (pid, curReg, curData) => {
      let cur = null;
      if (H.item && curReg) {
        const I = H.item; const p = M().personById(curReg, I.pid);
        if (I.kind === 'm') { const m = curReg.memo.find((x) => x.id === I.id); const s = M().stOf(curData, I.pid, 'memo', I.id); cur = m ? { state: m.closed ? 'closed' : 'open', text: m.text, flag: s.flag, note: s.text, due: m.due } : { state: 'not' }; }
        else { const e = curReg.events.find((x) => x.id === I.id); const s = e && M().eventStatus(curReg, curData, e); cur = e ? { state: 'open', text: e.text, flag: s.flag, note: s.text, due: e.due } : { state: 'not' }; }
        if (!p) cur = null;
      }
      if (H.loading && !H.item) return '<div class="panel muted">' + esc(H.loading) + '</div>';
      if (!H.weeks || !H.weeks.length) return '<div class="panel">Недельных копий пока нет. Они появляются раз в неделю, когда открывают Помощник.</div>';
      const nav = '<div class="hist-nav no-print"><button data-hw="' + (H.idx - 1) + '"' + (H.idx ? '' : ' disabled') + '>←</button>' +
        H.weeks.map((n, i) => '<button class="chip' + (i === H.idx ? ' active' : '') + '" data-hw="' + i + '">' + n.slice(8, 10) + '.' + n.slice(5, 7) + '</button>').join('') +
        '<button data-hw="' + (H.idx + 1) + '"' + (H.idx < H.weeks.length - 1 ? '' : ' disabled') + '>→</button></div>';
      const body = H.loading ? '<div class="muted">' + esc(H.loading) + '</div>' : !H.cur ? '<div class="msg warn">Копия этой недели не читается.</div>' :
        '<div class="msg warn small">Так отчёт выглядел на неделе с ' + wk(H.weeks[H.idx]) + ' (копия делается, когда в эту неделю впервые открывают Помощник). Здесь ничего не меняется.</div>' + diffHtml(pid) +
        '<div class="hist-week">' + personReport(H.cur.reg, H.cur.data, pid, H.weeks[H.idx], { histBtn: true }) + '</div>';
      return itemHtml(cur) + '<div class="panel hist"><div class="row between"><h2>История по неделям</h2><button data-act="histClose">← Вернуться к докладу</button></div>' + nav + body + '</div>';
    };
    // клик на странице: true — обработано
    H.click = (b) => {
      if (b.dataset.hw !== undefined) { H.go(+b.dataset.hw); return true; }
      if (b.dataset.hi) { const [k, id, pid] = b.dataset.hi.split('|'); H.showItem(k, id, pid); window.scrollTo(0, 0); return true; }
      if (b.dataset.act === 'histClose') { H.close(); return true; }
      if (b.dataset.act === 'histItemClose') { H.item = null; opts.render(); return true; }
      if (b.dataset.act === 'hist') { if (H.on) H.close(); else H.open(); return true; }
      return false;
    };
    return H;
  }

  // ---------- сводка для директора: что изменилось, что требует внимания ----------
  const itemLine = (reg, x, extra) => '<li><b>' + esc((M().personById(reg, x.pid) || {}).fio || '') + '</b> — ' + (x.kind === 'm' ? 'поручение' : 'мероприятие') + ' «' + esc(short(x.text)) + '»' + (extra ? ' <span class="muted small">' + extra + '</span>' : '') + '</li>';
  function changesHtml(reg, data, today) {
    const c = M().changes(reg, data, today); if (!c) return '';
    const blk = (t, list, cls, f) => list.length ? '<details class="chg ' + cls + '"><summary>' + t + ': <b>' + list.length + '</b></summary><ul>' + list.map(f).join('') + '</ul></details>' : '';
    const memoLine = (m) => '<li>«' + esc(short(m.text)) + '» — ' + esc(M().respName(reg, m)) + '</li>';
    const body = blk('Выполнено', c.done, 'c-done', (x) => itemLine(reg, x)) + blk('Стало «не выполнено»', c.fail, 'c-fail', (x) => itemLine(reg, x)) +
      blk('Новые просрочки', c.late, 'c-fail', (x) => itemLine(reg, x, 'срок ' + esc(M().fmtISO(x.due)))) + blk('Новые поручения', c.added, 'c-work', memoLine) + blk('Снято с контроля', c.closed, 'c-na', memoLine);
    return '<div class="panel changes"><h3>Что изменилось с ' + esc(M().fmtISO(c.since)) + '</h3>' + (body || '<div class="muted small">Изменений пока нет</div>') + '</div>';
  }
  function attentionHtml(reg, data, today, pid) {
    const list = M().attention(reg, data, today, pid);
    if (!list.length) return pid ? '' : '<div class="panel attention"><h3>Требуют внимания</h3><div class="muted small">Нет пунктов, где пояснение давно не меняется или срок прошёл без движения.</div></div>';
    const by = new Map(); for (const x of list) { if (!by.has(x.pid)) by.set(x.pid, []); by.get(x.pid).push(x); }
    return '<div class="panel attention"><h3>Требуют внимания: ' + list.length + '</h3><div class="muted small">Пояснение давно не меняется, срок прошёл без движения, срок переносили несколько раз или пояснения нет.</div>' +
      Array.from(by).map(([p, xs]) => '<details' + (pid ? ' open' : '') + '><summary><b>' + esc((M().personById(reg, p) || {}).fio || p) + '</b>: ' + xs.length + '</summary><ul>' +
        xs.map((x) => '<li>' + (x.kind === 'm' ? 'Поручение' : 'Мероприятие') + ' «' + esc(short(x.text)) + '» — ' + badge(x.flag) + ' <span class="attn-r">' + esc(x.reasons.join('; ')) + '</span>' +
          (x.note ? '<div class="muted small">Пояснение: ' + esc(short(x.note)) + '</div>' : '') + '</li>').join('') + '</ul></details>').join('') + '</div>';
  }
  // Карточка руководителя: всё по одному человеку на одной странице
  function personCard(reg, data, pid, today) {
    const v = M().personView(reg, data, pid, today); if (!v.person) return '';
    const late = [...v.memo.filter((m) => M().isOverdue(m.due, m.st.flag, today)).map((m) => ({ kind: 'поручение', text: m.text, due: m.due, flag: m.st.flag })),
      ...[].concat(...v.kpiOwn.map((k) => k.events.filter((e) => e.mine)), ...v.kpiOther.map((k) => k.events)).filter((e) => M().isOverdue(e.due, e.st.flag, today)).map((e) => ({ kind: 'мероприятие', text: e.text, due: e.due, flag: e.st.flag }))];
    const disc = M().discipline(reg, pid, 13);
    let h = '<div class="pcard"><div class="report-head"><h1>' + esc(v.person.fio) + '</h1>' + freshBadge(v) + '<span class="muted small">карточка на ' + esc(M().fmtISO(today)) + '</span></div>';
    h += '<h3 class="sec">Поручения</h3>' + countTiles(v.counts, 'поручений');
    if (v.evCounts.total) h += '<h3 class="sec">Мероприятия УПЦ</h3>' + countTiles(v.evCounts, 'мероприятий');
    h += '<h3 class="sec">Срок прошёл: ' + late.length + '</h3>' + (late.length ? '<ul>' + late.map((x) => '<li>' + x.kind + ' «' + esc(short(x.text)) + '» — срок ' + esc(M().fmtISO(x.due)) + ' ' + badge(x.flag) + '</li>').join('') + '</ul>' : '<div class="muted small">Нет</div>');
    const att = M().attention(reg, data, today, pid);
    h += '<h3 class="sec">Требуют внимания: ' + att.length + '</h3>' + (att.length ? '<ul>' + att.map((x) => '<li>' + (x.kind === 'm' ? 'поручение' : 'мероприятие') + ' «' + esc(short(x.text)) + '» — <span class="attn-r">' + esc(x.reasons.join('; ')) + '</span></li>').join('') + '</ul>' : '<div class="muted small">Нет</div>');
    h += '<h3 class="sec">Обновлял отчёт к совещанию</h3>' + (disc.length ? '<div class="disc">' + disc.map((d) => '<span class="dw ' + (d.fresh ? 'dw-ok' : 'dw-no') + '" title="неделя с ' + esc(M().fmtISO(d.week)) + '"></span>').join('') +
      ' <span class="small">' + disc.filter((d) => d.fresh).length + ' из ' + disc.length + ' нед.</span></div><div class="muted small">Квадрат — неделя: зелёный — отчёт обновлён к совещанию, красный — нет.</div>' : '<div class="muted small">Статистика копится с момента обновления — появится через несколько недель.</div>');
    return h + '</div>';
  }


  // ---------- вложения: Excel — таблицей, картинки — картинкой, PDF и остальное — кнопкой «Открыть» ----------
  const EXT = (name) => (String(name).match(/\.([a-z0-9]+)$/i) || [, ''])[1].toLowerCase();
  const IMG = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', webp: 'image/webp', bmp: 'image/bmp' };
  const MIME = {
    ...IMG, pdf: 'application/pdf', xlsx: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', xls: 'application/vnd.ms-excel',
    docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', doc: 'application/msword',
    pptx: 'application/vnd.openxmlformats-officedocument.presentationml.presentation', ppt: 'application/vnd.ms-powerpoint',
  };
  const fileKind = (name) => { const e = EXT(name); return e === 'xlsx' ? 'xlsx' : IMG[e] ? 'img' : e === 'pdf' ? 'pdf' : e === 'docx' ? 'docx' : 'other'; };
  function fileIcon(name) {
    const e = EXT(name);
    const t = { xlsx: 'XLS', xls: 'XLS', pdf: 'PDF', docx: 'DOC', doc: 'DOC', pptx: 'PPT', ppt: 'PPT' }[e] || (IMG[e] ? 'IMG' : (e || 'файл').toUpperCase().slice(0, 4));
    return '<span class="ficon f-' + esc(t.toLowerCase()) + '">' + esc(t) + '</span>';
  }
  function b64(bytes) { let s = ''; for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); return btoa(s); }
  const MAX_EMBED = 5 * 1024 * 1024;
  // HTML одного вложения. embed — для файлов-снимков (данные вписываются в страницу).
  // Word (.docx) → HTML: текст, заголовки, списки, таблицы, картинки. Сложное оформление упрощается.
  async function docxToHtml(bytes) {
    if (typeof mammoth === 'undefined') throw new Error('документ покажется, когда помощник обновит страницы');
    const r = await mammoth.convertToHtml({ arrayBuffer: bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength) });
    return String(r.value || '').replace(/\s(href|src)\s*=\s*"\s*javascript:[^"]*"/gi, '');
  }
  // HTML одного вложения. embed — для файлов-снимков (данные вписываются в страницу).
  async function attHtml(bytes, file, embed) {
    const k = fileKind(file);
    const type = MIME[EXT(file)] || 'application/octet-stream';
    const size = (bytes.length / 1048576).toFixed(1).replace('.', ',') + ' МБ';
    const big = embed && bytes.length > MAX_EMBED;
    const openBtn = (what) => (big ? '<span class="muted small">' + esc(file) + ' (' + size + ') — файл большой, лежит в папке «Данные/вложения»</span>'
      : embed ? '<button class="att-open" data-b64="' + b64(bytes) + '" data-name="' + esc(file) + '">' + what + '</button> <span class="muted small">' + size + '</span>'
        : '<button class="att-open" data-blob="' + URL.createObjectURL(new Blob([bytes], { type })) + '" data-name="' + esc(file) + '">' + what + '</button> <span class="muted small">' + size + '</span>');
    if (k === 'xlsx') return '<div class="xl-wrap">' + await xlsxToHtml(bytes) + '</div>';
    if (k === 'img') {
      const src = embed ? (big ? '' : 'data:' + type + ';base64,' + b64(bytes)) : URL.createObjectURL(new Blob([bytes], { type }));
      return src ? '<img class="att-img" src="' + src + '" alt="' + esc(file) + '">' : '<div class="muted small">Картинка больше 5 МБ — лежит в папке «Данные/вложения»</div>';
    }
    if (k === 'pdf') {
      // PDF показываем прямо в докладе встроенным просмотрщиком браузера
      const frame = big ? '' : embed ? '<div class="att-pdf-b64" data-b64="' + b64(bytes) + '"></div>'
        : '<iframe class="att-pdf" src="' + URL.createObjectURL(new Blob([bytes], { type })) + '#view=FitH"></iframe>';
      return frame + '<div class="att-tools">' + openBtn('Открыть PDF в отдельной вкладке') + '</div>';
    }
    if (k === 'docx') {
      let doc;
      try { doc = await docxToHtml(bytes); } catch (e) { doc = '<div class="muted small">' + esc(e.message) + '</div>'; }
      return '<div class="att-doc">' + (doc || '<div class="muted small">Документ пустой</div>') + '</div><div class="att-tools">' + openBtn('Открыть в Word') +
        ' <span class="muted small">Показан текст документа; точное оформление — в Word</span></div>';
    }
    return openBtn('Открыть файл') + '<div class="muted small">' + (/^pptx?$/.test(EXT(file)) ? 'Презентацию браузер показать не может — откроется в PowerPoint. Чтобы слайды были видны в докладе, сохраните презентацию в PDF и загрузите PDF.'
      : EXT(file) === 'doc' ? 'Старый формат Word (.doc) браузер показать не может. Чтобы текст был виден в докладе, сохраните документ как .docx или PDF.'
        : 'Этот файл браузер показать не может — откроется в программе на компьютере.') + '</div>';
  }
  // PDF из страницы-снимка: превращаем вписанные данные во встроенный просмотрщик
  function activatePdf(container) {
    for (const d of $$('.att-pdf-b64', container)) {
      const url = URL.createObjectURL(new Blob([Uint8Array.from(atob(d.dataset.b64), (c) => c.charCodeAt(0))], { type: 'application/pdf' }));
      const f = document.createElement('iframe'); f.className = 'att-pdf'; f.src = url + '#view=FitH';
      d.replaceWith(f);
    }
  }
  // «Открыть»: PDF и картинки — во вкладке браузера, остальное — сохранить и открыть программой.
  if (typeof document !== 'undefined') {
    document.addEventListener('click', async (e) => {
      const b = e.target.closest('.att-open');
      if (!b) return;
      const name = b.dataset.name;
      const type = MIME[EXT(name)] || 'application/octet-stream';
      let blob;
      if (b.dataset.b64) blob = new Blob([Uint8Array.from(atob(b.dataset.b64), (c) => c.charCodeAt(0))], { type });
      else blob = await (await fetch(b.dataset.blob)).blob();
      if (fileKind(name) === 'pdf' || fileKind(name) === 'img') { window.open(URL.createObjectURL(new Blob([blob], { type })), '_blank'); return; }
      await saveFile(new Uint8Array(await blob.arrayBuffer()), name, type, '.' + EXT(name), 'Файл');
    });
  }
  // pending — файлы, добавленные, но ещё не отправленные помощнику: { pid: { имя: байты } }
  async function hydrateAttachments(container, dir, reg, pending) {
    for (const el of $$('.att', container)) {
      const body = $('.att-body', el);
      const own = pending && pending[el.dataset.pid] && pending[el.dataset.pid][el.dataset.file];
      try {
        if (own) body.innerHTML = await attHtml(own, el.dataset.file, false);
        else if (root.SNAPSHOT && (!dir || !dir.getDirectoryHandle)) {
          // Страница со встроенными данными (без папки): вложения уже готовы внутри файла
          const h = root.SNAPSHOT.att && root.SNAPSHOT.att[el.dataset.pid] && root.SNAPSHOT.att[el.dataset.pid][el.dataset.file];
          body.innerHTML = h || 'Вложение появится, когда помощник откроет свою страницу';
          activatePdf(body);
        } else {
          const p = M().personById(reg, el.dataset.pid);
          const { bytes } = await Store.readBytes(dir, [Store.DATA, Store.ATT, p.slug, el.dataset.file]);
          body.innerHTML = await attHtml(bytes, el.dataset.file, false);
        }
        body.classList.remove('muted', 'small');
      } catch (e) { body.textContent = 'Не удалось открыть вложение: ' + e.message; }
    }
  }
  function fmtNum(v, numFmt) {
    if (typeof v !== 'number') return v;
    const pct = /%/.test(numFmt || '');
    const x = pct ? v * 100 : v;
    const digits = Math.abs(x) >= 1000 ? 0 : 2;
    return x.toLocaleString('ru-RU', { maximumFractionDigits: digits }) + (pct ? '%' : '');
  }
  async function xlsxToHtml(bytes) {
    if (typeof ExcelJS === 'undefined') throw new Error('таблица появится, когда помощник обновит страницы');
    const wb = new ExcelJS.Workbook();
    await wb.xlsx.load(bytes);
    let out = '';
    for (const ws of wb.worksheets) {
      if (ws.state === 'hidden') continue;
      const maxR = ws.rowCount; let maxC = 0;
      const used = new Set();
      ws.eachRow((row) => { if (row.hidden) return; row.eachCell((c, i) => { if (M().cellText(c.value) !== '' && !ws.getColumn(i).hidden) { maxC = Math.max(maxC, i); used.add(i); } }); });
      if (!maxC) continue;
      const skip = new Set(); const span = {};
      for (const ref of Object.keys(ws._merges || {})) {
        const m = ws._merges[ref].model || ws._merges[ref];
        span[m.top + ':' + m.left] = { rs: m.bottom - m.top + 1, cs: m.right - m.left + 1 };
        for (let r = m.top; r <= m.bottom; r++) for (let c = m.left; c <= m.right; c++) if (r !== m.top || c !== m.left) skip.add(r + ':' + c);
      }
      // Показываем только колонки, где есть данные (пустые и скрытые убираем)
      const cols = []; for (let c = 1; c <= maxC; c++) if (used.has(c)) cols.push(c);
      const rowEmpty = (r) => { if (ws.getRow(r).hidden) return true; for (const c of cols) if (M().cellText(ws.getCell(r, c).value) !== '') return false; return true; };
      // Лист делим на таблицы по заголовкам: строка с одной заполненной ячейкой после пустой строки
      // («Таблица №2 — Контрактование»). Пустые строки внутри таблицы просто пропускаем.
      const filled = (r) => { let n = 0; for (const c of cols) if (M().cellText(ws.getCell(r, c).value) !== '') n++; return n; };
      const blocks = []; let cur = null; let prevEmpty = true;
      for (let r = 1; r <= maxR; r++) {
        if (rowEmpty(r)) { prevEmpty = true; continue; }
        const caption = filled(r) === 1 && prevEmpty;
        if (!cur || caption) { cur = { title: '', rows: [] }; blocks.push(cur); }
        if (caption) { for (const c of cols) { const t = M().cellText(ws.getCell(r, c).value); if (t) cur.title = t; } }
        else cur.rows.push(r);
        prevEmpty = false;
      }
      // ширина колонки из Excel — как минимальная (в символах), чтобы узкие колонки не сжимались «по букве»
      const minW = (c) => Math.max(4, Math.min(30, Math.round((ws.getColumn(c).width || 10) * 0.9)));
      out += (wb.worksheets.length > 1 ? '<div class="att-sheet">' + esc(ws.name) + '</div>' : '');
      for (const blk of blocks) {
        const rows = blk.rows;
        if (!rows.length) { if (blk.title) out += '<div class="att-cap">' + esc(blk.title) + '</div>'; continue; }
        let h = (blk.title ? '<div class="att-cap">' + esc(blk.title) + '</div>' : '') + '<table class="grid xl"><tbody>';
        let first = true;
        for (const r of rows) {
          h += '<tr>';
          for (const c of cols) {
            if (skip.has(r + ':' + c)) continue;
            const cell = ws.getCell(r, c);
            const sp = span[r + ':' + c];
            let v = M().cellText(cell.value);
            const raw = cell.value && typeof cell.value === 'object' && 'result' in cell.value ? cell.value.result : cell.value;
            if (typeof raw === 'number') v = fmtNum(raw, cell.numFmt);
            if (raw instanceof Date) v = M().fmtISO(M().cellText(raw));
            const st = [];
            if (cell.font && cell.font.bold) st.push('font-weight:700');
            const fill = cell.fill && cell.fill.fgColor && cell.fill.fgColor.argb;
            if (fill && cell.fill.pattern === 'solid' && !/^FFFFFFFF$/i.test(fill)) st.push('background:#' + fill.slice(2));
            // объединение по вертикали считаем только по показанным строкам (пустые пропущены)
            const rs = sp ? rows.filter((x) => x >= r && x < r + sp.rs).length : 1;
            const cs = sp ? cols.filter((x) => x >= c && x < c + sp.cs).length : 1;
            if (first && cs === 1) st.push('min-width:' + minW(c) + 'ch');
            h += '<td' + (rs > 1 ? ' rowspan="' + rs + '"' : '') + (cs > 1 ? ' colspan="' + cs + '"' : '') +
              (typeof raw === 'number' ? ' class="num"' : '') + (st.length ? ' style="' + st.join(';') + '"' : '') + '>' + esc(v) + '</td>';
          }
          h += '</tr>';
          first = false;
        }
        out += h + '</tbody></table>';
      }
    }
    return out || '<div class="muted small">В файле нет данных</div>';
  }

  // ---------- свод поручений ----------
  function memoTable(reg, data, today, opts) {
    opts = opts || {};
    const list = reg.memo.filter((m) => (opts.closed ? m.closed : !m.closed))
      .map((m) => ({ ...m, st: M().memoStatus(reg, data, m) }))
      .filter((m) => !opts.flag || (opts.flag === 'late' ? M().isOverdue(m.due, m.st.flag, today) : (m.st.flag || 'none') === opts.flag))
      .filter((m) => !opts.person || M().isResp(m, opts.person));
    let h = '<table class="grid memo"><thead><tr><th class="c-due">Дата</th><th>Поручение</th><th class="c-resp">Ответственный</th><th class="c-due">Срок</th><th class="c-st">Статус</th><th>Пояснение</th>' +
      (opts.actions ? '<th class="c-act no-print"></th>' : '') + '</tr></thead><tbody>';
    for (const m of list) {
      const co = (m.co || []).map((id) => (M().personById(reg, id) || {}).fio).filter(Boolean);
      h += '<tr><td>' + esc(M().fmtISO(m.date)) + '</td><td>' + esc(m.text) + (co.length ? '<div class="muted small">Соисп.: ' + esc(co.join(', ')) + '</div>' : '') +
        (m.closed ? '<div class="muted small">Снято ' + esc(M().fmtISO(m.closed.date)) + '</div>' : '') + '</td><td>' + esc(M().respName(reg, m)) + '</td><td>' + due(m.due, m.st.flag, today) +
        '</td><td>' + badge(m.st.flag) + (m.st.progress ? '<div class="small">' + m.st.progress.done + ' из ' + m.st.progress.total + '</div>' : '') + '</td><td>' + esc(m.st.text) + notesHtml(M().coNotes(reg, data, m)) + '</td>' + (opts.actions ? '<td class="no-print">' + opts.actions(m) + '</td>' : '') + '</tr>';
    }
    if (!list.length) h += '<tr><td colspan="7" class="muted">Ничего нет</td></tr>';
    return h + '</tbody></table>';
  }

  // ---------- сводка по УПЦ ----------
  function upcOverview(reg, data, today, opts) {
    opts = opts || {};
    let h = '';
    for (const k of reg.kpis) {
      if (opts.person && k.reporter !== opts.person && !reg.events.some((e) => e.kpi === k.id && e.speaker === opts.person)) continue;
      const rep = M().personById(reg, k.reporter);
      const evs = reg.events.filter((e) => e.kpi === k.id).map((e) => ({ ...e, st: M().eventStatus(reg, data, e) }));
      const comment = rep && data[rep.id] && data[rep.id].data && data[rep.id].data.kpi ? data[rep.id].data.kpi[k.id] : '';
      h += '<div class="kpi">' + kpiHead(k) + (opts.editor ? '' : '<div class="muted small">Отчитывается: <b>' + esc(rep ? rep.fio : 'не назначен') + '</b></div>') +
        (comment ? '<div class="kpi-comment"><b>Комментарий:</b> ' + esc(comment) + '</div>' : '') +
        (opts.editor ? opts.editor(k, evs) : eventsTable(evs, reg, today, true)) + '</div>';
    }
    return h || '<div class="muted">Показателей нет</div>';
  }

  // ---------- графики: поручения по руководителям, прогноз по показателям УПЦ ----------
  // Простые полосы на HTML (без скриптов) — открываются и в версии для телефона.
  const SEG = [['done', 'выполнено'], ['work', 'в работе'], ['fail', 'не выполнено'], ['none', 'без статуса'], ['na', 'неактуально']];
  const plural = (n, a, b, c) => { const m = n % 10, h = n % 100; return m === 1 && h !== 11 ? a : m >= 2 && m <= 4 && (h < 12 || h > 14) ? b : c; };
  const initials = (fio) => { const w = String(fio || '').replace(/\./g, ' ').split(/\s+/).filter(Boolean); return ((w[0] || '')[0] || '') + ((w[1] || '')[0] || ''); };
  function chartMemo(reg, data, today) {
    const rows = M().reportPeople(reg).map((p) => ({ p, c: M().personView(reg, data, p.id, today).counts }));
    const max = Math.max(1, ...rows.map((r) => r.c.total));
    const legend = '<div class="ch-legend">' + SEG.map(([k, t]) => '<span><i class="sw sw-' + k + '"></i>' + t + '</span>').join('') + '<span class="late">● срок прошёл</span></div>';
    return '<div class="chart ch-memo"><div class="ch-title">Поручения на контроле по руководителям</div>' + legend +
      rows.map(({ p, c }) => {
        const segs = SEG.filter(([k]) => c[k]).map(([k, t]) => '<span class="seg sw-' + k + '" style="flex:' + c[k] + '" title="' + esc(p.fio) + ': ' + t + ' — ' + c[k] + '"></span>').join('');
        return '<div class="ch-row" data-person="' + esc(p.id) + '"><div class="ch-name"><span class="av av' + (M().reportPeople(reg).indexOf(p) % 5) + '">' + esc(initials(p.fio)) + '</span>' + esc(p.fio) + '</div><div class="ch-track"><div class="ch-bar" style="width:' + (100 * c.total / max).toFixed(1) + '%">' + segs + '</div></div>' +
          '<div class="ch-val">' + (c.total ? c.done + ' из ' + c.total + ' выполнено' : 'нет поручений') + (c.overdue ? ' · <span class="late">срок прошёл: ' + c.overdue + '</span>' : '') + '</div></div>';
      }).join('') + '</div>';
  }
  // ---------- динамика по неделям (из reg.history — запись раз в неделю) ----------
  const wk = (iso) => iso.slice(8, 10) + '.' + iso.slice(5, 7);
  // Поручения на контроле по неделям: две линии на одной шкале (на контроле, срок прошёл) — SVG без скриптов
  function chartTrend(reg, weeks) {
    const h = (reg.history || []).slice(-(weeks || 13));
    if (h.length < 2) return '<div class="chart ch-trend"><div class="ch-title">Динамика по неделям</div><div class="muted small">Статистика копится раз в неделю — график появится со второй недели.</div></div>';
    const W = 600, H = 210, L = 34, R = 26, T = 18, B = 30;
    const max = Math.max(5, ...h.map((x) => x.total)); const top = Math.ceil(max / 5) * 5;
    const X = (i) => L + (W - L - R) * (h.length === 1 ? 0 : i / (h.length - 1));
    const Y = (v) => T + (H - T - B) * (1 - v / top);
    const line = (k) => h.map((x, i) => (i ? 'L' : 'M') + X(i).toFixed(1) + ',' + Y(x[k]).toFixed(1)).join(' ');
    const area = line('total') + ' L' + X(h.length - 1).toFixed(1) + ',' + Y(0) + ' L' + X(0) + ',' + Y(0) + ' Z';
    const grid = [0, .5, 1].map((f) => { const v = Math.round(top * f); return '<line x1="' + L + '" y1="' + Y(v) + '" x2="' + (W - R) + '" y2="' + Y(v) + '" class="tg"/><text x="' + (L - 6) + '" y="' + (Y(v) + 4) + '" class="tl" text-anchor="end">' + v + '</text>'; }).join('');
    const xl = h.map((x, i) => (i === 0 || i === h.length - 1 || (h.length > 4 && i === Math.floor((h.length - 1) / 2)) ? '<text x="' + X(i).toFixed(1) + '" y="' + (H - 8) + '" class="tl" text-anchor="' + (i === 0 ? 'start' : i === h.length - 1 ? 'end' : 'middle') + '">' + wk(x.week) + '</text>' : '')).join('');
    const pts = h.map((x, i) => '<g><title>' + esc('Неделя с ' + wk(x.week) + ': на контроле ' + x.total + ', срок прошёл ' + x.overdue + ', выполнено ' + x.done) + '</title><circle cx="' + X(i).toFixed(1) + '" cy="' + Y(x.total).toFixed(1) + '" r="' + (i === h.length - 1 ? 5 : 3) + '" class="tp tp-t"/><circle cx="' + X(i).toFixed(1) + '" cy="' + Y(x.overdue).toFixed(1) + '" r="' + (i === h.length - 1 ? 5 : 3) + '" class="tp tp-o"/></g>').join('');
    const a = h[0], b = h[h.length - 1];
    const d = (v, w) => (v === w ? 'без изменений' : (v > w ? '+' : '−') + Math.abs(v - w));
    return '<div class="chart ch-trend"><div class="ch-title">Динамика по неделям <span class="muted">' + h.length + ' нед.</span></div>' +
      '<div class="ch-legend"><span><i class="sw sw-work"></i>на контроле</span><span><i class="sw sw-fail"></i>срок прошёл</span></div>' +
      '<svg class="trend-svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Динамика поручений по неделям"><defs><linearGradient id="trA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d63dd" stop-opacity=".22"/><stop offset="1" stop-color="#3d63dd" stop-opacity="0"/></linearGradient></defs>' +
      grid + '<path d="' + area + '" fill="url(#trA)"/><path d="' + line('total') + '" class="tline tl-t"/><path d="' + line('overdue') + '" class="tline tl-o"/>' + pts +
      '<text x="' + (X(h.length - 1) - 8) + '" y="' + (Y(b.total) - 9) + '" class="tv" text-anchor="end">' + b.total + '</text><text x="' + (X(h.length - 1) - 8) + '" y="' + (Y(b.overdue) - 9) + '" class="tv tv-o" text-anchor="end">' + b.overdue + '</text>' + xl + '</svg>' +
      '<div class="ch-val">За ' + h.length + ' нед.: на контроле ' + a.total + ' → ' + b.total + ' (' + d(b.total, a.total) + '), срок прошёл ' + a.overdue + ' → ' + b.overdue + ' (' + d(b.overdue, a.overdue) + ').</div></div>';
  }
  // Кольцо «N из M» — доля
  function ringSvg(v, total, label, center) {
    const r = 46, c = 2 * Math.PI * r, f = total ? Math.max(0, Math.min(1, v / total)) : 0;
    return '<div class="ring"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="' + r + '" class="rg-bg"/><circle cx="60" cy="60" r="' + r + '" class="rg-fg' + (f > 0 ? '' : ' zero') + '" stroke-dasharray="' + (c * f).toFixed(1) + ' ' + c.toFixed(1) + '" transform="rotate(-90 60 60)"/>' +
      '<text x="60" y="' + (center.length > 6 ? 66 : 69) + '" text-anchor="middle" class="rg-v' + (center.length > 6 ? ' sm' : '') + '">' + esc(center) + '</text></svg><div class="rg-l">' + label + '</div></div>';
  }
  // Кольцевая диаграмма статусов
  function statusDonut(c, label) {
    const r = 52, C = 2 * Math.PI * r; let off = 0;
    const segs = SEG.filter(([k]) => c[k === 'none' ? 'none' : k]).map(([k, t]) => {
      const len = C * c[k] / Math.max(1, c.total); const gap = len > 4 ? 2 : 0;
      const el = '<circle cx="70" cy="70" r="' + r + '" class="dn sw-' + k + '-st" stroke-dasharray="' + Math.max(0, len - gap).toFixed(1) + ' ' + C.toFixed(1) + '" stroke-dashoffset="' + (-off).toFixed(1) + '"><title>' + esc(t + ': ' + c[k]) + '</title></circle>';
      off += len; return el;
    }).join('');
    return '<div class="donut"><svg viewBox="0 0 140 140"><g transform="rotate(-90 70 70)">' + (c.total ? segs : '<circle cx="70" cy="70" r="' + r + '" class="rg-bg" style="stroke-width:20"/>') + '</g>' +
      '<text x="70" y="70" text-anchor="middle" class="dn-v">' + c.total + '</text><text x="70" y="88" text-anchor="middle" class="dn-l">' + esc(label || 'на контроле') + '</text></svg>' +
      '<div class="dn-legend">' + SEG.map(([k, t]) => '<div><i class="sw sw-' + k + '"></i>' + t + ' <b>' + c[k] + '</b></div>').join('') + '</div></div>';
  }
  // Сводка директора: главные цифры, кольца, динамика, внимание, руководители, статусы, УПЦ
  function dirSummary(reg, data, today) {
    const open = reg.memo.filter((m) => !m.closed).map((m) => ({ m, f: M().memoStatus(reg, data, m).flag }));
    const c = M().countFlags(open.map((x) => x.f));
    const late = open.filter((x) => M().isOverdue(x.m.due, x.f, today)).length;
    const hist = reg.history || []; const prev = hist.length >= 2 ? hist[hist.length - 2] : null;
    const delta = prev ? c.total - prev.total : null;
    const ch = M().changes(reg, data, today);
    const ppl = M().reportPeople(reg).filter((p) => p.onMeeting !== false);
    const fresh = ppl.filter((p) => M().freshness(reg, data[p.id] && data[p.id].data) === 'fresh').length;
    const evs = reg.events.map((e) => M().eventStatus(reg, data, e).flag); const evDone = evs.filter((f) => f === 'done').length;
    const att = M().attention(reg, data, today);
    const attItems = att.slice().sort((a, b) => (b.late ? 1 : 0) - (a.late ? 1 : 0)).slice(0, 5).map((x) => '<div class="it"><span class="dot ' + (x.late ? 'd-bad' : 'd-warn') + '"></span><div><b>' + esc((M().personById(reg, x.pid) || {}).fio || '') + ' — «' + esc(short(x.text)) + '»</b><small>' + esc(x.reasons.join('; ')) + '</small></div></div>').join('');
    return '<div class="dgrid">' +
      '<div class="hero"><div class="h-t">Поручения на контроле</div><div class="h-row"><div><div class="h-big">' + c.total + '</div><div class="h-l">всего на контроле</div></div>' +
        (delta !== null ? '<div><div class="h-big ' + (delta <= 0 ? 'h-good' : '') + '">' + (delta > 0 ? '+' : delta < 0 ? '−' : '') + Math.abs(delta) + '</div><div class="h-l">за неделю (было ' + prev.total + ')</div></div>' : '<div></div>') + '</div><hr>' +
        '<div class="h-row"><div><div class="h-mid">' + late + '</div><div class="h-l">срок прошёл</div></div><div><div class="h-mid">' + (ch ? ch.done.length : c.done) + '</div><div class="h-l">' + (ch ? 'выполнено с ' + M().fmtISO(ch.since).slice(0, 5) : 'выполнено') + '</div></div></div></div>' +
      '<div class="card c-ring">' + ringSvg(fresh, ppl.length, 'обновили отчёт<br>к совещанию', fresh + ' из ' + ppl.length) + '</div>' +
      '<div class="card c-ring">' + ringSvg(evDone, evs.length, 'мероприятий УПЦ<br>выполнено', evs.length ? Math.round(100 * evDone / evs.length) + '%' : '—') + '</div>' +
      '<div class="card c-trend">' + chartTrend(reg) + '</div>' +
      '<div class="card c-attn"><div class="ch-title">Требуют внимания <span class="muted">' + att.length + '</span></div>' + (attItems || '<div class="muted small">Нет пунктов без движения</div>') +
        (att.length > 5 ? '<details class="small" style="margin-top:6px"><summary>и ещё ' + (att.length - 5) + ' — показать все</summary>' + attentionHtml(reg, data, today).replace('class="panel attention"', 'class="attention"') + '</details>' : '') + '</div>' +
      '<div class="card c-people">' + chartMemo(reg, data, today) + '</div>' +
      '<div class="card c-status"><div class="ch-title">Статусы поручений</div>' + statusDonut(c) + '</div>' +
      '<div class="card c-kpi">' + chartKpi(reg, data) + '</div>' +
      '<div class="card c-changes">' + changesHtml(reg, data, today).replace('class="panel changes"', 'class="changes"') + '</div>' +
      '<div class="card c-full">' + chartDiscipline(reg) + '</div>' +
      '</div>';
  }
  // Дисциплина отчётности: кто обновлял отчёт к совещанию, по неделям
  function chartDiscipline(reg, weeks) {
    const h = (reg.history || []).slice(-(weeks || 13));
    if (h.length < 2) return '';
    const rows = M().reportPeople(reg).map((p) => {
      const cells = h.map((x) => ((x.people || []).includes(p.id) ? ((x.fresh || []).includes(p.id) ? 1 : 0) : null));
      const n = cells.filter((c) => c !== null).length, ok = cells.filter((c) => c === 1).length;
      return { p, cells, n, ok };
    }).filter((r) => r.n).sort((x, y) => x.ok / x.n - y.ok / y.n);
    return '<div class="chart ch-disc"><div class="ch-title">Обновляли отчёт к совещанию</div><div class="ch-legend"><span><i class="sw sw-done"></i>обновил</span><span><i class="sw sw-fail"></i>не обновил</span><span><i class="sw sw-rest"></i>не участвовал</span><span>сверху — те, кто чаще не обновляет</span></div>' +
      '<div class="dg-row dg-head"><div class="ch-name"></div><div class="dg-cells">' + h.map((x) => '<span class="dg-w">' + wk(x.week) + '</span>').join('') + '</div><div></div></div>' +
      rows.map((r) => '<div class="dg-row"><div class="ch-name">' + esc(r.p.fio) + '</div><div class="dg-cells">' +
        r.cells.map((c, i) => '<span class="dg ' + (c === null ? 'sw-rest' : c ? 'sw-done' : 'sw-fail') + '" title="' + esc(r.p.fio + ', неделя с ' + wk(h[i].week) + ': ' + (c === null ? 'не участвовал' : c ? 'обновил' : 'не обновил')) + '"></span>').join('') +
        '</div><div class="ch-val">' + r.ok + ' из ' + r.n + ' нед.</div></div>').join('') + '</div>';
  }
  const num = (s) => { const t = String(s === null || s === undefined ? '' : s).replace(/\s/g, '').replace(',', '.'); return /^-?\d+(\.\d+)?$/.test(t) ? +t : null; };
  const fmtN = (x) => (Math.abs(x) >= 100 ? Math.round(x) : Math.abs(x) >= 1 || x === 0 ? Math.round(x * 100) / 100 : +x.toPrecision(2)).toLocaleString('ru-RU', { maximumFractionDigits: 6 });
  function chartKpi(reg, data) {
    const G = { A: 'good', B: 'warn', C: 'bad' };
    const ks = reg.kpis.map((k) => {
      const g = String(k.grade || '').trim().toUpperCase().charAt(0);
      const goal = num(k.goal), fact = num(k.fact), fc = num(k.forecast);
      const evs = reg.events.filter((e) => e.kpi === k.id).map((e) => M().eventStatus(reg, data, e).flag);
      return { k, g, goal, fact, fc, evDone: evs.filter((f) => f === 'done').length, evTotal: evs.length, numeric: goal !== null && goal > 0 && fc !== null && fact !== null };
    });
    const order = { C: 0, B: 1, A: 2 };
    ks.sort((a, b) => (order[a.g] ?? 3) - (order[b.g] ?? 3));
    const cnt = (g) => ks.filter((x) => x.g === g).length;
    const tiles = cnt('A') + cnt('B') + cnt('C') ? '<div class="ch-grades">' + [['A', 'достигнем'], ['B', 'есть риск'], ['C', 'не достигнем']].map(([g, t]) =>
      '<div class="ch-grade g-' + G[g] + '"><b>' + cnt(g) + '</b><span>оценка ' + g + ' · ' + t + '</span></div>').join('') + '</div>'
      : '<div class="msg warn small">В карте УПЦ нет факта, прогноза и оценки — по каждому показателю показана доля выполненных мероприятий (зелёным).</div>';
    const row = (x) => {
      const chip = '<span class="gchip g-' + (G[x.g] || 'none') + '">' + esc(x.g || '—') + '</span>';
      let bar = '', txt = '';
      if (x.numeric) {
        const pf = Math.min(150, 100 * x.fc / x.goal), pa = Math.min(150, 100 * x.fact / x.goal);
        bar = '<div class="ch-track ch-kpi"><div class="ch-goal" style="left:' + (100 / 1.5).toFixed(1) + '%" title="цель"></div>' +
          '<div class="ch-fc g-' + (G[x.g] || 'none') + '" style="width:' + (pf / 1.5).toFixed(1) + '%" title="прогноз ' + Math.round(100 * x.fc / x.goal) + '% цели"></div>' +
          '<div class="ch-fact" style="left:' + (pa / 1.5).toFixed(1) + '%" title="факт ' + Math.round(100 * x.fact / x.goal) + '% цели"></div></div>';
        txt = 'цель ' + fmtN(x.goal) + ' · факт ' + fmtN(x.fact) + ' · прогноз ' + fmtN(x.fc) + (x.k.unit ? ' ' + esc(x.k.unit) : '');
      } else if (x.evTotal) {
        bar = '<div class="ch-track"><div class="ch-bar" style="width:100%">' + (x.evDone ? '<span class="seg sw-done" style="flex:' + x.evDone + '" title="выполнено ' + x.evDone + '"></span>' : '') +
          (x.evTotal - x.evDone ? '<span class="seg sw-rest" style="flex:' + (x.evTotal - x.evDone) + '" title="не выполнено ' + (x.evTotal - x.evDone) + '"></span>' : '') + '</div></div>';
        txt = 'мероприятий выполнено ' + x.evDone + ' из ' + x.evTotal;
      } else txt = 'нет числовой цели и мероприятий';
      return '<div class="ch-row ch-krow">' + chip + '<div class="ch-name" title="' + esc(x.k.name) + '">' + esc(M().shortKpi(x.k.name)) + '</div>' + (bar || '<div class="ch-track"></div>') + '<div class="ch-val">' + txt + '</div></div>';
    };
    return '<div class="chart ch-kpis"><div class="ch-title">Показатели УПЦ: прогноз достижения целей</div>' + tiles +
      '<div class="ch-legend"><span><i class="sw sw-goalmark"></i>цель (100%)</span><span><i class="sw sw-factmark"></i>факт</span><span><i class="sw g-good"></i>прогноз, цвет — оценка</span>' +
      '<span class="muted">шкала до 150% цели; там, где лучше меньше (НЗС, инвентаризация), смотрите на оценку</span></div>' + ks.filter((x) => x.numeric).map(row).join('') +
      (ks.some((x) => !x.numeric) ? '<div class="ch-sub">Без числовой цели — сколько мероприятий выполнено <span class="muted">(зелёное — выполнено, серое — остальные)</span></div>' + ks.filter((x) => !x.numeric).map(row).join('') : '') + '</div>';
  }

  // ---------- кто обновил ----------
  function whoCards(reg, data, today) {
    return '<div class="who">' + reg.people.filter((p) => !p.extra).map((p) => {
      const v = M().personView(reg, data, p.id, today);
      const c = v.counts;
      return '<div class="card fr-' + v.fresh + '" data-person="' + esc(p.id) + '"><div class="name">' + esc(p.fio) + (p.onMeeting === false ? ' <span class="muted small">(не на совещании)</span>' : '') + (p.fileMode ? ' <span class="muted small">· через файл</span>' : '') + '</div>' +
        '<div class="when">' + freshBadge(v) + (v.savedAt ? ' <span class="muted small">сохранён ' + esc(M().fmtDateTime(v.savedAt)) + '</span>' : '') + '</div><div class="nums">' +
        '<span class="badge s-done">выполнено ' + c.done + '</span><span class="badge s-work">в работе ' + c.work + '</span>' +
        (c.fail ? '<span class="badge s-fail">не выполнено ' + c.fail + '</span>' : '') + (c.none ? '<span class="badge s-none">без статуса ' + c.none + '</span>' : '') +
        (c.overdue ? '<span class="late small">срок прошёл: ' + c.overdue + '</span>' : '') + '</div></div>';
    }).join('') + '</div>';
  }

  // Печать нескольких докладов подряд, каждый с новой страницы.
  // prepare(el) — дождаться, пока в напечатанное попадут вложения.
  async function printHtml(html, prepare) {
    let el = $('#printArea');
    if (!el) { el = document.createElement('div'); el.id = 'printArea'; document.body.appendChild(el); }
    el.innerHTML = html;
    if (prepare) { try { await prepare(el); } catch (e) { /* печатаем без вложений */ } }
    document.body.classList.add('printing');
    window.print();
    document.body.classList.remove('printing');
    el.innerHTML = '';
  }

  // ---------- поля ввода: растут под текст, «развернуть» — большое окно ----------
  function ta(attrs, value, placeholder) {
    return '<div class="ta-wrap"><textarea rows="2" ' + attrs + (placeholder ? ' placeholder="' + esc(placeholder) + '"' : '') + '>' + esc(value) + '</textarea>' +
      '<button type="button" class="ta-exp no-print" title="Развернуть в большое окно" tabindex="-1">⤢</button></div>';
  }
  function grow(t) { t.style.height = 'auto'; t.style.height = (t.scrollHeight + 2) + 'px'; }
  function autoGrow(container) { $$('.ta-wrap textarea', container).forEach(grow); }
  if (typeof document !== 'undefined') {
    document.addEventListener('input', (e) => { if (e.target.matches && e.target.matches('.ta-wrap textarea')) grow(e.target); });
    document.addEventListener('click', (e) => {
      const b = e.target.closest('.ta-exp');
      if (!b) return;
      const src = b.parentNode.querySelector('textarea');
      const box = document.createElement('div');
      box.className = 'modal';
      const label = (src.closest('tr') && src.closest('tr').querySelector('textarea') !== src ? src.closest('tr').querySelector('textarea').value.slice(0, 120) : '') ||
        (src.closest('.edit-item') && src.closest('.edit-item').querySelector('.ei-text') ? src.closest('.edit-item').querySelector('.ei-text').innerText.split('\n')[0].slice(0, 160) : '');
      box.innerHTML = '<div class="modal-box"><div class="modal-title">' + esc(label || src.placeholder || 'Текст') + '</div><textarea class="modal-ta"></textarea>' +
        '<div class="row between"><span class="muted small">Esc — закрыть без изменений</span><span class="row"><button data-m="cancel">Отмена</button><button class="primary" data-m="ok">Готово</button></span></div></div>';
      document.body.appendChild(box);
      const t = box.querySelector('textarea');
      t.value = src.value; t.focus();
      const close = (ok) => {
        if (ok && t.value !== src.value) { src.value = t.value; src.dispatchEvent(new Event('input', { bubbles: true })); grow(src); }
        box.remove(); document.removeEventListener('keydown', key, true);
      };
      const key = (ev) => { if (ev.key === 'Escape') { ev.stopPropagation(); close(false); } };
      document.addEventListener('keydown', key, true);
      box.addEventListener('click', (ev) => { const m = ev.target.dataset && ev.target.dataset.m; if (m) close(m === 'ok'); else if (ev.target === box) close(false); });
    });
  }

  // Новое письмо в веб-почте (OWA) или, если так выбрано в настройках, в почтовой программе.
  // Как открывать письмо. У OWA на своём сервере формат ссылки на новое письмо зависит от версии Exchange,
  // поэтому вариантов несколько; «copy» работает всегда: открывает почту и кладёт текст письма в буфер.
  const MAIL_MODES = [
    ['owa-path', 'Новое письмо в OWA (основной способ)'],
    ['owa-ae', 'Новое письмо в OWA — ссылка вида ?ae=Item'],
    ['owa-hash', 'Новое письмо в OWA — ссылка вида #path=/mail/action/compose'],
    ['owa-copy', 'Открыть почту, текст письма — в буфер'],
    ['mailto', 'В почтовой программе компьютера (Р7)'],
  ];
  function mailMode(settings) { return (settings && settings.mailMode) || 'owa-path'; }
  function owaBase(settings) { return ((settings && settings.owaUrl) || 'https://mail.gazprom-neft.ru/owa/').replace(/[?#].*$/, '').replace(/\/?$/, '/'); }
  function mailUrl(settings, to, subject, body, mode) {
    mode = mode || mailMode(settings);
    if (mode === 'mailto') return null;
    const base = owaBase(settings);
    if (mode === 'owa-copy') return base;
    const q = 'to=' + encodeURIComponent(to.join(';')) + '&subject=' + encodeURIComponent(subject) + (body ? '&body=' + encodeURIComponent(body) : '');
    if (mode === 'owa-ae') return base + '?ae=Item&a=New&t=IPM.Note&' + q;
    if (mode === 'owa-hash') return base + '#path=/mail/action/compose&' + q;
    return base + '?path=/mail/action/compose&' + q;
  }
  function copyText(text) {
    try { if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).catch(() => copyOld(text)); return; } } catch (e) { /* старый способ */ }
    copyOld(text);
  }
  function copyOld(text) {
    const t = document.createElement('textarea'); t.value = text; t.style.position = 'fixed'; t.style.opacity = '0';
    document.body.appendChild(t); t.select(); try { document.execCommand('copy'); } catch (e) { /* */ } t.remove();
  }
  // Окошко с адресом, темой и текстом письма — каждое копируется кнопкой.
  function letterBox(to, subject, body) {
    let box = document.getElementById('letterBox');
    if (box) box.remove();
    box = document.createElement('div'); box.id = 'letterBox';
    box.innerHTML = '<div class="row between"><b>Письмо</b><button class="mini" data-lb="close">✕</button></div>' +
      '<div class="small muted">В почте нажмите «Создать», затем вставьте (Ctrl+V). Текст письма уже скопирован.</div>' +
      '<div class="lb-row"><span>Кому:</span> <b>' + esc(to.join('; ') || '—') + '</b> <button class="mini" data-lb="to">Копировать</button></div>' +
      '<div class="lb-row"><span>Тема:</span> <b>' + esc(subject) + '</b> <button class="mini" data-lb="subject">Копировать</button></div>' +
      '<div class="lb-row"><span>Текст:</span> <button class="mini" data-lb="body">Копировать текст</button></div>';
    box._v = { to: to.join('; '), subject, body };
    box.addEventListener('click', (e) => {
      const k = e.target.dataset && e.target.dataset.lb;
      if (!k) return;
      if (k === 'close') { box.remove(); return; }
      copyText(box._v[k]); toast('Скопировано', 'ok');
    });
    document.body.appendChild(box);
  }
  // Открыть письмо. Вызывать прямо по нажатию кнопки — иначе браузер не откроет новую вкладку.
  // Возвращает false, если вкладка не открылась.
  // Почтовый сервер не принимает слишком длинные ссылки (русская буква в ссылке занимает 6 знаков).
  // Длинный текст в ссылку не кладём: адресаты и тема встают сами, текст — в буфер, вставить Ctrl+V.
  // html — тот же текст с оформлением (таблицей), для вставки в письмо.
  const MAX_URL = 1900;
  function mail(settings, to, subject, body, mode, html) {
    mode = mode || mailMode(settings);
    if (mode === 'mailto') { mailto(to, subject, body); return true; }
    if (mode === 'owa-copy') { copyRich(html, body); letterBox(to, subject, body); return !!window.open(mailUrl(settings, to, subject, body, mode), '_blank'); }
    let url = mailUrl(settings, to, subject, body, mode);
    if (html || url.length > MAX_URL) {
      copyRich(html, body);
      url = mailUrl(settings, to, subject, '', mode);
      toast('Текст письма скопирован — в письме поставьте курсор в поле текста и нажмите Ctrl+V', 'ok');
    }
    return !!window.open(url, '_blank');
  }
  function copyRich(html, text) {
    if (!html) { copyText(text); return; }
    try {
      navigator.clipboard.write([new ClipboardItem({ 'text/html': new Blob([html], { type: 'text/html' }), 'text/plain': new Blob([text], { type: 'text/plain' }) })]).catch(() => copyText(text));
    } catch (e) { copyText(text); }
  }

  function mailto(to, subject, body) {
    const q = 'subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body.length > 1800 ? body.slice(0, 1800) + '\n…' : body);
    const a = document.createElement('a');
    a.href = 'mailto:' + to.map(encodeURIComponent).join(';') + '?' + q;
    document.body.appendChild(a); a.click(); a.remove();
  }
  async function copyHtml(html, text) {
    try {
      await navigator.clipboard.write([new ClipboardItem({ 'text/html': new Blob([html], { type: 'text/html' }), 'text/plain': new Blob([text], { type: 'text/plain' }) })]);
      return true;
    } catch (e) {
      try { await navigator.clipboard.writeText(text); return true; } catch (e2) { return false; }
    }
  }
  // Сохранение файла с правильным именем. У страниц, открытых с диска, обычная загрузка теряет имя
  // («download»), поэтому сначала — окно «Сохранить как». Возвращает { ok, aborted, name }.
  async function saveFile(bytes, name, type, ext, what) {
    if (window.showSaveFilePicker) {
      try {
        const h = await window.showSaveFilePicker({ suggestedName: name, startIn: 'downloads', types: [{ description: what || 'Файл', accept: { [type]: [ext] } }] });
        const w = await h.createWritable(); await w.write(bytes); await w.close();
        return { ok: true, name: h.name };
      } catch (e) {
        if (e.name === 'AbortError') return { ok: false, aborted: true };
      }
    }
    download(bytes, name, type);
    return { ok: true, name, viaDownload: true };
  }
  function download(bytes, name, type) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([bytes], { type: type || 'application/octet-stream' }));
    a.download = name; document.body.appendChild(a); a.click(); a.remove();
  }

  function toast(msg, kind) {
    let t = $('#toast');
    if (!t) { t = document.createElement('div'); t.id = 'toast'; document.body.appendChild(t); }
    t.textContent = msg; t.className = 'show ' + (kind || '');
    clearTimeout(t._h); t._h = setTimeout(() => (t.className = ''), 3500);
  }

  // ---------- общий экран «откройте папку» ----------
  function folderScreen(opts) {
    return '<div class="panel empty-state">' + (opts.error ? '<div class="msg bad">' + esc(opts.error) + '</div>' : '') +
      '<h2>' + esc(opts.title) + '</h2><p>' + opts.text + '</p><div class="row center">' +
      (opts.saved ? '<button class="primary" data-act="grant">Продолжить с папкой «' + esc(opts.saved) + '»</button>' : '') +
      '<button class="' + (opts.saved ? '' : 'primary') + '" data-act="pick">Выбрать папку…</button>' +
      (opts.demo ? '<button data-act="demo">Посмотреть на демо-данных</button>' : '') + '</div>' +
      (opts.fallback ? '<p class="small" style="margin-top:18px"><button class="linkish" data-act="browse">' + esc(opts.fallback) + '</button></p>' +
        '<p class="muted small">Обычное окно выбора папки. Браузер спросит «Загрузить файлы?» — это только чтение с вашего диска, никуда ничего не отправляется.</p>' : '') + '</div>';
  }

  root.View = {
    esc, $, $$, badge, due, ago, statusSelect, tile, countTiles, freshBadge, itemCard, freeTable, kpiHead, eventsTable, personReport,
    hydrateAttachments, xlsxToHtml, memoTable, upcOverview, whoCards, printHtml, mailto, copyHtml, download, saveFile, toast, folderScreen,
    history, chartMemo, chartKpi, chartTrend, ringSvg, statusDonut, dirSummary, chartDiscipline, changesHtml, attentionHtml, personCard, FILTERS, flagPass, filterChips, filterCounts, notesHtml, fileKind, fileIcon, attHtml, docxToHtml, activatePdf, b64, ta, autoGrow, mail, mailUrl, mailMode, MAIL_MODES, copyText, MIME, EXT,
  };
})(typeof window !== 'undefined' ? window : globalThis);
