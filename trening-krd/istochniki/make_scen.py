# -*- coding: utf-8 -*-
"""Сценарий на час: scenarij_chas.md + ответы сразу после упражнений + цветные плашки -> ../Сценарий_КРД_на_час.docx"""
import os, re, subprocess, sys, zipfile, shutil
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from data import SORT, NUZHNA, FISH, WHY, OSHIBKI, PICK, RACE
OUT = os.path.join(H, '..', 'Сценарий_КРД_на_час.docx')
cl = lambda t: re.sub(r'<[^>]+>', '', t).replace('*', '').strip()

def block(lines):
    return '\n::: {custom-style="Answers"}\n' + '\n\n'.join(lines) + '\n:::\n'

A = {}
B = {b['k']: b['t'].upper() for b in SORT['bins']}
L = ['ОТВЕТЫ']
for c in SORT['cases']:
    L.append(f'{c["tag"]}. {cl(c["nc"])} Причина: {cl(c["cause"])}')
    for i in SORT['items']:
        if i['c'] == c['id']:
            L.append(f'• «{cl(i["t"])}»: {B[i["a"]]}. {cl(i["e"])}')
A['12'] = block(L)

L = ['ОТВЕТЫ']
for k, q in enumerate(NUZHNA['questions'], 1):
    L.append(f'{k}. {cl(q["q"])} Ответ: {q["opts"][q["a"]].upper()}. {cl(q["why"])}')
A['14'] = block(L)

L = ['ОТВЕТЫ', f'Голова рыбы: {cl(FISH["problem"])}']
for c in FISH['cats'] + [{'k': 'none', 't': 'Не причина'}]:
    L.append(f'{c["t"].upper()}: ' + '; '.join(cl(x['t']) for x in FISH['cards'] if x['a'] == c['k']) + '.')
A['20'] = block(L)

L = ['ОТВЕТЫ']
for k, c in enumerate(WHY['cases'], 1):
    L.append(f'Кейс {k}{" (если останется время)" if k > 1 else ""}: {c["title"]}. {cl(c["problem"])}')
    for j, s in enumerate(c['steps'], 1):
        L.append(f'{j}. {cl(s["q"])} Верно: «{cl(next(o["t"] for o in s["opts"] if o.get("ok")))}».')
    L.append(f'Корень: {cl(c["root"])}')
    L.append(f'Правильное КРД: «{cl(next(o["t"] for o in c["krd"] if o.get("ok")))}».')
A['23'] = block(L)

L = ['ОТВЕТЫ']
for c in OSHIBKI['cols']:
    L.append(f'{c["name"].upper()}: ' + '; '.join('«' + cl(x['t']) + '»' for x in OSHIBKI['items'] if x['c'] == c['id']) + '.')
A['30'] = block(L)

L = ['ОТВЕТЫ']
for k, c in enumerate(PICK['cases'], 1):
    ok = next(o for o in c['opts'] if o.get('ok'))
    L.append(f'Случай {k}. {c["tag"]}. {cl(c["nc"])}')
    L.append(f'Правильное КРД: «{cl(ok["t"])}».')
    for o in c['opts']:
        if not o.get('ok'):
            L.append(f'• «{cl(o["t"])}»: {cl(o["lab"])}.')
A['33'] = block(L)

L = ['ОТВЕТЫ']
for k, q in enumerate(RACE['questions'], 1):
    L.append(f'{k}. {cl(q["q"])} Ответ: {cl(q["opts"][q["a"]]).upper()}.')
A['36'] = block(L)

md = open(os.path.join(H, 'scenarij_chas.md'), encoding='utf-8').read()
for k, v in A.items():
    assert '{{ANS_' + k + '}}' in md
    md = md.replace('{{ANS_' + k + '}}', v)
tmp = os.path.join(H, '_scen_chas_full.md'); open(tmp, 'w', encoding='utf-8').write(md)
subprocess.run(['pandoc', tmp, '-f', 'markdown', '-o', OUT, '--reference-doc', os.path.join(H, 'reference.docx')], check=True)

# раскраска стилей
STY = {'Slide': ('CFE2F3', '003196', '30'), 'Exercise': ('FCE4D6', 'C55A11', '30'), 'Answers': ('E2F0D9', '1E5E20', None)}
z = zipfile.ZipFile(OUT); files = {n: z.read(n) for n in z.namelist()}; z.close()
st = files['word/styles.xml'].decode('utf-8')
for name, (fill, color, size) in STY.items():
    m = re.search(r'<w:style [^>]*w:styleId="%s"[^>]*>.*?</w:style>' % name, st, re.S)
    assert m, name
    blk = m.group(0)
    ppr = f'<w:pPr><w:shd w:val="clear" w:color="auto" w:fill="{fill}"/><w:spacing w:before="{"240" if size else "0"}" w:after="{"120" if size else "60"}"/>' \
          f'<w:pBdr><w:left w:val="single" w:sz="24" w:space="6" w:color="{color}"/></w:pBdr></w:pPr>'
    szx = ('<w:sz w:val="%s"/>' % size) if size else ''
    bx = '<w:b/>' if size else ''
    rpr = '<w:rPr>' + bx + '<w:color w:val="' + color + '"/>' + szx + '</w:rPr>'
    blk2 = re.sub(r'<w:pPr>.*?</w:pPr>|<w:pPr/>', '', blk, flags=re.S)
    blk2 = re.sub(r'<w:rPr>.*?</w:rPr>|<w:rPr/>', '', blk2, flags=re.S)
    blk2 = blk2.replace('</w:style>', ppr + rpr + '</w:style>')
    st = st.replace(blk, blk2)
files['word/styles.xml'] = st.encode('utf-8')
tmpz = OUT + '.tmp'
with zipfile.ZipFile(tmpz, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, d in files.items(): z.writestr(n, d)
shutil.move(tmpz, OUT)
os.remove(tmp)
print('Готово:', os.path.abspath(OUT))
