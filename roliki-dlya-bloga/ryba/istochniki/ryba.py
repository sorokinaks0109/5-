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
s=Scena(0,13.95,-250,-70,2170,1150,1.22,[(0,560,470,1.22),(1.88,560,500,1.22),(2.24,1400,560,1.22),(3.76,1400,560,1.22),(4.1,960,536,1.01),(6.7,960,536,1.01),(7.25,1090,620,1.55),(7.75,1090,620,1.55),(8.15,470,420,1.55),(8.75,480,420,1.55),(9.1,1560,500,1.5),(9.6,1555,500,1.5),(10.0,960,536,1.01),(13.4,960,536,1.01),(14.3,1112,640,1.5)]);S.append(s)
papa=[(880,100),(1400,100),(1400,440),(1560,650),(1560,120),(1862,120),(1800,720),(1880,900),(1860,1010),(1600,1190),(1590,1500),(1040,1500),(1040,1260),(870,1150),(880,800),(960,560)]
s.ris(SEM,k0,0,0,[(None,[([(600,330),(720,440),(500,560),(640,680)],.3,.85),([(470,820),(720,900),(560,1120),(280,1200),(750,1250)],1.22,1.84),([(1980,560),(2140,520),(2100,740),(2380,690),(2520,800)],2.3,2.85),([(2420,1050),(2060,940),(1800,1160),(2300,1210)],3.2,3.75)]),(papa,[([(1050,250),(1260,170),(1290,430),(1130,540),(1280,620)],4.2,5.0),([(1000,900),(1120,1250),(1420,1290),(1500,1000),(1690,960)],5.4,6.25),([(1610,420),(1720,260),(1640,640)],6.6,6.95)])],zad=.28,wc=.5,shum=.3,zh=[
 (1660,470,125,400,dict(volna=(20,340,-3.6,lambda t:rz(t,6.9,7.5)))),(1395,850,42,110,dict(volna=(8,150,-4,lambda t:rz(t,6.9,7.5)))),svecha(812,1008,0),svecha(1980,1022,1.3),svecha(2052,1062,2.6),
 K([(425,430),(500,300),(720,300),(785,470),(775,650),(700,625),(650,590),(610,690),(430,680),(405,540)],50,(640,630),ugol=lambda t:poza(t,[(0,0),(1.75,-3),(4.2,2.5),(5.4,0),(8.25,5),(8.55,2.5),(8.75,5),(10.5,-2),(11.1,5),(11.5,2),(11.8,5),(12.7,-2)])),
 K([(955,300),(1000,140),(1230,90),(1370,240),(1380,480),(1310,585),(1180,590),(1090,520),(990,460)],55,(1210,600),ugol=lambda t:poza(t,[(0,0),(7.35,3.5),(8.2,-4.5),(9.2,5),(10.4,1),(11.0,-5),(11.4,4),(12.6,0)]),sdvig=lambda t:(0,poza(t,[(0,0),(10.45,16),(12.7,0)]))),
 K([(1915,630),(1925,480),(2080,410),(2240,430),(2235,590),(2175,685),(2095,722),(1990,720),(1930,695)],45,(2040,735),ugol=lambda t:poza(t,[(0,0),(3.7,-3),(5,0),(9.2,-6),(9.4,3),(9.6,-6),(10.45,3),(10.7,-6),(10.95,3),(11.2,-6),(11.5,3),(11.8,-5),(12.7,0)],.4)),
 K([(2285,800),(2320,660),(2520,640),(2585,750),(2555,900),(2440,925),(2340,910),(2280,890)],42,(2430,940),ugol=lambda t:poza(t,[(0,0),(3.8,3),(5,-2),(9.3,-5),(10.6,4),(11.3,-4),(12.0,3),(12.8,0)]))])
puf(s,1190,560,[7.0,7.35,7.7,8.0,9.9,10.6,11.3,12.0],.42,300)
nad=lambda t:(0,1500*max(0,t-13.3)**2);n0=len(s.L)
s.pr(OB,lambda t,f=poyav(1640,196,470/OB.shape[1],9.75,1.6,.7,b=13.35):f(t))
s.pr(s_tekstom(OB,'Ты!',190,250,True),poyav(215,140,300/OB.shape[1],10.95,3,1.1,b=13.35))
s.txt('Это ты',1645,162,84,10.4,10.9,OR);s.txt('не уследил!',1645,238,84,11.1,11.95,OR);Z1=nakl(ZACH,13);s.maz(Z1,450/Z1.shape[1],1648,172,[(0,.9),(.5,.5),(1,.1)],12.62,12.95)
for l in s.L[-3:]:l.fade=lambda t:1-rz(t,13.35,13.65)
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
m=.933;fx,fy=-225,-160;R_=Scena(13.95,59.75,-330,-260,2310,1340,1,[(13.9,1052,560,.86),(16.7,1052,560,.83),(17.0,1500,500,1.25),(17.7,1500,500,1.25),(18.15,960,540,.84),(19.5,960,540,.84),(20.0,1150,540,1.0),(23.4,1150,540,1.0),(23.85,960,540,.84),(26.7,960,540,.82)]+[(a,IX[n][0]+230,255 if n<3 else 770,1.22) for q in((0,27.15,28.9),(1,30.45,32.1),(2,33.65,35.6),(3,37.8,39.6),(4,41.45,43.3),(5,44.45,46.4)) for n,a in((q[0],q[1]),(q[0],q[2]))]+[(48.1,960,540,.82),(58.75,960,540,.82),(59.95,IX[2][0],IX[2][1]+60,1.75)]);s=R_;S.append(s)
bl=lambda t:1-.80*float(sm((t-17.95)/1.1))-.13*float(sm((t-19.6)/2.5))
s.ris(RYB,m,fx,fy,[(None,[([(2330,960),(1700,1120),(1000,1130),(520,960)],14.35,15.15),([(450,640),(900,560),(1500,480),(2050,680),(2230,780)],15.65,16.5)])],zad=.25,wc=.45,shum=.25,rasb=1300,fade=bl,sdv=lambda t:(0,-150*sum(max(0,1-((t-a-h)/h)**2)*q for a,h,q in((16.95,.2,1),(17.35,.13,.42)))),zh=[
 (470,740,190,230,dict(pv=(720,770),ugol=lambda t:rz(t,16.7,17.3)*4*sn(t,1.4))),(1800,330,430,150,dict(volna=(15,260,-1.9,lambda t:rz(t,15,17)))),(2230,480,100,190,dict(volna=(13,210,-2.4,lambda t:rz(t,15,17)))),
 (2057,700,25,25,dict(kraj=.75,sdvig=lambda t:(-15*okno(t,16.9,17.6,.18)+9*okno(t,17.6,18.6,.18),5*okno(t,16.9,17.6,.18)))),(2170,880,110,60,dict(pv=(2010,860),ugol=lambda t:5*okno(t,16.8,18.4)*abs(sn(t,1.6))))])
V_,N_=J['verh'],J['niz'];hl=[x0g-14,y0g-60,SKE.shape[1],y1g+60];gr=[(None,[([(130,470),(330,650),(130,1050),(480,hy)],18.15,18.62),([(480,hy-10),((480+x0g)/2,hy+14),(x0g,hy)],18.84,19.42)])];sh_=(V_[1][0]-V_[0][0])*.5
for g_,Tn in((N_,(24.0,24.42,24.84)),(V_,(25.75,26.15,26.55))):
    z=2 if g_ is V_ else -2;d=-110 if g_ is V_ else 110
    for n,a in enumerate(Tn):bx,by,tx,ty=g_[n];gr.append(([(bx-sh_,by+z),(bx+sh_,by+z),(tx+sh_,ty+d),(tx-sh_,ty+d)],[([(bx,by),((tx+bx)/2+16,(ty+by)/2),(tx,ty)],a,a+.3,1)]))
gr.append(([(hl[0],hl[1]),(hl[2],hl[1]),(hl[2],hl[3]),(hl[0],hl[3])],[([(x0g+20,hy),(x0g+40,y0g+20),((x0g+x1g)/2,y0g+60),(x1g-20,hy),((x0g+x1g)/2,y1g-60),(x0g+20,y1g-20)],20.05,20.95)]))
hx=440;l=s.ris(SKE,sk,SX,SY,gr,zad=.22,wc=.45,shum=.25,rasb=1300,zh=[K([(60,400),(400,400),(430,hy),(400,1160),(60,1160)],90,(500,hy),ugol=lambda t:rz(t,19.6,20)*4*sn(t,.7)+okno(t,48,51.8,.4)*13*sn(t,2.1)),
 (px(2367),633,27,27,dict(kraj=.7,sdvig=lambda t:(poza(t,[(0,0),(21.3,-10),(22.6,6),(23.9,-10),(27.2,-9),(37.7,-9),(47.5,0),(50.4,8),(52.4,-9),(55.2,-8)],.35),poza(t,[(0,0),(23.9,8),(25.6,-8),(27.2,-9),(37.7,10),(47.5,0),(50.4,10),(53.2,0),(55.2,-6)],.35))))])
s.txt('Ужин',cgx,cgy-6,88,22.0,22.45);s.txt('сгорел',cgx,cgy+70,88,22.75,23.3)
VER=[('Люди',27.2,'v1_telefon'),('Методы',30.4,'v2_kniga'),('Оборудование',33.6,'v3_duhovka'),('Материалы',37.75,'v4_ryby'),('Измерения',41.4,'v5_taimer'),('Среда',44.4,'v6_plita')]
def zhiv(n,a):
    z=a+1.6;v=lambda t:rz(t,z,z+.4)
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
    cxi,cyi=IX[n];tx,ty=(VT+NT)[n];s.txt(nz,tx-14+(0,-34,26,-26,8,6)[n],(ty-20 if n<3 else ty+62),74,a,a+(.62 if len(nz)>8 else .45),OR)
    A=zagruz(f+'.jpg',1);h,w=A.shape[:2];q=min(222/w,205/h);P=[(w*.2,h*.25),(w*.55,h*.14),(w*.82,h*.32),(w*.45,h*.5),(w*.2,h*.7),(w*.55,h*.84),(w*.85,h*.72)]
    s.ris(A,q,cxi-w*q/2,cyi-h*q/2,[(None,[(P,a+.8,a+1.6)])],zad=.2,wc=.4,shum=.25,rasb=900,seed=n+5,zh=zhiv(n,a)+[(w/2,h/2,w*.5,h*.52,dict(kraj=.25,sdvig=lambda t,T=(a+1.75,48.3+n*.13,55.3+n*.5),h=h:(0,-h*.13*sum(max(0,1-((t-q-.13)/.13)**2) for q in T))))])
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
uh=lambda t:1-rz(t,52.6,53.3);pad=lambda t:(0,900*max(0,t-52.35)**2);n0=len(s.L);s.txt('Кто виноват?',TX,1010,116,50.45,51.15,OR);Z2=nakl(ZACH,-2,.42);s.maz(Z2,560/Z2.shape[1],TX,980,[(1,.4),(.5,.45),(0,.6)],51.75,52.1)
for l in s.L[n0:]:l.fade,l.sdv=uh,pad
# 3. Проверяем духовку
s=Scena(59.75,69.2,-250,-70,2170,1150,1.22,[(59.7,560,520,1.2),(61.3,560,520,1.2),(61.7,1100,536,1.05),(62.6,960,536,1.0),(64.55,960,536,1.0),(64.95,1330,540,1.4),(66.45,1330,540,1.4),(66.85,960,536,1.0),(69.5,960,532,1.0)]);s.tr=[(65.98,26)];S.append(s)
s.ris(CH,k0,0,0,[(None,[([(200,350),(460,460),(860,260),(980,480),(640,620)],60.2,60.9),([(1100,1000),(840,860),(700,1250),(300,1100),(200,1280)],61.25,61.85)]),([(1480,150),(2700,150),(2700,1400),(1480,1400)],[([(1700,980),(1640,700),(2040,330),(2430,560),(2440,980),(2040,1200)],62.2,62.85)])],zad=.22,wc=.45,shum=.25,rasb=1300,zh=[
 K([(690,330),(760,150),(900,90),(1050,150),(1090,330),(1050,520),(960,585),(860,570),(740,470)],45,(960,600),ugol=lambda t:poza(t,[(0,0),(62.9,-4),(63.7,3),(64.6,-2),(65.95,8),(66.9,3),(68.3,-3)],.45),sdvig=lambda t:(0,poza(t,[(0,0),(65.95,-26),(66.3,0)],.3))),(640,630,140,120,dict(pv=(790,790),ugol=lambda t:rz(t,62.3,62.7)*4*sn(t,.9)))])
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
s.maz(Kv,mk,DX,DY+6,[(.02,.5),(.12,.2),(.5,.02),(.88,.2),(.98,.5)],66.95,67.32);s.maz(Kn,mk,DX,DY+6,[(.98,.5),(.86,.84),(.5,.98),(.14,.84),(.02,.5)],67.7,68.05)
s.txt('Главная причина',DX,78,100,68.42,69.0)
# 4. Золотистая рыба
s=Scena(69.2,73.95,-250,-70,2170,1150,1.22,[(69.1,960,536,1.0),(72.1,960,536,1.0),(72.35,1000,600,1.22),(73.0,1000,600,1.24),(73.35,960,536,1.0),(74.2,960,536,1.02)]);S.append(s)
rad=lambda t:rz(t,72.2,72.5);pr_=lambda t,hz,f=0:abs(sn(t,hz/2,f))
s.ris(FIN,k0,0,0,[(None,[([(620,340),(900,300),(1100,240),(1300,560),(1700,600),(2060,540),(2420,760)],69.85,70.85),([(2350,1150),(1900,1180),(1500,1040),(1100,1200),(500,1180)],71.35,72.15)])],zad=.2,wc=.45,shum=.25,rasb=1100,zh=[
 K([(1530,850),(1590,700),(1700,470),(1870,530),(1880,670),(1700,750),(1610,880)],45,(1540,850),ugol=lambda t:rad(t)*7*sn(t,1.6)),
 K([(815,330),(870,160),(1030,90),(1160,190),(1210,400),(1190,500),(1120,565),(1000,555),(930,490),(860,440)],36,(1070,590),ugol=lambda t:rad(t)*4*sn(t,1.1)),K([(465,600),(480,430),(560,310),(690,265),(810,340),(845,430),(850,560),(800,590),(710,590),(680,720),(520,720)],32,(720,640),ugol=lambda t:rad(t)*4*sn(t,1.3,1)),
 K([(1930,630),(1938,480),(2085,410),(2245,430),(2240,600),(2180,695),(2100,732),(2000,732),(1940,700)],40,(2050,745),ugol=lambda t:rad(t)*4*sn(t,1.4,2)),K([(1845,725),(1938,725),(1942,880),(1880,900)],24,(1890,900),sdvig=lambda t:(rad(t)*15*pr_(t,5),0)),K([(1946,740),(2000,745),(2008,860),(1950,880)],24,(1980,880),sdvig=lambda t:(-rad(t)*15*pr_(t,5),0)),
 K([(2215,760),(2220,640),(2280,520),(2375,520),(2355,640),(2300,760),(2300,840),(2235,850)],32,(2275,900),ugol=lambda t:rad(t)*8*sn(t,2.2)),K([(2312,870),(2312,700),(2450,655),(2565,715),(2575,850),(2515,925),(2430,935),(2345,910)],36,(2430,950),ugol=lambda t:rad(t)*5*sn(t,2.2,1)),svecha(805,1000,0),svecha(1972,1022,1.3),svecha(2046,1060,2.6)])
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
    B=R_.ekran(54.9);cv2.imwrite(p1+'.t.png',cv2.cvtColor(np.clip(B*1.05,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR));os.replace(p1+'.t.png',p1);R_.B=None
if not os.path.exists(p1):sdelat_vinetku()
V1=bez_fona(zagruz(p1,1));CHs=CH.copy().astype(np.float32);A_=STR[...,3:]/255;CHs[CY-r0:CY+r0,CX-r0:CX+r0]=CHs[CY-r0:CY+r0,CX-r0:CX+r0]*(1-A_)+STR[...,:3]*A_;V2=bez_fona(CHs[190:1350,1470:2620].astype(np.uint8));V3=bez_fona(FIN)
def shag(i,V,m,x,y,a,t1,t2,b,dx,dy,rot):
    s.pr(V,vlet(x,y,m,a,dx,dy,rot));s.txt(str(i),x-222,178,150,a+.25,a+.45,OR,ruka=False);s.txt(t1,x,828,92,b-1.05,b-.6);s.txt(t2,x,920,92,b-.5,b)
shag(1,V1,.315,325,480,74.35,'Соберите','все версии',75.9,-900,0,-25);shag(2,V2,.42,960,480,76.15,'Проверьте','каждую',77.75,0,-900,40);shag(3,V3,.215,1590,480,78.3,'Примите','решение',79.95,900,0,25)
s.pr(STV,poyav(652,476,140/STV.shape[1],75.95,2,.6));s.pr(STV,poyav(1268,476,140/STV.shape[1],77.85,2,.6));s.pr(GAL,poyav(1770,205,170/GAL.shape[0],80.1,9,1.2))
# 6. Вопрос зрителю
s=Scena(81.1,99,0,0,1920,1080,1.2,[(81.0,960,540,1.0),(86,960,560,1.05)]);S.append(s)
v6=lambda t:rz(t,82,82.6)
s.ris(RYB,.6,135,170,[(None,[([(300,800),(1300,700),(2400,800)],80.6,81.0,1)])],zad=.02,wc=.1,shum=.05,rasb=9000,ruka=False,sdv=lambda t:(0,-170*sum(max(0,1-((t-a-h)/h)**2)*q for a,h,q in((82.15,.2,1),(82.55,.13,.4),(83.75,.18,.7)))),zh=[(470,740,190,230,dict(pv=(720,770),ugol=lambda t:v6(t)*4*sn(t,1.1))),(1800,330,430,150,dict(volna=(15,260,-1.9,v6))),(2230,480,100,190,dict(volna=(13,210,-2.4,v6))),
 (2057,700,25,25,dict(kraj=.75,sdvig=lambda t:(-12*okno(t,82.2,83.7,.25)-2*okno(t,84,87,.2),-14*okno(t,82.2,83.7,.25)+8*okno(t,84,87,.2)))),(2170,880,110,60,dict(pv=(2010,860),ugol=lambda t:6*okno(t,81.8,83.6)*abs(sn(t,2.2))))])
s.txt('А какая рыба сгорела у вас?',960,205,150,81.95,83.5,INK)
# одна рука: пути по порядку, в точках экрана
P=[]
for sc in S:
    for C in sc.puti:
        if len(C)<200:n=np.linspace(C[0,2],C[-1,2],max(8,int((C[-1,2]-C[0,2])*150)));C=np.c_[[np.interp(n,C[:,2],C[:,q]) for q in range(4)]].T;C[:,2]=n
        P.append(np.array([(*sc.tochka(x,y,t),t,d) for x,y,t,d in C]))
P.sort(key=lambda p:p[0,2])
for p,q in zip(P,P[1:]):assert q[0,2]>=p[-1,2]-1e-6,('пути пересеклись',p[[0,-1],2],q[[0,-1],2])
HOD=Hod(P,DUR,pis=PIS);ruka_gde=HOD
SMY=noise(270,480,[90,36,12],12)*.6+np.linspace(0,.4,480,dtype=np.float32)[None];SMY=(SMY-SMY.min())/(SMY.max()-SMY.min());SMY=cv2.resize(SMY,(1920,1080),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32);VIN=(1-.10*np.clip(np.hypot((xx-960)/1100,(yy-540)/720)-.55,0,1)**1.6)[...,None]*np.array([1,.995,.985],np.float32)
RK=None;PER=.5
def kadr(t):
    global RK
    if RK is None:RK=Ruka()
    i=max(j for j,s in enumerate(S) if s.a<=t or j==0);I=S[i].ekran(t)
    if i and t-S[i].a<PER: # лист быстро перелистывается: старый уезжает, новый приезжает
        e=float(sm((t-S[i].a)/PER));dx,dy=((0,-1),(-1,0),(0,-1),(-1,0),(0,1))[(i-1)%5];O=S[i-1].ekran(t);X,Y=round(dx*e*1920),round(dy*e*1080);sd=lambda I,x,y:cv2.warpAffine(I,np.float32([[1,0,x],[0,1,y]]),(1920,1080));I=sd(O,X,Y)+sd(I,X-dx*1920,Y-dy*1080)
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
