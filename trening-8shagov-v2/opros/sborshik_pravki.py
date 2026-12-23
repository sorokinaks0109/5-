# -*- coding: utf-8 -*-
"""Правки сборщика: любые CSV/Excel, «до» и «после» одной пачкой, кто чего не прислал.
python3 sborshik_pravki.py исходный.html -> Сборщик_БП_тренинг.html"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); s = open(sys.argv[1], encoding='utf-8').read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
# 1. содержимое важнее расширения: Excel узнаём по первым байтам, кодировку CSV подбираем
r('  function readFiles(files, w) {', '''  function isBook(u) { return (u[0] === 0x50 && u[1] === 0x4B) || (u[0] === 0xD0 && u[1] === 0xCF); }
  function decode(u) {
    if (u[0] === 0xFF && u[1] === 0xFE) return new TextDecoder("utf-16le").decode(u);
    if (u[0] === 0xFE && u[1] === 0xFF) return new TextDecoder("utf-16be").decode(u);
    try { return new TextDecoder("utf-8", { fatal: true }).decode(u); } catch (e) { return new TextDecoder("windows-1251").decode(u); }
  }
  // всё слиплось в один столбец (так бывает после Excel): разбираем строку ещё раз
  function unglue(rows) {
    var one = rows.map(function (x) { return x.filter(function (c) { return String(c == null ? "" : c).trim() !== ""; }); });
    if (one.length && /^"?Формат"?[;,\\t]/.test(String(one[0][0] || "").trim())) return parseCsv(rows.map(function (x) { return x.join(";").replace(/;+$/, ""); }).join("\\n"));
    return rows;
  }
  function readFiles(files, w) {''')
r('fr = new FileReader(), isX = /\\.xls[xm]?$/i.test(f.name);', 'fr = new FileReader();')
r('''          if (isX) parseWorkbook(XLSX.read(new Uint8Array(fr.result), { type: "array" }), f.name, R);
          else R.recs = recordsFromRows(parseCsv(fr.result), w, f.name, R);''', '''          var u = new Uint8Array(fr.result);
          if (isBook(u)) parseWorkbook(XLSX.read(u, { type: "array" }), f.name, R);
          else R.recs = recordsFromRows(unglue(parseCsv(decode(u))), w, f.name, R);''')
r('      if (isX) fr.readAsArrayBuffer(f); else fr.readAsText(f, "utf-8");', '      fr.readAsArrayBuffer(f);')
r('rows: XLSX.utils.sheet_to_json(wb.Sheets[sn], { header: 1, raw: false, defval: "" }) }; });', 'rows: unglue(XLSX.utils.sheet_to_json(wb.Sheets[sn], { header: 1, raw: false, defval: "" })) }; });')
# 2. файл сразу попадает в колонку своего этапа; одинаковые имена файлов у разных людей не затирают друг друга
r('    var other = R.recs.filter(', '''    if (R.recs.length && R.recs.every(function (x) { return x.stage && x.stage === R.recs[0].stage; })) w = R.wave = R.recs[0].stage;
    var who = function (x) { return x.recs.map(function (y) { return personKey(y.fio) + "|" + (y.date || ""); }).join(","); };
    var other = R.recs.filter(''')
r('return !(x.wave === w && x.file === fname); });', 'return !(x.wave === w && x.file === fname && who(x) === who(R)); });')
r('? 2 : 1; }\n', '? 2 : 1; rec.date = get("Дата"); }\n')
# 3. два файла одного человека на один этап с разными ответами
r('REC = []; MERGE = { 1: [], 2: [] };\n', 'REC = []; MERGE = { 1: [], 2: [] }; DBL = {};\n')
r('REC = [], MERGE = { 1: [], 2: [] };', 'REC = [], MERGE = { 1: [], 2: [] }, DBL = {};')
r('if (ex) { mergeInto(ex, r);', 'if (ex) { if (JSON.stringify(ex.ans) !== JSON.stringify(r.ans)) DBL[r.wave + key] = { w: r.wave, fio: ex.fio, files: ex.files.concat(r.files) }; mergeInto(ex, r);')
# 4. в списке видно фамилию, этап можно поменять вручную
r('''<span class="fn" title="' + esc(R.file) + '">📄 ' + esc(R.file) + '</span>''', '''<span class="fn" title="' + esc(R.file) + '">' + (R.recs.length === 1 && R.recs[0].fio ? "<b>" + esc(R.recs[0].fio) + "</b> · " : "📄 ") + esc(R.file) + '</span>''')
r('''</span><button title="Убрать этот файл"''', '''</span>' + (R.recs.length ? '<button class="mv" title="Если сотрудник ошибся с этапом, перенесите анкету" data-mv="' + R.id + '">' + (w === 1 ? "это «после» →" : "← это «до»") + '</button>' : "") + '<button title="Убрать этот файл"''')
r('''      $$("[data-rm]", el)''', '''      $$("[data-mv]", el).forEach(function (b) { b.onclick = function () { RAW.forEach(function (R) { if (R.id === b.getAttribute("data-mv")) { R.wave = 3 - w; R.info = []; R.recs.forEach(function (x) { x.stage = 3 - w; }); } }); rebuild(); }; });
      $$("[data-rm]", el)''')
# 5. кто прислал обе анкеты, а кому напомнить
r('''    REC.forEach(function (r) { delete r._sc; });
    var has''', '''    (function () {
      var m = {}; REC.forEach(function (x) { var k = personKey(x.fio); m[k] = m[k] || { fio: x.fio }; m[k][x.wave] = 1; if (x.fio.length > m[k].fio.length) m[k].fio = x.fio; });
      var P = Object.keys(m).map(function (k) { return m[k]; }).sort(function (a, b) { return a.fio.localeCompare(b.fio, "ru"); });
      var nm = function (f) { return P.filter(f).map(function (x) { return esc(x.fio); }); }, both = nm(function (x) { return x[1] && x[2]; }), o1 = nm(function (x) { return !x[2]; }), o2 = nm(function (x) { return !x[1]; });
      var dbl = Object.keys(DBL).map(function (k) { return DBL[k]; });
      $("#whoBox").classList.toggle("hidden", !P.length);
      $("#whoBox").innerHTML = '<h2>Кто что прислал</h2><p><b class="up">Обе анкеты: ' + both.length + "</b>" + (both.length ? ". " + both.join(", ") : "") + '</p><p><b>Только «до», напомнить про «после»: ' + o1.length + "</b>" + (o1.length ? ". " + o1.join(", ") : "") + '</p><p><b>Только «после», анкеты «до» нет: ' + o2.length + "</b>" + (o2.length ? ". " + o2.join(", ") : "") + "</p>" +
        dbl.map(function (d) { return '<p class="warn">⚠ ' + esc(d.fio) + ": две разные анкеты «" + (d.w === 1 ? "до" : "после") + "» (" + esc(d.files.join(", ")) + "). Возможно, сотрудник ошибся с этапом. Перенесите нужную кнопкой в списке файлов.</p>"; }).join("");
    })();
    REC.forEach(function (r) { delete r._sc; });
    var has''')
i = s.index('<div class="load card" data-w="2">'); j = s.index('data-msgs></div>', i); j = s.index('</div>\n  </div>', j) + len('</div>\n  </div>')
s = s[:j] + '\n  <div id="whoBox" class="card hidden" style="padding:22px 26px;margin-top:18px"></div>' + s[j:]
r('</head>\n<body>\n<div class="top">', '<style>#whoBox h2{margin:0 0 10px;font-size:22px}#whoBox p{margin:6px 0;line-height:1.5}#whoBox .warn{background:#fff3e0;border-left:4px solid #f36f21;padding:8px 12px}.file .mv{width:auto!important;white-space:nowrap;font-size:12px!important;padding:3px 8px!important;color:#2b2878!important}</style>\n</head>\n<body>\n<div class="top">')
r('файлы .csv из опросника — можно бросить все сразу: «до» и «после» разложатся сами"; });', 'И «до», и «после» разложатся сами. Подойдут .csv и Excel, имя файла не важно"; });\n    $$("[data-drop] b").forEach(function (e) { e.parentNode.firstChild.textContent = "Перетащите сюда "; e.textContent = "все анкеты сразу"; });')
open(os.path.join(H, 'Сборщик_БП_тренинг.html'), 'w', encoding='utf-8').write(s)
