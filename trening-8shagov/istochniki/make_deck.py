# -*- coding: utf-8 -*-
"""Собирает «Тренинг_8_шагов.html»: движок (deck_engine_*.html), стиль ГПН (gpn.css), слайды (slides.html), QR (qrcode.js, MIT)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, '..', 'Тренинг_8_шагов.html')
rd = lambda n: open(os.path.join(H, n), encoding='utf-8').read()
head = rd('deck_engine_head.html').replace('</style>', rd('gpn.css') + '\n</style>')
tail = rd('deck_engine_tail.html').replace('</body>', '<script src="nastroiki.js"></script>\n<script>/* qrcode-generator 1.4.4, (c) Kazuhiko Arase, MIT */\n'
       + rd('qrcode.js') + '\n</script>\n<script>\n' + rd('qr_render.js') + '\n</script>\n</body>')
html = head + '\n<body>\n<div id="stage">\n' + rd('slides.html') + '\n</div>\n' + tail
# Ролики вшиваем прямо в HTML (base64): тренинг открывается одним файлом, видео играет в Chrome/Edge/Яндекс Браузере.
import base64, re
vids = re.findall(r'data-video="([^"]+)"', html)
box = ''
for name in vids:
    f = os.path.join(H, '..', 'slaidy', 'video', name + '.mp4')
    if os.path.exists(f):
        box += '<script type="text/plain" id="vd-%s">%s</script>\n' % (name, base64.b64encode(open(f, 'rb').read()).decode())
    else:
        print('нет ролика:', f)
html = html.replace('</body>', box + '</body>', 1)
open(OUT, 'w', encoding='utf-8').write(html)
print('Готово:', os.path.abspath(OUT), html.count('<section'), 'слайдов,', len(vids), 'ролика,', round(len(html)/2**20, 1), 'МБ')
