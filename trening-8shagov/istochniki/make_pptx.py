"""PowerPoint-версия тренинга «8 шагов» без интерактивных тренажёров.

1) Берёт собранный ../Тренинг_8_шагов.html, слайды-упражнения заменяет статичными слайдами с заданием.
2) Снимает каждый слайд браузером (все элементы раскрыты) в PNG.
3) Складывает PNG в ../Тренинг_8_шагов.pptx (16:9, каждый слайд — картинка во весь экран).
Запуск: python3 make_pptx.py
"""
import os, re, subprocess, sys, html, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import data as d
ROOT = os.path.dirname(H)
src = open(os.path.join(ROOT, 'Тренинг_8_шагов.html'), encoding='utf-8').read()
logo = re.search(r'<img class="logo"[^>]*>', src).group(0)
e = html.escape

def hd(title, tag):
    return f'<div class="hd"><h2>{e(title)}</h2><span class="tag">{e(tag)}</span>{logo}</div>'

def cards(items, cols, size=20):
    return (f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:12px">' +
            ''.join(f'<div class="card" style="font-size:{size}px;padding:14px 18px;line-height:1.3">{e(t)}</div>' for t in items) + '</div>')

def chips(items, color='#00478D', size=19):
    return '<div style="display:flex;flex-wrap:wrap;gap:8px">' + ''.join(
        f'<span style="background:{color};color:#fff;border-radius:20px;padding:7px 16px;font-size:{size}px">{e(t)}</span>' for t in items) + '</div>'

def task(t):
    return f'<div class="card" style="border-left:8px solid #3E8E41;background:#EEF7EE;font-size:22px;padding:14px 22px"><b>Задание.</b> {e(t)}</div>'

STATIC = {}
STATIC['Упражнение: найди потерю'] = (hd('Упражнение: найди потерю', 'групповое задание'),
    task('Прочитайте ситуацию и определите, какая из 8 потерь в ней видна. Ответ: номер потери в чат.') +
    chips([f'{k} {b["t"]}' for k, b in enumerate(d.POTERI['bins'], 1)]) +
    cards([i['t'] for i in d.POTERI['items']], 2, 19))
STATIC['Упражнение: 5W1H'] = (hd('Упражнение: формулируем проблему по 5W1H', 'групповое задание'),
    task(d.W5H1['context']['text']) +
    chips([b['t'] + ' ' + b['d'] for b in d.W5H1['bins']]) +
    cards([i['t'] for i in d.W5H1['items']], 2, 20))
STATIC['Упражнение: диаграмма Исикавы'] = (hd('Упражнение: диаграмма Исикавы', 'групповое задание'),
    task(f'Проблема: «{d.FISH["problem"]}». Разложите возможные причины по костям 6М. Какие карточки причинами не являются?') +
    chips([c['t'] + ': ' + c['d'] for c in d.FISH['cats']]) +
    cards([c['t'] for c in d.FISH['cards']], 2, 18))
STATIC['Упражнение: матрица 2×2'] = (hd('Упражнение: матрица 2×2', 'групповое задание'),
    task('Оцените каждое мероприятие по двум осям: эффект и ресурсы на внедрение. В какой квадрант оно попадает?') +
    chips([q['name'] + ' (' + q['hint'] + ')' for q in d.MATRIX['quads']], '#3E8E41') +
    cards([i['t'] for i in d.MATRIX['items']], 2, 19))
order = [s['t'] for s in d.ORDER['steps']]
mixed = [order[i] for i in (4, 0, 6, 2, 7, 1, 5, 3)]
STATIC['Упражнение: соберите 8 шагов'] = (hd('Упражнение: соберите 8 шагов', 'групповое задание'),
    task('Шаги метода перепутались. Расставьте их по порядку.') + cards(mixed, 2, 24))
STATIC['Итоговый тест'] = (hd('Итоговый тест', '8 вопросов'),
    task('Отвечаем на вопросы по всему тренингу.') +
    cards([f'{k}. {q["q"]}' for k, q in enumerate(d.TEST['questions'], 1)], 2, 19))

out = src
for title, (head, body) in STATIC.items():
    m = re.search(r'<section class="slide" data-title="%s" data-ex="1">.*?</section>' % re.escape(title), out, re.S)
    assert m, title
    out = out[:m.start()] + (f'<section class="slide" data-title="{e(title)}">{head}'
                             f'<div class="body" style="gap:14px;padding-top:20px;justify-content:flex-start">{body}</div></section>') + out[m.end():]
out = out.replace('</head>', '<style>#bar{display:none!important}</style></head>', 1)
tmpdir = tempfile.mkdtemp(prefix='pptx8_')
page = os.path.join(tmpdir, 'deck.html'); open(page, 'w', encoding='utf-8').write(out)
n = len(re.findall(r'<section class="slide', out))

js = os.path.join(tmpdir, 'shot.js')
open(js, 'w').write(r'''
const { chromium } = require('playwright');
(async () => {
  const [file, dir, n] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: {width:1600, height:900}, deviceScaleFactor: 1.2 });
  for (let k = 1; k <= +n; k++) {
    await p.goto('file://' + file + '?r=' + k + '#' + k); await p.waitForTimeout(400);
    await p.evaluate(() => { const s = document.querySelector('.slide.active');
      s.querySelectorAll('.f').forEach(f => f.classList.add('on'));
      s.querySelectorAll('.a,.pop').forEach(a => { a.style.animation = 'none'; a.style.opacity = 1; a.style.transform = 'none'; });
      s.querySelectorAll('path[stroke-dasharray]').forEach(x => x.style.strokeDashoffset = 0); });
    await p.waitForTimeout(900);
    const st = await p.$('#stage');
    await st.screenshot({ path: dir + '/s' + String(k).padStart(2, '0') + '.png' });
  }
  await b.close();
})();''')
subprocess.run(['node', js, page, tmpdir, str(n)], check=True)

from PIL import Image
from pptx import Presentation
from pptx.util import Emu
prs = Presentation(); prs.slide_width = Emu(12192000); prs.slide_height = Emu(6858000)
blank = prs.slide_layouts[6]
for k in range(1, n + 1):
    s = prs.slides.add_slide(blank)
    jpg = os.path.join(tmpdir, f's{k:02d}.jpg')
    Image.open(os.path.join(tmpdir, f's{k:02d}.png')).convert('RGB').save(jpg, quality=88)
    s.shapes.add_picture(jpg, 0, 0, prs.slide_width, prs.slide_height)
OUT = os.path.join(ROOT, 'Тренинг_8_шагов.pptx')
prs.save(OUT)
print('Готово:', OUT, n, 'слайдов', os.path.getsize(OUT) // 1024, 'КБ; кадры в', tmpdir)
