"""proba.html + assets -> ../Следствие_по_КРД_проба.html (один файл)"""
import os, base64
H = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(H, 'proba.html'), encoding='utf-8').read()
def uri(name, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(os.path.join(H, 'assets', name), 'rb').read()).decode())
for n in ('ptmono-cyr.woff2', 'ptmono-lat.woff2'):
    s = s.replace('url(assets/%s)' % n, 'url(%s)' % uri(n, 'font/woff2'))
s = s.replace('src="assets/logo.svg"', 'src="%s"' % uri('logo.svg', 'image/svg+xml'))
assert 'assets/' not in s
out = os.path.join(H, '..', 'Следствие_по_КРД_проба.html')
open(out, 'w', encoding='utf-8').write(s)
print(os.path.abspath(out), len(s) // 1024, 'КБ')
