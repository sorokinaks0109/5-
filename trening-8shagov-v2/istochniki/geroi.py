"""Герои кейса «Центральный склад»: сцена знакомства и окно А3."""
import os
import praktika as N
H = os.path.dirname(os.path.abspath(__file__))


def znakomstvo(hdr, c):
    return N.prk(hdr, c, 'znk', 'Кейс: центральный склад', '03 · Кейс тренинга', 'Знакомьтесь: центральный склад и его команда', '')


def knopka(slide, blok):
    """Добавляет на готовый слайд кнопку «Внести в А3» и окно с листом."""
    return slide.replace('</section>', '<button class="a3b" data-b="%d"><i>А3</i>Внести в А3</button><div class="a3w" data-b="%d"></div></section>' % (blok, blok))


CSS = open(os.path.join(H, 'geroi.css'), encoding='utf-8').read()
GI = sorted(f[2:-5] for f in os.listdir(os.path.join(H, 'img')) if f.startswith('g_'))
JS = 'window.KG={%s};\n' % ','.join("%s:'img/g_%s.webp'" % (n, n) for n in GI) + open(os.path.join(H, 'geroi.js'), encoding='utf-8').read()
