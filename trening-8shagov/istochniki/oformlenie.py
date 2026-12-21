"""Новое оформление по образцу тренинга КРД: обложки разделов, рубрика над заголовком, новый титул.
Запускается один раз: python3 oformlenie.py  (стили — tema.css, подключает make_single.py)"""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, 'slides.html')
s = open(P, encoding='utf-8').read()
assert 'class="slide cover"' not in s, 'уже применено'

# ---------- обложки разделов: (перед слайдом с таким заголовком, номер, название, пункты, картинка)
COVERS = [
    ('История: хронология', 1, 'Что такое проблема', ['откуда взялся метод', 'проблема = возможность', 'путь проблемы и стенд визуального управления']),
    ('Потери: откуда взялись', 2, 'Где прячутся проблемы', ['ценность и 8 видов потерь', '5С: сделать потери видимыми', 'практика: найди потерю на складе']),
    ('8 шагов: обзор', 3, '8 шагов: проблема и данные', ['весь путь на одном примере', 'шаг 1: формулировка, 5W1H', 'шаг 2: хронометраж и цель по SMART']),
    ('Шаг 3: корни проблемы', 4, 'Корневые причины', ['диаграмма Исикавы', '5 почему', 'какие причины устранять первыми']),
    ('Шаг 4: мозговой штурм', 5, 'От решения к стандарту', ['мозговой штурм и матрица 2×2', 'план, мониторинг, возврат к шагу 2', 'СОП и отчёт А3']),
    ('Упражнение: соберите 8 шагов', 6, 'Проверим себя', ['соберите 8 шагов и тест', '8 шагов и цикл PDCA', 'главное и чек-лист после']),
]
def cover(n, title, items):
    li = ''.join(f'<li>{x}</li>' for x in items)
    return (f'<!-- 0 -->\n<section class="slide cover" data-title="Раздел {n}: {title}">\n'
            f'  <div class="cv-panel"><span class="cv-pill a">Раздел {n}</span><h2 class="a" style="--d:.15s">{title}</h2><ul class="a" style="--d:.3s">{li}</ul><div class="cv-num">0{n}</div></div>\n'
            f'  <div class="cv-pic"><div class="picbox a" data-img="obl-{n}" style="--d:.25s"></div></div>\n'
            f'</section>\n\n')
for t, n, title, items in COVERS:
    key = f'<section class="slide" data-title="{t}"'
    if key not in s:
        key = f'<section class="slide" data-title="{t}" '
    i = s.index(key)
    i = s.rindex('<!-- ', 0, i)
    s = s[:i] + cover(n, title, items) + s[i:]

# ---------- титул
a = s.index('<section class="slide titlebg"'); b = s.index('</section>', a) + len('</section>')
s = s[:a] + '''<section class="slide titlebg" data-title="Титул">
  <div class="tl-left">
    <img src="slaidy/logo.svg" alt="Газпром нефть" class="tl-logo a">
    <div class="tl-co a">ООО «Газпромнефть-Снабжение» · операционная эффективность</div>
    <h1 class="a" style="--d:.15s">8 шагов решения проблем:<br><span>инструменты бережливого производства</span></h1>
    <div class="tl-sub a" style="--d:.3s">Потери · 5С · 5W1H · диаграмма Исикавы · матрица 2×2 · СОП</div>
    <div class="tl-who a" style="--d:.45s">Тренеры: <b>Диана Овчаренко</b>, <b>Ксения Сорокина</b></div>
  </div>
  <div class="tl-right"><div class="picbox a" data-img="obl-titul" style="--d:.3s"></div></div>
</section>''' + s[b:]

# ---------- рубрика над заголовком: «NN · раздел» или «NN · Шаг N»
parts = re.split(r'(<section class="slide[^"]*"[^>]*>)', s)
sec_n, sec_name = 0, 'Введение'
out = [parts[0]]
for k in range(1, len(parts), 2):
    tag, body = parts[k], parts[k + 1]
    m = re.search(r'data-title="Раздел (\d): ([^"]+)"', tag)
    if m:
        sec_n, sec_name = int(m.group(1)), m.group(2)
    def hd(mm):
        badge, h2a, title = mm.group(1), mm.group(2), mm.group(3)
        kick = (badge.capitalize() if badge else sec_name)
        kick = (f'{sec_n:02d} · ' if sec_n else '') + kick
        return f'<div class="hd"><div class="tt"><span class="kick">{kick}</span><h2>{title}</h2></div>'
    body = re.sub(r'<div class="hd">(?:<span class="stepbadge">([^<]*)</span>)?<h2([^>]*)>(.*?)</h2>', hd, body)
    out += [tag, body]
s = ''.join(out)

# перенумеровать комментарии
k = [0]
def rn(m):
    k[0] += 1; return f'<!-- {k[0]} -->\n'
s = re.sub(r'<!-- \d+ -->\n', rn, s)
open(P, 'w', encoding='utf-8').write(s)
print('слайдов:', s.count('<section class="slide'), 'рубрик:', s.count('class="kick"'))
