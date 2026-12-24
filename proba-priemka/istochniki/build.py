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
import cv2,numpy as np
def ster(p,box,f):
    """Стирает надпись с рисунка, чтобы игра писала поверх свои числа."""
    q=cv2.imdecode(np.fromfile(I+'istochniki/img/k/'+p,np.uint8),1);x,y,X,Y=box;m=np.zeros(q.shape[:2],np.uint8);m[y:Y,x:X]=f(q[y:Y,x:X].astype(int))*255
    return Image.fromarray(cv2.inpaint(q,cv2.dilate(m,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA)[:,:,::-1])
nakl=lambda r:np.add.outer(np.arange(r.shape[0]),-np.arange(r.shape[1])*.72)  # полоса вдоль надписи на пломбе
add('plomba',ster('z1_plomba.jpg',(580,405,735,530),lambda r:(r[:,:,2]<200)&(nakl(r)<62)&(nakl(r)>-40)),1280)
add('ves',ster('z1_ves.jpg',(722,46,838,94),lambda r:r[:,:,1]-r[:,:,2]>25),1280)
add('gryaz',im('k/z1_gryaz.jpg'),1280);add('ind_r',im('k/z1_udar.jpg'),1280);add('yash',Image.open(I+'igra/art/yash4a.jpg'),1280)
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
