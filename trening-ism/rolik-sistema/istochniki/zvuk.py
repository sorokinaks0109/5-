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
for k in 'BCDEGH':put(Q[k]-.6,sv(1.1,350,2600,400),.8)
A,B,C,D,E=(Q[k] for k in 'ABCDE')
put(A+3.2,tuk(120),1);put(A+4.15,pop(820,.1),.5);put(A+4.3,sv(.5,500,2000,600),.4)
put(B+1.9,pop(480),.6);put(B+2.9,pop(700),.5);put(B+4.5,sv(.9,1800,900,250,.4),.7);put(B+5.5,sv(.5,500,2000,600),.4)
for i in range(3):put(C+2+i*.45,pop(560+i*90),.55,-.4)
put(C+3.9,sv(.5,500,2000,600),.4)
for a in(2.75,3.95):put(D+a-.7,sv(.7,500,1800,700,.6),.45,.4);put(D+a,tuk(105),.8,.4);put(D+a+.25,pop(640),.4,.4)
put(D+4.6,sv(.5,500,2000,600),.4)
for i in range(4):put(E+.75+i*.5,tuk(110+i*12,.2),.7,.2);put(E+.75+i*.5,pop(500+i*80),.4,.2)
put(E+4.6,tuk(80,.4),1,.2)
wavfile.write('/tmp/claude-0/s/087486114843/scratchpad/ref8/zv.wav',SR,(np.clip(L/np.abs(L).max()*.22,-1,1)*32767).astype(np.int16))
