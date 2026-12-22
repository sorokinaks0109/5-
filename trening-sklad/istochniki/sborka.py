# zvonok.html -> ../Звонок_на_склад.html (один файл: шрифты и картинки внутри)
import base64,os
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..')
b=lambda p,m:'data:%s;base64,'%m+base64.b64encode(open(os.path.join(R,p),'rb').read()).decode()
s=open(H+'/zvonok.html',encoding='utf-8').read()
s=s.replace('FONTCYR',b('trening-8shagov-v2/istochniki/fonts/manrope-cyr.woff2','font/woff2')).replace('FONTLAT',b('trening-8shagov-v2/istochniki/fonts/manrope-lat.woff2','font/woff2'))
s=s.replace('<img src="IMG_kladovshchik"','<img id="i0"').replace("$('b0').onclick=call;","$('i0').src=IMG.kladovshchik;$('b0').onclick=call;")
for n in 'kladovshchik logist master nachalnik proveryayushchiy'.split(): s=s.replace('IMG_'+n,b('trening-krd-svet/istochniki/assets/p_%s.webp'%n,'image/webp'))
assert '—' not in s
o=os.path.join(H,'..','Звонок_на_склад.html');open(o,'w',encoding='utf-8').write(s);print(round(len(s)/1e6,2),'МБ')
