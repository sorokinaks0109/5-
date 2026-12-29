"""python3 make.py            собирает ../Тренинг_ИСМ_новый.html с роликами из ../video (webm, для почты)
python3 make.py hd КУДА   собирает файл в лучшем качестве с роликами из ../video_hd (webm, Full HD, 50 кадров)"""
import sys
import base64,re,os
K='../../../trening-krd-svet/istochniki/';b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
t=open('src.html').read().replace('/*TEMA*/',open('tema.css').read());k=open(K+'deck.html').read()
f=''.join("@font-face{font-family:Manrope;font-weight:200 800;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}"%(b(K+'fonts/manrope-'+n+'.woff2'),u) for n,u in(('cyr','U+0400-045F,U+2116'),('lat','U+0000-00FF,U+2000-206F')))
sy=''.join(re.findall(r'<symbol id="i-.*?</symbol>',k,re.S));assert sy
t=t.replace('/*FONTS*/',f).replace('<!--SYM-->','<svg width="0" height="0" style="position:absolute">'+sy+'</svg>').replace('LOGO','data:image/svg+xml;base64,'+b(K+'media/logo.svg'))
# картинки берутся из novyj/art, а общие из titul-proba/art
P=lambda n:next((p for p in('../art/'+n+'.webp','../../titul-proba/art/'+n+'.webp','../../rolik-sistema/art/'+n+'.webp') if os.path.exists(p)),None)
# каждая картинка вшивается один раз
im={}
def r(m):
    im.setdefault(m[1],'data:image/webp;base64,'+b(P(m[1]))) if P(m[1]) else print('нет картинки',m[1]);return m[0]
t=re.sub(r'art/(\w+)\.webp',r,t)
import json
t=t.replace("url(art/tit.webp)","url('+IM.tit+')")
t=re.sub(r'src="art/(\w+)\.webp"',r'data-p="\1"',t)
t=t.replace('</div><script>','</div><script>const IM='+json.dumps(im)+';document.querySelectorAll("[data-p]").forEach(x=>x.src=IM[x.dataset.p]);',1)
HD=sys.argv[1:2]==['hd']
for s,n in(('PDCA','pdca'),('SIST','sistema'),('RISK','risk'),('EKO','eko'),('POEZD','poezd')):
    assert t.count(s+'VIDEO')==1,s
    t=t.replace(s+'VIDEO','data:video/webm;base64,'+b(('../video_hd/' if HD else '../video/')+n+'.webm'))
o=sys.argv[2] if HD else '../Тренинг_ИСМ_новый.html'
open(o,'w').write(t);print(len(t)//1024,'КБ')
