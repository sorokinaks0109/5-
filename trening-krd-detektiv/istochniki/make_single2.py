"""deck2.html + assets -> ../Следствие_по_КРД_v2.html (один файл). Вставляет все assets/* как base64."""
import os, base64, re
H = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(H, 'deck2.html'), encoding='utf-8').read()
MIME = {'.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.mp4': 'video/mp4', '.webp': 'image/webp'}
def rep(m):
    name = m.group(1); p = os.path.join(H, 'assets', name)
    if not os.path.exists(p): raise SystemExit('нет файла assets/' + name)
    return 'data:%s;base64,%s' % (MIME[os.path.splitext(name)[1].lower()], base64.b64encode(open(p, 'rb').read()).decode())
s = re.sub(r'assets/([\w.\-/]+)', rep, s)
out = os.path.join(H, '..', 'Следствие_по_КРД_v2.html')
open(out, 'w', encoding='utf-8').write(s)
print(os.path.abspath(out), len(s) // 1024, 'КБ')
