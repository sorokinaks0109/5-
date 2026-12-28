# тихие звуки к ролику: движение воздуха на переходах, мягкие удары и щелчки
import numpy as np,re
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;src=open('rolik.html').read();Q={k:float(v) for k,v in re.findall(r'(\w+):([\d.]+)',re.search(r'const Q=\{(.*?)\}',src)[1])}
N=int(Q['end']*SR);L=np.zeros((N,2));rg=np.random.default_rng(5);nrm=lambda x:x/np.abs(x).max()
def put(t,x,g,pan=0):
    i=int(max(0,t)*SR);x=x[:N-i];L[i:i+len(x),0]+=x*g*(1-max(0,pan));L[i:i+len(x),1]+=x*g*(1+min(0,pan))
def sv(d,f0,f1,f2,pk=.45):
    n=int(d*SR);u=np.arange(n)/n;x=rg.standard_normal(n);out=np.zeros(n);f=np.where(u<pk,f0*(f1/f0)**(u/pk),f1*(f2/f1)**((u-pk)/(1-pk)))
    for q in np.geomspace(min(f0,f1,f2),max(f0,f1,f2),9):out+=sosfilt(butter(2,[q*.75,q*1.33],'band',fs=SR,output='sos'),x)*np.exp(-(np.log(f/q)/.38)**2)
    return nrm(out*np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**2))
def pop(f=620,d=.12):
    t=np.arange(int(d*SR))/SR;return nrm(np.sin(2*np.pi*np.cumsum(f*(1+.5*np.exp(-t/.012)))/SR)*np.exp(-t/.028)*np.minimum(1,t/.002))
def tuk(f=95,d=.3):
    t=np.arange(int(d*SR))/SR;return nrm(np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t/.02)))/SR)*np.exp(-t/.075)*np.minimum(1,t/.002))
for k in 'BRCSDETG':put(Q[k]-.6,sv(1.1,350,2600,400),.8)
A,B,R,C,S,D,E,T,G=(Q[k] for k in 'ABRCSDETG')
wt=sosfilt(butter(2,[250,900],'band',fs=SR,output='sos'),rg.standard_normal(N));wt=nrm(wt)*(.6+.4*np.sin(2*np.pi*.23*np.arange(N)/SR))
a=int(A*SR);b=int((C-.3)*SR);e=np.minimum(1,np.minimum(np.arange(b-a)/SR/1.2,(b-a-np.arange(b-a))/SR/1.2));L[a:b]+=(wt[a:b]*e*.28)[:,None]
a=int(S*SR);b=int((D-.3)*SR);e=np.minimum(1,np.minimum(np.arange(b-a)/SR/1.2,(b-a-np.arange(b-a))/SR/1.2));L[a:b]+=(wt[a:b]*e*.24)[:,None]
put(A+3.8,sv(.5,500,2000,600),.4)
put(B+5.4,tuk(85,.4),1.2,.1);put(B+5.4,sv(.9,2400,1200,400,.12),.7,.1)
for i,a in enumerate((.93,.86,1.11,.96)):put(B+5.4+a,sv(.5,1900,900,350,.12),.5-.06*i,-.1)
put(R+4.2,tuk(110,.3),.7,-.4);put(R+4.25,sv(.8,2200,1100,400,.12),.45,-.4);put(R+5.15,sv(.6,1900,900,350,.12),.35,-.4);put(R+7.9,pop(560),.5)
put(C+2.7,pop(520),.4);put(S+3.3,tuk(58,.6),1);put(S+4.6,sv(2.6,1100,500,160,.35),.7,.3);put(S+9.1,pop(480),.5)
for i in range(3):put(D+5.3+i*.8,sv(.8,500,1800,700,.5),.35,.3*(-1)**i)
for i in range(0,36,3):put(D+8+i*.03,pop(520+i*8,.06),.22)
put(D+9.5,pop(880),.6);put(D+11.2,pop(520),.5)
put(E+6.2,pop(620),.45,.2);put(E+8.1,pop(700),.45,.3);put(E+10.4,pop(520),.5)
put(T+4.7,tuk(100),.6);put(T+6.8,tuk(100),.6)
u=np.arange(int(1.5*SR))/SR;put(T+7.6,nrm(np.sin(2*np.pi*np.cumsum(90+70*(u/1.5)**2)/SR)*np.sin(np.pi*u/1.5)**.6),.35)
for i in range(2):put(T+8.7+i*.45,pop(760,.16),.5,.3)
for i in range(4):put(G+.05+i*.2,tuk(110+i*10,.2),.6)
put(G+3.2,sv(.6,500,2000,600),.4)
def moz(t,d):
    for i in range(16):put(t+i*d/16,pop(420+int(rg.integers(0,9))*70,.07),.2,float(rg.uniform(-.6,.6)))
moz(R-.5,1);moz(E-.5,1)
put(A+2.2,sv(1.6,300,1200,500,.4),.45);put(C+.45,tuk(75,.35),.9,.3);put(C+2.3,sv(1.4,300,1200,500,.5),.35);put(D+.4,tuk(75,.35),.9)
put(E+1.6,sv(2,300,1200,500,.4),.45);put(E+6.4,tuk(120,.2),.5,.3);put(E+8.4,tuk(130,.2),.5,.3)
wavfile.write('/tmp/claude-0/s/087486114843/scratchpad/ref10/zv.wav',SR,(np.clip(L/np.abs(L).max()*.22,-1,1)*32767).astype(np.int16))
