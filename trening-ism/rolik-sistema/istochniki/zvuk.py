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
A,B,C,D,E,G,H=(Q[k] for k in 'ABCDEGH')
def moz(t,d):
    for i in range(16):put(t+i*d/16,pop(420+int(rg.integers(0,9))*70,.07),.2,float(rg.uniform(-.6,.6)))
for q in (B,E,H):put(q-.5,sv(1,350,2600,400,.5),.8)
moz(C-.5,1);put(D-.6,sv(.6,400,1500,600,.5),.5,-.3);put(D-.1,sv(.7,500,2200,500,.5),.6,.3);put(G-.4,sv(.8,400,2800,700,.6),.7)
put(A+.05,sv(2.6,250,1100,500,.6),.45);put(A+.7,pop(520),.4);put(A+2.75,pop(640),.4);put(A+5.25,sv(.7,500,1900,700,.6),.5,-.4)
for i in range(8):put(A+5.4+i*.12,pop(900,.04),.22,-.4)
a=A+5.2;put(a+3.2,tuk(120),1.1,.3);put(a+4.15,pop(820,.1),.5,.3);put(a+4.6,sv(.5,500,2000,600),.4,-.3)
put(B+.2,sv(.7,400,1500,600,.5),.4);put(B+2.2,pop(480),.6);put(B+3.2,tuk(85,.35),1);put(B+3.5,pop(700),.5,.2);put(B+4.8,sv(.9,1800,900,250,.4),.7);put(B+5.7,sv(.6,400,1500,600,.5),.4,.4);put(B+7.5,sv(.5,500,2000,600),.4,-.3)
put(C+.5,sv(.7,400,1500,600,.5),.45,.4);put(C+1.2,tuk(80,.35),.8,.3)
for i in range(3):put(C+3.8+i*.85,pop(560+i*90),.55,-.4)
put(C+6.9,sv(.5,500,2000,600),.4,-.3)
for a in(2.6,3.6):put(D+a-.7,sv(.7,500,1800,700,.6),.45,.4);put(D+a,tuk(105),.9,.4);put(D+a+.25,pop(640),.4,.4)
put(D+4.95,sv(.5,500,2000,600),.4,-.3)
for i in range(4):put(E+.85+i*.5,tuk(110+i*12,.2),.7,.2);put(E+.85+i*.5,pop(500+i*80),.4,.2)
put(E+4.4,tuk(80,.4),1,.2)
put(H+1.7,sv(.6,600,1900,900,.6),.35,-.3);put(H+3.4,sv(.6,600,1900,900,.6),.35,-.3)
wavfile.write('/tmp/claude-0/s/087486114843/scratchpad/ref8/zv.wav',SR,(np.clip(L/np.abs(L).max()*.22,-1,1)*32767).astype(np.int16))
