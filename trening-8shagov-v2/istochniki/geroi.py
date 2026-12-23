"""Герои кейса «Центральный склад»: сцена знакомства и окно А3."""
import os
import praktika as N
H = os.path.dirname(os.path.abspath(__file__))


def znakomstvo(hdr, c):
    return N.prk(hdr, c, 'znk', 'Кейс: центральный склад', '03 · Кейс тренинга', 'Знакомьтесь: центральный склад и его команда', '')


def okno(slide, blok='', scena='', text='Внести в А3', znak='А3', knopka=True):
    """Добавляет на готовый слайд кнопку и окно: лист А3 (blok) или сцену с командой (scena)."""
    kn = '<button class="a3b"><i>%s</i>%s</button>' % (znak, text) if knopka else ''
    w = '<div class="a3w scw" data-s="%s"></div>' % scena if scena else '<div class="a3w" data-b="%s"></div>' % blok
    return slide.replace('</section>', kn + w + '</section>')


def primenit(SL, hdr, c):
    """Ставит героев и окна на слайды кейса."""
    T = {'Упражнение: 5W1H': '1', 'Шаг 2 на кейсе: хронометраж': '2', 'Шаг 3: 5 почему': '3', 'Упражнение: матрица 2×2': '4,5', 'Шаг 6: план мероприятий': '6',
         'Шаг 7: реализация и мониторинг': '7', 'Шаг 8: стандартизация': '8', 'Формат А3': '9'}
    n = 0
    for k, h in enumerate(SL):
        t = h.split('data-title="', 1)[1].split('"', 1)[0]
        if t == 'Кейс: центральный склад':
            SL[k] = znakomstvo(hdr, c)
        if t == 'Шаг 4: мозговой штурм':
            h = SL[k] = okno(h, scena='shturm', text='Как это было у команды', znak='▶')
        if t == 'Шаг 2 на кейсе: хронометраж':
            a = '<div class="card f pad kpi hl"><div class="big">70%</div>'
            assert a in h
            h = h.replace(a, '<div class="card f pad kpi hl tmr"><img src="img/g_kladovshchik_cut.webp" alt=""><div class="rq">Груз приняли за полдня. А бумаги всё ждём!</div><div class="big">70%</div>')
        if t in T:
            h = SL[k] = okno(h, T[t], text='Наш лист А3' if T[t] == '9' else 'Внести в А3')
            n += 1
        if T.get(t) == '7':
            assert '<section class="slide "' in h
            SL[k] = okno(h, scena='tri', knopka=False).replace('<section class="slide "', '<section class="slide " id="sh7"', 1)
    assert n == len(T), n

CSS = open(os.path.join(H, 'geroi.css'), encoding='utf-8').read()
GI = sorted(f[2:-5] for f in os.listdir(os.path.join(H, 'img')) if f.startswith('g_'))
JS = 'window.KG={%s};\n' % ','.join("%s:'img/g_%s.webp'" % (n, n) for n in GI) + open(os.path.join(H, 'geroi.js'), encoding='utf-8').read()
