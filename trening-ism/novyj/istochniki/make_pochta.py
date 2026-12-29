# -*- coding: utf-8 -*-
"""Две части тренинга для рабочей почты, каждая до 19 МБ.
Запускать после make.py: берёт готовый ../Тренинг_ИСМ_новый.html, убирает чужие ролики и картинки.
Номера слайдов общие, из 54. За последним слайдом первой части стрелка сама открывает вторую:
обе части должны лежать в одной папке под своими названиями."""
import base64, json, os, re
t = open('../Тренинг_ИСМ_новый.html').read()
V = {n: 'data:video/webm;base64,' + base64.b64encode(open(f'../video/{n}.webm', 'rb').read()).decode() for n in ('sistema', 'pdca', 'risk', 'eko', 'poezd')}
F1, F2 = 'Тренинг_ИСМ_часть_1_слайды_1-37.html', 'Тренинг_ИСМ_часть_2_слайды_38-54.html'
assert t.count('const PART=null;') == 1
for name, a, b, keep, other in ((F1, 1, 37, ('sistema', 'pdca', 'risk'), F2), (F2, 38, 54, ('eko', 'poezd'), F1)):
    s = t.replace('const PART=null;', 'const PART=' + json.dumps({'a': a, 'b': b, 'file': other}, ensure_ascii=False) + ';')
    for n, d in V.items():
        assert s.count(d) == 1, n
        if n not in keep: s = s.replace(d, '')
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
