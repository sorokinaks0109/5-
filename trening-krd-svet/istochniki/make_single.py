"""deck.html + fonts/ media/ assets/ -> ../Тренинг_КРД.html (один файл). Отсутствующие картинки assets/ заменяются пустышкой."""
import os, base64, re
H = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(H, 'deck.html'), encoding='utf-8').read()
MIME = {'.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.png': 'image/png', '.mp4': 'video/mp4', '.mp3': 'audio/mpeg', '.webp': 'image/webp'}
miss = []
def rep(m):
    rel = m.group(1); p = os.path.join(H, rel)
    if not os.path.exists(p):
        miss.append(rel); return 'data:image/gif;base64,R0lGODlhAQABAAAAACw='
    return 'data:%s;base64,%s' % (MIME[os.path.splitext(p)[1].lower()], base64.b64encode(open(p, 'rb').read()).decode())
ro = open(os.path.join(H, 'rolik.html'), encoding='utf-8').read()
ro = re.sub(r'((?:fonts|rolik)/[\w.\-]+)', rep, ro)
s = s.replace('src="rolik.html"', 'src="data:text/html;base64,%s"' % base64.b64encode(ro.encode('utf-8')).decode())
s = re.sub(r'((?:fonts|media|assets)/[\w.\-]+)', rep, s)
out = os.path.join(H, '..', 'Тренинг_КРД.html')
open(out, 'w', encoding='utf-8').write(s)
print(os.path.abspath(out), len(s) // 1024, 'КБ', ('нет файлов: ' + ', '.join(sorted(set(miss)))) if miss else '')
