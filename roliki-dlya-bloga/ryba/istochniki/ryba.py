"""Ролик «Кто сжёг рыбу?». Кадры: python3 ryba.py snim папка 1 5 12.3 ...   Видео: python3 ryba.py video выход.mp4 с по   Время штрихов: python3 ryba.py vremya файл.json"""
import sys,os,json,subprocess,cv2,numpy as np
from dvizhok import *
cv2.setNumThreads(1);FPS=50;DUR=86.0;TMP=os.environ.get('TMP_R','/tmp/ryba');os.makedirs(TMP,exist_ok=True)
class Scena:
    """лист: границы в условных единицах (1 = точка экрана при камере 1), запас резкости k"""
    def __init__(s,a,b,x0,y0,x1,y1,k,kam):s.a,s.b,s.x0,s.y0,s.k,s.kam=a,b,x0,y0,k,kam;s.w,s.h=int((x1-x0)*k),int((y1-y0)*k);s.L=[];s.puti=[];s.dop=[];s.B=None;s.n=0
    def q(s,P):return [((p[0]-s.x0)*s.k,(p[1]-s.y0)*s.k) for p in P]
    def _p(s,C,st='R'):s.puti.append((np.c_[C[:,0]/s.k+s.x0,C[:,1]/s.k+s.y0,C[:,2]],st))
    def lin(s,P,a,b,w=9,col=INK,ruka=True,seed=1,vh=.12):
        l=shtrih(s.q(P),a,b,w*s.k,col,ruka,seed,vh);s.L.append(l)
        if ruka:s._p(l.put)
    def txt(s,t,x,y,z,a,b,col=INK,ruka=True,sred=True):
        (X,Y),=s.q([(x,y)]);l=nadpis(t,X,Y,round(z*s.k),a,b,col,ruka,sred);s.L.append(l)
        if ruka:s._p(l.put)
    def ris(s,A,m,x,y,G,**kw):
        (X,Y),=s.q([(x,y)]);l=risunok(A,m*s.k,round(X),round(Y),[g[:4] for g in G],**kw);s.L.append(l)
        for C,g in zip(l.puti,G):s._p(C,g[4] if len(g)>4 else 'R')
        return l
    def maz(s,I,m,cx,cy,P,a,b,ruka=True,st='R',**kw):
        """кисть: рисунок I по центру cx,cy, P доли ширины и высоты"""
        h,w=I.shape[:2];(X,Y),=s.q([(cx-w*m/2,cy-h*m/2)]);l=mazok(I,m*s.k,round(X),round(Y),[(w*p,h*q) for p,q in P],a,b,ruka,**kw);l.a=l.a*1;s.L.append(l)
        if ruka:s._p(l.put,st)
    def pr(s,I,f):
        def g(t):
            v=f(t)
            if v is None:return None
            return (v[0]-s.x0)*s.k,(v[1]-s.y0)*s.k,v[2]*s.k,v[3],v[4]
        s.L.append(Predmet(I,g))
    def list_(s,t):
        if s.B is None or t<s.t:s.B=bumaga(s.h,s.w);s.n=0
        s.t=t
        while s.n<len(s.L) and s.L[s.n].kon<t-.05 and s.L[s.n].fade is None and not s.L[s.n].zh and not s.L[s.n].sdv and not s.dop:s.L[s.n].na(s.B,t);s.n+=1
        B=s.B.copy()
        for l in s.L[s.n:]:l.na(B,t)
        for f in s.dop:f(B,t)
        return B
    def cam(s,t):
        K=s.kam
        if t<=K[0][0]:return K[0][1:]
        for p,q in zip(K,K[1:]):
            if t<q[0]:
                u=float(sm((t-p[0])/(q[0]-p[0])));z=p[3]*(q[3]/p[3])**u;v=u if abs(q[3]-p[3])<1e-6 else (1/z-1/p[3])/(1/q[3]-1/p[3]);return p[1]+(q[1]-p[1])*v,p[2]+(q[2]-p[2])*v,z
        return K[-1][1:]
    def ekran(s,t):
        cx,cy,z=s.cam(t);f=z/s.k;M=np.array([[f,0,960-(cx-s.x0)*z],[0,f,540-(cy-s.y0)*z]],np.float32);B=s.list_(t)
        if f<.62:B=cv2.resize(B,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);M[:,:2]*=2
        return cv2.warpAffine(B,M,(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    def tochka(s,x,y,t):cx,cy,z=s.cam(t);return 960+(x-cx)*z,540+(y-cy)*z
k0=1920/2752
SEM,RYB,DUH,FIN=[zagruz(f+'_ishodnik.jpg',1) for f in('semya','ryba','duhovka','final')]
# штрихи на папином предплечье мягче
m=np.zeros(DUH.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(1142,893),(1238,905),(1206,958),(1160,1016),(1112,1008)])],1);g=cv2.cvtColor(DUH,cv2.COLOR_RGB2GRAY);bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,np.ones((13,13)));DUH=cv2.inpaint(DUH,cv2.dilate(((bh>13)&(m>0)).astype(np.uint8),np.ones((5,5))),7,cv2.INPAINT_TELEA)
# стрелка градусника отдельно от шкалы
CX,CY,UG=2040,767,30.7
def ter(p):return np.array([[1530+x*1.2889,200+y*1.2889] for x,y in p])
al=np.zeros(DUH.shape[:2],np.uint8);cv2.fillPoly(al,[ter([(630,299),(421,407),(396,398),(366,425),(299,468),(319,513),(372,477),(396,483),(430,464),(440,436)]).astype(np.int32)],255,cv2.LINE_AA);cv2.circle(al,(CX,CY),49,255,-1,cv2.LINE_AA)
r0=430;STR=np.dstack([DUH,cv2.GaussianBlur(al,(0,0),1)])[CY-r0:CY+r0,CX-r0:CX+r0].astype(np.float32)
gy,gx=np.mgrid[0:DUH.shape[0],0:DUH.shape[1]].astype(np.float32);dx,dy=gx-CX,CY-gy;rr=np.hypot(dx,dy);c,q=np.cos(np.radians(UG)),np.sin(np.radians(UG));vd,pp=dx*c+dy*q,-dx*q+dy*c
CH=DUH.copy();CH[((rr<292)&(vd>0)&(pp>-72)&(pp<48))|((rr<205)&(vd<=0)&(np.abs(pp)<85))|(rr<100)]=(253,253,253)
pov=cv2.warpAffine(DUH,cv2.getRotationMatrix2D((CX,CY),13,1),(DUH.shape[1],DUH.shape[0]));z=(rr>=290)&(rr<364)&(vd>0)&(np.abs(pp)<44);CH[z]=pov[z]
for a,b in((37.2,16),(16.6,16)):
    u=np.radians(a);cv2.line(CH,(int(CX+262*np.cos(u)),int(CY-262*np.sin(u))),(int(CX+284*np.cos(u)),int(CY-284*np.sin(u))),(40,44,54),6,cv2.LINE_AA)
def strelka(sc,x,y,m,ugol,poyav):
    """стрелка поверх листа: x,y место картинки, m её масштаб"""
    def f(B,t):
        p=float(np.clip((t-poyav)/.5,0,1))
        if p<=0:return
        f_=m*sc.k;R=cv2.getRotationMatrix2D((r0,r0),ugol(t)-UG,f_);X,Y=(x+CX*m-sc.x0)*sc.k,(y+CY*m-sc.y0)*sc.k;n=int(r0*f_)+4;ix,iy=int(X)-n,int(Y)-n;R[:,2]+=(X-ix-r0,Y-iy-r0);S=STR.copy();S[...,:3]*=S[...,3:]/255;W=cv2.warpAffine(S,R,(2*n,2*n),flags=cv2.INTER_AREA)
        x0,y0=max(0,ix),max(0,iy);x1,y1=min(sc.w,ix+2*n),min(sc.h,iy+2*n)
        if x1<=x0 or y1<=y0:return
        W=W[y0-iy:y1-iy,x0-ix:x1-ix];sh=cv2.warpAffine(cv2.GaussianBlur(W[...,3],(0,0),5),np.float32([[1,0,7],[0,1,10]]),(W.shape[1],W.shape[0]))/255;Q=B[y0:y1,x0:x1]
        Q*=1-sh[...,None]*.22*p;A=W[...,3:]/255*p;Q*=1-A;Q+=W[...,:3]*p
    return f
# помощники движения
def rz(t,a,b):return float(sm((t-a)/(b-a)))
def okno(t,a,b,m=.4):return rz(t,a,a+m)*(1-rz(t,b-m,b))
sn=lambda t,hz,f=0:float(np.sin(6.2832*hz*t+f))
def ogon(f):return lambda t:7*sn(t,2.3,f)+5*sn(t,3.9,f*2.1)
def svecha(x,y,f):return (x,y,20,36,dict(pv=(x,y+38),ugol=ogon(f),kraj=.5))
web=lambda f:np.asarray(Image.open(ART+f).convert('RGBA'))
OB,STV,STN,KOL,ZACH,VOP,GAL,BLE,DYM=[web(f'o{i}_{n}.webp') for i,n in enumerate('oblachko strelka_vpravo strelka_vniz kolco zacherk vopros galochka blesk dym'.split(),1)]
def nakl(I,g,sy=.5,tem=.86):
    """мазок потоньше, темнее и под наклоном"""
    I=cv2.resize(I,None,fx=1,fy=sy,interpolation=cv2.INTER_AREA).astype(np.float32);I[...,:3]*=I[...,3:]/255*np.array([.93,tem*.62,tem*.6],np.float32);h,w=I.shape[:2];c,q=abs(np.cos(np.radians(g))),abs(np.sin(np.radians(g)));W,H_=int(w*c+h*q)+4,int(w*q+h*c)+4
    M=cv2.getRotationMatrix2D((w/2,h/2),g,1);M[:,2]+=(W/2-w/2,H_/2-h/2);O=cv2.warpAffine(I,M,(W,H_),flags=cv2.INTER_CUBIC);a=np.maximum(O[...,3:],1);O[...,:3]=np.clip(O[...,:3]*255/a,0,255);O[...,3]=np.clip(O[...,3]*1.15,0,255);return O.astype(np.uint8)
def bez_fona(A):
    """белый фон в прозрачность"""
    F=np.clip(A.astype(np.float32)/250,0,1);a=np.clip((1-F.min(2))*1.6,0,1)[...,None];C=np.where(a>.01,(F-1)/np.maximum(a,.01)+1,1);return np.dstack([np.clip(C,0,1)*255,a*255])
def poyav(x,y,k,a,kach=0,hz=.5,rot=0,b=1e9):
    """упруго выскакивает и чуть покачивается, к b исчезает"""
    def f(t):
        p=pruzhina(t,a)
        if p<=0 or t>b+.3:return None
        return x,y,k*p,rot+kach*sn(t-a,hz)+(1-min(1,(t-a)/.4))*-14,min(1,(t-a)/.12)*(1-rz(t,b,b+.3))
    return f
S=[]
# 1. Семья ждёт рыбу
s=Scena(0,13.95,0,0,1920,1072,1.2,[(0,960,536,1.01),(3.7,960,536,1.01),(7.4,975,528,1.07),(8.2,975,528,1.07),(10.2,960,536,1.01),(12.95,960,536,1.01),(15.2,1112,690,1.9)]);S.append(s)
papa=[(960,120),(1385,120),(1400,440),(1560,650),(1560,120),(1862,120),(1800,720),(1880,900),(1860,1010),(1600,1190),(1590,1500),(1040,1500),(1040,1260),(870,1150),(880,800),(960,560)]
spor=lambda t:okno(t,9.9,12.5)
s.ris(SEM,k0,0,0,[(None,[(560,330),(700,560),(520,860),(300,1150),(720,1270)],.1,3.0,'L'),([(1480,0),(2752,0),(2752,1536),(1480,1536)],[(2500,640),(2400,840),(2480,1100),(2000,1300),(1780,1180),(2120,860),(2090,520)],.5,3.6),(papa,[(1130,190),(1250,470),(1050,800),(1130,1130),(1420,1130),(1690,960),(1640,620),(1720,230)],4.3,7.1)],zh=[
 (1660,470,125,400,dict(volna=(17,340,-2.6,lambda t:rz(t,7,8.2)))),(1395,850,42,110,dict(volna=(7,150,-3.2,lambda t:rz(t,7,8.2)))),
 svecha(812,1008,0),svecha(1980,1022,1.3),svecha(2052,1062,2.6),
 (610,470,180,200,dict(pv=(650,650),ugol=lambda t:rz(t,4,5)*2.2*sn(t,.32)+spor(t)*4*sn(t,1.25))),
 (2060,590,140,150,dict(pv=(2070,740),ugol=lambda t:rz(t,5,6)*1.6*sn(t,.27,1)+spor(t)*4.5*sn(t,1.6))),
 (2425,800,175,165,dict(pv=(2430,960),ugol=lambda t:rz(t,5,6)*2.6*sn(t,.4,2)+spor(t)*3*sn(t,1.9))),
 (1180,370,200,235,dict(pv=(1200,630),ugol=lambda t:rz(t,7.6,8.6)*1.3*sn(t,.3)-rz(t,10.3,11.2)*4,sdvig=lambda t:(0,rz(t,10.3,11.2)*12)))])
s.pr(OB,poyav(1640,196,470/OB.shape[1],9.55,1.1,.45))
s.txt('Это ты',1645,162,84,10.45,10.95,OR);s.txt('не уследил!',1645,238,84,11.4,12.15,OR)
Z1=nakl(ZACH,13);s.maz(Z1,450/Z1.shape[1],1648,172,[(0,.9),(.5,.5),(1,.1)],12.7,13.25)
# 2. Рыба становится диаграммой
J=json.load(open(ART+'skelet.json'));SKE=zagruz('skelet_ishodnik.jpg',1)
# хребет длиннее, чтобы подписи помещались между рёбрами
RA,XA,XB=1.46,500,1830;gx_=np.arange(SKE.shape[1]+int((XB-XA)*(RA-1)),dtype=np.float32);xe=XA+(XB-XA)*RA;mx_=np.where(gx_<XA,gx_,np.where(gx_<xe,XA+(gx_-XA)/RA,gx_-xe+XB)).astype(np.float32)
SKE=cv2.remap(SKE,np.repeat(mx_[None],SKE.shape[0],0),np.repeat(np.arange(SKE.shape[0],dtype=np.float32)[:,None],len(gx_),1),cv2.INTER_CUBIC);px=lambda x:x if x<XA else XA+(x-XA)*RA if x<XB else x+xe-XB
for g in('verh','niz'):J[g]=[[px(a),b,px(c),d] for a,b,c,d in J[g]]
g=J['golova'];J['golova']=[px(g[0]),g[1],px(g[2]),g[3]];J['centr']=[px(J['centr_golovy'][0])+6,J['centr_golovy'][1]]
sk=.585;x0g,y0g,x1g,y1g=J['golova'];hy=float(np.mean([v[1] for v in J['verh']+J['niz']]));SX=1868-x1g*sk;SY=540-hy*sk
W_=lambda x,y:(SX+x*sk,SY+y*sk);VT=[W_(*v[2:]) for v in J['verh']];NT=[W_(*v[2:]) for v in J['niz']];cgx,cgy=W_(*J['centr'])
IX=[((VT+NT)[n][0]-20,(VT[n][1]-190 if n<3 else NT[n-3][1]+182)) for n in range(6)]
m=.933;fx,fy=-225,-160;R_=Scena(13.95,59.75,-330,-260,2310,1340,1,[(13.9,1052,560,.86),(17.6,1052,560,.83),(20.4,1010,540,.93),(23.2,1010,540,.93),(26.6,960,540,.82)]+[(a,IX[n][0]+230,255 if n<3 else 770,1.22) for n,a in((0,28.5),(1,31.6),(2,34.9),(3,39),(4,42.6),(5,45.6))]+[(48.1,960,540,.82),(57.7,960,540,.82),(60.6,IX[2][0],IX[2][1]+120,1.45)]);s=R_;S.append(s)
bl=lambda t:1-.80*float(sm((t-17.95)/1.1))-.13*float(sm((t-19.6)/2.5))
s.ris(RYB,m,fx,fy,[(None,[(2330,980),(1400,1180),(620,1000),(1300,780),(2180,700),(1500,470),(480,600)],14.7,16.6)],zad=.3,wc=.55,shum=.25,fade=bl,zh=[
 (470,740,190,230,dict(pv=(720,770),ugol=lambda t:rz(t,16.7,17.3)*4*sn(t,1.4))),(1800,330,430,150,dict(volna=(15,260,-1.9,lambda t:rz(t,15,17)))),(2230,480,100,190,dict(volna=(13,210,-2.4,lambda t:rz(t,15,17)))),
 (2057,700,25,25,dict(kraj=.75,sdvig=lambda t:(-15*okno(t,16.9,17.6,.18)+9*okno(t,17.6,18.6,.18),5*okno(t,16.9,17.6,.18)))),(2170,880,110,60,dict(pv=(2010,860),ugol=lambda t:5*okno(t,16.8,18.4)*abs(sn(t,1.6))))])
hl=[x0g-14,y0g-60,SKE.shape[1],y1g+60];gr=[(None,[(110,470),(330,700),(130,1060),(480,hy),(J['verh'][1][0],hy),(x0g,hy)],18.2,19.55,'L')]
sh_=(J['verh'][1][0]-J['verh'][0][0])*.5
for n,(a,st) in enumerate(((26.0,'L'),(25.0,'R'),(23.95,'R'))):
    for g in('verh','niz'):
        bx,by,tx,ty=J[g][n];z=2 if g=='verh' else -2;Q=[(tx,ty),((tx+bx)/2+6,(ty+by)/2),(bx,by)];o=J['niz' if g=='verh' else 'verh'][n]
        P_=[(J['verh'][n][2],J['verh'][n][3]),((J['verh'][n][2]+J['verh'][n][0])/2,(J['verh'][n][3]+J['verh'][n][1])/2),(J['verh'][n][0],hy),((J['niz'][n][2]+J['niz'][n][0])/2,(J['niz'][n][3]+J['niz'][n][1])/2),(J['niz'][n][2],J['niz'][n][3])]
        if n==1:P_=P_[::-1]
        d=110 if g=='niz' else -110;gr.append(([(bx-sh_,by+z),(bx+sh_,by+z),(tx+sh_,ty+d),(tx-sh_,ty+d)],P_,a,a+.75,st))
gr.append(([(hl[0],hl[1]),(hl[2],hl[1]),(hl[2],hl[3]),(hl[0],hl[3])],[(x0g+20,y0g+20),((x0g+x1g)/2,y0g+30),(x1g-20,hy),((x0g+x1g)/2,y1g-30),(x0g+20,y1g-20)],19.95,21.0))
hx=440
l=s.ris(SKE,sk,SX,SY,gr,zad=.3,wc=.6,shum=.3,zh=[(hx-170,hy,250,340,dict(pv=(hx+30,hy),ugol=lambda t:rz(t,20,21)*3*sn(t,.55)+okno(t,48.2,51,.8)*7*sn(t,1.3))),(px(2367),633,27,27,dict(kraj=.7,sdvig=lambda t:(-9*okno(t,26.8,47.4,.5)+3*sn(t,.23)*rz(t,21.5,22),(-9*okno(t,26.8,37.3,.5)+10*okno(t,37.5,47.4,.5)))))])
# ребро рисует одна рука: у нижней половины тот же путь, второй раз его не считаем
vid=set();pu=[]
for C,st in s.puti:
    kk=round(float(C[0,2]),3)
    if kk not in vid:vid.add(kk);pu.append((C,st))
s.puti=pu
s.txt('Ужин',cgx,cgy-6,88,22.2,22.6);s.txt('сгорел',cgx,cgy+70,88,22.95,23.4)
VER=[('Люди',27.1,'v1_telefon'),('Методы',30.4,'v2_kniga'),('Оборудование',33.6,'v3_duhovka'),('Материалы',37.75,'v4_ryby'),('Измерения',41.4,'v5_taimer'),('Среда',44.4,'v6_plita')]
def zhiv(n,a):
    z=a+2.2;v=lambda t:rz(t,z,z+.4)
    if n==0:return [(330,330,330,340,dict(kraj=.3,pv=(330,340),ugol=lambda t:v(t)*6*sn(t,8)*max(0,sn(t,.75))))]
    if n==1:return [(640,350,190,220,dict(pv=(780,510),ugol=lambda t:v(t)*5*sn(t,.8)))]
    if n==2:return [(330,120,120,75,dict(volna=(9,80,-4,v)))]
    if n==3:return [(155,325,95,70,dict(kraj=.25,sdvig=lambda t:(v(t)*(-16+14*sn(t,.9)),v(t)*8*sn(t,1.4)))),(715,270,95,150,dict(pv=(690,275),ugol=lambda t:v(t)*13*sn(t,1.7))),(330,300,40,40,dict(pv=(400,300),sdvig=lambda t:(v(t)*5*sn(t,1.7),0)))]
    if n==4:return []
    return [(150,250,75,130,dict(volna=(9,110,-4,v))),(265,190,60,90,dict(volna=(8,90,-5,v))),(385,140,50,110,dict(volna=(8,100,-4,v))),(735,230,75,130,dict(volna=(9,100,-4.5,v))),(320,285,95,35,dict(sdvig=lambda t:(0,-v(t)*9*abs(sn(t,3.2))),pv=(320,300),ugol=lambda t:v(t)*4*sn(t,3.2))),(490,235,85,95,dict(sdvig=lambda t:(0,-v(t)*12*max(0,sn(t,.9))),pv=(490,330),ugol=lambda t:v(t)*4*sn(t,.9))),(635,240,45,90,dict(pv=(630,340),ugol=lambda t:v(t)*13*sn(t,1.3)))]
def svet(sc,x,y,rx,ry,f,col=(255,150,40)):
    """тёплый свет поверх листа"""
    rx,ry=rx*sc.k,ry*sc.k;X,Y=(x-sc.x0)*sc.k,(y-sc.y0)*sc.k;x0,x1,y0,y1=max(0,int(X-rx*2)),min(sc.w,int(X+rx*2)),max(0,int(Y-ry*2)),min(sc.h,int(Y+ry*2));gy,gx=np.mgrid[y0:y1,x0:x1].astype(np.float32);G=(np.exp(-((gx-X)/rx)**2-((gy-Y)/ry)**2)[...,None]*np.array(col,np.float32)/255)
    def g(B,t):
        v=f(t)
        if abs(v)>.004:R=B[y0:y1,x0:x1];R+=(255-R)*G*v if v>0 else R*G*v
    return g
for n,(nz,a,f) in enumerate(VER):
    cxi,cyi=IX[n];tx,ty=(VT+NT)[n];s.txt(nz,tx-14+(0,-34,26,-26,8,6)[n],(ty-20 if n<3 else ty+62),74,a,a+(.75 if len(nz)>8 else .55),OR)
    A=zagruz(f+'.jpg',1);h,w=A.shape[:2];q=min(222/w,205/h);P=[(w*.2,h*.25),(w*.55,h*.14),(w*.82,h*.32),(w*.45,h*.5),(w*.2,h*.7),(w*.55,h*.84),(w*.85,h*.72)]
    s.ris(A,q,cxi-w*q/2,cyi-h*q/2,[(None,P,a+1.05,a+2.2)],zad=.3,wc=.6,shum=.3,rasb=700,seed=n+5,zh=zhiv(n,a))
    if n==2:s.dop.append(svet(s,cxi,cyi+25*q*4,62,45,lambda t:rz(t,36,36.5)*(.28+.22*sn(t,.8))))
    if n==4:
        zx,zy=cxi-w*q/2+286*q,cyi-h*q/2+322*q # стрелка таймера бежит по кругу
        def tik(B,t,zx=zx,zy=zy,q=q):
            p=rz(t,43.6,44)
            if p<=0:return
            u=np.floor((t-43.6)*2.5);u=(u+float(sm(((t-43.6)*2.5-u)*2.2)))*30;g=np.radians(u-90);X,Y=(zx-s_.x0)*s_.k,(zy-s_.y0)*s_.k;o=lambda r:(int((X+np.cos(g)*r*q)*16),int((Y+np.sin(g)*r*q)*16));x0,y0=int(X-90),int(Y-90);Q=B[y0:y0+180,x0:x0+180];M=np.zeros(Q.shape[:2],np.uint8);e=lambda c:(c[0]-x0*16,c[1]-y0*16)
            cv2.line(M,e(o(-26)),e(o(112)),255,6,cv2.LINE_AA,4);cv2.circle(M,e((int(X*16),int(Y*16))),9*16,255,-1,cv2.LINE_AA,4);al=M[...,None].astype(np.float32)/255*p;Q*=1-al;Q+=al*np.array([206,52,40],np.float32)
        s_=s;s.dop.append(tik)
for n in range(6):s.pr(VOP,poyav(IX[n][0]+136,IX[n][1]+(-42 if n<3 else 22),112/VOP.shape[0],55.3+n*.5,9,.9))
TX=1640;s.txt('Диаграмма',TX,60,140,48.1,48.75);s.txt('Исикавы',TX,186,140,49.15,49.75)
uh=lambda t:1-rz(t,52.6,53.3);pad=lambda t:(0,900*max(0,t-52.35)**2);n0=len(s.L);s.txt('Кто виноват?',TX,1010,116,50.45,51.15,OR);Z2=nakl(ZACH,-2,.42);s.maz(Z2,560/Z2.shape[1],TX,980,[(1,.4),(.5,.45),(0,.6)],51.5,52.05)
for l in s.L[n0:]:l.fade,l.sdv=uh,pad
# 3. Проверяем духовку
s=Scena(59.75,69.2,0,0,1920,1072,1.2,[(59.7,960,536,1.0),(61.9,960,536,1.01),(64.2,960,536,1.01),(66.2,960,536,1.02),(69.5,960,532,1.0)]);S.append(s)
udiv=lambda t:pruzhina(t,65.0,.7)*(1-rz(t,68,69))
s.ris(CH,k0,0,0,[(None,[(180,330),(480,420),(300,760),(420,1050),(780,1330),(1200,1290),(1120,900),(880,640),(900,300)],60.15,61.55,'L'),([(1480,150),(2700,150),(2700,1400),(1480,1400)],[(1700,520),(2040,320),(2430,560),(2440,980),(2040,1200),(1650,990),(1720,640),(2040,480),(2330,700)],61.0,62.5)],zad=.3,wc=.55,shum=.3,zh=[
 (900,340,190,215,dict(pv=(960,580),ugol=lambda t:rz(t,62.3,63)*1.8*sn(t,.35)+udiv(t)*4,sdvig=lambda t:(0,-14*udiv(t)))),(640,630,140,120,dict(pv=(790,790),ugol=lambda t:rz(t,62.3,63)*3.2*sn(t,.6)))])
s.dop.append(svet(s,400*k0,740*k0,150,190,lambda t:rz(t,62,62.6)*(.12+.10*sn(t,.9)+.05*sn(t,2.3))+.3*rz(t,65,66)))
s.txt('180°',165,112,120,62.95,63.5,OR,ruka=False);s.pr(STN,poyav(352,118,128/STN.shape[0],63.65,2,.6))
def ug(t):
    d=t-64.75
    if d<=0:return 118.+1.2*sn(t,1.1)
    e=float(sm(d/1.35));return 118+(UG-118)*e+(3.2*np.exp(-(d-1.2)*3.2)*np.sin((d-1.2)*13)+.9*sn(t,7) if d>1.2 else 0)*min(1,max(0,(d-1.2)/.12))
s.dop.append(strelka(s,0,0,k0,ug,62.5));DX,DY=CX*k0,CY*k0;s.dop.append(svet(s,DX,DY,330,330,lambda t:rz(t,65.6,66.2)*(.12+.10*sn(t,1.3)),(255,40,20)))
s.txt('250°',DX,DY+196,130,65.85,66.5,OR)
s.maz(KOL,872/max(KOL.shape[:2]),DX,DY+6,[(.6,.02),(.2,.12),(.02,.5),(.16,.86),(.5,.98),(.86,.84),(.98,.5),(.84,.14),(.5,.02)],67.0,68.1)
s.txt('Главная причина',DX,78,100,68.35,69.1)
# 4. Золотистая рыба
s=Scena(69.2,73.95,0,0,1920,1072,1.2,[(69.1,960,536,1.0),(71.5,960,536,1.01),(74.2,990,560,1.08)]);S.append(s)
rad=lambda t:rz(t,72.2,72.7)
s.ris(FIN,k0,0,0,[(None,[(1080,160),(1200,480),(1080,860),(1250,1100),(1650,1020),(1780,700),(2060,560),(1980,960),(1900,1230),(2300,1180),(2400,860),(2380,640)],70.0,72.15),([(0,0),(900,0),(860,700),(880,1000),(1000,1250),(1000,1536),(0,1536)],[(640,320),(740,620),(560,900),(330,1130),(760,1280)],69.95,71.6,'L')],zad=.25,wc=.55,shum=.3,rasb=1100,zh=[
 (1700,680,175,150,dict(pv=(1540,840),ugol=lambda t:rad(t)*4*sn(t,1.1))),(1020,350,195,225,dict(pv=(1040,610),ugol=lambda t:rad(t)*3*sn(t,.8))),(690,440,170,190,dict(pv=(720,620),ugol=lambda t:rad(t)*3.5*sn(t,1.1,1))),
 (2055,570,170,185,dict(pv=(2055,720),ugol=lambda t:rad(t)*2*sn(t,1.0,2))),(1885,830,48,85,dict(kraj=.5,sdvig=lambda t:(rad(t)*13*max(0,sn(t,2.4)),0))),(1972,835,48,85,dict(kraj=.5,sdvig=lambda t:(-rad(t)*13*max(0,sn(t,2.4)),0))),
 (2305,690,72,170,dict(pv=(2310,900),ugol=lambda t:rad(t)*4.5*sn(t,1.5))),(2430,810,110,125,dict(pv=(2430,930),ugol=lambda t:rad(t)*4*sn(t,1.7,1))),svecha(805,1000,0),svecha(1972,1022,1.3),svecha(2046,1060,2.6)])
for x,y,m_,a in((1010,650,.62,72.2),(1340,690,.8,72.35),(1180,590,.5,72.5)):s.pr(BLE,poyav(x,y,m_*150/BLE.shape[0]*1.3,a,12,.7))
rg=np.random.default_rng(6)
for n in range(54): # праздничные мазки сверху
    h,w=34,20;M=np.zeros((h*2,w*2),np.uint8);cv2.ellipse(M,(w,h),(int(w*.62),int(h*.62)),0,0,360,255,-1,cv2.LINE_AA);c=np.array([(236,98,28),(255,196,60),(38,132,132),(214,60,52),(104,160,70)][n%5],np.float32);I_=np.dstack([np.ones((h*2,w*2,1),np.float32)*c*(.86+.22*noise(h*2,w*2,[22,9],n)[...,None]),M.astype(np.float32)*.92]);I_[...,:3]=np.clip(I_[...,:3],0,255)
    x_,v_,a_,fz=rg.uniform(40,1880),rg.uniform(330,560),72.05+rg.uniform(0,1.2),rg.uniform(0,6)
    s.pr(I_,lambda t,x_=x_,v_=v_,a_=a_,fz=fz:None if t<a_ else (x_+38*np.sin(2.2*t+fz),-40+v_*(t-a_),.62,40*np.sin(3.1*t+fz)+fz*57,.95))
# 5. Три шага
s=Scena(73.95,81.1,0,0,1920,1080,1.2,[(74,960,540,1.0),(81.3,960,540,1.03)]);S.append(s)
p1=TMP+'/diagramma.png'
def sdelat_vinetku():
    B=R_.ekran(54.9);cv2.imwrite(p1+'.t.png',cv2.cvtColor(np.clip(B*1.05,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR));os.replace(p1+'.t.png',p1);R_.B=None
if not os.path.exists(p1):sdelat_vinetku()
V1=bez_fona(zagruz(p1,1));CHs=CH.copy().astype(np.float32);A_=STR[...,3:]/255;CHs[CY-r0:CY+r0,CX-r0:CX+r0]=CHs[CY-r0:CY+r0,CX-r0:CX+r0]*(1-A_)+STR[...,:3]*A_;V2=bez_fona(CHs[190:1350,1470:2620].astype(np.uint8));V3=bez_fona(FIN)
def shag(i,V,m,x,y,a,t1,t2,b):
    s.pr(V,poyav(x,y,m,a,.8,.35));s.txt(str(i),x-222,178,150,a+.05,a+.3,OR,ruka=False);s.txt(t1,x,828,92,b-1.2,b-.75);s.txt(t2,x,920,92,b-.45,b)
shag(1,V1,.315,325,480,74.4,'Соберите','все версии',75.85);shag(2,V2,.42,960,480,76.15,'Проверьте','каждую',77.65);shag(3,V3,.215,1590,480,78.3,'Примите','решение',79.95)
s.pr(STV,poyav(652,476,140/STV.shape[1],75.95,2,.6));s.pr(STV,poyav(1268,476,140/STV.shape[1],77.85,2,.6));s.pr(GAL,poyav(1770,205,150/GAL.shape[0],80.1,5,.8))
# 6. Вопрос зрителю
s=Scena(81.1,99,0,0,1920,1080,1.2,[(81.0,960,540,1.0),(86,960,560,1.05)]);S.append(s)
v6=lambda t:rz(t,82,82.6)
s.ris(RYB,.6,135,170,[(None,[(300,800),(1300,700),(2400,800)],81.05,81.75)],zad=.05,wc=.6,shum=.3,ruka=False,zh=[(470,740,190,230,dict(pv=(720,770),ugol=lambda t:v6(t)*4*sn(t,1.1))),(1800,330,430,150,dict(volna=(15,260,-1.9,v6))),(2230,480,100,190,dict(volna=(13,210,-2.4,v6))),
 (2057,700,25,25,dict(kraj=.75,sdvig=lambda t:(-12*okno(t,82.2,83.7,.25)-2*okno(t,84,87,.2),-14*okno(t,82.2,83.7,.25)+8*okno(t,84,87,.2)))),(2170,880,110,60,dict(pv=(2010,860),ugol=lambda t:6*okno(t,81.8,83.6)*abs(sn(t,2.2))))])
s.txt('А какая рыба сгорела у вас?',960,205,150,81.95,83.5,INK)
# две руки: у каждой свои пути, между ними плавные переходы
PP={'R':[],'L':[]}
for sc in S:
    for C,st in sc.puti:PP[st].append((C[0,2],C[-1,2],C,sc))
for st in PP:
    PP[st].sort(key=lambda p:p[0])
    for p,q in zip(PP[st],PP[st][1:]):assert q[0]>=p[1]-1e-6,('пути пересеклись',st,p[:2],q[:2])
P=sorted(PP['R']+PP['L'],key=lambda p:p[0])
def tip(p,t):C=p[2];return p[3].tochka(float(np.interp(t,C[:,2],C[:,0])),float(np.interp(t,C[:,2],C[:,1])),t)
def ruka_syr(t,st='R'):
    P=PP[st];VNE=(2100,1330) if st=='R' else (-180,1330)
    for p in P:
        if p[0]<=t<=p[1]:return (*tip(p,t),0.)
    pr=[p for p in P if p[1]<t];sl=[p for p in P if p[0]>t];A=pr[-1] if pr else None;B=sl[0] if sl else None
    a=tip(A,A[1]) if A else None;b=tip(B,B[0]) if B else None;L=lambda p,q:float(np.hypot(p[0]-q[0],p[1]-q[1]))
    dl=lambda p:float(np.clip(L(p,VNE)*1.875/42/50,.6,1.15));da=dl(a) if A else 0;db_=dl(b) if B else 0
    if A and B and B[0]-A[1]<da+db_+.15:
        d=B[0]-A[1];e=float(sm((t-A[1])/d));l=np.sin(np.pi*e)*min(1,L(a,b)/380)*min(1,d/.25);return a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e-l*20,l
    if A and t-A[1]<da:e=float(sm((t-A[1])/da));return a[0]+(VNE[0]-a[0])*e,a[1]+(VNE[1]-a[1])*e,min(1,e*3)
    if B and B[0]-t<db_:e=float(sm(1-(B[0]-t)/db_));return VNE[0]+(b[0]-VNE[0])*e,VNE[1]+(b[1]-VNE[1])*e,min(1,(1-e)*3)
_G={}
def ruka_gde(t,st='R'):
    """то же, но со сглаженными поворотами"""
    if st not in _G:
        from scipy.ndimage import gaussian_filter1d as g1
        q=[ruka_syr(i/100,st) for i in range(int(DUR*100)+1)];on=np.array([1. if v else 0. for v in q]);X=np.array([v if v else (0,0,0) for v in q],float);w=g1(on,4.5)+1e-9;_G[st]=(on,np.stack([g1(X[:,k]*on,4.5)/w for k in range(3)],1))
    on,X=_G[st];i=min(int(round(t*100)),len(on)-1);return tuple(X[i]) if on[i] else None
SMY=noise(270,480,[90,36,12],12)*.6+np.linspace(0,.4,480,dtype=np.float32)[None];SMY=(SMY-SMY.min())/(SMY.max()-SMY.min());SMY=cv2.resize(SMY,(1920,1080),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32);VIN=(1-.10*np.clip(np.hypot((xx-960)/1100,(yy-540)/720)-.55,0,1)**1.6)[...,None]*np.array([1,.995,.985],np.float32)
RK=None;PER=.7
def kadr(t):
    global RK
    if RK is None:RK=Ruka()
    i=max(j for j,s in enumerate(S) if s.a<=t or j==0);I=S[i].ekran(t)
    if i and t-S[i].a<PER: # старый лист размывается, проступает новый
        u=(t-S[i].a)/PER;m=np.clip((u*1.35-SMY)/.35,0,1)[...,None];m=m*m*(3-2*m);I=S[i-1].ekran(t)*(1-m)+I*m
    for st in 'LR':
        g=ruka_gde(t,st)
        if g:RK.na(I,*g,lev=st=='L')
    I*=VIN;return np.clip(I+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    r=sys.argv[1]
    if r=='snim':
        os.makedirs(sys.argv[2],exist_ok=True)
        for t in map(float,sys.argv[3:]):cv2.imwrite(f'{sys.argv[2]}/{t:05.2f}.jpg',cv2.cvtColor(kadr(t),cv2.COLOR_RGB2BGR),[1,92])
    if r=='vremya':json.dump([[round(float(p[0]),3),round(float(p[1]),3),round(float(np.hypot(*np.diff(p[2][:,:2],axis=0).T).sum())),round(tip(p,(p[0]+p[1])/2)[0])] for p in P],open(sys.argv[2],'w'))
    if r=='video':
        a,b=float(sys.argv[3]),float(sys.argv[4]);ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        for n in range(round(a*FPS),round(b*FPS)):ff.stdin.write(kadr(n/FPS).tobytes())
        ff.stdin.close();ff.wait()
