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
A,B,C,D,E,F,G,H=(Q[k] for k in 'ABCDEFGH')
def noise(a,d,lo,hi,g,m=7,pan=0):
    n=int(d*SR);u=np.arange(n)/SR;x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.standard_normal(n))*(1+.4*np.sin(2*np.pi*m*u));put(a,nrm(x)*np.minimum(1,np.minimum(u/.4,(d-u)/.7)),g)
def moz(t,d):
    for i in range(16):put(t+i*d/16,pop(420+int(rg.integers(0,9))*70,.07),.2,float(rg.uniform(-.6,.6)))
for q in (D,E,G):put(q-.5,sv(1,350,2600,400,.5),.8)
put(C-.45,sv(.9,400,2800,700,.6),.7);put(H-.6,sv(.6,400,1500,600,.5),.5,-.3);put(H-.1,sv(.7,500,2200,500,.5),.6,.3)
moz(B-.5,1);moz(F-.5,1)
noise(.02,2.6,50,220,.55);put(.05,sv(2.2,600,2200,350,.3),.5);put(A+1.3,sv(1.8,300,1200,500,.5),.35);put(A+4.1,pop(640),.4)
put(B+2,sv(1,900,2400,1500,.6),.4,.4);put(B+3.05,sv(1,900,2400,1500,.6),.4,.4)
for i,a in enumerate((2.65,3.55,4.85)):put(B+a,pop(520+i*110),.5)
put(B+6.5,tuk(85,.35),1.1,.3)
put(C+.2,pop(460),.45,.3);put(C+.45,pop(540),.45,.4);put(C+3.9,sv(1.5,400,1500,700,.6),.4,.3);put(C+5.4,tuk(110,.2),.7,.3);put(C+5.6,pop(820),.6,.3)
noise(D+.1,2.9,50,240,.6);put(D+2.9,tuk(55,.6),1.5);put(D+2.92,sv(.7,1800,2600,500,.05),.5);put(D+4.2,sv(1.4,300,1200,500,.5),.35)
put(E+.6,tuk(100),.6,-.3);put(E+1.4,pop(720),.5,-.3);put(E+1.7,sv(.7,500,2000,700,.6),.5,.4);put(E+3,tuk(62,.5),1.2,.3);put(E+3.2,pop(300),.5,.3)
noise(F+.5,1.6,900,2600,.2,23);put(F+1.2,sv(.5,500,1900,700,.6),.4,-.3);put(F+3.9,sv(.5,500,1900,700,.6),.4,-.3)
for i in range(6):put(F+1.4+i*.22,pop(480+i*40,.1),.25,-.3);put(F+4.1+i*.2,pop(560+i*40,.1),.25,-.3)
put(G+.1,tuk(85,.35),.8,.3)
for a in (5.6,7.2):put(G+a,sv(.5,500,1900,700,.6),.4,-.3);put(G+a+.75,pop(820),.55,-.3)
put(H+1.25,pop(760),.6);put(H+2.6,sv(.6,400,1500,600,.5),.4,-.4);put(H+5,sv(1.7,900,2800,1300,.8),.55,.2);put(H+6.6,tuk(130,.2),.7,.4)
wavfile.write('/tmp/claude-0/s/087486114843/scratchpad/ref13/zv.wav',SR,(np.clip(L/np.abs(L).max()*.22,-1,1)*32767).astype(np.int16))
