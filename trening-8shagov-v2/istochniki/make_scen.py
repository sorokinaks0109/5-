# -*- coding: utf-8 -*-
"""scenarij.md + ответы из упражнений (ex/) + снимки слайдов -> ../Сценарий_тренинга_8_шагов.docx
python3 make_scen.py (снимки слайдов лежат в snimki/01.jpg…53.jpg)"""
import os, re, sys, json, io
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT as VA
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); SHOTS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'snimki')
K, D = '0B5CAD', '0F766E'                    # Ксения синяя, Диана бирюзовая
OR, OK, NAVY, GREY = 'F36F21', '15803D', '0A2A57', '5D6E82'
SEC = [('Открытие', 'Диана', '1–3', 3), ('1. Что такое проблема', 'Ксения', '4–10', 10), ('2. Где прячутся проблемы', 'Диана', '11–19', 16), ('3. Проблема и данные', 'Ксения', '20–27', 17),
       ('4. Корневые причины', 'Диана', '28–35', 17), ('5. От решения к стандарту', 'Ксения', '36–46', 20), ('6. Проверим себя', 'Диана', '47–53', 13)]
COL = {'Ксения': K, 'Диана': D}
def ex(f):
    s = open(os.path.join(H, 'ex', f + '.html'), encoding='utf-8').read(); return json.loads(re.search(r'const DATA=(\{.*?\});\n', s, re.S).group(1))
def cl(t):
    t = re.sub(r'<[^>]+>', '', t)
    for a, b in (('«Нужны люди» — это уже решение, «кладовщики не успевают» — оценка', '«Нужны люди»: это уже решение, «кладовщики не успевают»: оценка'), ('» — решение, ему', '»: это решение, ему'), ('начальства — не последствие', 'начальства не считается последствием'),
                 ('Цель — меньше', 'Цель: меньше'), ('результата — и обучить', 'результата, и обучить')): t = t.replace(a, b)
    assert '—' not in t, t
    return t

doc = Document(); st = doc.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11.5); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.1
s0 = doc.sections[0]; s0.page_width, s0.page_height = Cm(21), Cm(29.7); s0.left_margin = s0.right_margin = Cm(1.8); s0.top_margin = Cm(1.9); s0.bottom_margin = Cm(1.5); s0.header_distance = Cm(.8); s0.footer_distance = Cm(.7)
W = 17.4
def shade(el, fill):
    x = OxmlElement('w:shd'); x.set(qn('w:val'), 'clear'); x.set(qn('w:color'), 'auto'); x.set(qn('w:fill'), fill); el.append(x)
def run(p, t, b=False, i=False, c=None, z=None):
    r = p.add_run(t); r.bold = b; r.italic = i
    if c: r.font.color.rgb = RGBColor.from_string(c)
    if z: r.font.size = Pt(z)
    return r
def table(rows, widths, border=None):
    t = doc.add_table(rows=rows, cols=len(widths)); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    for c_, w_ in zip(t.columns, widths): c_.width = Cm(w_)
    pr = t._tbl.tblPr; b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single' if border else 'nil'); x.set(qn('w:sz'), '6'); x.set(qn('w:color'), border or 'auto'); b.append(x)
    pr.append(b)
    m = OxmlElement('w:tblCellMar')
    for e, v in (('top', 70), ('left', 130), ('bottom', 70), ('right', 130)):
        x = OxmlElement('w:' + e); x.set(qn('w:w'), str(v)); x.set(qn('w:type'), 'dxa'); m.append(x)
    pr.append(m)
    for r in t.rows:
        x = OxmlElement('w:cantSplit'); r._tr.get_or_add_trPr().append(x)
        for c, w in zip(r.cells, widths): c.width = Cm(w); c.vertical_alignment = VA.CENTER; c.paragraphs[0].paragraph_format.space_after = Pt(0); c.paragraphs[0].paragraph_format.line_spacing = 1.05
    return t
def fill(c, f): shade(c._tc.get_or_add_tcPr(), f)
def gap(h=4, keep=False):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = Pt(h); p.paragraph_format.keep_with_next = keep
def keep(t):
    for r in t.rows:
        for c in r.cells:
            for p in c.paragraphs: p.paragraph_format.keep_with_next = True
def rich(p, t):
    """**жирный**, *\\[действие\\]*, вопросы группе не трогаем"""
    for x in re.split(r'(\*\\\[.*?\\\]\*|\*\*.*?\*\*)', t):
        if x.startswith('*\\['): run(p, '[' + x[3:-3] + ']', i=True, c=GREY, z=11)
        elif x.startswith('**'): run(p, x[2:-2], b=True, c=NAVY)
        elif x: run(p, x)
def para(t):
    p = doc.add_paragraph(); p.paragraph_format.widow_control = True
    # вопрос группе: предложение с «?» перед ремаркой «выслушайте/пауза/дайте»
    t = t.replace('Какая из восьми, по-вашему, чаще всего встречается у вас?', '**Какая из восьми, по-вашему, чаще всего встречается у вас?**')
    m = re.search(r'((?:[^.?!\]]*\?\s*)+)(\*\\\[(?:Выслушайте|Пауза|Дайте)[^\]]*\\\]\*)', t)
    if m and '\\[' not in m.group(1):
        rich(p, t[:m.start()]); r = run(p, ' ' + m.group(1).strip() + ' ', b=True, c='B45309'); shade(r._r.get_or_add_rPr(), 'FFEFD9'); run(p, ' '); rich(p, m.group(2) + t[m.end():])
    else: rich(p, t)
def head(r, *cells, fillc=NAVY):
    for c, t in zip(r.cells, cells): fill(c, fillc); run(c.paragraphs[0], t, b=True, c='FFFFFF', z=10)
    x = OxmlElement('w:tblHeader'); r._tr.get_or_add_trPr().append(x)
def key(t, n=4):
    w = t.split(' '); return ' '.join(w[:n]), (' ' + ' '.join(w[n:])) if len(w) > n else ''
def answers(rows, h1, h2, note='', wide=9.4, colors=None, num=False):
    """rows: (что на экране, ответ, пояснение[, номер кнопки])"""
    btn = len(rows[0]) > 3; ww = ([1.1] if num else []) + [wide - (1.1 if num else 0)] + ([2.3] if btn else []) + [W - wide - (2.3 if btn else 0)]
    t = table(len(rows) + 1, ww, 'CBD5E1'); head(t.rows[0], *((['№'] if num else []) + [h1] + (['КНОПКА'] if btn else []) + [h2]))
    for k, row in enumerate(rows):
        q, a, e = row[:3]; c = t.rows[k + 1].cells
        if num: run(c[0].paragraphs[0], str(k + 1), b=True, c=NAVY, z=14); c[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        q1, q2 = key(q) if not num else (q, ''); p = c[1 if num else 0].paragraphs[0]; run(p, q1, b=True, c='111827', z=11.5); run(p, q2, z=11)
        f = (colors or {}).get(a, OK); fill(c[-1], f); run(c[-1].paragraphs[0], a, b=True, c='FFFFFF', z=12 if num and btn else 14)
        if btn: fill(c[-2], f); p = c[-2].paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; run(p, str(row[3]), b=True, c='FFFFFF', z=22)
        if e: p2 = c[-1].add_paragraph(); p2.paragraph_format.space_after = Pt(0); p2.paragraph_format.line_spacing = 1; run(p2, e, c='FFFFFF', z=10)
    if note: gap(3); p = doc.add_paragraph(); run(p, note, i=True, c=GREY, z=10.5)
    gap(6)
P, F, M = ex('01-poteri'), ex('03-ishikava'), ex('04-matrica'); Q5, T6 = ex('02-5w1h'), ex('06-test')
SHUF = 'Карточки на экране идут вразнобой. В таблице они стоят по алфавиту: ищите по первым словам.'
def block(n):
    if n == 'POTERI':
        nm = {b['k']: (i + 1, b['t']) for i, b in enumerate(P['bins'])}
        answers(sorted((cl(i['t']), nm[i['a']][1], '', nm[i['a']][0]) for i in P['items']), 'СИТУАЦИЯ НА ЭКРАНЕ', 'ОТВЕТ', SHUF + ' Цифра совпадает с номером на кнопке. Про инженера, который переписывает данные, могут поспорить: там есть и лишняя обработка. Соглашайтесь, это тоже верно.', 8.7)
    if n == 'W5H1': answers([(q['k'], cl(q['opts'][q['a']]), '', q['a'] + 1) for q in Q5['questions']], 'ВОПРОС', 'ОТВЕТ', 'Вопросы и варианты всегда идут в этом порядке. ' + cl(Q5['summary']).replace('Формулировка проблемы.', 'Формулировка, которая появится в конце:'), 4.2, num=True)
    if n == 'FISH':
        nm = {b['k']: b['t'] for b in F['cats']}; nm['none'] = 'Не причина (корзина)'
        answers(sorted((cl(i['t']), nm[i['a']], '') for i in F['cards']), 'КАРТОЧКА НА ЭКРАНЕ', 'КУДА КЛАСТЬ', SHUF, 9.8, {'Не причина (корзина)': 'B91C1C'})
    if n == 'MATRIX':
        nm = {q['id']: q['name'] for q in M['quads']}; hi = {q['id']: q['hint'] for q in M['quads']}
        answers(sorted((cl(i['t']), nm[i['c']], hi[i['c']]) for i in M['items']), 'КАРТОЧКА НА ЭКРАНЕ', 'КВАДРАНТ', SHUF + ' Цвет ответа совпадает с цветом квадранта на экране.', 10.6,
                {nm['tl']: '2F7D32', nm['tr']: '1673D1', nm['bl']: '0E8C96', nm['br']: '6B7280'})
    if n == 'SOP': answers([('Первая', 'Разгрузка поставки', 'кладовщик и водитель погрузчика · 1 ч'), ('Вторая', 'Пересчёт и сканирование', 'кладовщик · 2 ч'), ('Третья', 'Входной контроль по слоту', 'инженер входного контроля · 4 ч'), ('Четвёртая', 'Согласование акта', 'МОЛ и начальник смены · 4 ч'), ('Пятая', 'Размещение на хранение', 'кладовщик · 2 ч')], 'ОПЕРАЦИЯ', 'НАЖАТЬ', 'Итого 13 часов.', 5)
    if n == 'ORDER': answers([('Шаг %d' % (k + 1), t, '') for k, t in enumerate(['Формулировка проблемы', 'Сбор информации о проблеме', 'Поиск корневых причин', 'Разработка вариантов решений', 'Выбор оптимального решения', 'Разработка плана мероприятий', 'Реализация и мониторинг', 'Стандартизация и тиражирование'])], 'МЕСТО', 'ШАГ', '', 4)
    if n == 'TEST': answers([(cl(q['q']), cl(q['opts'][q['a']]), '', q['a'] + 1) for q in T6['questions']], 'ВОПРОС', 'ОТВЕТ', 'Вопросы и варианты всегда идут в этом порядке.', 9, num=True)

def plaque(n, title, mins, who, exr):
    c = OR if exr else COL[who]; t = table(1, [2.3, W - 2.3 - 3.7, 3.7]); a, b, d = t.rows[0].cells
    fill(a, c); fill(b, 'FFF1E7' if exr else {'Ксения': 'E3EEFA', 'Диана': 'DDF3F0'}[who]); fill(d, 'FFF1E7' if exr else {'Ксения': 'E3EEFA', 'Диана': 'DDF3F0'}[who])
    p = a.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; run(p, n, b=True, c='FFFFFF', z=24)
    p2 = a.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER; p2.paragraph_format.space_after = Pt(0); run(p2, 'слайд', c='FFFFFF', z=8.5)
    p = b.paragraphs[0]
    if exr: run(p, 'УПРАЖНЕНИЕ', b=True, c='C2410C', z=9); p = b.add_paragraph(); p.paragraph_format.space_after = Pt(0)
    run(p, title, b=True, c=NAVY, z=14); p = b.add_paragraph(); p.paragraph_format.space_after = Pt(0); run(p, mins, c=GREY, z=10)
    if exr: run(p, ' · читает и нажимает Ксения, чат смотрит Диана' if who == 'Ксения' else ' · читает Диана, нажимает и смотрит чат Ксения', b=True, c='C2410C', z=10)
    f = os.path.join(SHOTS, n.zfill(2) + '.jpg')
    if SHOTS and os.path.exists(f):
        im = Image.open(f).convert('RGB').resize((480, 270), Image.LANCZOS); bio = io.BytesIO(); im.save(bio, 'JPEG', quality=80); bio.seek(0); p = d.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT; p.add_run().add_picture(bio, width=Cm(3.2))
    keep(t); gap(6, True)

def banner(name, who, sl, mins):
    s = doc.add_section(); s.header.is_linked_to_previous = False; h = s.header.paragraphs[0]; h.text = ''; run(h, 'ГОВОРИТ ' + who.upper(), b=True, c=COL[who], z=11); run(h, '   ' + name + ' · слайды ' + sl, c=GREY, z=10)
    t = table(1, [W]); c = t.rows[0].cells[0]; fill(c, COL[who]); p = c.paragraphs[0]; p.paragraph_format.space_before = Pt(8)
    run(p, 'ГОВОРИТ ' + who.upper(), b=True, c='FFFFFF', z=12); p = c.add_paragraph(style='Heading 1'); p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(2); run(p, name, b=True, c='FFFFFF', z=24)
    p = c.add_paragraph(); p.paragraph_format.space_after = Pt(8); run(p, 'Слайды %s · %d минут' % (sl, mins), c='FFFFFF', z=12); gap(10)

# ---------- первая страница ----------
h = s0.header.paragraphs[0]; run(h, '8 шагов решения проблем · сценарий', c=GREY, z=10)
fp = s0.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r = run(fp, '', c=GREY, z=10)
for t_, x in (('begin', None), (None, 'PAGE'), ('end', None)):
    e = OxmlElement('w:fldChar' if t_ else 'w:instrText')
    if t_: e.set(qn('w:fldCharType'), t_)
    else: e.text = x
    r._r.append(e)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2); run(p, '8 шагов решения проблем', b=True, c=NAVY, z=26)
p = doc.add_paragraph(); run(p, 'Сценарий тренинга на двоих, 90 минут онлайн', c=GREY, z=13)
t = table(len(SEC) + 1, [3.2, 8.2, 3.2, 2.8], 'CBD5E1'); head(t.rows[0], 'ГОВОРИТ', 'РАЗДЕЛ', 'СЛАЙДЫ', 'МИНУТ')
for r_, (n, w, sl, m) in zip(t.rows[1:], SEC):
    c = r_.cells; fill(c[0], COL[w]); run(c[0].paragraphs[0], w, b=True, c='FFFFFF', z=13); run(c[1].paragraphs[0], n, b=True, c=NAVY, z=12.5); run(c[2].paragraphs[0], sl); run(c[3].paragraphs[0], str(m))
gap(6); km = sum(x[3] for x in SEC if x[1] == 'Ксения'); dm = sum(x[3] for x in SEC if x[1] == 'Диана')
FRONT = ['Полный маршрут занимает %d минут: у Ксении %d, у Дианы %d.' % (km + dm, km, dm),
 '**Чтобы уложиться в 90 минут,** сократите: «Найди потерю» до 6 ситуаций из 10 (минус 2 минуты), на слайдах 15–16 только суть и «у нас» без исторических примеров (минус 1,5), слайд 35 одной фразой (минус 0,5), слайд 46 пропустить, таблица есть в памятке (минус 1), «Соберите 8 шагов» на слайде 48 пропустить (минус 2). Ролики, кейс и тест не сокращайте.',
 '**Экран показывает Ксения** и переключает все слайды. В разделах Дианы Ксения листает по ходу речи, нажимает ответы и читает чат. В разделах Ксении чат читает Диана.',
 '**Как читать сценарий.** Цвет показывает, кто говорит: синий Ксения, бирюзовый Диана. Имя повторяется вверху каждой страницы. Справа в плашке стоит картинка слайда. Обычный текст произносите, *\\[серый курсив в скобках\\]* обозначает действие, а оранжевым выделены вопросы группе.',
 '**Ответы.** Каждое упражнение начинается с новой страницы. В таблице слева то, что вы видите на экране, справа на цветном фоне правильный ответ. Нажимайте вариант, за который большинство, даже если он неверный: упражнение само покажет правильный.',
 '**Управление.** F разворачивает на весь экран, → и пробел ведут вперёд, ← назад, T открывает оглавление. Из упражнений вперёд ведёт кнопка › внизу справа. Ролики запускаются кнопкой «Смотреть ролик» (слайды 22, 30 и 33), в видеосвязи включите передачу звука компьютера.',
 '**Перед началом** обновите страницу клавишей F5, пройдите все упражнения и ролики, проверьте звук у участников. Приготовьте для рассылки памятку и пример отчёта А3.']
for x in FRONT: para(x)

# ---------- разделы ----------
md = open(os.path.join(H, 'scenarij.md'), encoding='utf-8').read(); assert '—' not in md
parts = re.split(r'^# (.+)$', md, flags=re.M)[1:]; k = 0; used = []; FIRST = {x[2].split('–')[0] for x in SEC}
for name, body in zip(parts[::2], parts[1::2]):
    if name.startswith('Если'):
        s = doc.add_section(); s.header.is_linked_to_previous = False; run(s.header.paragraphs[0], 'Если что-то пошло не так', c=GREY, z=10)
        p = doc.add_paragraph(style='Heading 1'); run(p, name, b=True, c=NAVY, z=20)
        rows = [[c.strip() for c in l.strip('|').split('|')] for l in body.strip().split('\n') if l.startswith('|') and '---' not in l]
        t = table(len(rows), [6.4, 11], 'CBD5E1'); head(t.rows[0], *[x.upper() for x in rows[0]])
        for r_, x in zip(t.rows[1:], rows[1:]): run(r_.cells[0].paragraphs[0], x[0], b=True, c=NAVY); run(r_.cells[1].paragraphs[0], x[1])
        continue
    n, who, sl, mins = SEC[k]; k += 1; banner(n, who, sl, mins)
    for m in re.finditer(r'::: \{custom-style="(\w+)"\}\nСЛАЙД (\d+) · (.+?) · ([\d,]+ (?:мин|секунд))\n:::\n(.*?)(?=\n:::|\Z)', body, re.S):
        exr = m.group(1) == 'Exercise'; used.append(int(m.group(2)))
        if exr and m.group(2) != '48': doc.add_paragraph().add_run().add_break(__import__('docx').enum.text.WD_BREAK.PAGE); doc.paragraphs[-1].paragraph_format.space_after = Pt(0); doc.paragraphs[-1].paragraph_format.line_spacing = Pt(1)
        if m.group(2) not in FIRST and not (exr and m.group(2) != '48'): gap(9)
        plaque(m.group(2), re.sub(r'^(Упражнение|Практика) ', '', m.group(3)), m.group(4), who, exr)
        ps = [x.strip() for x in m.group(5).split('\n\n') if x.strip()]; tk = [x for x in ps if x.startswith('@@')]; ps = [x for x in ps if not x.startswith('@@')]
        for x in ps:
            para(x)
            if tk and x.startswith('*\\['): block(tk.pop()[2:])
        assert not tk, m.group(2)
assert used == list(range(1, 54)), used
doc.save(os.path.join(H, '..', 'Сценарий_тренинга_8_шагов.docx')); print('готово, слайдов', len(used), '| Ксения', km, 'Диана', dm)
