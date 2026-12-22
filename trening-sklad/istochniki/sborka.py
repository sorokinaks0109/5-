# zvonok.html, mashina.html, zavis.html -> ../*.html (каждое упражнение в одном файле: шрифты и картинки внутри)
import base64,os
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..')
b=lambda p,m:'data:%s;base64,'%m+base64.b64encode(open(os.path.join(R,p),'rb').read()).decode()
rd=lambda n:open(os.path.join(H,n),encoding='utf-8').read()
z=rd('zvonok.html');css=z[z.index('<style>')+7:z.index('</style>')]
for src,out in (('zvonok.html','Звонок_на_склад.html'),('mashina.html','Машина_у_ворот.html'),('zavis.html','Почему_груз_завис.html')):
    s=rd(src).replace('/*ОБЩИЙ СТИЛЬ*/',css)
    s=s.replace('FONTCYR',b('trening-8shagov-v2/istochniki/fonts/manrope-cyr.woff2','font/woff2')).replace('FONTLAT',b('trening-8shagov-v2/istochniki/fonts/manrope-lat.woff2','font/woff2'))
    s=s.replace('<img src="IMG_kladovshchik"','<img id="i0"').replace("$('b0').onclick=call;","$('i0').src=IMG.kladovshchik;$('b0').onclick=call;")
    for n in 'kladovshchik logist master nachalnik proveryayushchiy'.split(): s=s.replace('IMG_'+n,b('trening-krd-svet/istochniki/assets/p_%s.webp'%n,'image/webp'))
    assert '—' not in s
    if 'VIDEO_mashina' in s: s=s.replace('VIDEO_mashina',b('trening-sklad/istochniki/media/rolik-mashina.mp4','video/mp4')).replace('POSTER_mashina',b('trening-sklad/istochniki/media/rolik-mashina.jpg','image/jpeg'))
    open(os.path.join(H,'..',out),'w',encoding='utf-8').write(s);print(out,round(len(s)/1e6,2),'МБ')
