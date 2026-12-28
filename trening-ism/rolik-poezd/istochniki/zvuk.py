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
for k in 'BCDEFGH':put(Q[k]-.6,sv(1.1,350,2600,400),.8)
A,B,C,D,E,F,G,H=(Q[k] for k in 'ABCDEFGH')
def hum(a,d,g):
    n=int(d*SR);u=np.arange(n)/SR;x=sosfilt(butter(2,[50,220],'band',fs=SR,output='sos'),rg.standard_normal(n))*(1+.4*np.sin(2*np.pi*7*u));put(a,nrm(x)*np.minimum(1,np.minimum(u/.8,(d-u)/.8)),g)
hum(A+.2,3.4,.45);put(A+.6,pop(520),.4);put(A+3.4,pop(640),.4)
for i,a in enumerate((2.6,4,5.4)):put(B+a,pop(520+i*110),.5)
put(C+1.2,pop(760),.6)
hum(D+.3,3.2,.5);put(D+3.42,tuk(62,.5),1.1);put(D+3.9,pop(440),.4)
put(E+1.4,tuk(100),.6,-.3);put(E+1.5,pop(720),.5,-.3);put(E+4.3,tuk(75,.4),.9,.3)
n=int(2.2*SR);u=np.arange(n)/SR;x=sosfilt(butter(2,[900,2600],'band',fs=SR,output='sos'),rg.standard_normal(n));put(F+.9,nrm(x)*np.minimum(1,np.minimum(u/.3,(2.2-u)/.6)),.22)
for i in range(6):put(F+1.7+i*.25,pop(480+i*30,.1),.25);put(F+4.5+i*.22,pop(560+i*30,.1),.25)
put(G+.6,pop(520),.4);put(G+1.8,pop(700),.5)
put(H+1.2,pop(760),.6);put(H+3,pop(520),.4);put(H+4.7,sv(1.8,900,2600,1200,.8),.4)
wavfile.write('/tmp/claude-0/s/087486114843/scratchpad/ref13/zv.wav',SR,(np.clip(L/np.abs(L).max()*.22,-1,1)*32767).astype(np.int16))
