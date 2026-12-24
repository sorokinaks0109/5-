import base64,io,os
from PIL import Image
K='../istochniki/img/';A='../igra/art/'
def im(f,w,box=None):
    i=Image.open(K+f).convert('RGB')
    if box:i=i.crop([int(v*(i.width if k%2==0 else i.height)) for k,v in enumerate(box)])
    i.thumbnail((w,w));b=io.BytesIO();i.save(b,'webp',quality=84);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
f=lambda n:base64.b64encode(open(A+n+'.woff2','rb').read()).decode()
I=dict(start=im('oblozhka.jpg',1600),talk=im('d5a.jpg',1600),nina=im('p_nina.jpg',260),lena=im('p_lena.jpg',260),mas=im('p_master.jpg',260),me=im('evrika.png' if 0 else 'svoya.jpg',260,(.3,.17,.8,.5)))
css=''.join(f"@font-face{{font-family:{x};src:url(data:font/woff2;base64,{f(n+'-'+s)}) format('woff2');font-weight:300 900;unicode-range:{r}}}" for x,n in(('G','golos'),('U','unbounded')) for s,r in(('cyrillic','U+0301,U+0400-045F,U+0490-0491,U+2116'),('latin','U+0000-00FF,U+2000-206F,U+20BD,U+2212')))+open('style.css').read()
import json
h=f'<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>На буровой ждут</title><style>{css}</style><body><div id="st"></div><script>const IMG={json.dumps(I)};\n{open("game.js").read()}</script></body></html>'
open('Проба_На_буровой_ждут.html','w').write(h);print(round(len(h)/1e6,1),'МБ')
