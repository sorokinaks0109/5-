"""Рисует кузов с шестью ящиками для задания 1: python3 kuzov.py исходник.jpg -> art/kuzov.jpg"""
import sys,random,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
K=2;im=Image.open(sys.argv[1]).convert('RGB');im=im.resize((im.width*K,im.height*K),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,90,2))
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'arlito-Bold.ttf' in f][0]
box=(393,270,588,491);sp=im.crop([v*K for v in box]).convert('RGBA');W,H=sp.size
m=Image.new('L',sp.size,0);ImageDraw.Draw(m).polygon([(0,23*K),(29*K,0),(176*K,0),(W,23*K),(W,H),(0,H)],fill=255);sp.putalpha(m)
random.seed(4)
def crate(n,x,y,kind=''):
    c=sp.copy();d=ImageDraw.Draw(c,'RGBA')
    f=ImageFont.truetype(F,76);d.text((100*K,114*K),'№ '+n,font=f,fill=(22,50,74),anchor='mm')
    if kind=='doska':
        d.polygon([(146*K,24*K),(194*K,24*K),(194*K,84*K),(146*K,84*K)],fill=(236,208,150),outline=(70,45,30),width=4)
        d.polygon([(146*K,24*K),(194*K,24*K),(176*K,1*K),(136*K,1*K)],fill=(246,224,172),outline=(70,45,30),width=4)
        for a in((152,31),(188,31),(152,77),(188,77)):d.ellipse([a[0]*K-4,a[1]*K-4,a[0]*K+4,a[1]*K+4],fill=(90,70,50))
        d.line([(170*K,26*K),(170*K,83*K)],fill=(200,168,110),width=3)
    if kind=='udar':
        X,Y=158*K,160*K;d.ellipse([X-24,Y-24,X+24,Y+24],fill=(240,240,240),outline=(40,40,40),width=4);d.ellipse([X-14,Y-14,X+14,Y+14],fill=(205,25,25))
    if kind=='gryaz':
        for _ in range(170):
            a,b=random.gauss(100,60),220-abs(random.gauss(0,24));r=random.choice([2,3,4,6,9])
            if 3<a<192 and 30<b<217:d.ellipse([a*K-r,b*K-r,a*K+r*1.6,b*K+r],fill=(66,42,24,170))
    sh=Image.new('RGBA',(W+40,60),(0,0,0,0));ImageDraw.Draw(sh).ellipse([10,10,W+30,50],fill=(0,0,0,110));sh=sh.filter(ImageFilter.GaussianBlur(8));im.paste(sh,(x*K-20,(y+H//K)*K-34),sh);im.paste(c,(x*K,y*K),c)
crate('1',178,270,'udar');crate('2',393,270,'gryaz');crate('3',608,270,'doska');crate('4',198,64);crate('6',404,64);crate('4',601,64)
d=ImageDraw.Draw(im)  # пломба на двери
d.arc([944*K,478*K,980*K,530*K],0,360,fill=(200,210,220),width=6);d.rounded_rectangle([945*K,524*K,987*K,546*K],8,fill=(250,200,70),outline=(50,35,10),width=4)
for f,t in(('4a',('№ 4','Прокладки','12 кг')),('4b',('№ 4','Фильтры','18 кг'))):  # два ящика № 4 крупно
    c=Image.new('RGB',(1000,667),(70,92,108));z=sp.resize((sp.width*2,sp.height*2),Image.LANCZOS);c.paste(z,(110,-120),z);d=ImageDraw.Draw(c);d.rectangle((255,170,745,540),fill=(246,246,244),outline=(60,42,30),width=6)
    for i,(x,h) in enumerate(zip(t,(104,82,82))):d.text((500,235+i*118),x,font=ImageFont.truetype(F,h),fill=(22,50,74),anchor='mm')
    c.save(f'art/yash{f}.jpg',quality=88)
d=ImageDraw.Draw(im)
im.save('art/kuzov.jpg',quality=86);im.resize((1000,667)).save('/tmp/claude-0/s/087486114843/scratchpad/igry/kz.png')
