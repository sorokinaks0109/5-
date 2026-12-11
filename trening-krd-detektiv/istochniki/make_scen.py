# -*- coding: utf-8 -*-
"""scenarij.md -> ../Сценарий_Следствие_по_КРД.docx с цветными плашками"""
import os, re, subprocess, zipfile, shutil
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, '..', 'Сценарий_Следствие_по_КРД.docx')
subprocess.run(['pandoc', os.path.join(H, 'scenarij.md'), '-f', 'markdown', '-o', OUT, '--reference-doc', os.path.join(H, 'reference.docx')], check=True)
STY = {'Slide': ('CFE2F3', '003196', '28'), 'Exercise': ('FCE4D6', 'C55A11', '24'), 'Answers': ('E2F0D9', '1E5E20', None)}
z = zipfile.ZipFile(OUT); files = {n: z.read(n) for n in z.namelist()}; z.close()
st = files['word/styles.xml'].decode('utf-8')
for name, (fill, color, size) in STY.items():
    m = re.search(r'<w:style [^>]*w:styleId="%s"[^>]*>.*?</w:style>' % name, st, re.S)
    assert m, name
    blk = m.group(0)
    ppr = f'<w:pPr><w:shd w:val="clear" w:color="auto" w:fill="{fill}"/><w:spacing w:before="{"240" if size else "0"}" w:after="{"120" if size else "60"}"/>' \
          f'<w:pBdr><w:left w:val="single" w:sz="24" w:space="6" w:color="{color}"/></w:pBdr></w:pPr>'
    rpr = '<w:rPr>' + ('<w:b/>' if size else '') + '<w:color w:val="' + color + '"/>' + (('<w:sz w:val="%s"/>' % size) if size else '') + '</w:rPr>'
    blk2 = re.sub(r'<w:pPr>.*?</w:pPr>|<w:pPr/>', '', blk, flags=re.S)
    blk2 = re.sub(r'<w:rPr>.*?</w:rPr>|<w:rPr/>', '', blk2, flags=re.S)
    st = st.replace(blk, blk2.replace('</w:style>', ppr + rpr + '</w:style>'))
files['word/styles.xml'] = st.encode('utf-8')
tmp = OUT + '.tmp'
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, d in files.items(): z.writestr(n, d)
shutil.move(tmp, OUT)
print('Готово:', os.path.abspath(OUT))
