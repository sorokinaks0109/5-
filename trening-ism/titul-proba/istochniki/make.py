import base64,re,os
K='../../../trening-krd-svet/istochniki/';b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
t=open('src.html').read();k=open(K+'deck.html').read()
f=''.join("@font-face{font-family:Manrope;font-weight:200 800;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}"%(b(K+'fonts/manrope-'+n+'.woff2'),u) for n,u in(('cyr','U+0400-045F,U+2116'),('lat','U+0000-00FF,U+2000-206F')))
sy=''.join(re.findall(r'<symbol id="i-.*?</symbol>',k,re.S));assert sy
t=t.replace('/*FONTS*/',f).replace('<!--SYM-->','<svg width="0" height="0" style="position:absolute">'+sy+'</svg>').replace('LOGO','data:image/svg+xml;base64,'+b(K+'media/logo.svg'))
# каждая картинка вшивается один раз
im={}
def r(m):
    im.setdefault(m[1],'data:image/webp;base64,'+b('../art/'+m[1]+'.webp')) if os.path.exists('../art/'+m[1]+'.webp') else print('нет',m[1]);return m[0]
t=re.sub(r'art/(\w+)\.webp',r,t)
import json
t=t.replace("url(art/tit.webp)","url('+IM.tit+')")
t=re.sub(r'src="art/(\w+)\.webp"',r'data-p="\1"',t)
t=t.replace('</div><script>','</div><script>const IM='+json.dumps(im)+';document.querySelectorAll("[data-p]").forEach(x=>x.src=IM[x.dataset.p]);',1)
open('../Титул_и_заставки_ИСМ.html','w').write(t);print(len(t)//1024,'КБ')
