# zvonok, mashina, zavis -> отдельные упражнения; trening.html + три блока -> ../Тренинг_Груз_под_контролем.html (всё внутри одного файла)
import base64,io,json,os,re,sys
POKAZ='pokaz' in sys.argv;MEDIA='media_hq' if POKAZ else 'media'   # python3 sborka.py: для почты; python3 sborka.py pokaz: весь тренинг с роликами в лучшем качестве
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..')
b=lambda p,m:'data:%s;base64,'%m+base64.b64encode(open(os.path.join(R,p),'rb').read()).decode()
rd=lambda n:open(os.path.join(H,n),encoding='utf-8').read()
def pic(n,h):
    m=Image.open(os.path.join(R,'trening-krd-svet/istochniki/rolik3',n+'.png')).convert('RGBA');m=m.crop(m.getbbox());m.thumbnail((3000,h));o=io.BytesIO();m.save(o,'webp',quality=88);return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
def art(n,w):   # иллюстрации fal: art/hd (большие), мелкие размеры для карточек
    p=os.path.join(H,'art','hd',n+'.webp');p=p if os.path.exists(p) or 'chern' not in sys.argv else os.path.join(H,'art','hd','hranenie.webp');m=Image.open(p).convert('RGB');m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS) if m.width>w else m
    o=io.BytesIO();m.save(o,'webp',quality=88 if w>1300 else 84,method=6);return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
z=rd('zvonok.html');css=z[z.index('<style>')+7:z.index('/* только «Звонок» */')]
LOGO=b('trening-8shagov-v2/istochniki/img/logo.svg','image/svg+xml')
LUDI='kladovshchik logist master nachalnik proveryayushchiy'.split()
OB={'FC':b('trening-8shagov-v2/istochniki/fonts/manrope-cyr.woff2','font/woff2'),'FL':b('trening-8shagov-v2/istochniki/fonts/manrope-lat.woff2','font/woff2')}
OB.update({'I_'+n:b('trening-krd-svet/istochniki/assets/p_%s.webp'%n,'image/webp') for n in LUDI})
SEC=dict(re.findall(r'<!--([a-z0-9]+)-->\n(.*?)(?=<!--[a-z0-9]+-->|\Z)',rd('teoriya.html'),re.S))   # слайды теории
def qr():   # узор «как QR» для учебного ярлыка
    import random;r=random.Random(7);N=17;eye=lambda x,y:any(a<=x<a+5 and c<=y<c+5 for a,c in ((0,0),(12,0),(0,12)))
    d=''.join('M%d %dh1v1h-1z'%(x,y) for y in range(N) for x in range(N) if not eye(x,y) and r.random()<.48)+''.join('M%d %dh5v5h-5zm1 1v3h3v-3z'%(a,c) for a,c in ((0,0),(12,0),(0,12)))
    return '<svg viewBox="0 0 17 17" fill="#0A2A57" fill-rule="evenodd"><path d="%s"/></svg>'%d
def sob(src):   # всё, кроме шрифтов и портретов: их метки #...# подставляются в конце
    s=re.sub('<!--SEC:([a-z0-9]+)-->',lambda m:SEC[m.group(1)],rd(src)).replace('QR_KOD',qr()).replace('/*ОБЩИЙ СТИЛЬ*/',css).replace('/*ЦИКЛ*/',rd('cikl.js')).replace('/*СВЯЗЬ*/',rd('oblik.js')+rd('svyaz.js')).replace('/*ОБЛИК*/',rd('oblik.js')).replace('</style></head>',rd('oblik.css')+'</style></head>',1).replace('LOGO_GPN',LOGO).replace('FONTCYR','#FC#').replace('FONTLAT','#FL#')
    for n in LUDI: s=s.replace('IMG_'+n,'#I_%s#'%n)
    assert '—' not in s,src
    def ar(m):   # картинка хранится в файле один раз, на месте остаётся метка #A_имя_ширина#
        k='A_%s_%d'%(m.group(1),int(m.group(2) or 2000))
        if k not in OB: OB[k]=art(m.group(1),int(m.group(2) or 2000))
        return '#'+k+'#'
    s=re.sub('ART_([a-z]+(?:_[a-z]+|_1)?)(?:@([0-9]+))?',ar,s)
    for n in set(re.findall('VIDEO_([a-z]+)',s)): s=s.replace('VIDEO_'+n,b('trening-sklad/istochniki/'+MEDIA+'/rolik-%s.mp4'%n,'video/mp4')).replace('POSTER_'+n,b('trening-sklad/istochniki/media/rolik-%s.jpg'%n,'image/jpeg'))
    return s
pod=lambda s:re.sub('#(FC|FL|I_[a-z]+|A_[a-z0-9_]+)#',lambda m:OB[m.group(1)],s)
def pishi(out,s): open(os.path.join(H,'..',out),'w',encoding='utf-8').write(s);print(out,round(len(s)/1e6,2),'МБ')
bl={}
for f,src,out in (('f1','mashina.html','Машина_у_ворот.html'),('f2','zavis.html','Почему_груз_завис.html'),('f3','zvonok.html','Звонок_на_склад.html')):
    bl[f]=sob(src)
    if not POKAZ: pishi(out,pod(bl[f]))
t=pod(re.sub(r'src="#(A_[a-z0-9_]+)#"',r'data-a="\1"',sob('trening.html'))).replace('PIC_fura',pic('o_fura',620)).replace('PIC_poddon',pic('o_poddon',420)).replace('PIC_pogruzchik',pic('o_pogruzchik',420)).replace('PIC_master',pic('p_master',900)).replace('/*ЗНАЧКИ*/','')
t=t.replace('/*БЛОКИ*/',json.dumps({'obsh':OB,'html':bl},ensure_ascii=False).replace('</','<\\/').replace('<!--','<\\!--'))
pishi('Тренинг_Груз_под_контролем_для_показа.html' if POKAZ else 'Тренинг_Груз_под_контролем.html',t)
