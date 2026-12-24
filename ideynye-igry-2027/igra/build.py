"""Собирает игру в один файл: python3 build.py"""
import base64,io,json,re,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));I=H+'/../istochniki/img/';js=open(H+'/game.js',encoding='utf-8').read();css=open(H+'/style.css',encoding='utf-8').read()
b=lambda d,t:f'data:{t};base64,'+base64.b64encode(d).decode()
IMG={}
def add(n,f,w):
    im=Image.open(f)
    if n=='evrika': bg=Image.new('RGB',im.size,'#F7DCC4');bg.paste(im,(0,0),im.convert('RGBA'));im=bg
    im=im.convert('RGB');w=min(w,im.width);im=im.resize((w,w*im.height//im.width),Image.LANCZOS);o=io.BytesIO();im.save(o,'WEBP',quality=84,method=6);IMG[n]=b(o.getvalue(),'image/webp')
add('oblozhka',I+'oblozhka.jpg',1920);add('d2b',I+'d2b.jpg',1500);add('kuzov',H+'/art/kuzov.jpg',1800)
for n in('yash4a','yash4b'): add(n,H+f'/art/{n}.jpg',900)
for n in('evrika.png','p_master.jpg'): add(n.split('.')[0],I+n,240)
for n in sorted(set(re.findall(r"'((?:z\d+|p)_[a-z0-9]+)'",js))):
    if os.path.exists(I+'k/'+n+'.jpg'): add(n,I+'k/'+n+'.jpg',1000)
for n in('oblozhka','vstuplenie','p_nina','p_lena','p_gromov'): IMG['g_'+n]=b(open(H+f'/art/g_{n}.webp','rb').read(),'image/webp')
fnt=''.join(f"@font-face{{font-family:{fam};font-weight:400 900;src:url({b(open(H+'/art/'+fam.lower()+'-'+k+'.woff2','rb').read(),'font/woff2')}) format('woff2');unicode-range:{u}}}" for fam in('Golos','Unbounded') for k,u in(('cyrillic','U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'),('latin','U+0000-00FF,U+2013-2014,U+2018-201E,U+2026,U+203A')))
assert '—' not in js
h=f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Неделя на базе «Междуречье»: понедельник и вторник</title><style>{fnt}{css}</style></head><body><main id="st"></main><script>const IMG={json.dumps(IMG)};\n{js}</script></body></html>'
out=H+'/../Игра_Междуречье_дни_1_и_2.html';open(out,'w',encoding='utf-8').write(h);print(len(IMG),'картинок,',round(os.path.getsize(out)/1e6,1),'МБ')
