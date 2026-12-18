/* global Model, View */
// Версия для телефона директора: один HTML-файл без скриптов (Outlook на iPhone скрипты не запускает).
// Всё вписано в файл, руководители раскрываются нажатием, широкие таблицы листаются вбок.
(function (root) {
  'use strict';
  const M = () => root.Model;
  const V = () => root.View;

  // Новый стиль (декабрь 2026): шрифт Manrope берётся из страницы, где собирают файл (там он встроен)
  const THEME = [
    'body{font-family:"Manrope",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:linear-gradient(180deg,#f1f4fc,#e7ecfb);color:#141c3a}',
    'header{background:radial-gradient(300px 120px at 95% 0%,rgba(47,181,165,.55),transparent 70%),linear-gradient(120deg,#141c52,#24369c 60%,#3d5ce0);padding:16px 16px}header h1{font-weight:800}',
    'h2{color:#1b2a6b;font-weight:800}.chart,.tile,details,.kpi{border-radius:14px!important;border-color:#e2e6f2!important;background:#fff}.card{border-radius:12px!important;background:#fff}',
    '.ch-bar{gap:3px;height:12px}.ch-bar .seg{border-radius:99px!important}.ch-track{height:12px}.ch-kpi{background:#edf0fa;border-radius:99px}.ch-fc{border-radius:99px}.ch-legend .sw{border-radius:50%}',
    '.hero{color:#fff;border-radius:16px;padding:16px 18px;margin:10px 0;background:radial-gradient(260px 180px at 100% 0%,rgba(47,181,165,.7),transparent 60%),linear-gradient(140deg,#141c52,#2a3fb0 55%,#3d5ce0)}',
    '.hero .r{display:grid;grid-template-columns:1fr 1fr;gap:12px}.hero b{display:block;font-size:34px;line-height:1;font-weight:800}.hero span{font-size:12px;opacity:.8}.hero .g{color:#c6f36b}',
    '.trend-svg{width:100%;height:auto;display:block}.trend-svg .tg{stroke:#e3e7f5}.trend-svg .tl{font-size:12px;fill:#8a93b2}.trend-svg .tline{fill:none;stroke-width:2.5}.trend-svg .tl-t{stroke:#3d63dd}.trend-svg .tl-o{stroke:#d9473f}',
    '.trend-svg .tp{stroke:#fff;stroke-width:2}.trend-svg .tp-t{fill:#3d63dd}.trend-svg .tp-o{fill:#d9473f}.trend-svg .tv{font-size:14px;font-weight:800;fill:#141c3a}.trend-svg .tv-o{fill:#d9473f}',
    '.donut{display:flex;align-items:center;gap:14px;background:#fff;border:1px solid #e2e6f2;border-radius:14px;padding:12px}.donut svg{width:120px;height:120px;flex:0 0 auto}.donut .dn{fill:none;stroke-width:20}',
    '.dn.sw-done-st{stroke:#2e9e6b}.dn.sw-work-st{stroke:#3d63dd}.dn.sw-fail-st{stroke:#d9473f}.dn.sw-none-st{stroke:#e3a51a}.dn.sw-na-st{stroke:#a3adc2}.dn-v{font-size:28px;font-weight:800;fill:#141c3a}.dn-l{font-size:11px;fill:#5f6889}',
    '.dn-legend{font-size:13px;line-height:1.8}.dn-legend .sw{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px}.rg-bg{fill:none;stroke:#e9ecf8;stroke-width:12}',
    '.av{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;font-size:9.5px;font-weight:800;color:#fff;margin-right:6px;vertical-align:middle}.av0{background:#3d5ce0}.av1{background:#2fb5a5}.av2{background:#7b83e8}.av3{background:#1b2a6b}.av4{background:#b07d10}',
  ].join('');
  const fontCss = () => { try { const t = (document.getElementById('css') || {}).textContent || ''; return (t.match(/@font-face\s*\{[^}]*\}/g) || []).join(''); } catch (e) { return ''; } };
  const CSS = [
    '.chart{background:#fff;border:1px solid #d9e0e8;border-radius:10px;padding:10px;margin:6px 0 10px}.ch-title{font-weight:700;margin-bottom:4px}',
    '.ch-legend{display:flex;flex-wrap:wrap;gap:2px 10px;font-size:12px;color:#5d6b7a;margin-bottom:8px}.ch-legend .sw{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:4px}',
    '.ch-row{padding:5px 0;font-size:13px;border-top:1px solid #eef1f4}.ch-name{font-weight:600}.ch-val{color:#5d6b7a;font-size:12px}.ch-krow .gchip{float:left;margin-right:6px}',
    '.ch-track{position:relative;height:14px;margin:3px 0}.ch-bar{display:flex;gap:2px;height:14px}.ch-bar .seg{min-width:3px}.ch-bar .seg:first-child{border-radius:4px 0 0 4px}.ch-bar .seg:last-child{border-radius:0 4px 4px 0}',
    '.dg-row{display:grid;grid-template-columns:96px 1fr 58px;gap:4px;align-items:center;padding:2px 0;font-size:12px}.dg-cells{display:flex;gap:2px}.dg{width:10px;height:12px;border-radius:2px;display:inline-block}.dg-w{display:none}',
    '.sw-done{background:#2e9e6b}.sw-work{background:#3d63dd}.sw-fail{background:#d9473f}.sw-none{background:#e3a51a}.sw-na{background:#a3adc2}.sw-rest{background:#e6e9f4}',
    '.ch-kpi{background:#eef1f4;border-radius:4px}.ch-fc{position:absolute;left:0;top:3px;height:8px;border-radius:0 4px 4px 0}.ch-goal{position:absolute;top:-3px;bottom:-3px;width:2px;background:#1d2733}',
    '.ch-fact{position:absolute;top:1px;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:#fff;border:2px solid #1d2733}.sw-goalmark{background:#1d2733;width:3px!important}.sw-factmark{background:#fff;border:2px solid #1d2733;border-radius:50%!important}',
    '.g-good{background:#2e9e6b;color:#fff}.g-warn{background:#e3a51a;color:#141c3a}.g-bad{background:#d9473f;color:#fff}.g-none{background:#a3adc2;color:#fff}',
    '.gchip{display:inline-flex;width:22px;height:22px;border-radius:6px;align-items:center;justify-content:center;font-weight:700;font-size:12px}',
    '.ch-grades{display:flex;gap:6px;margin:4px 0 8px;flex-wrap:wrap}.ch-grade{border-radius:8px;padding:4px 10px}.ch-grade b{font-size:20px;margin-right:6px}.ch-grade span{font-size:12px}',
    'body{margin:0;background:#f4f6f9;color:#1d2733;font:15px/1.4 -apple-system,"Segoe UI",Roboto,Arial,sans-serif;-webkit-text-size-adjust:100%}',
    'header{background:#1f3a5f;color:#fff;padding:12px 14px}header h1{margin:0;font-size:18px}header div{font-size:13px;opacity:.85}',
    'main{padding:10px 10px 40px;max-width:900px;margin:0 auto}',
    'h2{font-size:16px;margin:18px 0 8px;color:#1f3a5f}',
    '.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}',
    '.tile{background:#fff;border:1px solid #d9e0e8;border-radius:10px;padding:8px 10px}.tile b{display:block;font-size:24px;line-height:1.1}.tile span{font-size:12px;color:#5d6b7a}',
    '.badge{display:inline-block;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:600;white-space:nowrap}',
    '.s-done{background:#e3f4ea;color:#1e7b45}.s-work{background:#e5eef9;color:#1f5fa8}.s-fail{background:#fde4e2;color:#b3261e}.s-na{background:#eceff2;color:#5d6b7a}.s-none{background:#fff4d6;color:#8a5a00}',
    '.t-done b{color:#1e7b45}.t-work b{color:#1f5fa8}.t-fail b{color:#b3261e}.t-na b{color:#5d6b7a}.t-none b{color:#8a5a00}',
    '.card{background:#fff;border:1px solid #d9e0e8;border-left:5px solid #e0a800;border-radius:10px;padding:8px 10px;margin:6px 0}',
    '.f-done{border-left-color:#1e7b45}.f-work{border-left-color:#1f5fa8}.f-fail{border-left-color:#b3261e}.f-na{border-left-color:#9aa6b2}',
    '.what{font-weight:600}.st{white-space:pre-wrap;margin:4px 0}.meta{font-size:13px;color:#5d6b7a}.late{color:#b3261e;font-weight:600}',
    '.notes{font-size:13px;background:#f6f8fa;border-radius:6px;padding:4px 8px;margin-top:4px;white-space:pre-wrap}',
    'details{background:#fff;border:1px solid #d9e0e8;border-radius:10px;margin:8px 0}',
    'details>summary{padding:10px 12px;cursor:pointer;list-style:none}details>summary::-webkit-details-marker{display:none}',
    'details>summary .nm{font-weight:700;font-size:16px}details>summary .nm:after{content:" ▸";color:#5d6b7a}details[open]>summary .nm:after{content:" ▾"}',
    'details .in{padding:0 10px 10px}',
    'h3{font-size:13px;text-transform:uppercase;letter-spacing:.03em;color:#1f3a5f;margin:14px 0 6px}',
    '.scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:4px 0}',
    'table{border-collapse:collapse;background:#fff;font-size:13px}td,th{border:1px solid #d9e0e8;padding:4px 6px;vertical-align:top;text-align:left;white-space:pre-wrap}th{background:#e9eff6}',
    '.free td,.free th{min-width:90px}.free td:first-child{min-width:150px}.free td:nth-child(2){min-width:180px}',
    'table.xl td{min-width:60px}.num{text-align:right}',
    '.kpi{background:#fbfcfe;border:1px solid #d9e0e8;border-radius:8px;padding:8px;margin:6px 0}.kpi .nm{font-weight:700}.kpi .v{font-size:13px;color:#5d6b7a}',
    'img{max-width:100%;height:auto;border:1px solid #d9e0e8;border-radius:6px}',
    '.muted{color:#5d6b7a}.small{font-size:13px}',
    '.att-doc{background:#fff;border:1px solid #d9e0e8;border-radius:8px;padding:8px 10px}.att-doc table{margin:6px 0}',
    '.att-cap{font-weight:700;margin:8px 0 4px}.att-sheet{font-weight:600;color:#5d6b7a;margin:8px 0 4px}',
  ].join('\n');

  function build(reg, data, today, att, at) {
    const esc = V().esc;
    const badge = (f) => '<span class="badge s-' + (f || 'none') + '">' + esc(M().statusLabel(f)) + '</span>';
    const due = (d, f) => (d ? (M().isOverdue(d, f, today) ? '<span class="late">' + esc(M().fmtISO(d)) + ' · срок прошёл</span>' : esc(M().fmtISO(d))) : '—');
    const notes = (list) => (list && list.length ? '<div class="notes">' + list.map((x) => '<b>Соисп. ' + esc(x.fio) + ':</b> ' + esc(x.text)).join('\n') + '</div>' : '');
    const card = (it, extra) => '<div class="card f-' + (it.st.flag || 'none') + '"><div class="what">' + esc(it.text) + '</div>' + (extra || '') +
      (it.st.text ? '<div class="st">' + esc(it.st.text) + '</div>' : '') + notes(it.notes) +
      '<div class="meta">' + badge(it.st.flag) + ' · срок: ' + due(it.due, it.st.flag) + '</div></div>';
    const tiles = (c, label) => '<div class="tiles">' + [[c.total, label, ''], [c.done, 'выполнено', 'done'], [c.work, 'в работе', 'work'], [c.fail, 'не выполнено', 'fail'], [c.none, 'без статуса', 'none'], [c.overdue || 0, 'срок прошёл', 'fail']]
      .map(([v, l, k]) => '<div class="tile t-' + k + '"><b>' + v + '</b><span>' + l + '</span></div>').join('') + '</div>';
    const free = (rows) => {
      const r = rows.filter((x) => x.kind !== 'head' || x.task);
      if (!r.some((x) => x.kind !== 'head')) return '<div class="muted small">Не заполнено</div>';
      return '<div class="scroll"><table class="free"><tr><th>Задача</th><th>Пояснение</th><th>Отв.</th><th>Срок</th><th>Статус</th><th>%</th></tr>' +
        r.map((x) => (x.kind === 'head' ? '<tr><td colspan="6"><b>' + esc(x.task) + '</b></td></tr>'
          : '<tr><td>' + esc(x.task) + '</td><td>' + esc(x.text) + '</td><td>' + esc(x.resp) + '</td><td>' + due(x.due, x.flag) + '</td><td>' + (x.flag ? badge(x.flag) : '') + '</td><td class="num">' + (x.pct === '' || x.pct === undefined ? '' : esc(x.pct) + '%') + '</td></tr>')).join('') + '</table></div>';
    };
    const events = (evs) => (evs.length ? evs.map((e) => '<div class="card f-' + (e.st.flag || 'none') + '"><div>' + esc(e.text) + '</div>' + (e.st.text ? '<div class="st">' + esc(e.st.text) + '</div>' : '') +
      '<div class="meta">' + badge(e.st.flag) + ' · срок: ' + due(e.due, e.st.flag) + '</div></div>').join('') : '<div class="muted small">Мероприятий нет</div>');
    const kpiHead = (k) => '<div class="nm">' + esc(M().shortKpi(k.name)) + (k.top3 ? ' <span class="badge s-work">ТОП-3</span>' : '') + '</div>' +
      '<div class="v">Цель: ' + esc(k.goal) + ' · Факт: ' + esc(String(k.fact).slice(0, 80)) + ' · Прогноз: ' + esc(String(k.forecast).slice(0, 80)) + (k.grade ? ' · Оценка: ' + esc(k.grade) : '') + '</div>';

    const open = reg.memo.filter((m) => !m.closed).map((m) => ({ ...m, st: M().memoStatus(reg, data, m), notes: M().coNotes(reg, data, m) }));
    const all = M().countFlags(open.map((m) => m.st.flag));
    all.overdue = open.filter((m) => M().isOverdue(m.due, m.st.flag, today)).length;
    const bad = open.filter((m) => m.st.flag === 'fail' || M().isOverdue(m.due, m.st.flag, today));

    const people0 = M().reportPeople(reg);
    let h = '<header><h1>Отчёт первой линейки</h1><div>Данные на ' + esc(M().fmtDateTime(at)) + '</div></header><main>';
    const hist = reg.history || []; const prev = hist.length >= 2 ? hist[hist.length - 2] : null; const delta = prev ? all.total - prev.total : null;
    const ppl = people0.filter((p) => p.onMeeting !== false); const fr = ppl.filter((p) => M().freshness(reg, data[p.id] && data[p.id].data) === 'fresh').length;
    h += '<div class="hero"><div class="r"><div><b>' + all.total + '</b><span>на контроле</span></div>' + (delta !== null ? '<div><b class="' + (delta <= 0 ? 'g' : '') + '">' + (delta > 0 ? '+' : delta < 0 ? '−' : '') + Math.abs(delta) + '</b><span>за неделю</span></div>' : '<div></div>') +
      '<div><b>' + all.overdue + '</b><span>срок прошёл</span></div><div><b>' + fr + ' из ' + ppl.length + '</b><span>обновили отчёт</span></div></div></div>';
    h += V().statusDonut(all);
    h += '<h2>Просрочено и не выполнено: ' + bad.length + '</h2>' + (bad.length ? bad.map((m) => card(m, '<div class="meta">Отв.: ' + esc(M().respName(reg, m)) + '</div>')).join('') : '<div class="muted">Нет</div>');
    h += '<h2>По руководителям</h2>' + V().chartMemo(reg, data, today);
    h += '<h2>Динамика</h2>' + V().chartTrend(reg) + V().chartDiscipline(reg);
    const people = M().reportPeople(reg);
    for (const p of people) {
      const v = M().personView(reg, data, p.id, today);
      const c = v.counts;
      const fresh = v.fresh === 'fresh' ? '<span class="badge s-done">актуален на ' + esc(M().fmtISO(v.reportDate)) + '</span>' : v.fresh === 'stale' ? '<span class="badge s-fail">не обновлён</span>' : '<span class="badge s-fail">не заполнялся</span>';
      h += '<details><summary><div class="nm">' + esc(p.fio) + '</div><div class="small">' + fresh + ' ' +
        '<span class="badge s-done">' + c.done + '</span> <span class="badge s-work">' + c.work + '</span> ' + (c.fail ? '<span class="badge s-fail">не вып. ' + c.fail + '</span> ' : '') +
        (c.none ? '<span class="badge s-none">без статуса ' + c.none + '</span> ' : '') + (c.overdue ? '<span class="late">срок прошёл: ' + c.overdue + '</span>' : '') + '</div></summary><div class="in">';
      h += '<h3>Поручения</h3>' + (v.memo.length ? v.memo.map((m) => card(m, m.all && m.all.progress ? '<div class="meta">Поручено ' + m.all.progress.total + ' · выполнили ' + m.all.progress.done + '</div>' : '')).join('') : '<div class="muted small">Открытых нет</div>');
      if (v.co.length) h += '<h3>Соисполнитель</h3>' + v.co.map((m) => card(m, '<div class="meta">Отв.: ' + esc(M().respName(reg, m)) + '</div>')).join('');
      const T = M().sections(reg);
      if (T.ros) h += '<h3>' + esc(T.rosPlain) + '</h3>' + free(v.ros);
      if (T.proj) h += '<h3>' + esc(T.projPlain) + '</h3>' + free(v.proj);
      if (v.kpiOwn.length || v.kpiOther.length) {
        h += '<h3>Показатели УПЦ</h3>';
        for (const k of v.kpiOwn) h += '<div class="kpi">' + kpiHead(k) + (k.comment ? '<div class="notes">' + esc(k.comment) + '</div>' : '') + events(k.events) + '</div>';
        for (const k of v.kpiOther) h += '<div class="kpi">' + kpiHead(k) + events(k.events) + '</div>';
      }
      if (v.attachments.length) {
        h += '<h3>Приложения</h3>';
        for (const a of v.attachments) {
          const body = att && att[p.id] && att[p.id][a.file];
          const kind = V().fileKind(a.file);
          h += '<div class="small"><b>' + esc(a.name) + '</b></div>' +
            (body && (kind === 'xlsx' || kind === 'img' || kind === 'docx') ? '<div class="scroll">' + body.replace(/<div class="att-tools">[\s\S]*?<\/div>$/, '').replace(/<button[^>]*>[\s\S]*?<\/button>/g, '') + '</div>'
              : '<div class="muted small">' + esc(a.file) + ' — файл в папке отчёта</div>');
        }
      }
      h += '</div></details>';
    }
    h += '<h2>Показатели УПЦ</h2>' + V().chartKpi(reg, data);
    h += '</main>';
    return '<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' +
      '<title>Отчёт первой линейки ' + esc(M().fmtISO(today)) + '</title><style>' + fontCss() + CSS + THEME + '</style></head><body>' + h + '</body></html>';
  }

  root.Mobile = { build };
})(typeof window !== 'undefined' ? window : globalThis);
