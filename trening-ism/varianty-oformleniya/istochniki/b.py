import base64,re
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
t=open('src.html').read();K='/home/user/5-/trening-krd-svet/istochniki/fonts/manrope-';F='node_modules/@fontsource-variable/'
f=''
for n,c,l in(('Manrope',K+'cyr.woff2',K+'lat.woff2'),('SofiaC',F+'sofia-sans-condensed/files/sofia-sans-condensed-cyrillic-wght-normal.woff2',F+'sofia-sans-condensed/files/sofia-sans-condensed-latin-wght-normal.woff2'),('Onest',F+'onest/files/onest-cyrillic-wght-normal.woff2',F+'onest/files/onest-latin-wght-normal.woff2')):
    for p,u in((c,'U+0400-045F,U+2116'),(l,'U+0000-00FF,U+2000-206F')): f+="@font-face{font-family:'%s';font-weight:200 900;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}"%(n,b(p),u)
t=t.replace('/*FONTS*/',f)
import os
# картинки один раз, через словарь
im={x[:-5]:'data:image/webp;base64,'+b('img/'+x) for x in os.listdir('img')}
import json
used={k:v for k,v in im.items() if f'img/{k}.webp' in t or f"'{k}'" in t}
t=t.replace('src="img/${n}.webp"','src="${IM[n]}"');t=re.sub(r'src="img/(\w+)\.webp"',r'src="${IM.\1}"',t)
t=t.replace('<script>','<script>const IM='+json.dumps(used)+';',1)
open('Варианты_оформления_ИСМ.html','w').write(t);print(len(t)//1024,'КБ')
