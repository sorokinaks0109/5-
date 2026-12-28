# -*- coding: utf-8 -*-
"""scenarij.md -> ../Сценарий_тренинга_ИСМ_новый.docx с цветными плашками.
Оформление общее со сценарием КРД, образец лежит там же."""
import os, re, subprocess, zipfile, shutil
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, '..', 'Сценарий_тренинга_ИСМ_новый.docx')
REF = os.path.join(H, '..', '..', '..', 'trening-krd-svet', 'istochniki', 'reference.docx')
subprocess.run(['pandoc', os.path.join(H, 'scenarij.md'), '-f', 'markdown', '-o', OUT, '--reference-doc', REF], check=True)
STY = {'Slide': ('DCEBFA', '0B5CAD', '26'), 'Exercise': ('FFE9DB', 'C2561A', '24'), 'Answers': ('E3F4EA', '1B6B45', None)}
z = zipfile.ZipFile(OUT); files = {n: z.read(n) for n in z.namelist()}; z.close()
st = files['word/styles.xml'].decode('utf-8')
for name, (fill, color, size) in STY.items():
    m = re.search(r'<w:style [^>]*w:styleId="%s"[^>]*>.*?</w:style>' % name, st, re.S)
    assert m, name
    blk = m.group(0)
    ppr = '<w:pPr>' + ('<w:keepNext/>' if size else '') + \
          f'<w:pBdr><w:left w:val="single" w:sz="24" w:space="6" w:color="{color}"/></w:pBdr>' \
          f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/><w:spacing w:before="{"240" if size else "0"}" w:after="{"120" if size else "60"}"/></w:pPr>'
    rpr = '<w:rPr>' + ('<w:b/>' if size else '') + '<w:color w:val="' + color + '"/>' + (('<w:sz w:val="%s"/>' % size) if size else '') + '</w:rPr>'
    blk2 = re.sub(r'<w:pPr>.*?</w:pPr>|<w:pPr/>', '', blk, flags=re.S)
    blk2 = re.sub(r'<w:rPr>.*?</w:rPr>|<w:rPr/>', '', blk2, flags=re.S)
    st = st.replace(blk, blk2.replace('</w:style>', ppr + rpr + '</w:style>'))
files['word/styles.xml'] = st.encode('utf-8')
# заголовок зелёного блока не отрывается от ответов
dx = files['word/document.xml'].decode('utf-8')
dx = re.sub(r'(<w:pPr><w:pStyle w:val="Answers" ?/>)(</w:pPr><w:r>(?:<w:rPr>.*?</w:rPr>)?<w:t[^>]*>[А-ЯЁ ]+</w:t></w:r></w:p>)', r'\1<w:keepNext/>\2', dx)
files['word/document.xml'] = dx.encode('utf-8')
tmp = OUT + '.tmp'
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, d in files.items(): z.writestr(n, d)
shutil.move(tmp, OUT)
print('Готово:', os.path.abspath(OUT))
