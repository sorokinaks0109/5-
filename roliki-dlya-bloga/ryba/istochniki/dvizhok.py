"""Движок рисованного ролика: контур проявляется вслед за рукой, потом по нему растекается краска."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.spatial import cKDTree
import os
H=os.path.dirname(os.path.abspath(__file__));ART=H+'/../art/'
INK=np.array([26,38,56],np.float32);OR=np.array([236,98,28],np.float32)
sm=lambda t:np.clip(t,0,1)**3*(np.clip(t,0,1)*(np.clip(t,0,1)*6-15)+10)
def noise(h,w,sc,seed):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32)
    for i,s in enumerate(sc):
        n=r.random((max(3,int(h/s)+3),max(3,int(w/s)+3))).astype(np.float32);o+=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)/(i+1)
    o-=o.min();return o/o.max()
def krivaya(P,n=26):
    """плавная кривая через точки"""
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for u in np.arange(n)/n:o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.array(o+[P[-1]])
def po_vremeni(P,a,b,n=26,vh=.12):
    """кривая с ровной скоростью и мягким началом и концом: x,y,t"""
    C=krivaya(P,n) if len(P)>2 else np.linspace(P[0],P[1],40);s=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];s/=s[-1]
    u=np.linspace(0,1,400);v=np.where(u<vh,u*u/(2*vh),np.where(u>1-vh,1-vh-(1-u)**2/(2*vh),u-vh/2));v=v/v[-1]
    return np.c_[C,a+(b-a)*np.interp(s,v,u)]
class Sloy:
    """кусок листа: цвет, плотность контура, время контура и время краски"""
    def __init__(s,x,y,a,col,T,w=.07,art=None,Tc=None,wc=.8,put=None,fade=None):
        s.x,s.y,s.a,s.col,s.T,s.w,s.art,s.Tc,s.wc,s.put,s.fade=int(x),int(y),a,col,T,w,art,Tc,wc,put,fade
        s.nach=float(T.min());s.kon=float(T[a>.05].max()+w) if (a>.05).any() else s.nach
        if art is not None:s.nach=min(s.nach,float(Tc.min()));s.kon=max(s.kon,float(Tc.max()+wc))
    def na(s,B,t):
        if t<s.nach:return
        h,w=s.T.shape;X0,Y0=max(0,s.x),max(0,s.y);X1,Y1=min(B.shape[1],s.x+w),min(B.shape[0],s.y+h);q=(slice(Y0-s.y,Y1-s.y),slice(X0-s.x,X1-s.x));R=B[Y0:Y1,X0:X1]
        k=1. if s.fade is None else s.fade(t)
        if k<=0:return
        i=np.clip((t-s.T[q])/s.w,0,1)*s.a[q]*k
        if s.art is not None:
            c=np.clip((t-s.Tc[q])/s.wc,0,1);c=c*c*(3-2*c);A=s.art[q]
            m=(c*k)[...,None];g=1-m*(1-A)
            if t<s.kon:g=g*(1-(c*(1-c)*.55*k)[...,None]*(1-A)) # мокрый край темнее
            R*=g;i=i*(1-c)
        i=i[...,None];R*=1-i;R+=i*s.col
def shtrih(P,a,b,w=9,col=INK,ruka=True,seed=1,vh=.12):
    """линия маркером: P точки в координатах листа"""
    C=po_vremeni(P,a,b,vh=vh);m=int(w*2+6);x0,y0=np.floor(C[:,:2].min(0)-m).astype(int);x1,y1=np.ceil(C[:,:2].max(0)+m).astype(int);W,Hh=x1-x0,y1-y0;k=3
    M=np.zeros((Hh*k,W*k),np.uint8);D=krivaya(C[:,:2],4);r=noise(1,len(D),[60,20],seed)[0]
    for i in range(len(D)-1):
        e=min(1,(i+6)/22,(len(D)-i+4)/18);cv2.line(M,tuple(int(v) for v in ((D[i]-(x0,y0))*k*8)),tuple(int(v) for v in ((D[i+1]-(x0,y0))*k*8)),255,max(2,int(w*k*(.62+.3*e+.22*(r[i]-.5)))),cv2.LINE_AA,3)
    al=cv2.resize(M,(W,Hh),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    gy,gx=np.mgrid[0:Hh,0:W];pl=np.c_[np.interp(np.linspace(0,len(C)-1,len(C)*3),range(len(C)),C[:,0]),np.interp(np.linspace(0,len(C)-1,len(C)*3),range(len(C)),C[:,1])];tt=np.interp(np.linspace(0,len(C)-1,len(C)*3),range(len(C)),C[:,2])
    T=np.full(al.shape,b+9,np.float32);q=al>0;T[q]=tt[cKDTree(pl).query(np.c_[gx[q]+x0,gy[q]+y0])[1]]
    return Sloy(x0,y0,al*.96,col,T,.05,put=C if ruka else None)
F={}
def shrift(z,k):
    if (z,k) not in F:F[z,k]=ImageFont.truetype(f'{H}/caveat-{k}.ttf',z)
    return F[z,k]
LAT=set(' .,!?:«»°0123456789-%')
def nadpis(s,x,y,z,a,b,col=INK,ruka=True,sred=True):
    """надпись: проявляется вслед за одним плавным движением руки; y это базовая линия"""
    kus=[];kk=None
    for ch in s:
        k='latin' if ch in LAT else 'cyrillic'
        if k==kk or ch==' ' and kus:kus[-1][0]+=ch
        else:kus.append([ch,k]);kk=k
    W=sum(shrift(z*2,k).getlength(c) for c,k in kus)/2
    if sred:x=x-W/2
    m=int(z*.3);im=Image.new('L',(int(W+2*m)*2,int(z*1.7)*2));d=ImageDraw.Draw(im);u=m*2
    for c,k in kus:d.text((u,int(z*1.15)*2),c,font=shrift(z*2,k),fill=255,anchor='ls');u+=shrift(z*2,k).getlength(c)
    al=np.asarray(im.resize((im.width//2,im.height//2),Image.LANCZOS)).astype(np.float32)/255;h,w=al.shape;gy,gx=np.mgrid[0:h,0:w]
    p=(gx-m+(gy-z*.9)*.22)/W;v=np.linspace(0,1,200);e=.1;pr=np.where(v<e,v*v/(2*e),np.where(v>1-e,1-e-(1-v)**2/(2*e),v-e/2));pr/=pr[-1];T=(a+(b-a)*np.interp(np.clip(p,0,1),pr,v)).astype(np.float32)
    n=60;xs=np.linspace(0,1,n);ts=a+(b-a)*np.interp(xs,pr,v);voln=np.sin(xs*np.pi*max(1.5,W/z*.55))*z*.05
    P=np.c_[x+xs*W,y-z*.2+voln,ts]
    return Sloy(round(x-m),round(y-int(z*1.15)),al,col,T,.08,put=P if ruka else None)
def zagruz(f,k,crop=None):
    A=cv2.cvtColor(cv2.imread(ART+f if '/' not in f else f),cv2.COLOR_BGR2RGB)
    if crop:A=A[crop[1]:crop[1]+crop[3],crop[0]:crop[0]+crop[2]]
    return A
def risunok(A,k,x,y,gruppy,zad=.55,wc=.85,rasb=900,ruka=True,seed=3,fade=None,shum=.5):
    """A картинка RGB, k масштаб, x,y место на листе, gruppy: [(маска или None, [точки в пикселях картинки], начало, конец)]"""
    h,w=int(A.shape[0]*k),int(A.shape[1]*k);S=cv2.resize(A,(w,h),interpolation=cv2.INTER_AREA);G=cv2.cvtColor(S,cv2.COLOR_RGB2GRAY)
    bh=cv2.morphologyEx(G,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))).astype(np.float32)
    al=np.clip((bh-34)/52,0,1)*np.clip((175-G.astype(np.float32))/60,0,1)
    d=4;hh,ww=h//d+1,w//d+1;gy,gx=np.mgrid[0:hh,0:ww]*d;T=np.zeros((hh,ww),np.float32);put=[]
    for mk,P,a,b in gruppy:
        C=po_vremeni(np.array(P)*k,a,b);D,i=cKDTree(C[:,:2]).query(np.c_[gx.ravel(),gy.ravel()]);t=(C[i,2]+np.maximum(0,D-30)/rasb).reshape(hh,ww)
        if mk is None:T[:]=t
        else:
            M=np.zeros((hh,ww),np.uint8);cv2.fillPoly(M,[(np.array(mk)*k/d).astype(np.int32)],1);T=np.where(M>0,t,T)
        put.append(C+np.array([x,y,0]))
    Tb=cv2.GaussianBlur(T.astype(np.float32),(0,0),38/d);N=noise(hh,ww,[150/d,50/d,18/d],seed)
    up=lambda v:cv2.resize(v.astype(np.float32),(ww*d,hh*d),interpolation=cv2.INTER_CUBIC)[:h,:w]
    s=Sloy(x,y,al,INK,up(T),.16,art=np.clip(S.astype(np.float32)/250,0,1),Tc=up(Tb+zad+(N-.35)*shum),wc=wc,fade=fade);s.puti=put if ruka else [];return s
def bumaga(h,w,seed=9):
    r=np.random.default_rng(seed);n=cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),1.1);f=noise(h,w,[420,160],seed)
    v=1+n*.016-f*.012;return np.clip(np.array([253,251,246],np.float32)*v[...,None],0,255).astype(np.float32)
def sdelat_ruku():
    """рука с продолженным рукавом: RGBA, точка кончика маркера"""
    im=np.asarray(Image.open(ART+'ruka.webp').convert('RGBA')).astype(np.float32);W,Hh=6200,4700;O=np.zeros((Hh,W,4),np.float32)
    p1,p2=np.array([1888.,1166]),np.array([1646.,1716]);dr=lambda g:np.array([np.cos(np.radians(g)),np.sin(np.radians(g))])
    U=[p1-dr(25)*70+np.array([6,14]),p1+dr(24)*500+np.array([0,-34]),p1+dr(22)*2300,p1+dr(22)*4400];L=[p2-dr(25)*70+np.array([4,-18]),p2+dr(27)*480+np.array([0,40]),p2+dr(29)*2100,p2+dr(29)*4600]
    a,b=krivaya(U),krivaya(L);M=np.zeros((Hh,W),np.uint8);cv2.fillPoly(M,[np.vstack([a,b[::-1]]).astype(np.int32)],255,cv2.LINE_AA)
    n=noise(Hh,W,[900,330,120,45],5);n2=noise(Hh,W,[700,260],8);cl=[np.array(c,np.float32) for c in((34,96,108),(62,140,142),(132,190,176),(196,200,120))]
    C=cl[0]+(cl[1]-cl[0])*np.clip(n*1.7-.3,0,1)[...,None];C=C+(cl[2]-C)*np.clip((n-.6)*2,0,.4)[...,None];C=C+(cl[3]-C)*np.clip((n2-.74)*3,0,.2)[...,None]
    C*=(1+np.random.default_rng(2).normal(size=(Hh,W)).astype(np.float32)*.018)[...,None]
    O[...,:3]=C;O[...,3]=M
    for q,g in((a,15),(b,17),(krivaya([p1+dr(60)*170+dr(24)*60,p1+dr(48)*420,p1+dr(38)*820]),8),(krivaya([p2-dr(60)*120+dr(27)*160,p2+dr(20)*620-dr(90)*110]),8)):
        for i in range(len(q)-1):cv2.line(O,tuple(map(int,q[i]*8)),tuple(map(int,q[i+1]*8)),(24,38,66,255),g,cv2.LINE_AA,3)
    gy,gx=np.mgrid[0:2048,0:2048].astype(np.float32);nr=np.array([p2[1]-p1[1],-(p2[0]-p1[0])]);nr/=np.hypot(*nr);z=(gx-p1[0])*nr[0]+(gy-p1[1])*nr[1];al=im[...,3]*np.clip((9-z)/3,0,1)/255
    R=O[:2048,:2048];A=al[...,None];R[...,:3]=R[...,:3]*(1-A)+im[...,:3]*A;R[...,3]=R[...,3]*(1-al)+al*255
    k=.5;O[...,:3]*=O[...,3:]/255;O=cv2.resize(O,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);return O,(258*k+1,1493*k-2)
class Ruka:
    def __init__(s,k=.40):
        s.O,s.tip=sdelat_ruku();s.k=k*2/1.0*.92;h,w=s.O.shape[:2];s.sh=cv2.GaussianBlur(cv2.resize(s.O[...,3]/255,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),7)
    def na(s,I,x,y,lift):
        k=s.k*(1+.025*lift);g=np.radians(np.interp(x,[0,1920],[4,-5])+lift*1.5);c,q=np.cos(g)*k,np.sin(g)*k;M=lambda f,dx,dy:np.array([[c*f,-q*f,x+dx-(c*s.tip[0]-q*s.tip[1])],[q*f,c*f,y+dy-(q*s.tip[0]+c*s.tip[1])]],np.float32)
        sh=cv2.warpAffine(s.sh,M(4,16+26*lift,20+34*lift),(1920,1080),flags=cv2.INTER_LINEAR);I*=1-sh[...,None]*(.24-.09*lift)*np.array([1,.93,.85],np.float32)
        R=cv2.warpAffine(s.O,M(1,0,-lift*16),(1920,1080),flags=cv2.INTER_LINEAR);I*=1-R[...,3:]/255;I+=R[...,:3]
