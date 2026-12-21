"""Вопросы-двойники 30–32 и показатели «Знания» / «Практика» в опроснике и сборщике «Бережливое производство до/после тренинга».
Старые вопросы и их номера не меняются: ответы, собранные раньше, считаются как прежде.
Запуск: python3 dvojniki.py  (правит оба HTML рядом; повторный запуск ничего не ломает)"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
OP = os.path.join(H, 'Опросник_БП_до_и_после_тренинга.html')
SB = os.path.join(H, 'Сборщик_БП_тренинг.html')

Q30 = '''  { id: 30, block: "BP", need: "all",
    q: "Для чего нужна стандартная операционная процедура (СОП)?",
    o: ["Чтобы было что показать при проверке",
        "Для сложных и редких операций, которые легко забыть",
        "Для повторяющихся ключевых операций: каждый делает лучшим способом, и результат не зависит от того, кто работает"],
    changed: "Новый вопрос (двойник вопроса 19): проверяет знание, поэтому меняется сразу после тренинга" },

  { id: 31, block: "BP", need: "all",
    q: "Работа фактически идёт не так, как написано в СОП. Что делать?",
    o: ["Работать как привыкли: СОП — формальность",
        "Работать строго по СОП, даже если так хуже",
        "Сообщить и обновить СОП: она должна описывать реальный и лучший способ работы"],
    changed: "Новый вопрос (двойник вопроса 22)" },
'''
Q32 = '''
  { id: 32, block: "BP", need: "all",
    q: "Вы заметили проблему в работе подразделения. Что делаете?",
    o: ["Ничего: это не моя зона ответственности",
        "Говорю руководителю устно",
        "Фиксирую на стенде визуального управления в разделе «Проблемы и риски»: её видят, решают в срок и отслеживают статус"],
    changed: "Новый вопрос (двойник вопроса 29)" }'''

SUMMARY = '''
/* Показатели поверх разделов: «Знания» меняются сразу после тренинга, «Практика» — через 2–4 недели.
   В общий итог не входят, итог считается по разделам, как раньше. */
var BP_SUMMARY = [
  { id: "KNOW", name: "Знания (сразу после тренинга)", ids: [20, 21, 25, 26, 27, 28, 30, 31, 32], color: "#2e8b3e", soft: "#e6f4e8", icon: "bulb", extra: true },
  { id: "PRAC", name: "Практика (через 2–4 недели)", ids: [19, 22, 29], color: "#8a6d3b", soft: "#f6efe2", icon: "calendar", extra: true }
];
'''

def common(s):
    if 'id: 30, block: "BP"' in s:
        return s
    # вопросы: 30 и 31 после 22, 32 после 29
    a = s.index('  { id: 24, block: "BP"'); s = s[:a] + Q30 + '\n' + s[a:]
    a = s.index('  { id: 29, block: "BP"'); b = s.index('}', s.index('changed:', a)) + 1
    s = s[:b] + ',' + Q32 + s[b:]
    # разделы: двойники рядом со своими вопросами
    s = s.replace('ids: [19, 20, 21, 22, 24]', 'ids: [19, 20, 21, 22, 30, 31, 24]')
    s = s.replace('ids: [27, 28, 29]', 'ids: [27, 28, 29, 32]')
    # порядок вариантов
    s = s.replace('25:[2,0,1], 26:[1,0,2], 27:[0,2,1], 28:[2,1,0], 29:[1,2,0]',
                  '25:[2,0,1], 26:[1,0,2], 27:[0,2,1], 28:[2,1,0], 29:[1,2,0], 30:[1,2,0], 31:[2,0,1], 32:[0,2,1]')
    s = s.replace('var REMOVED_QUESTIONS =', SUMMARY + 'var REMOVED_QUESTIONS =', 1)
    # подсчёт: дополнительные показатели считаются по своим вопросам и не входят в итог
    old = '''  BLOCKS.forEach(function (b) {
    if (cnt[b.id]) { blocks[b.id] = sums[b.id] / cnt[b.id] / 5 * 100; tot += blocks[b.id]; n++; }
    else blocks[b.id] = null;
  });'''
    new = '''  BLOCKS.forEach(function (b) {
    if (b.extra) {
      var xs = b.ids.map(qById).filter(function (q) { return q && !q.textOnly && (askedOnly || isApplicable(q, who, ans)); })
        .map(function (q) { return ans[q.id]; }).filter(function (v) { return v === 0 || v === 3 || v === 5; });
      blocks[b.id] = xs.length ? xs.reduce(function (p, v) { return p + v; }, 0) / xs.length / 5 * 100 : null;
      return;
    }
    if (cnt[b.id]) { blocks[b.id] = sums[b.id] / cnt[b.id] / 5 * 100; tot += blocks[b.id]; n++; }
    else blocks[b.id] = null;
  });'''
    assert old in s; s = s.replace(old, new)
    return s

# ---------- опросник ----------
s = open(OP, encoding='utf-8').read()
if 'id: 30, block: "BP"' not in s:
    s = common(s)
    # нумерация по порядку показа, а не по номеру вопроса
    old = 'var num = QUESTIONS.filter(function (x) { return x.block === "BP" && isApplicable(x, WHO, st.ans) && x.id <= q.id; }).length;'
    new = ('var order = []; SECTIONS.forEach(function (sx) { visible(sx).forEach(function (x) { order.push(x.id); }); });\n'
           '      var num = order.indexOf(q.id) + 1;')
    assert old in s; s = s.replace(old, new)
    # итог по «Знаниям» и «Практике» в файле ответов и на экране результата
    s = s.replace('v = ["SUOD-BP", "1",', 'v = ["SUOD-BP", "2",')
    old = '    h.push("Блок: Бережливое производство, %"); v.push(t == null ? "" : Math.round(t));'
    new = old + '\n    BP_SUMMARY.forEach(function (x) { var p = secPct(ans, x); h.push(x.name + ", %"); v.push(p == null ? "" : Math.round(p)); });'
    assert old in s; s = s.replace(old, new)
    old = '''        '<p class="muted" style="margin:12px 0 0;font-size:14px">Процент — средний балл от максимума'''
    new = '''        BP_SUMMARY.map(function (sec) {
          var p1 = a1 ? secPct(a1, sec) : null, p2 = secPct(a2, sec);
          return '<div class="brow"><div class="top"><span>' + esc(sec.name) + "</span><span>" + (a1 ? fmtPct(p1) + " → " : "") + fmtPct(p2) + '</span></div><div class="bars2">' +
            (a1 ? '<div class="bar"><i style="width:' + (p1 || 0) + '%;background:#b9bcd6"></i></div>' : "") + '<div class="bar"><i style="width:' + (p2 || 0) + "%;background:" + sec.color + '"></i></div></div></div>';
        }).join("") +
        '<p class="muted" style="margin:12px 0 0;font-size:14px">«Практика» — вопросы о том, как устроена работа (СОП, стенд); она меняется не сразу, а за несколько недель. Процент — средний балл от максимума'''
    assert old in s; s = s.replace(old, new)
    open(OP, 'w', encoding='utf-8').write(s)
    print('опросник: готово')

# ---------- сборщик ----------
s = open(SB, encoding='utf-8').read()
if 'id: 30, block: "BP"' not in s:
    s = common(s)
    old = 'BLOCKS.length = 0; BP_SECTIONS.forEach(function (x) { BLOCKS.push(x); });'
    new = 'BLOCKS.length = 0; BP_SECTIONS.forEach(function (x) { BLOCKS.push(x); }); BP_SUMMARY.forEach(function (x) { BLOCKS.push(x); });'
    assert old in s; s = s.replace(old, new)
    # «самый слабый раздел» и «среднее по N разделам» — только по настоящим разделам
    n0 = s.count('var v = s.blocks[b.id]; if (v != null && (mn == null')
    s = s.replace('var v = s.blocks[b.id]; if (v != null && (mn == null', 'if (b.extra) return; var v = s.blocks[b.id]; if (v != null && (mn == null')
    assert n0 == 2, n0
    old = '"Общий уровень (среднее по " + activeBlocks().length + " " + UNIT + ")"'
    new = '"Общий уровень (среднее по " + activeBlocks().filter(function (b) { return !b.extra; }).length + " " + UNIT + ")"'
    assert old in s; s = s.replace(old, new)
    open(SB, 'w', encoding='utf-8').write(s)
    print('сборщик: готово')
