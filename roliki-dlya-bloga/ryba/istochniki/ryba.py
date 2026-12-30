"""Ролик «Кто сжёг рыбу?». Кадры: python3 ryba.py snim папка 1 5 12.3 ...   Видео: python3 ryba.py video выход.mp4 с по   Время штрихов: python3 ryba.py vremya файл.json"""
import sys,os,json,subprocess,cv2,numpy as np
from dvizhok import *
cv2.setNumThreads(1);FPS=50;DUR=86.0;TMP=os.environ.get('TMP_R','/tmp/ryba');os.makedirs(TMP,exist_ok=True)
PIS=[]
class Scena:
    """лист: границы в условных единицах (1 = точка экрана при камере 1), запас резкости k"""
    def __init__(s,a,b,x0,y0,x1,y1,k,kam):s.a,s.b,s.x0,s.y0,s.k,s.kam=a,b,x0,y0,k,kam;s.w,s.h=int((x1-x0)*k),int((y1-y0)*k);s.L=[];s.puti=[];s.dop=[];s.tr=[];s.B=None;s.n=0
    def q(s,P):return [((p[0]-s.x0)*s.k,(p[1]-s.y0)*s.k) for p in P]
    def _p(s,C):s.puti.append(np.c_[C[:,0]/s.k+s.x0,C[:,1]/s.k+s.y0,C[:,2],C[:,3] if C.shape[1]>3 else np.ones(len(C))])
    def lin(s,P,a,b,w=9,col=INK,ruka=True,seed=1,vh=.12):
        l=shtrih(s.q(P),a,b,w*s.k,col,ruka,seed,vh);s.L.append(l)
        if ruka:s._p(l.put)
    def txt(s,t,x,y,z,a,b,col=INK,ruka=True,sred=True):
        (X,Y),=s.q([(x,y)]);l=nadpis(t,X,Y,round(z*s.k),a,b,col,ruka,sred);s.L.append(l)
        if ruka:s._p(l.put);PIS.append(a)
    def ris(s,A,m,x,y,G,**kw):
        (X,Y),=s.q([(x,y)]);l=risunok(A,m*s.k,round(X),round(Y),G,u=s.k,**kw);s.L.append(l)
        for C in l.puti:s._p(C)
        return l
    def maz(s,I,m,cx,cy,P,a,b,ruka=True,**kw):
        """кисть: рисунок I по центру cx,cy, P доли ширины и высоты"""
        h,w=I.shape[:2];(X,Y),=s.q([(cx-w*m/2,cy-h*m/2)]);l=mazok(I,m*s.k,round(X),round(Y),[(w*p,h*q) for p,q in P],a,b,ruka,**kw);s.L.append(l)
        if ruka:s._p(l.put)
    def pr(s,I,f):
        def g(t):
            v=f(t)
            if v is None:return None
            return (v[0]-s.x0)*s.k,(v[1]-s.y0)*s.k,v[2]*s.k,v[3],v[4]
        s.L.append(Predmet(I,g))
    def list_(s,t):
        if s.B is None or t<s.t:s.B=bumaga(s.h,s.w);s.n=0
        s.t=t
        while s.n<len(s.L) and s.L[s.n].kon<t-.05 and s.L[s.n].fade is None and not s.L[s.n].zh and not s.L[s.n].sdv:s.L[s.n].na(s.B,t);s.n+=1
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
        cx,cy,z=s.cam(t);f=z/s.k;tx,ty=[sum(A*np.exp(-(t-a)*7)*np.sin((t-a)*o) for a,A in s.tr if t>a) for o in(61,47)];M=np.array([[f,0,960+tx-(cx-s.x0)*z],[0,f,540+ty-(cy-s.y0)*z]],np.float32);B=s.list_(t)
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
RYBA_T=[(1100,620),(1200,480),(1410,365),(1560,385),(1700,480),(1900,520),(2100,600),(2210,650),(2300,730),(2300,1000),(1100,1000)]
ROT=[(2070,862),(2130,872),(2200,836),(2276,832),(2262,868),(2190,900),(2110,905)]
STUL=[(2470,925),(2500,905),(2640,935),(2640,1100),(2470,1100)]
K=lambda P,kr,pv,**kw:('K',P,kr,dict(pv=pv,**kw))
def puf(sc,x,y,T,m=.3,vys=230):
    """клубы дыма вылетают и тают"""
    for n,a in enumerate(T):
        def f(t,a=a,n=n):
            v=(t-a)/1.3
            return None if v<=0 or v>=1 else (x+(26 if n%2 else -26)*np.sin(v*3+n)+(n%3-1)*22,y-vys*(1-(1-v)**2),m*(.35+.8*v**.6),(18 if n%2 else -18)*v,.85*min(1,v*8)*(1-v)**1.2)
        sc.pr(DYM,f)
def vlet(x,y,k,a,dx=0,dy=0,rot=0,kach=.8):
    def f(t):
        p=pruzhina(t,a,.6)
        return None if t<=a else (x+dx*(1-p),y+dy*(1-p),k,rot*(1-p)+kach*sn(t-a,.35),min(1,(t-a)/.08))
    return f
def s_tekstom(I,t,z,cy,flip=False):
    """облачко с готовой надписью"""
    I=np.ascontiguousarray(I[:,::-1] if flip else I).astype(np.float32);l=nadpis(t,I.shape[1]/2,cy,z,0,1,OR,False);h,w=l.a.shape;y0,x0=max(0,l.y),max(0,l.x);R=I[y0:y0+h,x0:x0+w];a=l.a[:R.shape[0],:R.shape[1],None];R[...,:3]=R[...,:3]*(1-a)+OR*a;return I
S=[]
# 1. Семья ждёт рыбу
s=Scena(0,13.6,-250,-420,2170,1150,1.22,[(0,600,330,1.22),(.92,600,330,1.22),(1.2,600,560,1.22),(1.88,600,560,1.22),(2.24,1400,430,1.22),(2.9,1400,430,1.22),(3.2,1400,620,1.22),(3.76,1400,620,1.22),(4.12,960,205,1.22),(5.02,960,205,1.22),(5.35,960,560,1.03),(6.3,960,540,1.03),(6.56,1180,235,1.15),(6.95,1180,235,1.15),(7.3,1090,620,1.55),(7.66,1090,620,1.55),(8.2,470,420,1.55),(8.58,475,420,1.55),(9.2,1560,500,1.4),(9.6,1555,500,1.4),(10.0,960,536,1.01),(13.2,960,536,1.01),(14.2,1112,640,1.35)]);S.append(s)
papa=[(880,100),(1400,100),(1400,440),(1560,650),(1560,120),(1862,120),(1800,720),(1880,900),(1860,1010),(1600,1190),(1590,1500),(1040,1500),(1040,1260),(870,1150),(880,800),(960,560)]
s.ris(SEM,k0,0,0,[(None,[([(600,330),(720,440),(500,560),(640,680)],.3,.85),([(470,820),(720,900),(560,1120),(280,1200),(750,1250)],1.22,1.84),([(1980,560),(2140,520),(2100,740),(2380,690),(2520,800)],2.3,2.85),([(2420,1050),(2060,940),(1800,1160),(2300,1210)],3.2,3.75)]),(papa,[([(1050,250),(1260,170),(1290,430),(1130,540),(1280,620)],4.2,5.0),([(1000,900),(1120,1250),(1420,1290),(1500,1000),(1690,960)],5.4,6.25),([(1610,420),(1720,260),(1640,640)],6.6,6.95)])],zad=.28,wc=.5,shum=.3,zh=[
 (1660,470,125,400,dict(tv=[[(1400,560),(1500,700),(1560,820),(1600,850),(1740,835),(1880,870),(1880,1200),(1200,1200),(1300,600)]],pol=110,volna=(20,340,-3.6,lambda t:rz(t,6.9,7.5)))),svecha(812,1008,0),svecha(1980,1022,1.3),svecha(2052,1062,2.6),
 K([(425,430),(500,300),(720,300),(785,470),(775,650),(700,625),(650,590),(610,690),(430,680),(405,540)],50,(640,630),ugol=lambda t:poza(t,[(0,0),(1.75,-3),(4.2,2.5),(5.4,0),(8.25,5),(8.55,2.5),(8.75,5),(10.5,-2),(11.1,5),(11.5,2),(11.8,5),(12.7,-2)])),
 K([(955,300),(1000,140),(1230,90),(1370,240),(1380,480),(1310,585),(1180,590),(1090,520),(990,460)],55,(1210,600),ugol=lambda t:poza(t,[(0,0),(7.35,3.5),(8.2,-4.5),(9.2,5),(10.4,1),(11.0,-5),(11.4,4),(12.6,0)]),sdvig=lambda t:(0,poza(t,[(0,0),(10.45,16),(12.7,0)]))),
 K([(1915,630),(1925,480),(2080,410),(2240,430),(2235,590),(2175,685),(2095,722),(1990,720),(1930,695)],45,(2040,735),ugol=lambda t:poza(t,[(0,0),(3.7,-3),(5,0),(9.2,-6),(9.4,3),(9.6,-6),(10.45,3),(10.7,-6),(10.95,3),(11.2,-6),(11.5,3),(11.8,-5),(12.7,0)],.4)),
 K([(2285,800),(2320,660),(2520,640),(2585,750),(2555,900),(2440,925),(2340,910),(2280,890)],42,(2430,940),tv=[STUL],ugol=lambda t:poza(t,[(0,0),(3.8,3),(5,-2),(9.3,-5),(10.6,4),(11.3,-4),(12.0,3),(12.8,0)]))])
puf(s,1190,560,[7.0,7.35,7.7,8.0,9.9,10.6,11.3,12.0],.42,300)
nad=lambda t:(0,1500*max(0,t-13.3)**2);n0=len(s.L)
s.pr(OB,lambda t,f=poyav(1640,196,470/OB.shape[1],9.75,1.6,.7,b=13.35):f(t))
s.pr(s_tekstom(OB,'Ты!',190,250,True),poyav(215,140,300/OB.shape[1],10.95,3,1.1,b=13.35))
s.txt('Это ты',1645,162,84,10.4,10.9,OR);s.txt('не уследил!',1645,238,84,11.1,11.95,OR);Z1=nakl(ZACH,13);s.maz(Z1,450/Z1.shape[1],1648,172,[(0,.9),(.5,.5),(1,.1)],12.62,12.95)
for l in s.L[-3:]:l.fade=lambda t:1-rz(t,13.35,13.65)
# 2. Рыба становится диаграммой: лист R_, при камере (960,540,1) точка листа равна точке экрана
J=json.load(open(ART+'skelet.json'));K0=zagruz('skelet_ishodnik.jpg',1);kl=1.22
RA,XA,XB=2.0,500,1830;gx_=np.arange(K0.shape[1]+int((XB-XA)*(RA-1)),dtype=np.float32);xe=XA+(XB-XA)*RA;mx_=np.where(gx_<XA,gx_,np.where(gx_<xe,XA+(gx_-XA)/RA,gx_-xe+XB)).astype(np.float32)
SKE=cv2.remap(K0,np.repeat(mx_[None],K0.shape[0],0),np.repeat(np.arange(K0.shape[0],dtype=np.float32)[:,None],len(gx_),1),cv2.INTER_CUBIC);sx_,sy_=1860/len(gx_)*kl,.34*kl;SKE=cv2.resize(SKE,(int(1860*kl),int(K0.shape[0]*sy_)),interpolation=cv2.INTER_AREA)
px=lambda x:(x if x<XA else XA+(x-XA)*RA if x<XB else x+xe-XB)*sx_;py=lambda y:y*sy_
for g in('verh','niz'):J[g]=[[px(a),py(b),px(c),py(d)] for a,b,c,d in J[g]]
g=J['golova'];x0g,y0g,x1g,y1g=px(g[0]),py(g[1]),px(g[2]),py(g[3]);hy=py(770.);SX,SY=30,540-hy/kl;W_=lambda x,y:(SX+x/kl,SY+y/kl);V_,N_=J['verh'],J['niz'];VT=[W_(*v[2:]) for v in V_];NT=[W_(*v[2:]) for v in N_];cgx=SX+px(2130)/kl
m=.75;fx,fy=20,-30;R_=Scena(13.6,59.6,-250,-330,2170,1210,kl,[(13.5,1080,540,.88),(15.4,1080,540,.88),(15.68,1080,235,.95),(16.6,1080,235,.95),(16.95,1500,480,1.3),(17.65,1500,480,1.3),(18.1,960,540,1.0),(19.45,960,540,1.0),(19.98,1310,470,1.25),(23.35,1310,470,1.25),(23.85,960,540,1.0),(25.2,960,540,1.0),(25.55,960,400,1.0),(26.7,960,400,1.0),(27.0,960,540,1.0),(54.6,960,540,1.0),(55.2,960,540,.88),(58.85,960,540,.88)]);s=R_
bl=lambda t:1-.80*float(sm((t-17.95)/1.1))-.2*float(sm((t-19.6)/5))
if 1:
    s.ris(RYB,m,fx,fy,[(None,[([(2330,960),(1700,1120),(1000,1130),(520,960)],14.5,15.3),([(450,640),(900,560),(1500,480),(2050,680),(2230,780)],15.7,16.55)])],zad=.25,wc=.45,shum=.25,rasb=1300,fade=bl,sdv=lambda t:(0,-150*sum(max(0,1-((t-a-h)/h)**2)*q for a,h,q in((16.95,.2,1),(17.35,.13,.42)))),zh=[
     (1800,330,430,150,dict(tv=[RYBA_T],pol=60,volna=(15,260,-1.9,lambda t:rz(t,15,17)))),(2230,480,100,190,dict(tv=[RYBA_T],pol=60,volna=(13,210,-2.4,lambda t:rz(t,15,17)))),
     (2057,700,25,25,dict(kraj=.75,sdvig=lambda t:(-15*okno(t,16.9,17.6,.18)+9*okno(t,17.6,18.6,.18),5*okno(t,16.9,17.6,.18)))),K(ROT,14,(2040,860),ugol=lambda t:3.5*okno(t,16.8,18.4)*abs(sn(t,1.6)))])
gr=[(None,[([(px(130),py(470)),(px(330),py(650)),(px(130),py(1050)),(px(480),hy)],18.15,18.62),([(px(480),hy-4),((px(480)+x0g)/2,hy+6),(x0g,hy)],18.84,19.42)])];sh_=(V_[1][0]-V_[0][0])*.5
for g_,Tn in((N_,(24.0,24.42,24.84)),(V_,(25.75,26.15,26.55))):
    d=-60 if g_ is V_ else 60
    for n,a in enumerate(Tn):bx,by,tx,ty=g_[n];gr.append(([(bx-sh_,by),(bx+sh_,by),(tx+sh_,ty+d),(tx-sh_,ty+d)],[([(bx,by),((tx+bx)/2+12,(ty+by)/2),(tx,ty)],a,a+.3,1)]))
gr.append(([(x0g-6,y0g-40),(SKE.shape[1],y0g-40),(SKE.shape[1],y1g+40),(x0g-6,y1g+40)],[([(x0g+12,hy),(x0g+25,y0g+12),((x0g+x1g)/2,y0g+30),(x1g-12,hy),((x0g+x1g)/2,y1g-30),(x0g+12,y1g-12)],20.05,20.95)]))
glaz=(px(2367),py(633));s.ris(SKE,1/kl,SX,SY,gr,zad=.22,wc=.45,shum=.25,rasb=1300,zh=[K([(px(60),py(400)),(px(400),py(400)),(px(430),hy),(px(400),py(1160)),(px(60),py(1160))],36,(px(500),hy),ugol=lambda t:rz(t,19.6,20)*4*sn(t,.7)),
 (*glaz,13,11,dict(kraj=.7,sdvig=lambda t:(poza(t,[(0,0),(21.3,-4),(22.6,3),(23.9,-4),(29.7,-4),(47.5,0),(50.4,3),(52.4,-4),(55.2,-4)],.35),poza(t,[(0,0),(23.9,3),(25.6,-3),(29.7,-4),(40.6,4),(47.5,0),(50.4,4),(53.2,0),(55.2,-3)],.35))))])
s.txt('Ужин',cgx,532,78,22.0,22.45);s.txt('сгорел',cgx,596,78,22.75,23.3)
# шесть костей: каждая сначала живёт на своей странице, потом летит на место
CV=[(255,178,92),(150,205,130),(255,150,120),(120,190,225),(110,196,196),(245,200,90)]
BONE=[] # имя, рисунок, начало страницы, конец, сторона предмета, размер надписи
for q in(('Люди','v1_telefon',26.95,29.75,0,270),('Методы','v2_kniga',30.3,32.95,1,230),('Оборудование','v3_duhovka',33.45,36.95,0,178),('Материалы','v4_ryby',37.55,40.65,1,186),('Измерения','v5_taimer',41.2,43.7,0,215),('Среда','v6_plita',44.25,46.85,1,270)):BONE.append(q)
PLITA=[[(208,315),(232,300),(250,285),(300,268),(300,245),(343,245),(343,268),(395,285),(408,300),(432,320),(432,335),(405,345),(440,375),(440,480),(800,600),(800,700),(120,700),(120,600),(215,480),(200,430),(70,395),(70,370),(110,372),(212,400),(215,380),(240,370),(236,345),(208,335)],
 [(468,375),(492,375),(492,345),(560,335),(558,318),(605,316),(608,330),(645,345),(650,330),(690,292),(704,297),(668,350),(670,375),(692,378),(692,395),(668,408),(700,440),(800,382),(818,390),(815,405),(700,460),(690,520),(800,600),(470,600),(470,450),(492,408),(470,395)]]
def zhiv(n,z,sh):
    """гнётся только пар; кот и хвосты поворачиваются целиком, без изгиба соседних предметов"""
    v=lambda t:rz(t,z,z+.3);O=lambda *q,**kw:oblast(1,*q,sh=sh,**kw)
    if n==2:return [O(330,120,130,75,volna=(10,80,-5,v),tv=[[(60,212),(590,212),(590,710),(60,710)]],pol=60)]
    if n==3:return [kontur(1,[(716,238),(795,140),(805,265),(795,392),(716,312)],30,sh,(690,275),ugol=lambda t:v(t)*9*sn(t,2.1))]
    if n==5:
        p=dict(tv=PLITA,pol=45);return [O(155,230,62,120,volna=(9,110,-5,v),**p),O(250,180,50,85,volna=(8,90,-6,v),**p),O(380,140,42,110,volna=(8,100,-5,v),**p),O(745,225,55,120,volna=(9,100,-5.5,v),**p),
         kontur(1,[(425,172),(470,142),(540,142),(572,170),(585,250),(585,300),(540,318),(455,318),(420,300),(398,262)],26,sh,(490,335),sdvig=lambda t:(0,-v(t)*15*max(0,sn(t,.9))),ugol=lambda t:v(t)*4*sn(t,.9),tv=PLITA,pol=12),
         kontur(1,[(597,180),(668,172),(672,215),(655,285),(625,296),(597,270)],24,sh,(628,335),ugol=lambda t:v(t)*9*sn(t,1.6),tv=PLITA,pol=12)]
    return []
def detali(n,z,P,al):
    v=lambda t:rz(t,z,z+.3)
    if n==1:return [Detal(P,al,[(459,232),(466,200),(492,183),(530,183),(566,203),(592,235),(606,288),(642,334),(722,410),(803,480),(825,513),(823,541),(802,553),(774,543),(700,456),(603,349),(560,322),(515,308),(478,279)],(795,517),lambda t:(v(t)*2.6*sn(t,1.0),0,0))]
    if n==5:return [Detal(P,al,[(227,300),(243,284),(298,268),(299,246),(344,246),(344,268),(394,283),(412,300),(402,316),(320,325),(240,318)],(320,312),lambda t:(v(t)*1.2*sn(t,3.6),0,-v(t)*5*abs(sn(t,3.6))),verh=296)]
    return []
class Vesh:
    """предмет косточки: живой рисунок без фона"""
    def __init__(s,n):
        N,f,a,b,st,z=BONE[n];s.n,s.N,s.a,s.b,s.z,s.col=n,N,a,b,z,CV[n];A=bez_fona(zagruz(f+'.jpg',1)).astype(np.float32);s.h,s.w=A.shape[:2];s.P=A[...,:3]*A[...,3:]/255;s.al=A[...,3].copy();s.det=detali(n,a+.9,s.P,s.al);s.zh=zhiv(n,a+.9,(s.h,s.w))
        i=np.argwhere(s.al>40);y0,x0=i.min(0);y1,x1=i.max(0);bw,bh=x1-x0,y1-y0;s.c=((x0+x1)/2-s.w/2,(y0+y1)/2-s.h/2);s.K=min(850/bw,(700 if n==2 else 800)/bh);s.X,s.Y=(560,548) if st==0 else (1365,548);s.Y+=50*(n==2);s.k=min(310/bw,225/bh);vx,vy=(VT+NT)[n]
        up=n<3;s.lx=vx+(-60,-40,45,-95,-5,40)[n];s.ly=vy+(-14 if up else 66);s.x=s.lx;s.y=(s.ly-66-108) if up else (s.ly+24+108);s.py=Pyatno(s.col,(4,9,14,23,31,37)[n]);s.kad=None
        l=nadpis(N,0,0,82,0,1,OR,False);s.lab=Spr(np.dstack([np.ones((*l.a.shape,3),np.float32)*OR,l.a*255]));s.ld=(l.x+l.a.shape[1]/2,l.y+l.a.shape[0]/2)
        if n==3:c=int(np.flatnonzero((s.al[:,150:330]>60).sum(0)==0).mean())+150 if ((s.al[:,150:330]>60).sum(0)==0).any() else 240;s.rez=c
    def spr(s,t):
        if s.kad and abs(s.kad[0]-t)<1e-6:return s.kad[1]
        P,al=ozhivit(s.P,s.al,s.zh,t) if s.zh else (s.P,s.al);S=np.dstack([P,al])
        for q in s.det:S=q.na(S,t)
        if s.n==4:
            u=np.floor((t-s.a)*2.5);u=(u+float(sm(((t-s.a)*2.5-u)*2.2)))*30+20;g=np.radians(u-90);M=np.zeros(al.shape,np.uint8);o=lambda q:(int((286+np.cos(g)*q)*16),int((322+np.sin(g)*q)*16));cv2.line(M,o(-28),o(118),255,11,cv2.LINE_AA,4);cv2.circle(M,(286*16,322*16),16*16,255,-1,cv2.LINE_AA,4);a=M[...,None].astype(np.float32)/255;S=S*(1-a)+a*np.array([206,52,40,255],np.float32)
        S=Spr(S,True);s.kad=(t,S);return S
    def zvon(s,t):return 5*sn(t,9)*max(0,sn(t,.75,.6))*rz(t,s.a+.7,s.a+.9) if s.n==0 else 0. # телефон дрожит
    def poz(s,t):
        """место на странице: x,y,масштаб по ширине, по высоте, поворот, плотность"""
        u=t-s.a-.12;X,Y,K_=s.X,s.Y,s.K
        if u<=0:return None
        p=pruzhina(u,0,.7)
        if s.n==0:return X-1300*(1-p),Y,K_,K_,-14*(1-p)+s.zvon(t),1
        if s.n==1:return X+90*(1-p),Y,K_*max(.02,p),K_*max(.02,p),24*(1-p)+1.2*sn(t,.4),1
        if s.n==4:
            f=.34;e=u/f
            if e<1:return X,Y-1100*(1-e*e),K_,K_,-9*(1-e),1
            w=u-f;return X,Y-95*abs(np.sin(w*8.5))*np.exp(-w*4.6),K_,K_,3*np.exp(-w*4)*np.sin(w*16),1
        if s.n==5:e=float(sm(u/.8));return X,Y+50*(1-e),K_*(.86+.14*e),K_*(.86+.14*e),1.0*sn(t,.5),e
        return X,Y,K_,K_,.8*sn(t,.45),1
    def ris(s,B,x,y,kx,ky,rot,p,t,S=None):
        c,q=np.cos(np.radians(rot)),np.sin(np.radians(rot));a,b=s.c[0]*kx,s.c[1]*ky;(S or s.spr(t)).na(B,x-c*a+q*b,y-q*a-c*b,kx,ky,rot,p)
    def poverh(s,B,t):
        """перелёт на своё место"""
        e=float(sm((t-s.b)/.5));l=lambda a,b:a+(b-a)*e;g=s.poz(s.b) if s.n!=2 else (s.X,s.Y,s.K,s.K,0,1);x,y=l(s.X,s.x),l(s.Y,s.y)-90*np.sin(np.pi*e);s.py.na(B,x,y,np.exp(l(0,np.log(380/1118))),1.);k=np.exp(l(np.log(s.K),np.log(s.k)));s.ris(B,x,y,k,k,l(g[4],0)+14*np.sin(np.pi*e)*(1 if s.n%2 else -1),1,t)
    def na_meste(s,sc):
        """на схеме, после прилёта"""
        T=(52.5+s.n*.3,)
        def f(B,t):
            if t<s.b+.5:return
            w=t-s.b-.5;k=s.k*(1+.2*np.exp(-w*6)*np.sin(w*20+.1));dy=-15*sum(max(0,1-((t-q-.13)/.13)**2) for q in T);X=lambda x:(x-sc.x0)*sc.k;Y=lambda y:(y-sc.y0)*sc.k
            s.py.na(B,X(s.x),Y(s.y),380/1118*sc.k);s.ris(B,X(s.x),Y(s.y+dy),k*sc.k,k*sc.k,s.zvon(t)*.8,1,t);p=pruzhina(t,s.b+.4,.5);s.lab.na(B,X(s.lx+s.ld[0]),Y(s.ly+s.ld[1]),p*sc.k)
        return f
VE=[Vesh(n) for n in range(6)]
for v in VE:R_.dop.append(v.na_meste(R_))
R_.n0dop=26.9
BUM=bumaga(1080,1920)
class Stranica:
    """лист во весь экран, точка листа равна точке экрана"""
    def __init__(s,a):s.a=a;s.x0=s.y0=0;s.k=1.;s.L=[];s.puti=[];s.fon=[];s.dop=[]
    q,_p,txt,ris,maz,pr=Scena.q,Scena._p,Scena.txt,Scena.ris,Scena.maz,Scena.pr
    def tochka(s,x,y,t):return x,y
    def ekran(s,t):
        B=BUM.copy()
        for f in s.fon+[(lambda B,t,l=l:l.na(B,t)) for l in s.L]+s.dop:f(B,t)
        return B
ST=[]
def bez_poseredine(v): # большая рыба плывёт за маленькой
    a=v.al.copy();b=v.al.copy();xx=np.arange(v.w);a[:,v.rez:]=0;b[:,:v.rez]=0;return [Spr(np.dstack([v.P*(m>0)[...,None],m]),True) for m in(a,b)]
for v in VE:
    s=Stranica(v.a);ST.append(s);s.fon.append(lambda B,t,v=v:v.py.na(B,v.X,v.Y,1.,float(1-(1-np.clip((t-v.a-.05)/.6,0,1))**3)))
    tx=1370 if v.X<960 else (425 if v.n==3 else 460);W0=v.a+(.8 if v.n==5 else .62);s.txt(v.N,tx,710 if v.n==0 else 640,v.z,W0,W0+(.85 if len(v.N)>8 else .65),INK);s.L[-1].fade=lambda t,b=v.b:1-rz(t,b,b+.18)
    if v.n==2: # духовку рисует рука
        A=zagruz('v3_duhovka.jpg',1);h,w=A.shape[:2];x0=v.X-(w/2+v.c[0])*v.K;y0=v.Y-(h/2+v.c[1])*v.K;s.ris(A,v.K,x0,y0,[(None,[([(w*.2,h*.42),(w*.75,h*.36),(w*.8,h*.5),(w*.3,h*.55),(w*.3,h*.75),(w*.8,h*.85)],v.a+1.95,v.a+2.75)])],zad=.15,wc=.35,shum=.2,rasb=1300);l=s.L[-1];l.fade=lambda t,q=v.a+3.0:0. if t>=q else 1.
        def pech(B,t,v=v):
            if t>=v.a+3.0:v.ris(B,v.X,v.Y,v.K,v.K,0,1,t)
        s.dop.append(pech);s.dop.append(svet_:=(lambda B,t,v=v:GL(B,v,t)))
    elif v.n==3:
        SA=bez_poseredine(v)
        def plyvut(B,t,v=v,SA=SA):
            u=t-v.a
            for i,S_ in enumerate(SA):
                p=1-(1-np.clip((u-.12-.38*i)/(.95),0,1))**3;g=rz(t,v.b-.35,v.b);x=v.X+1500*(1-p)+(1-g)*p*((-26+22*sn(t,.8)) if i==0 else 16*sn(t,.55));y=v.Y+(1-g)*(26*sn(t,1.0,i*1.3)+90*np.sin(3*p)*(1-p));v.ris(B,x,y,v.K,v.K,(1-g)*(5*sn(t,1.0,i*1.3+1.2)),1,t,S_)
        s.dop.append(plyvut)
    else:
        def vyh(B,t,v=v):
            g=v.poz(t)
            if g:v.ris(B,*g,t)
        s.dop.append(vyh)
for i in range(9): # пар над плитой
    a=44.3+i*.09;s=ST[5]
    def par(B,t,a=a,i=i):
        u=(t-a)/1.0
        if 0<u<1:PUF.na(B,VE[5].X+(-330+82*i),760-(260+30*(i%3))*u**.7,1.3*(.5+.7*u),None,25*(i%2*2-1)*u,.9*min(1,u*6)*(1-u))
    s.dop.append(par)
def GL(B,v,t): # духовка дышит жаром
    p=rz(t,v.a+2.3,v.a+2.8)*(.30+.22*sn(t,1.1))
    if p>.01:
        x,y=v.X+(325-v.w/2-v.c[0])*v.K,v.Y+(490-v.h/2-v.c[1])*v.K;y0,x0=int(y-230),int(x-300);gy,gx=np.mgrid[0:460,0:600].astype(np.float32);G=np.exp(-((gx-300)/170)**2-((gy-230)/110)**2)[...,None]*np.array([1,.62,.18],np.float32)*p;R=B[y0:y0+460,x0:x0+600];R+=(255-R)*G
PUF=Spr(DYM)
# название: рыба проплывает под надписью
TI=Stranica(47.9);PT=Pyatno((110,196,196),52,1750,980,.42);TI.fon.append(lambda B,t:PT.na(B,960,520,1.,float(1-(1-np.clip((t-47.95)/.7,0,1))**3)));SKs=Spr(bez_fona(SKE))
TI.txt('Диаграмма',960,680,250,48.4,49.05);TI.txt('Исикавы',960,910,250,49.2,49.8)
def plyv(B,t):
    e=np.clip((t-48.3)/1.9,0,1);SKs.na(B,-700+(e*.5+.5*float(sm(e)))*1760,250+22*sn(t,.9),.62,.62,3.5*sn(t,.9,1.2))
TI.dop.append(plyv)
s=R_;uh=lambda t:1-rz(t,52.6,53.2);pad=lambda t:(0,1100*max(0,t-52.35)**2);n0=len(s.L);s.txt('Кто',1672,835,122,50.95,51.17,INK);s.txt('виноват?',1672,945,122,51.24,51.62,INK);Z2=nakl(ZACH,-2,.42);s.maz(Z2,470/Z2.shape[1],1672,915,[(1,.4),(.5,.45),(0,.6)],51.84,52.14)
for l in s.L[n0:]:l.fade,l.sdv=uh,pad
LR,LM=178,1.42 # лупа: радиус стекла и увеличение
def lupa_risunok():
    """оправа и ручка, рисуются кодом; центр стекла в середине картинки"""
    k=2;n=int(LR*2.9)*2;c=n*k//2;f=16;I=np.zeros((n*k,n*k,3),np.float32);A=np.zeros((n*k,n*k),np.float32);g=noise(n,n,[90,34,12],77);g=cv2.resize(g,(n*k,n*k))
    def pl(m,col,ten=0.):
        nonlocal I,A
        m=cv2.GaussianBlur(m,(0,0),.8).astype(np.float32)/255;C=np.array(col,np.float32)*(.80+.36*g[...,None]);C=C+ten*(np.arange(n*k)/(n*k)-.5)[:,None,None]*-90;I=I*(1-m[...,None])+np.clip(C,0,255)*m[...,None];A=np.maximum(A,m)
    Z=lambda:np.zeros((n*k,n*k),np.uint8);R=LR*k;w=[np.cos(np.radians(48)),np.sin(np.radians(48))];T=lambda a,b:(int(c+w[0]*a-w[1]*b),int(c+w[1]*a+w[0]*b))
    def brus(a,b,h1,h2,col,ob=10,ten=0):
        P=np.array([T(a,-h1),T(b,-h2),T(b,h2),T(a,h1)],np.int32)
        for e,cl in((ob,INK),(0,col)):m=Z();cv2.fillPoly(m,[P],255,cv2.LINE_AA);cv2.circle(m,T(b,0),h2,255,-1,cv2.LINE_AA);m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e+1,e+1))) if e else m;pl(m,cl,ten)
    brus(R+20,R+66,20,20,(190,196,200));brus(R+66,R+330,30,40,(226,122,44),12);m=Z();cv2.line(m,T(R+95,-12),T(R+310,-20),255,9,cv2.LINE_AA);pl(m,(250,184,120))
    m=Z();cv2.circle(m,(c,c),R+16,255,52,cv2.LINE_AA);pl(m,INK);m=Z();cv2.circle(m,(c,c),R+16,255,34,cv2.LINE_AA);pl(m,(196,204,208),1);m=Z();cv2.ellipse(m,(c,c),(R+20,R+20),0,195,262,255,8,cv2.LINE_AA);pl(m,(252,252,250))
    S=np.dstack([I,A*255]);S[...,:3]*=A[...,None];return Spr(cv2.resize(S,(n,n),interpolation=cv2.INTER_AREA),True)
LUP=lupa_risunok();LO=[(54.75,2350,1420)]+[(55.3+i*.62,VE[n].x,VE[n].y) for i,n in enumerate((5,4,3,0,1,2))] # остановки лупы
def lupa_gde(t):
    if t<=LO[0][0] or t>=59.2:return None
    if t>58.72:e=float(sm((t-58.72)/.46));return LO[-1][1]+e*900,LO[-1][2]-e*700,8*e
    for (a,x,y),(b,X,Y) in zip(LO,LO[1:]):
        if t<=b:
            d=.36 if a>55 else b-a;e=float(sm((t-(b-d))/d));q=np.sin(np.pi*e);return x+(X-x)*e,y+(Y-y)*e+(34*q if abs(Y-y)<200 else 0),6*q
    return LO[-1][1],LO[-1][2],0.
def lupa(B,t):
    g=lupa_gde(t)
    if g is None:return
    k=R_.k;x,y=(g[0]-R_.x0)*k,(g[1]-R_.y0)*k;y+=3*sn(t,.8);R=LR*k;h,w=B.shape[:2];x0,x1,y0,y1=max(0,int(x-R-2)),min(w,int(x+R+2)),max(0,int(y-R-2)),min(h,int(y+R+2))
    if x1>x0+4 and y1>y0+4:
        gy,gx=np.mgrid[y0:y1,x0:x1].astype(np.float32);C=cv2.remap(B,np.float32(x+(gx-x)/LM),np.float32(y+(gy-y)/LM),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);d=np.hypot(gx-x,gy-y);m=np.clip(R-d,0,1)[...,None];C=C+(255-C)*(.10*np.clip(1-np.hypot(gx-x+R*.45,gy-y+R*.45)/(R*.6),0,1))[...,None];C*=(1-.16*np.clip((d/R-.80)/.2,0,1)**2)[...,None];q=B[y0:y1,x0:x1];q*=1-m;q+=C*m
    LUP.na(B,x,y,k,k,g[2])
R_.dop.append(lupa)
okx,oky=VE[2].x+(325-VE[2].w/2-VE[2].c[0])*VE[2].k,VE[2].y+(490-VE[2].h/2-VE[2].c[1])*VE[2].k;R_.kam+=[(59.75,okx,oky,4.2)]
def svet(sc,x,y,rx,ry,f,col=(255,150,40)):
    """тёплый свет поверх листа"""
    rx,ry=rx*sc.k,ry*sc.k;X,Y=(x-sc.x0)*sc.k,(y-sc.y0)*sc.k;x0,x1,y0,y1=max(0,int(X-rx*2)),min(sc.w,int(X+rx*2)),max(0,int(Y-ry*2)),min(sc.h,int(Y+ry*2));gy,gx=np.mgrid[y0:y1,x0:x1].astype(np.float32);G=(np.exp(-((gx-X)/rx)**2-((gy-Y)/ry)**2)[...,None]*np.array(col,np.float32)/255)
    def g(B,t):
        v=f(t)
        if abs(v)>.004:R=B[y0:y1,x0:x1];R+=(255-R)*G*v if v>0 else R*G*v
    return g
S.append(R_)
# 3. Проверяем духовку
s=Scena(59.6,69.1,-250,-400,2170,1150,1.22,[(59.5,640,150,1.2),(60.98,640,150,1.2),(61.28,640,460,1.2),(61.92,640,460,1.2),(62.2,1205,400,1.0),(62.86,1205,400,1.0),(63.15,960,430,1.0),(64.55,960,430,1.0),(64.95,1330,540,1.4),(66.45,1330,540,1.4),(66.88,960,440,1.0),(68.1,960,440,1.0),(68.4,960,430,1.0),(69.8,960,430,1.0)]);s.tr=[(65.98,26)];S.append(s)
s.ris(CH,k0,0,0,[(None,[([(200,350),(460,460),(860,260),(980,480),(640,620)],60.25,60.95),([(1100,1000),(840,860),(700,1250),(300,1100),(200,1280)],61.3,61.9)]),([(1480,150),(2700,150),(2700,1400),(1480,1400)],[([(1700,980),(1640,700),(2040,330),(2430,560),(2440,980),(2040,1200)],62.2,62.85)])],zad=.22,wc=.45,shum=.25,rasb=1300,zh=[
 K([(690,330),(760,150),(900,90),(1050,150),(1090,330),(1050,520),(960,585),(860,570),(740,470)],45,(960,600),ugol=lambda t:poza(t,[(0,0),(62.9,-4),(63.7,3),(64.6,-2),(65.95,8),(66.9,3),(68.3,-3)],.45),sdvig=lambda t:(0,poza(t,[(0,0),(65.95,-26),(66.3,0)],.3)))])
puf(s,330,330,[65.9,66.15,66.4,66.7,67.1,67.6],.6,260)
s.dop.append(svet(s,400*k0,740*k0,150,190,lambda t:rz(t,62,62.6)*(.12+.10*sn(t,.9)+.05*sn(t,2.3))+.3*rz(t,65,66)))
s.txt('180°',165,112,120,63.2,63.65,OR);s.pr(STN,poyav(352,118,128/STN.shape[0],63.75,5,1.1))
def ug(t):
    d=t-64.75
    if d<=0:return 118.+1.2*sn(t,1.1)
    e=float(sm(d/1.35));return 118+(UG-118)*e+(3.2*np.exp(-(d-1.2)*3.2)*np.sin((d-1.2)*13)+.9*sn(t,7) if d>1.2 else 0)*min(1,max(0,(d-1.2)/.12))
s.dop.append(strelka(s,0,0,k0,ug,62.5));DX,DY=CX*k0,CY*k0;s.dop.append(svet(s,DX,DY,330,330,lambda t:rz(t,65.6,66.2)*(.12+.10*sn(t,1.3)),(255,40,20)))
s.txt('250°',DX,DY+196,130,65.85,66.5,OR)
Kv,Kn=KOL.copy(),KOL.copy();hk=KOL.shape[0];gk=np.clip((np.arange(hk)-hk/2)/10+.5,0,1)[:,None];Kv[...,3]=Kv[...,3]*(1-gk);Kn[...,3]=Kn[...,3]*gk;mk=872/max(KOL.shape[:2])
s.maz(Kv,mk,DX,DY+6,[(.02,.5),(.12,.2),(.5,.02),(.88,.2),(.98,.5)],66.95,67.35,ruka=False);s.maz(Kn,mk,DX,DY+6,[(.98,.5),(.86,.84),(.5,.98),(.14,.84),(.02,.5)],67.35,67.75,ruka=False)
s.txt('Главная причина',DX,78,100,68.42,69.0)
# 4. Золотистая рыба
s=Scena(69.1,73.95,-250,-440,2170,1150,1.22,[(69.1,960,215,1.05),(70.95,960,215,1.05),(71.3,960,550,1.02),(72.1,960,536,1.0),(72.35,1000,600,1.22),(73.0,1000,600,1.24),(73.35,960,536,1.0),(74.2,960,536,1.02)]);S.append(s)
rad=lambda t:rz(t,72.2,72.5);pr_=lambda t,hz,f=0:abs(sn(t,hz/2,f))
s.ris(FIN,k0,0,0,[(None,[([(620,340),(900,300),(1100,240),(1300,560),(1700,600),(2060,540),(2420,760)],69.85,70.85),([(2350,1150),(1900,1180),(1500,1040),(1100,1200),(500,1180)],71.35,72.15)])],zad=.2,wc=.45,shum=.25,rasb=1100,zh=[
 K([(1530,850),(1590,700),(1700,470),(1870,530),(1880,670),(1700,750),(1610,880)],45,(1540,850),ugol=lambda t:rad(t)*7*sn(t,1.6)),
 K([(815,330),(870,160),(1030,90),(1160,190),(1210,400),(1190,500),(1120,565),(1000,555),(930,490),(860,440)],36,(1070,590),ugol=lambda t:rad(t)*4*sn(t,1.1)),K([(465,600),(480,430),(560,310),(690,265),(810,340),(845,430),(850,560),(800,590),(710,590),(680,720),(520,720)],32,(720,640),ugol=lambda t:rad(t)*4*sn(t,1.3,1)),
 K([(1930,630),(1938,480),(2085,410),(2245,430),(2240,600),(2180,695),(2100,732),(2000,732),(1940,700)],40,(2050,745),ugol=lambda t:rad(t)*4*sn(t,1.4,2)),K([(1845,725),(1938,725),(1942,880),(1880,900)],24,(1890,900),sdvig=lambda t:(rad(t)*8*pr_(t,5),0)),K([(1946,740),(2000,745),(2008,860),(1950,880)],24,(1980,880),sdvig=lambda t:(-rad(t)*8*pr_(t,5),0)),
 K([(2215,760),(2220,640),(2280,520),(2375,520),(2355,640),(2300,760),(2290,790),(2245,790)],30,(2275,860),ugol=lambda t:rad(t)*8*sn(t,2.2)),K([(2312,870),(2312,700),(2450,655),(2565,715),(2575,850),(2515,925),(2430,935),(2345,910)],36,(2430,950),tv=[STUL],ugol=lambda t:rad(t)*5*sn(t,2.2,1)),svecha(805,1000,0),svecha(1972,1022,1.3),svecha(2046,1060,2.6)])
for x,y,m_,a in((1010,650,.62,72.2),(1340,690,.8,72.35),(1180,590,.5,72.5)):s.pr(BLE,poyav(x,y,m_*150/BLE.shape[0]*1.3,a,12,.7))
rg=np.random.default_rng(6)
for n in range(54): # праздничные мазки сверху
    h,w=34,20;M=np.zeros((h*2,w*2),np.uint8);cv2.ellipse(M,(w,h),(int(w*.62),int(h*.62)),0,0,360,255,-1,cv2.LINE_AA);c=np.array([(236,98,28),(255,196,60),(38,132,132),(214,60,52),(104,160,70)][n%5],np.float32);I_=np.dstack([np.ones((h*2,w*2,1),np.float32)*c*(.86+.22*noise(h*2,w*2,[22,9],n)[...,None]),M.astype(np.float32)*.92]);I_[...,:3]=np.clip(I_[...,:3],0,255)
    x_,v_,a_,fz=rg.uniform(40,1880),rg.uniform(420,720),72.1+rg.uniform(0,1.1),rg.uniform(0,6)
    s.pr(I_,lambda t,x_=x_,v_=v_,a_=a_,fz=fz:None if t<a_ else (x_+38*np.sin(2.2*t+fz),-40+v_*(t-a_),.62,40*np.sin(3.1*t+fz)+fz*57,.95))
# 5. Три шага
s=Scena(73.95,81.1,0,0,1920,1080,1.2,[(74,960,540,1.0),(81.3,960,540,1.03)]);S.append(s)
p1=TMP+'/diagramma.png'
def sdelat_vinetku():
    B=R_.ekran(54.75);cv2.imwrite(p1+'.t.png',cv2.cvtColor(np.clip(B*1.05,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR));os.replace(p1+'.t.png',p1);R_.B=None
if not os.path.exists(p1):sdelat_vinetku()
V1=bez_fona(zagruz(p1,1));CHs=CH.copy().astype(np.float32);A_=STR[...,3:]/255;CHs[CY-r0:CY+r0,CX-r0:CX+r0]=CHs[CY-r0:CY+r0,CX-r0:CX+r0]*(1-A_)+STR[...,:3]*A_;V2=bez_fona(CHs[190:1350,1470:2620].astype(np.uint8));V3=bez_fona(FIN)
def shag(i,V,m,x,y,a,t1,t2,b,dx,dy,rot):
    s.pr(V,vlet(x,y,m,a,dx,dy,rot));s.txt(str(i),x-222,178,150,a+.25,a+.45,OR,ruka=False);s.txt(t1,x,828,92,b-1.05,b-.6);s.txt(t2,x,920,92,b-.5,b)
shag(1,V1,.315,325,480,74.35,'Соберите','все версии',75.9,-900,0,-25);shag(2,V2,.42,960,480,76.15,'Проверьте','каждую',77.75,0,-900,40);shag(3,V3,.215,1590,480,78.3,'Примите','решение',79.95,900,0,25)
s.pr(STV,poyav(652,476,140/STV.shape[1],75.95,2,.6));s.pr(STV,poyav(1268,476,140/STV.shape[1],77.85,2,.6));s.pr(GAL,poyav(1770,205,170/GAL.shape[0],80.1,9,1.2))
# 6. Вопрос зрителю
s=Scena(81.1,99,0,0,1920,1080,1.2,[(81.0,960,540,1.0),(86,960,560,1.05)]);S.append(s)
v6=lambda t:rz(t,82,82.6)
s.ris(RYB,.6,135,5,[(None,[([(300,800),(1300,700),(2400,800)],80.6,81.0,1)])],zad=.02,wc=.1,shum=.05,rasb=9000,ruka=False,sdv=lambda t:(0,-170*sum(max(0,1-((t-a-h)/h)**2)*q for a,h,q in((82.15,.2,1),(82.55,.13,.4),(83.75,.18,.7)))),zh=[(1800,330,430,150,dict(tv=[RYBA_T],pol=60,volna=(15,260,-1.9,v6))),(2230,480,100,190,dict(tv=[RYBA_T],pol=60,volna=(13,210,-2.4,v6))),
 (2057,700,25,25,dict(kraj=.75,sdvig=lambda t:(-12*okno(t,82.2,83.7,.25)-2*okno(t,84,87,.2),-14*okno(t,82.2,83.7,.25)+8*okno(t,84,87,.2)))),K(ROT,14,(2040,860),ugol=lambda t:3.5*okno(t,81.8,83.6)*abs(sn(t,2.2)))])
s.txt('А какая рыба сгорела у вас?',960,985,150,81.95,83.5,INK)
# одна рука: пути по порядку, в точках экрана
P=[]
for sc in S+ST+[TI]:
    for C in sc.puti:
        if len(C)<200:n=np.linspace(C[0,2],C[-1,2],max(8,int((C[-1,2]-C[0,2])*150)));C=np.c_[[np.interp(n,C[:,2],C[:,q]) for q in range(4)]].T;C[:,2]=n
        P.append(np.array([(*sc.tochka(x,y,t),t,d) for x,y,t,d in C]))
P.sort(key=lambda p:p[0,2])
for p,q in zip(P,P[1:]):assert q[0,2]>=p[-1,2]-1e-6,('пути пересеклись',p[[0,-1],2],q[[0,-1],2])
HOD=Hod(P,DUR,pis=PIS,lev=[VE[2].a+1.95],raz=[13.6]+[v.a for v in VE]+[v.b for v in VE]+[47.9,50.35,59.6,69.1,73.95,81.1]);ruka_gde=HOD
SMY=noise(270,480,[90,36,12],12)*.6+np.linspace(0,.4,480,dtype=np.float32)[None];SMY=(SMY-SMY.min())/(SMY.max()-SMY.min());SMY=cv2.resize(SMY,(1920,1080),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32);VIN=(1-.10*np.clip(np.hypot((xx-960)/1100,(yy-540)/720)-.55,0,1)**1.6)[...,None]*np.array([1,.995,.985],np.float32)
RK=None
# порядок кадров: начало, лист, способ смены, длительность, цвет или место
SM=[(0,S[0],'',0,0),(13.6,R_,'dym',1.0,(206,209,214))]
for v,p,(sp,d_,c_) in zip(VE,ST,(('kraska',.6,((255,178,92),620,560)),('kniga',.6,0),('kraska',.6,((236,98,28),560,560)),('volna',.65,(70,150,200)),('list',.45,(0,1)),('dym',.8,(222,226,230)))):SM+=[(v.a,p,sp,d_,c_),(v.b,R_,'sliv',.5,v)]
SM+=[(47.9,TI,'kraska',.6,((60,150,155),960,540)),(50.35,R_,'kniga',.55,0),(59.6,S[2],'okno',.5,0),(69.1,S[3],'kniga',.6,0),(73.95,S[4],'list',.45,(-1,0)),(81.1,S[5],'dym',.85,(206,209,214))]
hy_,wy_=540,960;NZ=[cv2.resize(noise(270,480,q,sd),(1920,1080),interpolation=cv2.INTER_CUBIC) for q,sd in(([105,42,18],31),([90,34,13,6],12))];TX=(.86+.24*NZ[1])[...,None]
def smena(A,B,vid,u,c):
    if vid=='kraska': # краска растекается кругом, внутри новая страница
        cl,x,y=c;e=u*u*(3-2*u)*1.0;R=e*1500+20;q=np.hypot(xx-x,yy-y)+(NZ[0]-.5)*330;o=np.clip((R+190*np.sin(np.pi*min(1,u*1.05))**.7-q)/22,0,1)[...,None];m=np.clip((R-q)/10,0,1)[...,None]
        if u>.97:m=np.maximum(m,(u-.97)/.03)
        I=A*(1-o)+np.array(cl,np.float32)*TX*o;return I*(1-m)+B*m
    if vid=='dym': # дым поднимается, закрывает лист и рассеивается
        f=(1080-yy)/1080*.62+NZ[1]*.5;a=np.clip((u*2.35-f)/.16,0,1);b=np.clip((u*2.35-1.12-(NZ[0]*.7+f*.35))/.3,0,1);b=b*b*(3-2*b);k=np.clip((u-.42)/.1,0,1);D=np.array(c,np.float32)*(.84+.26*NZ[0]+.10*NZ[1])[...,None];kr=(np.exp(-((u*2.35-f-.05)/.045)**2)*.25)[...,None];D=np.minimum(255,D*(1-kr));I=A*(1-k)+B*k;m=(a*(1-b))[...,None];return I*(1-m)+D*m
    if vid=='kniga': # верхний лист снимают: он уезжает влево и поворачивается, рисунок на нём не сжимается
        e=float(sm(u));M=cv2.getRotationMatrix2D((0,1500),-15*e,1);M[:,2]+=(-2050*e,-60*e);P=cv2.warpAffine(A,M,(1920,1080),flags=cv2.INTER_LINEAR);m=cv2.warpAffine(np.full((1080,1920),255,np.uint8),M,(1920,1080)).astype(np.float32)/255;M[0,2]+=26;q=cv2.resize(cv2.GaussianBlur(cv2.resize(cv2.warpAffine(np.full((1080,1920),1,np.float32),M,(1920,1080)),(480,270)),(0,0),9),(1920,1080));I=B*(1-.34*q[...,None]);m=m[...,None];return I*(1-m)+P*m
    if vid=='volna': # волна справа налево
        e=float(sm(u));X=2250-e*2700;f=X+70*np.sin(yy/115+u*9)+34*np.sin(yy/47-u*13);m=np.clip((xx-f-240)/8,0,1)[...,None];o=np.clip((xx-f)/8,0,1)[...,None];o2=np.clip((xx-f-120-20*np.sin(yy/60+u*7))/8,0,1)[...,None];C=np.array(c,np.float32);I=A*(1-o)+(C*.45+140)*TX*o;I=I*(1-o2)+C*TX*o2;return I*(1-m)+B*m
    if vid=='okno': # влетаем в окошко духовки
        e=float(sm(u));w,h=190+e*1100,118+e*700;q=np.maximum(np.abs(xx-960)-w+60,0)**2+np.maximum(np.abs(yy-540)-h+60,0)**2;q=np.sqrt(q)-60;m=np.clip(-q/6,0,1)*min(1,u*5);g=np.exp(-np.maximum(q,0)/90)*(1-e)*.85*min(1,u*5);I=A+(np.array((255,160,50),np.float32)-A)*g[...,None];I=I*(1-m[...,None])+B*m[...,None];return I
    dx,dy=c;e=float(sm(u));X,Y=round(dx*e*1920),round(dy*e*1080);sd=lambda I,x,y:cv2.warpAffine(I,np.float32([[1,0,x],[0,1,y]]),(1920,1080));return sd(A,X,Y)+sd(B,X-dx*1920,Y-dy*1080)
def kadr(t):
    global RK
    if RK is None:RK=Ruka()
    i=max(j for j,q in enumerate(SM) if q[0]<=t or j==0);a,sc,vid,d_,c=SM[i];u=(t-a)/d_ if d_ else 2
    if vid=='sliv' and u<1: # страница тает, предмет летит на косточку
        e=rz(u,0,.8);I=R_.ekran(t)*e+BUM*(1-e);ST[c.n].L[0].na(I,t);c.poverh(I,t)
    else:
        I=sc.ekran(t)
        if u<1:I=smena(SM[i-1][1].ekran(t),I,vid,u,c)
    g=ruka_gde(t)
    if g:RK.na(I,*g)
    I*=VIN;return np.clip(I+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    r=sys.argv[1]
    if r=='snim':
        os.makedirs(sys.argv[2],exist_ok=True)
        for t in map(float,sys.argv[3:]):cv2.imwrite(f'{sys.argv[2]}/{t:05.2f}.jpg',cv2.cvtColor(kadr(t),cv2.COLOR_RGB2BGR),[1,92])
    if r=='vremya': # каждый штрих отдельно
        o=[]
        for p in P:
            q=np.flatnonzero(np.diff(np.r_[0,p[:,3]>.5,0].astype(int)))
            for a,b in q.reshape(-1,2):
                c=p[a:b]
                if len(c)>2:o.append([round(float(c[0,2]),3),round(float(c[-1,2]),3),round(float(np.hypot(*np.diff(c[:,:2],axis=0).T).sum())),round(float(c[:,0].mean()))])
        json.dump(o,open(sys.argv[2],'w'))
    if r=='video':
        a,b=float(sys.argv[3]),float(sys.argv[4]);ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        for n in range(round(a*FPS),round(b*FPS)):ff.stdin.write(kadr(n/FPS).tobytes())
        ff.stdin.close();ff.wait()
