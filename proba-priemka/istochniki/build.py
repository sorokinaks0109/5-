"""Собирает пробу в один файл: python3 build.py. Картинки и шрифты берутся из папки «Идейных игр»."""
import base64,io,json,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));I=H+'/../../ideynye-igry-2027/';b=lambda d,t:f'data:{t};base64,'+base64.b64encode(d).decode()
IMG={}
def add(n,im,w):
    if n=='evrika': bg=Image.new('RGB',im.size,'#F7DCC4');bg.paste(im,(0,0),im.convert('RGBA'));im=bg
    im=im.convert('RGB');w=min(w,im.width);im=im.resize((w,w*im.height//im.width),Image.LANCZOS);o=io.BytesIO();im.save(o,'WEBP',quality=86,method=6);IMG[n]=b(o.getvalue(),'image/webp')
im=lambda p:Image.open(I+'istochniki/img/'+p)
add('d1a',im('d1a.jpg'),1920);add('evrika',im('evrika.png'),840);add('p_master',im('p_master.jpg'),300)
for n in('z1_du','z1_ves','z1_udar','z1_flanec','z1_plomba'): add(n,im(f'k/{n}.jpg'),1280)
# целый индикатор: убираем красный цвет с того же рисунка
u=im('k/z1_udar.jpg').convert('RGB');px=u.load()
for y in range(u.height):
    for x in range(u.width):
        r,g,c=px[x,y];k=min(1,max(0,(r-max(g,c)-45)/40))
        if k: v=min(255,int(150+(r+g+c)/3*.62));px[x,y]=tuple(int(o*(1-k)+n*k) for o,n in zip((r,g,c),(v-14,v,v)))
add('ind_ok',u,1280)
fnt=''.join(f"@font-face{{font-family:{f};font-weight:400 900;src:url({b(open(I+'igra/art/'+f.lower()+'-'+k+'.woff2','rb').read(),'font/woff2')}) format('woff2');unicode-range:{r}}}" for f in('Golos','Unbounded') for k,r in(('cyrillic','U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'),('latin','U+0000-00FF,U+2013-2014,U+2018-201E,U+2026,U+203A')))
js=open(H+'/game.js',encoding='utf-8').read();css=open(H+'/style.css',encoding='utf-8').read();assert '—' not in js
h=f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Приёмка груза: проба</title><style>{fnt}{css}</style></head><body><main id="st"></main><script>const IMG={json.dumps(IMG)};\n{js}</script></body></html>'
o=H+'/../Проба_Приёмка_груза.html';open(o,'w',encoding='utf-8').write(h);print(round(os.path.getsize(o)/1e6,1),'МБ')
