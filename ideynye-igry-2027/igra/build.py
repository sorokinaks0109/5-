"""Собирает игру в один файл: python3 build.py"""
import base64,io,json,re,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));I=H+'/../istochniki/img/';js=open(H+'/game.js',encoding='utf-8').read();css=open(H+'/style.css',encoding='utf-8').read()
b=lambda d,t:f'data:{t};base64,'+base64.b64encode(d).decode()
big=['oblozhka','d1a','d1b','d2a','d2b','d3a','vstuplenie'];por=['p_gromov','p_nina','p_lena','p_master']
names=big+por+['evrika','kuzov','yash4']+sorted(set(re.findall(r"'(z[1-9]_[a-z]+)'",js)));IMG={}
for n in names:
    f=H+'/art/kuzov.jpg' if n in('kuzov','yash4') else I+n+('.png' if n=='evrika' else '.jpg') if n in big+por+['evrika'] else I+'k/'+n+'.jpg'
    im=Image.open(f)
    if n=='evrika': bg=Image.new('RGB',im.size,'#F7DCC4');bg.paste(im,(0,0),im.convert('RGBA'));im=bg
    im=im.convert('RGB')
    if n=='yash4': im=im.crop((360,90,820,590))
    w={'kuzov':1800,'yash4':460}.get(n,1600 if n in big else 220 if n in por+['evrika'] else 1000);w=min(w,im.width);im=im.resize((w,w*im.height//im.width),Image.LANCZOS)
    o=io.BytesIO();im.save(o,'WEBP',quality=82,method=6);IMG[n]=b(o.getvalue(),'image/webp')
fnt=''.join(f"@font-face{{font-family:Golos;font-weight:400 900;src:url({b(open(H+'/art/golos-'+k+'.woff2','rb').read(),'font/woff2')}) format('woff2');unicode-range:{u}}}" for k,u in(('cyrillic','U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'),('latin','U+0000-00FF,U+2013-2014,U+2018-201E,U+2026,U+203A')))
assert '—' not in js
h=f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Неделя на базе «Междуречье»: понедельник и вторник</title><style>{fnt}{css}</style></head><body><main id="st"></main><script>const IMG={json.dumps(IMG)};\n{js}</script></body></html>'
out=H+'/../Игра_Междуречье_дни_1_и_2.html';open(out,'w',encoding='utf-8').write(h);print(len(names),'картинок,',round(os.path.getsize(out)/1e6,1),'МБ')
