"""Собирает тренинг ИСМ в один HTML-файл: презентация, упражнения и картинки внутри.

Запуск: python3 make_single.py  ->  ../Тренинг_ИСМ.html
Картинки-заглушки на слайдах: <div class="picbox" data-img="ИМЯ"></div>, файл kartinki/ИМЯ.jpg
"""
import base64, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'Тренинг_ИСМ.html')

s = open(os.path.join(HERE, 'prezentaciya.html'), encoding='utf-8').read()

def data_uri(path):
    ext = os.path.splitext(path)[1].lower().lstrip('.')
    mime = {'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'png': 'image/png', 'webp': 'image/webp', 'svg': 'image/svg+xml'}[ext]
    return f'data:{mime};base64,' + base64.b64encode(open(path, 'rb').read()).decode()

# 1. картинки из папки slaidy
def img(m):
    return f'src="{data_uri(os.path.join(HERE, m.group(1)))}"'
s = re.sub(r'src="(slaidy/[^"]+)"', img, s)

# 2. картинки-заглушки из папки kartinki
missing, used = [], 0
def pic(m):
    global used
    name = m.group(2)
    for ext in ('jpg', 'png', 'webp'):
        p = os.path.join(ROOT, 'kartinki', f'{name}.{ext}')
        if os.path.exists(p):
            used += 1
            return f'{m.group(1)}><img src="{data_uri(p)}" alt=""></div>'
    missing.append(name)
    return m.group(0)
s = re.sub(r'(<div class="picbox[^"]*"[^>]*?data-img="([a-z0-9-]+)"[^>]*?)\s*></div>', pic, s)

# 3. упражнения: внутрь файла, в режиме embed
ex = {}
for src in re.findall(r'data-src="(uprazhneniya/[^"?]+)\?embed"', s):
    t = open(os.path.join(HERE, src), encoding='utf-8').read()
    t = t.replace("location.search.indexOf('embed')>=0", 'true')
    ex[src] = base64.b64encode(t.encode('utf-8')).decode()
s = re.sub(r'data-src="(uprazhneniya/[^"?]+)\?embed"', r'data-src="\1"', s)
js = 'window.EX={' + ','.join(f'"{k}":"{v}"' for k, v in ex.items()) + '};'
old = "const fr=s.querySelector('iframe[data-src]');if(fr&&!fr.src)fr.src=fr.dataset.src;"
assert s.count(old) == 1
s = s.replace(old, "const fr=s.querySelector('iframe[data-src]');if(fr&&!fr.dataset.ok){fr.dataset.ok=1;"
              "fr.srcdoc=new TextDecoder().decode(Uint8Array.from(atob(window.EX[fr.dataset.src]),c=>c.charCodeAt(0)))}")
s = s.replace('<script>\n(function(){', '<script>' + js + '</script>\n<script>\n(function(){', 1)
assert 'window.EX=' in s

open(OUT, 'w', encoding='utf-8').write(s)
print(f'Готово: {OUT}: {s.count(chr(60)+"section class=")} слайдов, {len(ex)} упражнений, '
      f'{os.path.getsize(OUT)//1024} КБ; картинок вшито: {used}, нет файлов: {", ".join(missing) or "нет"}')
