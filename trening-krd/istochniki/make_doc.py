# -*- coding: utf-8 -*-
"""Собирает сценарий .docx: scenarij.md + ответы из data.py. Оформление берётся из reference.docx."""
import os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from data import SORT, NUZHNA, FISH, WHY, OSHIBKI, PICK, RACE
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, '..', 'Сценарий_онлайн-тренинга_КРД.docx')
clean = lambda t: re.sub(r'<[^>]+>', '', t).replace('|', '/')
L = ['', '# Ответы к упражнениям', '',
     'Для тренера. Порядок карточек и вариантов в упражнениях перемешивается, поэтому ищите карточку по тексту.', '']
L += ['## Слайд 12 · Коррекция или КРД?', '']
B = {b['k']: b['t'] for b in SORT['bins']}
for c in SORT['cases']:
    L += [f'**{c["tag"]}.** {c["nc"]} Причина: {c["cause"]}', '', '| Мероприятие | Ответ | Почему |', '|---|---|---|']
    L += [f'| {clean(i["t"])} | {B[i["a"]]} | {clean(i["e"])} |' for i in SORT['items'] if i['c'] == c['id']] + ['']
L += ['## Слайд 14 · Нужна ли коррекция? Нужно ли КРД?', '']
for k, q in enumerate(NUZHNA['questions'], 1):
    L += [f'{k}. {q["q"]} **Ответ: {q["opts"][q["a"]]}.** {q["why"]}']
L += ['', '## Слайд 20 · Рыбья кость', '', f'Проблема: {FISH["problem"]}.', '', '| Кость | Причины |', '|---|---|']
for c in FISH['cats'] + [{'k': 'none', 't': 'Не причина'}]:
    L += [f'| {c["t"]} | ' + '; '.join(x['t'] for x in FISH['cards'] if x['a'] == c['k']) + ' |']
L += ['', 'Главная причина: «В порядке ввода оборудования в эксплуатацию нет шага „проверить, есть ли инструкция по ОТ“».', '']
L += ['## Слайд 23 · Дойди до корня', '']
for k, c in enumerate(WHY['cases'], 1):
    L += [f'**Кейс {k}. {c["title"]}.** {c["problem"]}', '']
    for j, s in enumerate(c['steps'], 1):
        L += [f'{j}. {s["q"]} {next(o["t"] for o in s["opts"] if o.get("ok"))}.']
    L += ['', f'Корень: {c["root"]}.', '', f'**КРД:** {next(o["t"] for o in c["krd"] if o.get("ok"))}', '', 'Остальные варианты КРД:', '']
    L += [f'- {o["t"]}: {o["why"]}' for o in c['krd'] if not o.get('ok')] + ['']
L += ['## Слайд 30 · Ох уж эти формулировки', '', '| Колонка | Мероприятия |', '|---|---|']
for c in OSHIBKI['cols']:
    L += [f'| {c["name"]} | ' + '; '.join(x['t'] for x in OSHIBKI['items'] if x['c'] == c['id']) + ' |']
L += ['', '## Слайд 33 · Выбери лучшее КРД', '']
for k, c in enumerate(PICK['cases'], 1):
    ok = next(o for o in c['opts'] if o.get('ok'))
    L += [f'**Случай {k}. {c["tag"]}.** {c["nc"]} Причина: {c["cause"]}', '', f'Правильное КРД: {ok["t"]}', '']
    L += [f'- {o["t"]}: {o["lab"]}. {o["why"]}' for o in c['opts'] if not o.get('ok')] + ['']
L += ['## Слайд 36 · Испытание джедая', '']
for k, q in enumerate(RACE['questions'], 1):
    L += [f'{k}. {q["q"]} **{q["opts"][q["a"]]}.** {q["why"]}']
md = open(os.path.join(H, 'scenarij.md'), encoding='utf-8').read() + '\n'.join(L) + '\n'
tmp = os.path.join(H, '_scenarij_full.md'); open(tmp, 'w', encoding='utf-8').write(md)
subprocess.run(['pandoc', tmp, '-f', 'markdown', '-o', OUT, '--reference-doc', os.path.join(H, 'reference.docx')], check=True)
print('Готово:', os.path.abspath(OUT))
