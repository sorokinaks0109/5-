"""deck.html + assets -> ../Следствие_по_КРД.html (один файл)"""
import os, base64
H = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(H, 'deck.html'), encoding='utf-8').read()
def uri(name, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(os.path.join(H, 'assets', name), 'rb').read()).decode())
for n in ('ptmono-cyr.woff2', 'ptmono-lat.woff2'):
    s = s.replace('url(assets/%s)' % n, 'url(%s)' % uri(n, 'font/woff2'))
s = s.replace('src="assets/logo.svg"', 'src="%s"' % uri('logo.svg', 'image/svg+xml'))
MIME = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.mp4': 'video/mp4'}
for n in sorted(os.listdir(os.path.join(H, 'assets'))):
    ext = os.path.splitext(n)[1].lower()
    if ext in MIME and 'src="assets/%s"' % n in s:
        s = s.replace('src="assets/%s"' % n, 'src="%s"' % uri(n, MIME[ext]))
assert 'assets/' not in s
out = os.path.join(H, '..', 'Следствие_по_КРД.html')
open(out, 'w', encoding='utf-8').write(s)
print(os.path.abspath(out), len(s) // 1024, 'КБ')
