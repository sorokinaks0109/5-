"""Новые практики для «8 шагов»: потери с примерами из проектов, 5С «Найди строп», СОП «Один ящик»."""
import os
H = os.path.dirname(os.path.abspath(__file__))
KI = sorted(f[2:-5] for f in os.listdir(os.path.join(H, 'img')) if f.startswith('k_'))


def prk(hdr, crumbs, sid, title, k, h, body):
    return ('<section class="slide prk" id="%s" data-title="%s">%s<div class="ttl ex"><div class="k">%s</div><h2>%s</h2></div><div class="pb">%s</div></section>'
            % (sid, title, hdr(crumbs), k, h, body))


def poteri(hdr, c):
    return prk(hdr, c, 'pot', 'Упражнение: найди потерю', 'Практика · номер потери в чат', 'Найди потерю', '')


def kont(hdr, c):
    return prk(hdr, c, 'kon', 'Упражнение 5С: найди строп', 'Практика · 5С', 'Найди строп', '')


def yashik(hdr, c):
    return prk(hdr, c, 'ysh', 'Упражнение СОП: один ящик', 'Практика · возьмите лист и ручку', 'Один ящик, две попытки', '')



def pochemu(hdr, c):
    return prk(hdr, c, 'pch', 'Шаг 3: 5 почему', '04 · Шаг 3 · кейс', '5 почему: от проблемы к корню', '')



def svetofor(hdr, c):
    return prk(hdr, c, 'svt', 'Шаг 3: приоритизация причин', '04 · Шаг 3 · кейс', 'Какую причину устранять первой', '')


CSS = open(os.path.join(H, 'praktika.css'), encoding='utf-8').read()
JS = 'window.KI={%s};\n' % ','.join("%s:'img/k_%s.webp'" % (n, n) for n in KI) + open(os.path.join(H, 'praktika.js'), encoding='utf-8').read()
