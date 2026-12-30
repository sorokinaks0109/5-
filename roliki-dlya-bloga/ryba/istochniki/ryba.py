"""Ролик «Кто сжёг рыбу?». Кадры: python3 ryba.py snim папка 1 5 12.3 ...   Видео: python3 ryba.py video выход.mp4 с по   Время штрихов: python3 ryba.py vremya файл.json"""
import sys,os,json,subprocess,cv2,numpy as np
from dvizhok import *
cv2.setNumThreads(1);FPS=50;DUR=86.0;TMP=os.environ.get('TMP_R','/tmp/ryba');os.makedirs(TMP,exist_ok=True)
class Scena:
    """лист: границы в условных единицах (1 = точка экрана при камере 1), запас резкости k"""
    def __init__(s,a,b,x0,y0,x1,y1,k,kam):s.a,s.b,s.x0,s.y0,s.k,s.kam=a,b,x0,y0,k,kam;s.w,s.h=int((x1-x0)*k),int((y1-y0)*k);s.L=[];s.puti=[];s.dop=[];s.B=None;s.n=0
    def q(s,P):return [((p[0]-s.x0)*s.k,(p[1]-s.y0)*s.k) for p in P]
    def _p(s,C):s.puti.append(np.c_[C[:,0]/s.k+s.x0,C[:,1]/s.k+s.y0,C[:,2]])
    def lin(s,P,a,b,w=9,col=INK,ruka=True,seed=1,vh=.12):
        l=shtrih(s.q(P),a,b,w*s.k,col,ruka,seed,vh);s.L.append(l)
        if ruka:s._p(l.put)
    def txt(s,t,x,y,z,a,b,col=INK,ruka=True,sred=True):
        (X,Y),=s.q([(x,y)]);l=nadpis(t,X,Y,round(z*s.k),a,b,col,ruka,sred);s.L.append(l)
        if ruka:s._p(l.put)
    def ris(s,A,m,x,y,G,**kw):
        (X,Y),=s.q([(x,y)]);l=risunok(A,m*s.k,round(X),round(Y),G,**kw);s.L.append(l)
        for C in l.puti:s._p(C)
        return l
    def list_(s,t):
        if s.B is None or t<s.t:s.B=bumaga(s.h,s.w);s.n=0
        s.t=t
        while s.n<len(s.L) and s.L[s.n].kon<t-.05 and s.L[s.n].fade is None and not s.dop:s.L[s.n].na(s.B,t);s.n+=1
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
S=[]
# 1. Семья ждёт рыбу
s=Scena(0,13.95,0,0,1920,1072,1.25,[(0,960,536,1.01),(3.7,960,536,1.01),(7.4,975,528,1.07),(8.2,975,528,1.07),(10.2,960,536,1.01),(12.95,960,536,1.01),(15.2,1112,690,1.9)]);S.append(s)
papa=[(960,120),(1385,120),(1400,440),(1560,650),(1560,120),(1862,120),(1800,720),(1880,900),(1860,1010),(1600,1190),(1590,1500),(1040,1500),(1040,1260),(870,1150),(880,800),(960,560)]
s.ris(SEM,k0,0,0,[(None,[(560,330),(700,560),(560,920),(330,1160),(800,1270),(1450,1330),(1900,1260),(2400,1140),(2430,760),(2130,540),(2060,840)],.12,3.45),(papa,[(1130,190),(1250,470),(1050,800),(1130,1130),(1420,1130),(1690,960),(1640,620),(1720,230)],4.15,7.1)])
s.lin([(1475,292),(1360,215),(1385,95),(1615,48),(1850,92),(1868,205),(1720,278),(1560,282),(1478,350),(1500,276)],9.6,10.45,8)
s.txt('Это ты',1618,148,92,10.75,11.15,OR);s.txt('не уследил!',1618,238,92,11.5,12.15,OR)
s.lin([(1372,268),(1610,170),(1862,66)],12.75,13.3,12,OR,vh=.2)
# 2. Рыба становится диаграммой
m=.933;fx,fy=-225,-160;R_=Scena(13.95,59.2,-330,-230,2310,1290,1,[(13.9,1052,560,.86),(17.4,1052,560,.83),(20.6,960,540,.93),(23.2,960,540,.93),(26.6,955,540,.86),(47.3,955,540,.86),(49.4,955,535,.76),(59.5,955,535,.775)]);s=R_;S.append(s)
bl=lambda t:1-.78*float(sm((t-17.75)/1.2))-.12*float(sm((t-22.6)/2.5))
s.ris(RYB,m,fx,fy,[(None,[(2330,980),(1400,1180),(620,1000),(1300,780),(2180,700),(1500,470),(480,600)],14.7,16.65)],zad=.3,wc=.55,shum=.25,fade=bl)
s.lin([(30,392),(95,440),(152,540),(100,640),(34,700),(66,545),(30,392)],18.15,18.8,11)
s.lin([(150,540),(620,546),(1100,533),(1500,545)],19.0,19.65,14,vh=.15)
gol=[(1500,322),(1680,372),(1810,452),(1884,545),(1806,640),(1680,716),(1500,768),(1532,545),(1500,322)]
g0=len(s.L);s.lin(gol,19.92,20.98,12)
# заливка головы акварелью
G=krivaya(s.q(gol));M=np.zeros((s.h,s.w),np.uint8);cv2.fillPoly(M,[G.astype(np.int32)],255,cv2.LINE_AA);x0,y0=int(G[:,0].min()),int(G[:,1].min());x1,y1=int(G[:,0].max())+1,int(G[:,1].max())+1;M=M[y0:y1,x0:x1].astype(np.float32)/255
n=noise(*M.shape,[150,60,22],4);cv=np.array([255,186,92],np.float32)+(np.array([246,132,62],np.float32)-np.array([255,186,92],np.float32))*np.clip(n*1.5-.3,0,1)[...,None];T=20.5+np.linspace(0,.7,M.shape[1])[None]+n*.45
s.L.insert(g0,Sloy(x0,y0,M,cv,T.astype(np.float32),.5))
s.txt('Ужин',1676,532,100,22.2,22.6);s.txt('сгорел',1676,626,100,22.95,23.4)
KX=[430,815,1190];VER=[('Люди',27.1,'v1_telefon'),('Методы',30.4,'v2_kniga'),('Оборудование',33.6,'v3_duhovka'),('Материалы',37.75,'v4_ryby'),('Измерения',41.4,'v5_taimer'),('Среда',44.4,'v6_plita')]
KN=[(0,1),(1,1),(2,1),(0,-1),(1,-1),(2,-1)]
for i,v,a in((2,1,23.95),(1,-1,25.0),(0,1,26.05)):
    x=KX[i];s.lin([(x-140,538-v*252),(x-62,538-v*118),(x,538),(x-62,538+v*118),(x-140,538+v*252)],a,a+.68,10,vh=.2,seed=int(a*9))
for (nz,a,f),(i,v) in zip(VER,KN):
    x=KX[i];s.txt(nz,x-54,(392 if v>0 else 728),68,a,a+(.75 if len(nz)>8 else .55),OR,sred=False)
    A=zagruz(f+'.jpg',1);h,w=A.shape[:2];q=min(292/w,262/h);cxi,cyi=x-150,(128 if v>0 else 952)
    P=[(w*.2,h*.25),(w*.55,h*.14),(w*.82,h*.32),(w*.45,h*.5),(w*.2,h*.7),(w*.55,h*.84),(w*.85,h*.72)]
    s.ris(A,q,cxi-w*q/2,cyi-h*q/2,[(None,P,a+1.05,a+2.25)],zad=.3,wc=.7,shum=.3,rasb=700,seed=i+5)
s.txt('Диаграмма Исикавы',960,-50,128,48.1,49.5)
s.txt('Кто виноват?',960,1196,104,50.6,51.3,OR);s.lin([(1225,1170),(960,1160),(700,1178)],51.6,52.1,11,vh=.2)
for n_,((nz,a,f),(i,v)) in enumerate(zip(VER,KN)):s.txt('?',KX[i]+42,(165 if v>0 else 992),128,55.6+n_*.55,56.05+n_*.55,OR,ruka=False)
# 3. Проверяем духовку
s=Scena(59.2,69.2,0,0,1920,1072,1.25,[(59.4,960,536,1.0),(61.9,960,536,1.01),(64.2,960,536,1.01),(66.2,960,536,1.02),(69.5,960,532,1.0)]);S.append(s)
s.ris(CH,k0,0,0,[(None,[(180,330),(480,420),(300,760),(420,1050),(780,1330),(1200,1290),(1120,900),(880,640),(900,300)],59.9,61.4),([(1480,150),(2700,150),(2700,1400),(1480,1400)],[(1700,520),(2040,320),(2430,560),(2440,980),(2040,1200),(1650,990),(1720,640),(2040,480),(2330,700)],61.95,63.2)],zad=.35,wc=.6,shum=.35)
s.txt('180°',165,118,120,63.05,63.6,OR,ruka=False);s.lin([(305,92),(368,112),(352,186)],63.7,64.0,9,OR,False);s.lin([(326,164),(351,190),(378,166)],64.05,64.25,9,OR,False)
def ug(t):
    d=t-64.75
    if d<=0:return 118.
    e=float(sm(d/1.35));return 118+(UG-118)*e+(3.2*np.exp(-(d-1.2)*3.2)*np.sin((d-1.2)*13) if d>1.2 else 0)*min(1,max(0,(d-1.2)/.12))
s.dop.append(strelka(s,0,0,k0,ug,63.1));DX,DY=CX*k0,CY*k0
s.txt('250°',DX,DY+196,130,65.85,66.5,OR)
s.lin([(DX+60,DY-392),(DX-250,DY-308),(DX-392,DY-20),(DX-290,DY+290),(DX,DY+398),(DX+300,DY+285),(DX+398,DY-10),(DX+280,DY-300),(DX-10,DY-404),(DX-120,DY-372)],67.0,68.1,12,OR)
s.txt('Главная причина',DX,104,112,68.4,69.15)
# 4. Золотистая рыба
s=Scena(69.2,73.95,0,0,1920,1072,1.25,[(69.4,960,536,1.0),(71.5,960,536,1.01),(74.2,990,560,1.1)]);S.append(s)
s.ris(FIN,k0,0,0,[(None,[(560,330),(700,620),(420,1080),(850,1180),(1080,900),(1130,400),(1280,620),(1200,1080),(1700,1050),(1960,1200),(2030,620),(2380,640),(2400,980)],70.2,72.3)],zad=.3,wc=.7,shum=.35,rasb=1100)
# 5. Три шага
s=Scena(73.95,81.1,0,0,1920,1080,1.25,[(74,960,540,1.0),(81.3,960,540,1.03)]);S.append(s);s5=s
def shag(i,A,m,x,y,a,t1,t2,b):
    h,w=A.shape[:2];s.ris(A,m,x-w*m/2,y-h*m/2,[(None,[(w*.1,h*.2),(w*.5,h*.5),(w*.9,h*.8)],a-.1,a+.45)],zad=.1,wc=.6,shum=.35,ruka=False)
    s.txt(str(i),x-222,178,150,a+.05,a+.3,OR,ruka=False);s.txt(t1,x,828,88,b-1.2,b-.75);s.txt(t2,x,916,88,b-.45,b)
p1=TMP+'/diagramma.png'
def sdelat_vinetku():
    B=R_.ekran(54.9);cv2.imwrite(p1,cv2.cvtColor(np.clip(B*1.045,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR));R_.B=None
if not os.path.exists(p1):sdelat_vinetku()
V1=zagruz(p1,1,(180,124,1560,822));V2=CH[190:1350,1470:2620]
shag(1,V1,.365,330,480,74.4,'Соберите','все версии',75.85);shag(2,V2,.42,960,480,76.15,'Проверьте','каждую',77.65);shag(3,FIN,.205,1590,480,78.3,'Примите','решение',79.95)
s.dop.append(lambda B,t,f=strelka(s,960-575*.42-1470*.42,480-580*.42-190*.42,.42,lambda t:UG,76.5):f(B,t))
s.lin([(575,470),(640,452),(706,470)],75.85,76.05,10,OR,False);s.lin([(682,446),(709,471),(680,494)],76.07,76.17,10,OR,False)
s.lin([(1222,470),(1285,452),(1348,470)],77.75,78.0,10,OR,False);s.lin([(1324,446),(1351,471),(1322,494)],78.05,78.2,10,OR,False)
# 6. Вопрос зрителю
s=Scena(81.1,99,0,0,1920,1080,1.25,[(81.2,960,540,1.0),(86,960,560,1.05)]);S.append(s)
s.ris(RYB,.6,135,170,[(None,[(300,800),(1300,700),(2400,800)],81.2,81.9)],zad=.05,wc=.6,shum=.3,ruka=False)
s.txt('А какая рыба сгорела у вас?',960,205,150,81.75,83.5,INK)
# рука: все пути по порядку, между ними плавные переходы
P=[]
for sc in S:
    for C in sc.puti:P.append((C[0,2],C[-1,2],C,sc))
P.sort(key=lambda p:p[0])
for p,q in zip(P,P[1:]):assert q[0]>=p[1]-1e-6,('пути пересеклись',p[:2],q[:2])
def tip(p,t):C=p[2];return p[3].tochka(float(np.interp(t,C[:,2],C[:,0])),float(np.interp(t,C[:,2],C[:,1])),t)
VNE=(2120,1290)
def ruka_syr(t):
    for p in P:
        if p[0]<=t<=p[1]:return (*tip(p,t),0.)
    pr=[p for p in P if p[1]<t];sl=[p for p in P if p[0]>t];A=pr[-1] if pr else None;B=sl[0] if sl else None
    a=tip(A,A[1]) if A else None;b=tip(B,B[0]) if B else None;L=lambda p,q:float(np.hypot(p[0]-q[0],p[1]-q[1]))
    dl=lambda p:float(np.clip(L(p,VNE)*1.875/42/50,.6,1.3));da=dl(a) if A else 0;db_=dl(b) if B else 0
    if A and B and B[0]-A[1]<da+db_+.15: # короткая пауза: рука переезжает сразу к следующей линии
        d=B[0]-A[1];e=float(sm((t-A[1])/d));l=np.sin(np.pi*e)*min(1,L(a,b)/380)*min(1,d/.25);return a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e-l*20,l
    if A and t-A[1]<da:e=float(sm((t-A[1])/da));return a[0]+(VNE[0]-a[0])*e,a[1]+(VNE[1]-a[1])*e,min(1,e*3)
    if B and B[0]-t<db_:e=float(sm(1-(B[0]-t)/db_));return VNE[0]+(b[0]-VNE[0])*e,VNE[1]+(b[1]-VNE[1])*e,min(1,(1-e)*3)
_G=None
def ruka_gde(t):
    """то же, но со сглаженными поворотами"""
    global _G
    if _G is None:
        from scipy.ndimage import gaussian_filter1d as g1
        q=[ruka_syr(i/100) for i in range(int(DUR*100)+1)];on=np.array([1. if v else 0. for v in q]);X=np.array([v if v else (0,0,0) for v in q],float);w=g1(on,4.5)+1e-9;_G=(on,np.stack([g1(X[:,k]*on,4.5)/w for k in range(3)],1))
    i=min(int(round(t*100)),len(_G[0])-1);return tuple(_G[1][i]) if _G[0][i] else None
SMY=noise(270,480,[90,36,12],12)*.6+np.linspace(0,.4,480,dtype=np.float32)[None];SMY=(SMY-SMY.min())/(SMY.max()-SMY.min());SMY=cv2.resize(SMY,(1920,1080),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32);VIN=(1-.10*np.clip(np.hypot((xx-960)/1100,(yy-540)/720)-.55,0,1)**1.6)[...,None]*np.array([1,.995,.985],np.float32)
RK=None;PER=.7
def kadr(t):
    global RK
    if RK is None:RK=Ruka()
    i=max(j for j,s in enumerate(S) if s.a<=t or j==0);I=S[i].ekran(t)
    if i and t-S[i].a<PER: # старый лист размывается, проступает новый
        u=(t-S[i].a)/PER;m=np.clip((u*1.35-SMY)/.35,0,1)[...,None];m=m*m*(3-2*m);I=S[i-1].ekran(t)*(1-m)+I*m
    g=ruka_gde(t)
    if g:RK.na(I,*g)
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
