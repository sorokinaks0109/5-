# -*- coding: utf-8 -*-
"""Две части тренинга для рабочей почты, каждая до 19 МБ. Качество роликов не меняется.
Запускать после make.py: берёт готовый ../Тренинг_ИСМ_новый.html, убирает чужие ролики
и не даёт листать за границу части. Номера слайдов остаются общими, из 54."""
import base64, json, os, re
t = open('../Тренинг_ИСМ_новый.html').read()
V = {n: 'data:video/mp4;base64,' + base64.b64encode(open(f'../video/{n}.mp4', 'rb').read()).decode() for n in ('sistema', 'pdca', 'risk', 'eko', 'poezd')}
SHOW = 'function show(k,fast){'
START = "show((+location.hash.slice(1)||1)-1,1);"
assert t.count(SHOW) == 1 and t.count(START) == 1
PL = ("const ZT0=x=>{let e=document.getElementById('zt0');if(!e){e=document.createElement('div');e.id='zt0';"
      "e.style.cssText='position:fixed;left:50%;bottom:9%;transform:translateX(-50%);background:#fff;color:#004596;"
      "font:700 28px Manrope,Arial,sans-serif;padding:20px 36px;border-radius:18px;box-shadow:0 18px 50px #0c2a4588;z-index:999;white-space:nowrap';"
      "document.body.append(e)}e.textContent=x;e.style.display='block';clearTimeout(ZT0.t);ZT0.t=setTimeout(()=>e.style.display='none',4000)};")
for name, a, b, keep, m1, m2 in (
        ('Тренинг_ИСМ_часть_1_слайды_1-29.html', 1, 29, ('sistema', 'pdca'), '', 'Первая часть закончилась. Откройте файл «часть 2»'),
        ('Тренинг_ИСМ_часть_2_слайды_30-54.html', 30, 54, ('risk', 'eko', 'poezd'), 'Предыдущие слайды в файле «часть 1»', 'Это последний слайд')):
    s = t
    for n, d in V.items():
        assert s.count(d) == 1, n
        if n not in keep: s = s.replace(d, '')
    s = s.replace(SHOW, PL + SHOW + f"if(k<{a - 1}){{if(n>=0){{ZT0('{m1}'||'Это первый слайд');return}}k={a - 1}}}if(k>{b - 1}){{if(n>=0){{ZT0('{m2}');return}}k={b - 1}}}")
    # картинки, которые нужны только слайдам другой части, в файл не кладём
    i = s.index('const IM=') + 9; im, e = json.JSONDecoder().raw_decode(s[i:]); rest = s[:i] + s[i + e:]
    q = [m.start() for m in re.finditer('<section', rest)]
    assert len(q) == 54, len(q)
    q.append(rest.index('</section>', q[-1]))
    mine = rest[:q[0]] + rest[q[a - 1]:q[b]] + rest[q[54]:]
    keep_im = {k: v for k, v in im.items() if re.search(r'\b' + k + r'\b', mine)}
    print('картинок', len(keep_im), 'из', len(im))
    s = s[:i] + json.dumps(keep_im) + s[i + e:]
    open('../' + name, 'w').write(s)
    print(name, round(os.path.getsize('../' + name) / 1e6, 1), 'МБ')
