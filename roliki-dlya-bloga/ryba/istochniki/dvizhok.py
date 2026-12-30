"""Движок рисованного ролика: контур проявляется вслед за рукой, потом по нему растекается краска."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.spatial import cKDTree
import os
H=os.path.dirname(os.path.abspath(__file__));ART=os.environ.get('ART_R',H+'/../art/')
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
def tverd(gx,gy,w,k,tv,pol):
    """твёрдые предметы (контуры tv) не гнутся: возле них движение сходит на нет на полосе pol"""
    if not tv:return w
    M=np.ones(w.shape,np.uint8);o=np.array([gx[0,0],gy[0,0]])
    for P in tv:cv2.fillPoly(M,[np.round(np.array(P,float)*k-o).astype(np.int32)],0)
    d=np.clip((cv2.distanceTransform(M,cv2.DIST_L2,5)-2)/(pol*k),0,1);return (w*d*d*(3-2*d)).astype(np.float32)
def oblast(k,cx,cy,rx,ry,pv=None,ugol=None,sdvig=None,volna=None,kraj=.4,sh=None,tv=None,pol=40):
    """живой кусок рисунка: овал cx,cy,rx,ry (точки картинки), опора pv, поворот ugol(t) в градусах, сдвиг sdvig(t), волна (размах, длина, скорость, сила(t))"""
    K=1+kraj;x0,x1,y0,y1=[int(v*k) for v in(cx-rx*K,cx+rx*K,cy-ry*K,cy+ry*K)];x0,y0=max(0,x0),max(0,y0)
    if sh:x1,y1=min(x1,sh[1]),min(y1,sh[0])
    gy,gx=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.hypot((gx/k-cx)/rx,(gy/k-cy)/ry);w=np.clip((K-d)/kraj,0,1);w=(w*w*(3-2*w)).astype(np.float32)
    w=tverd(gx,gy,w,k,tv,pol);return dict(b=(x0,y0,x1,y1),gx=gx,gy=gy,w=w,k=k,pv=pv or(cx,cy),u=ugol,s=sdvig,v=volna)
def kontur(k,P,kr,sh,pv,ugol=None,sdvig=None,tv=None,pol=14):
    """живой кусок по контуру P: внутри движется как твёрдый, на полосе kr вокруг плавно сходит на нет"""
    P=np.array(P,float)*k;kr=kr*k;x0,y0=np.maximum(0,P.min(0)-kr-2).astype(int);x1,y1=np.minimum([sh[1],sh[0]],P.max(0)+kr+2).astype(int);M=np.ones((y1-y0,x1-x0),np.uint8);cv2.fillPoly(M,[(P-[x0,y0]).astype(np.int32)],0)
    w=np.clip(1-cv2.distanceTransform(M,cv2.DIST_L2,5)/kr,0,1);w=(w*w*(3-2*w)).astype(np.float32);gy,gx=np.mgrid[y0:y1,x0:x1].astype(np.float32);w=tverd(gx,gy,w,k,tv,pol);return dict(b=(x0,y0,x1,y1),gx=gx,gy=gy,w=w,k=k,pv=pv,u=ugol,s=sdvig,v=None)
def ozhivit(A,al,Z,t):
    sm_=[]
    for z in Z:
        k=z['k'];dx=dy=0.
        if z['u'] is not None or z['s'] is not None:
            a=np.radians(z['u'](t)) if z['u'] else 0.;ox,oy=z['s'](t) if z['s'] else (0.,0.)
            if abs(a)>1e-5 or abs(ox)+abs(oy)>1e-3:
                X,Y=z['gx']-z['pv'][0]*k,z['gy']-z['pv'][1]*k;c,q=np.cos(a),np.sin(a);dx=c*X+q*Y-X-ox*k;dy=-q*X+c*Y-Y-oy*k
        if z['v'] is not None:
            R,l,v,f=z['v'];g=f(t)
            if g>1e-3:dx=dx+R*k*g*np.sin(z['gy']/(l*k)*6.283+t*v)
        if isinstance(dx,float) and isinstance(dy,float):continue
        sm_.append((z,dx*z['w'],dy*z['w'] if not isinstance(dy,float) else np.zeros_like(z['w'])))
    if not sm_:return A,al
    A2,al2=A.copy(),al.copy()
    # пересекающиеся куски складываем в одно смещение
    H_,W_=al.shape;gr=[]
    for z,dx,dy in sm_:
        b=z['b'];g=[q for q in gr if not(b[2]<=q[0][0] or b[0]>=q[0][2] or b[3]<=q[0][1] or b[1]>=q[0][3])];L=[(z,dx,dy)]
        for q in g:L+=q[1];gr.remove(q);b=(min(b[0],q[0][0]),min(b[1],q[0][1]),max(b[2],q[0][2]),max(b[3],q[0][3]))
        gr.append((b,L))
    for (x0,y0,x1,y1),L in gr:
        my,mx=np.mgrid[y0:y1,x0:x1].astype(np.float32)
        for z,dx,dy in L:
            b=z['b'];S=(slice(b[1]-y0,b[3]-y0),slice(b[0]-x0,b[2]-x0));mx[S]+=dx;my[S]+=dy
        A2[y0:y1,x0:x1]=cv2.remap(A,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);al2[y0:y1,x0:x1]=cv2.remap(al,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return A2,al2
class Predmet:
    """вырезанный рисунок (RGBA), который двигается целиком: f(t) даёт None или (x,y,масштаб,поворот,плотность) в точках листа"""
    fade=1;kon=1e9;nach=-1e9
    def __init__(s,S,f,mnozh=False):s.S=S.astype(np.float32).copy();s.S[...,:3]*=s.S[...,3:]/255;s.f=f
    def na(s,B,t):
        g=s.f(t)
        if g is None:return
        x,y,k,a,p=g;h,w=s.S.shape[:2]
        if p<=.003 or k<=.01:return
        c,q=np.cos(np.radians(a))*k,np.sin(np.radians(a))*k;ex=abs(c)*w/2+abs(q)*h/2+3;ey=abs(q)*w/2+abs(c)*h/2+3;x0,y0,x1,y1=max(0,int(x-ex)),max(0,int(y-ey)),min(B.shape[1],int(x+ex)+1),min(B.shape[0],int(y+ey)+1)
        if x1<=x0 or y1<=y0:return
        S=s.S
        if k<.5:
            if not hasattr(s,'S2'):s.S2=cv2.resize(S,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
            S=s.S2;c*=2;q*=2;w/=2;h/=2
        W=cv2.warpAffine(S,np.float32([[c,-q,x-x0-c*w/2+q*h/2],[q,c,y-y0-q*w/2-c*h/2]]),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);R=B[y0:y1,x0:x1];R*=1-W[...,3:]/255*p;R+=W[...,:3]*p
def pruzhina(t,a,d=.55):
    """выскакивает с лёгким отскоком: 0 до a, потом 1"""
    u=(t-a)/d
    return 0. if u<=0 else float(1-np.exp(-5.2*u)*np.cos(8.2*u))
def poza(t,K,d=.5):
    """резко меняет положение с отскоком: K=[(время,значение),...]"""
    v=p=K[0][1]
    for a,b in K[1:]:v+=(b-p)*pruzhina(t,a,d);p=b
    return v
def plan(al,mk,C,u,seed=1):
    """живые штрихи: маркер обводит настоящие линии рисунка возле медленного пути C; u точек листа в экранной единице. Отдаёт x,y,t,касание"""
    d=2;I=cv2.GaussianBlur(cv2.resize(al,None,fx=1/d,fy=1/d,interpolation=cv2.INTER_AREA),(0,0),1.6);h,w=I.shape;gx,gy=cv2.Sobel(I,5,1,0),cv2.Sobel(I,5,0,1);g=lambda v:cv2.GaussianBlur(v,(0,0),4)
    th=.5*np.arctan2(2*g(gx*gy),g(gx*gx)-g(gy*gy))+np.pi/2;ink=I>.22
    if mk is not None:ink&=cv2.resize(mk.astype(np.uint8),(w,h),interpolation=cv2.INTER_NEAREST)>0
    ys,xs=np.nonzero(ink);tr=cKDTree(np.c_[xs,ys]) if len(xs) else None;V=np.zeros((h,w),bool);R=np.random.default_rng(seed);u=u/d;t,b=C[0,2],C[-1,2];at=lambda q:np.array([np.interp(q,C[:,2],C[:,0]),np.interp(q,C[:,2],C[:,1])])/d;p=None;O=[]
    def hod(q,s):
        L=[q];a=th[int(q[1]),int(q[0])];D=np.array([np.cos(a),np.sin(a)])*s;n=0;mx=R.uniform(80,190)*u
        while n<mx:
            z=L[-1]+D*3;x,y=int(z[0]),int(z[1])
            if not(4<=x<w-4 and 4<=y<h-4):break
            nr=np.array([-D[1],D[0]]);v=[I[int(z[1]+nr[1]*o),int(z[0]+nr[0]*o)]-abs(o)*.02 for o in(-3,-2,-1,0,1,2,3)];o=int(np.argmax(v))-3
            if v[o+3]<.13:break
            z=z+nr*o*.6;a=th[int(z[1]),int(z[0])];N=np.array([np.cos(a),np.sin(a)]);N=N if N@D>0 else -N;D=D*.55+N*.45;D/=np.hypot(*D);L.append(z);n+=3
        return np.array(L)
    while t<b-.05:
        ds=R.uniform(.17,.30);c=at(min(b,t+ds*.6));best=None
        if tr is not None:
            for rad in(75,150):
                q=tr.query_ball_point(c,rad*u);q=[i for i in q if not V[ys[i],xs[i]]]
                if not q:continue
                for i in R.choice(q,min(12,len(q)),replace=False):
                    s0=np.array([xs[i],ys[i]],float);A,B=hod(s0,1),hod(s0,-1);L=np.vstack([B[::-1],A[1:]]) if len(A)+len(B)>2 else A
                    m=np.hypot(*np.diff(L,axis=0).T).sum()/u if len(L)>1 else 0;L=L if p is None or np.hypot(*(L[0]-p))<np.hypot(*(L[-1]-p)) else L[::-1];oc=min(m,230)-(0 if p is None else .45*np.hypot(*(L[0]-p))/u)
                    if m>24 and (best is None or oc>best[0]):best=(oc,L,m)
                if best:break
        if best is None:
            a=R.uniform(0,6.28);e=np.array([np.cos(a),np.sin(a)])*38*u;L=np.linspace(c-e,c+e,12);m=76
        else:L,m=best[1:]
        if m>240:n=int(len(L)*240/m);L=L[:max(4,n)];m=240
        for z in L[::2]:cv2.circle(V_:=V.view(np.uint8),(int(z[0]),int(z[1])),max(3,int(9*u)),1,-1)
        if p is not None:
            hp=min(.22,.05+np.hypot(*(L[0]-p))/u/2000);n=max(2,int(hp*100));e=sm(np.arange(1,n)/n)[:,None];Q=p+(L[0]-p)*e;O.append(np.c_[Q,t+hp*np.arange(1,n)/n,np.zeros(n-1)]);t+=hp
        ds=float(np.clip(m/900,.13,.27));s=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];s/=s[-1];n=max(6,int(ds*100));v=np.linspace(0,1,n);e=.35*v+.65*v*v*(3-2*v);Q=np.c_[np.interp(e,s,L[:,0]),np.interp(e,s,L[:,1])];O.append(np.c_[Q,t+ds*v,np.ones(n)]);t+=ds+.004;p=L[-1]
    O=np.vstack(O);O[:,:2]*=d;O[:,2]=C[0,2]+(O[:,2]-O[0,2])*(b-C[0,2])/(O[-1,2]-O[0,2]);return O
class Sloy:
    """кусок листа: цвет, плотность контура, время контура и время краски"""
    def __init__(s,x,y,a,col,T,w=.07,art=None,Tc=None,wc=.8,put=None,fade=None,zh=None,sdv=None):
        s.x,s.y,s.a,s.col,s.T,s.w,s.art,s.Tc,s.wc,s.put,s.fade,s.zh,s.sdv=int(x),int(y),a,col,T,w,art,Tc,wc,put,fade,zh,sdv
        s.nach=float(T.min());s.kon=float(T[a>.05].max()+w) if (a>.05).any() else s.nach
        if art is not None:s.nach=min(s.nach,float(Tc.min()));s.kon=max(s.kon,float(Tc.max()+wc))
    def na(s,B,t):
        if t<s.nach:return
        h,w=s.T.shape;sx,sy=(s.x,s.y) if s.sdv is None else (s.x+int(s.sdv(t)[0]),s.y+int(s.sdv(t)[1]));X0,Y0=max(0,sx),max(0,sy);X1,Y1=min(B.shape[1],sx+w),min(B.shape[0],sy+h)
        if X1<=X0 or Y1<=Y0:return
        q=(slice(Y0-sy,Y1-sy),slice(X0-sx,X1-sx));R=B[Y0:Y1,X0:X1];ART_,AL_=s.art,s.a
        if s.zh:ART_,AL_=ozhivit(s.art,s.a,s.zh,t)
        k=1. if s.fade is None else s.fade(t)
        if k<=0:return
        i=np.clip((t-s.T[q])/s.w,0,1)*AL_[q]*k
        if s.art is not None:
            c=np.clip((t-s.Tc[q])/s.wc,0,1);c=c*c*(3-2*c);A=ART_[q]
            m=(c*k)[...,None];g=1-m*(1-A)
            if t<s.kon:g=g*(1-(c*(1-c)*.55*k)[...,None]*(1-A)) # мокрый край темнее
            R*=g;i=i*(1-c)
        i=i[...,None];R*=1-i;R+=i*(s.col[q] if s.col.ndim>1 else s.col)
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
    n=160;xs=np.linspace(0,1,n);ts=a+(b-a)*np.interp(xs,pr,v);voln=np.sin(xs*2*np.pi*max(2,round(min(len(s)*1.0,6.2*(b-a)))))*z*.2*np.minimum(1,np.minimum(xs,1-xs)*12)
    P=np.c_[x+xs*W,y-z*.2+voln,ts]
    return Sloy(round(x-m),round(y-int(z*1.15)),al,col,T,.08,put=P if ruka else None)
def zagruz(f,k,crop=None):
    A=cv2.cvtColor(cv2.imread(ART+f if '/' not in f else f),cv2.COLOR_BGR2RGB)
    if crop:A=A[crop[1]:crop[1]+crop[3],crop[0]:crop[0]+crop[2]]
    return A
def risunok(A,k,x,y,gruppy,zad=.55,wc=.85,rasb=900,ruka=True,seed=3,fade=None,shum=.5,zh=None,u=1.2,sdv=None):
    """A картинка RGB, k масштаб, x,y место на листе, gruppy: [(маска или None, [точки в пикселях картинки], начало, конец)]"""
    h,w=int(A.shape[0]*k),int(A.shape[1]*k);S=cv2.resize(A,(w,h),interpolation=cv2.INTER_AREA);G=cv2.cvtColor(S,cv2.COLOR_RGB2GRAY)
    bh=cv2.morphologyEx(G,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))).astype(np.float32)
    al=np.clip((bh-34)/52,0,1)*np.clip((175-G.astype(np.float32))/60,0,1)
    d=4;hh,ww=h//d+1,w//d+1;gy,gx=np.mgrid[0:hh,0:ww]*d;T=np.zeros((hh,ww),np.float32);put=[]
    for gn,(mk,PP) in enumerate(gruppy):
        M=None
        if mk is not None:M=np.zeros((hh,ww),np.uint8);cv2.fillPoly(M,[(np.array(mk)*k/d).astype(np.int32)],1)
        KK=[]
        for pn,p in enumerate(PP):
            C=po_vremeni(np.array(p[0])*k,p[1],p[2]);prosto=len(p)>3;C=np.c_[C,np.ones(len(C))] if prosto else plan(al,None if M is None else cv2.resize(M,(w,h),interpolation=cv2.INTER_NEAREST),C,u,seed*100+gn*10+pn);KK.append(C);put.append(C+np.array([x,y,0,0]))
        C=np.vstack(KK);C=C[C[:,3]>.5];D,i=cKDTree(C[:,:2]).query(np.c_[gx.ravel(),gy.ravel()]);t=(C[i,2]+np.maximum(0,D-26*u)/(rasb*u)).reshape(hh,ww)
        T=t.astype(np.float32) if M is None else np.where(M>0,t,T)
    Tb=cv2.GaussianBlur(T.astype(np.float32),(0,0),38/d);N=noise(hh,ww,[150/d,50/d,18/d],seed)
    up=lambda v:cv2.resize(v.astype(np.float32),(ww*d,hh*d),interpolation=cv2.INTER_CUBIC)[:h,:w]
    s=Sloy(x,y,al,INK,up(T),.16,art=np.clip(S.astype(np.float32)/250,0,1),Tc=up(Tb+zad+(N-.35)*shum),wc=wc,fade=fade,zh=[kontur(k,z[1],z[2],(h,w),**z[3]) if z[0]=='K' else oblast(k,*z[:4],sh=(h,w),**z[4]) for z in zh] if zh else None,sdv=sdv);s.puti=put if ruka else [];return s
def mazok(S,k,x,y,P,a,b,ruka=True,w=.08,rasb=0,fade=None,sdv=None,vh=.12):
    """S рисунок RGBA, левый верхний угол x,y, P путь в точках рисунка: проявляется вслед за рукой"""
    S=cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32);h,w_=S.shape[:2];C=po_vremeni(np.array(P,float)*k,a,b,vh=vh);gy,gx=np.mgrid[0:h:3,0:w_:3];D,i=cKDTree(C[:,:2]).query(np.c_[gx.ravel(),gy.ravel()])
    T=(C[i,2]+(D/rasb if rasb else 0)).reshape(gx.shape).astype(np.float32);T=cv2.resize(T,(gx.shape[1]*3,gx.shape[0]*3),interpolation=cv2.INTER_LINEAR)[:h,:w_]
    return Sloy(x,y,S[...,3]/255,S[...,:3],T,w,put=C+np.array([x,y,0]) if ruka else None,fade=fade,sdv=sdv)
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
    def __init__(s,k=.34):
        s.O,s.tip=sdelat_ruku();s.k=k*2/1.0*.92;h,w=s.O.shape[:2];s.sh=cv2.GaussianBlur(cv2.resize(s.O[...,3]/255,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),7)
    def na(s,I,x,y,lift,g,sx,sy,dl):
        """x,y кончик; sx,sy=±1 из какого угла экрана рука (1,1 справа снизу); g подъём руки к вертикали, dl качание кисти, градусы"""
        tx,ty=s.tip;k=s.k*(1+.02*lift);R=lambda a:np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);A=R(np.radians(dl))@np.diag([sx,sy])@R(np.radians(g))*k
        M=lambda f,dx,dy:np.c_[A*f,np.array([x+dx,y+dy])-A@np.array([tx,ty])].astype(np.float32)
        sh=cv2.warpAffine(s.sh,M(4,14+22*lift,18+28*lift),(1920,1080),flags=cv2.INTER_LINEAR);I*=1-sh[...,None]*(.24-.09*lift)*np.array([1,.93,.85],np.float32)
        W=cv2.warpAffine(s.O,M(1,0,-lift*9),(1920,1080),flags=cv2.INTER_LINEAR);I*=1-W[...,3:]/255;I+=W[...,:3]
UGLY=[(1,1),(-1,1)];GG=np.arange(0,41,4.) # рука только снизу и сбоку
def vidno(X,Y,sx,sy,g,L=470.):
    """сколько руки видно на экране, если кончик в X,Y"""
    x=np.where(sx>0,1920-X,X);y=np.where(sy>0,1080-Y,Y);c=lambda a:(max(1e-3,np.cos(np.radians(a))),np.sin(np.radians(a)))
    a,b=c(g-2),c(g+25);l=np.minimum(x/a[0],y/a[1] if a[1]>.01 else 1e9);x2,y2=x-L*a[0],y-L*a[1];return np.where(l<L,l,L+np.maximum(0,np.minimum(x2/b[0],y2/b[1])))
class Hod:
    """движение одной руки: пути [(массив x,y,t,касание на экране)], у каждого свой ближайший угол, между ними рука уходит и заходит"""
    def __init__(s,P,D,F=200,pis=(),lev=(),raz=()):
        from scipy.ndimage import gaussian_filter1d as g1
        s.F=F;N=len(P);E=[];s.g=[]
        for p in P: # для каждого угла свой наклон руки, который меняется вдоль пути
            e=[];g_=[];dt=max(1e-3,(p[-1,2]-p[0,2])/(len(p)-1))
            for u in UGLY:
                L=np.array([vidno(p[:,0],p[:,1],*u,g) for g in GG]);g=GG[(np.maximum(L,590)*1.+GG[:,None]*1.6).argmin(0)];g=g1(g,.045/dt,mode='nearest');g_.append(g);e.append(max(float(vidno(p[q,0],p[q,1],*u,g[q])) for q in range(0,len(p),2)))
            E.append(np.array(e)+(np.array([0,170]) if any(abs(p[0,2]-q)<1e-3 for q in pis) else 0)+(np.array([260,0]) if any(abs(p[0,2]-q)<1e-3 for q in lev) else 0));s.g.append(g_)
        f=lambda e:(e/100)**2.4+np.maximum(0,e-640)*.25;c=f(E[0]);B=[]
        for i in range(1,N):
            gap=P[i][0,2]-P[i-1][-1,2];W=np.full((2,2),3. if gap>=.36 else 60*(.36-gap)/.36+45);np.fill_diagonal(W,0);G=c[:,None]+W;B.append(G.argmin(0));c=G.min(0)+f(E[i])
        j=int(c.argmin());V=[j]
        for b in B[::-1]:j=int(b[j]);V.append(j)
        s.V=V=V[::-1];s.dl=[float(E[i][V[i]]) for i in range(N)];n=int(D*F)+1;s.X=np.full((n,3),np.nan);s.G=np.zeros((n,3));T=np.arange(n)/F
        def kr(p,v,g):a=np.radians(g+12);l=float(vidno(p[0],p[1],*UGLY[v],g))+190;return np.array([p[0]+UGLY[v][0]*np.cos(a)*l,p[1]+UGLY[v][1]*np.sin(a)*l]),l
        def zap(a,b,f,g,v):
            for q in range(max(0,int(np.ceil(a*F))),min(n,int(np.floor(b*F))+1)):s.X[q]=f(T[q]);s.G[q]=(*UGLY[v],g(T[q]))
        dn=lambda l:.10+l/4000;kl=lambda v:min(1.,max(0.,v))
        s.kus=[];nach=None
        for i,p in enumerate(P):
            v=V[i];g0,g9=s.g[i][v][0],s.g[i][v][-1]
            if nach is None:
                o,l=kr(p[0],v,g0);d=dn(l);a=p[0,2]-d;zap(a,p[0,2],lambda t:(*(p[0,:2]+(o-p[0,:2])*(1-kl((t-a)/d))**2.3),.6*(1-kl((t-a)/d))),lambda t:g0,v);nach=a
            zap(p[0,2],p[-1,2],lambda t:(np.interp(t,p[:,2],p[:,0]),np.interp(t,p[:,2],p[:,1]),.35*(1-np.interp(t,p[:,2],p[:,3]))),lambda t:np.interp(t,p[:,2],s.g[i][v]),v)
            o,l=kr(p[-1],v,g9);d=dn(l)
            if i+1<N:
                q=P[i+1];q0=q[0,2];z=V[i+1];gap=q0-p[-1,2];gz=s.g[i+1][z][0];o2,l2=kr(q[0],z,gz);d2=dn(l2)
                if v==z and gap<max(.6,d+d2) and not any(p[-1,2]<=q<=C_ for q in raz for C_ in(q0,)):
                    A,C=p[-1],q[0];h=min(1,np.hypot(*(A[:2]-C[:2]))/300);e=lambda t:float(sm((t-A[2])/max(gap,1e-3)));zap(A[2],C[2],lambda t:(*(A[:2]+(C[:2]-A[:2])*e(t)),.5*h*np.sin(np.pi*kl((t-A[2])/max(gap,1e-3)))),lambda t:g9+(gz-g9)*e(t),v);continue
                if d+d2>gap:d,d2=gap*d/(d+d2),gap*d2/(d+d2)
            a=p[-1,2];zap(a,a+d-1e-6,lambda t:(*(p[-1,:2]+(o-p[-1,:2])*kl((t-a)/d)**2.1),.6*kl((t-a)/d)),lambda t:g9,v);s.kus.append((nach,a+d));nach=None
            if i+1<N and gap-d-d2<1e-6:
                a=q[0,2]-d2;zap(a+1e-6,q[0,2],lambda t:(*(q[0,:2]+(o2-q[0,:2])*(1-kl((t-a)/d2))**2.3),.6*(1-kl((t-a)/d2))),lambda t:gz,z);nach=a
        s.D=np.zeros(n);w=~np.isnan(s.X[:,0]);z=np.r_[True,(np.diff(s.G[:,:2],axis=0)!=0).any(1)]|~w;i=0
        while i<n: # запястье отстаёт от кончика, поэтому кисть качается, а рукав почти стоит
            if not w[i]:i+=1;continue
            j=i+1
            while j<n and w[j] and not z[j]:j+=1
            if j-i>6:
                s.X[i:j]=g1(s.X[i:j],.013*F,axis=0,mode='nearest');p=s.X[i:j,:2];ps=g1(p,.15*F,axis=0,mode='nearest');a=np.radians(s.G[i:j,2]-2);v=np.c_[s.G[i:j,0]*np.cos(a),s.G[i:j,1]*np.sin(a)]*430;q=ps+v-p;dd=np.degrees(np.arctan2(v[:,0]*q[:,1]-v[:,1]*q[:,0],(v*q).sum(1)));s.D[i:j]=g1(12*np.tanh(dd/12),.02*F,mode='nearest')
            i=j
    def __call__(s,t):
        i=int(round(t*s.F));i=min(i,len(s.X)-1);return None if np.isnan(s.X[i,0]) else (*s.X[i],s.G[i,2],int(s.G[i,0]),int(s.G[i,1]),s.D[i])

class Spr:
    """вырезанный рисунок для больших перемещений: разные масштабы по ширине и высоте, поворот, плотность"""
    def __init__(s,S,gotov=False):
        s.L=[S.astype(np.float32).copy()]
        if not gotov:s.L[0][...,:3]*=s.L[0][...,3:]/255
    def na(s,B,x,y,kx,ky=None,rot=0,p=1.):
        ky=kx if ky is None else ky;i=0
        if p<=.003 or min(abs(kx),abs(ky))<.004:return
        while max(abs(kx),abs(ky))*2**i<.55 and i<3:
            i+=1
            if len(s.L)<=i:s.L.append(cv2.resize(s.L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        S=s.L[i];h,w=S.shape[:2];X,Y=kx*s.L[0].shape[1]/w,ky*s.L[0].shape[0]/h;c,q=np.cos(np.radians(rot)),np.sin(np.radians(rot));M=np.array([[c*X,-q*Y],[q*X,c*Y]]);e=np.abs(M)@[w/2,h/2]+2;x0,y0=max(0,int(x-e[0])),max(0,int(y-e[1]));x1,y1=min(B.shape[1],int(x+e[0])+1),min(B.shape[0],int(y+e[1])+1)
        if x1<=x0 or y1<=y0:return
        o=np.array([x-x0,y-y0])-M@[w/2,h/2];W=cv2.warpAffine(S,np.c_[M,o].astype(np.float32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);R=B[y0:y1,x0:x1];R*=1-W[...,3:]/255*p;R+=W[...,:3]*p
class Pyatno:
    """акварельное пятно, растекается: R от 0 до 1"""
    def __init__(s,c,seed,w=1300,h=1060,p=.55):
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32);n=noise(h,w,[320,120,45,18],seed);s.q=np.hypot((xx-w/2)/(w*.43),(yy-h/2)/(h*.43))+(n-.5)*.5;s.t=p*(.55+.6*noise(h,w,[260,90,30],seed+3));s.c=np.array(c,np.float32);s.s=Spr(np.dstack([np.ones((h,w,3),np.float32)*s.c,s.al(1)*255]))
    def al(s,R):d=R-s.q;return np.clip(d/.05,0,1)*s.t+np.exp(-((d-.035)/.03)**2)*(d>0)*.22
    def na(s,B,x,y,k,R=1.,p=1.,rot=0):
        if R>=.999:return s.s.na(B,x,y,k,k,rot,p)
        if R<=.01:return
        h,w=s.q.shape;a=s.al(R);Spr(np.dstack([np.ones((h,w,3),np.float32)*s.c,a*255])).na(B,x,y,k,k,rot,p)

class Detal:
    """твёрдая деталь рисунка (крышка, ложка): вырезана по контуру, двигается целиком; под ней дорисовано то, что было закрыто"""
    def __init__(s,P,al,K,pv,f,verh=None):
        """P,al рисунок без фона (меняется на месте), K контур, pv опора, f(t) -> (поворот, dx, dy); выше линии verh под деталью пусто"""
        h,w=al.shape;K=np.array(K,float);M=np.zeros((h,w),np.uint8);cv2.fillPoly(M,[np.round(K*16).astype(np.int32)],255,cv2.LINE_AA,4);m=M.astype(np.float32)/255
        s.S=np.dstack([P*m[...,None],al*m]);s.pv,s.f=pv,f;D=cv2.dilate(M,np.ones((9,9),np.uint8));U=lambda x:cv2.inpaint(np.clip(x,0,255).astype(np.uint8),D,7,cv2.INPAINT_TELEA).astype(np.float32);F,Fa=U(P),U(al);a=np.where(D>0,Fa,al)
        if verh is not None:a[(D>0)&(np.arange(h)[:,None]<verh)]=0
        g=(D>0);P[g]=F[g]*(a[g]>0)[:,None];al[:]=a
    def na(s,S,t):
        u,dx,dy=s.f(t);M=cv2.getRotationMatrix2D(s.pv,-u,1);M[:,2]+=(dx,dy);W=cv2.warpAffine(s.S,M,(S.shape[1],S.shape[0]),flags=cv2.INTER_LINEAR);a=W[...,3:]/255;S*=1-a;S+=W;return S
