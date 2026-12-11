# -*- coding: utf-8 -*-
"""Собирает Тренинг_КРД.html: движок из шаблона (deck_engine_*.html), слайды из slides.html."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, '..', 'Тренинг_КРД.html')
rd = lambda n: open(os.path.join(H, n), encoding='utf-8').read()
head = rd('deck_engine_head.html').replace('</style>', rd('deck_extra.css') + '\n</style>')
html = head + '\n<body>\n<div id="stage">\n' + rd('slides.html') + '\n</div>\n' + rd('deck_engine_tail.html')
open(OUT, 'w', encoding='utf-8').write(html)
print('Готово:', os.path.abspath(OUT), html.count('<section'), 'слайдов')
