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
for k in 'BNZCDETSHI':put(Q[k]-.6,sv(1.1,350,2600,400),.8)
A,B,N_,Z,C,D,E,T,S_,H,I=(Q[k] for k in 'ABNZCDETSHI')
def kap(f=900):
    t=np.arange(int(.18*SR))/SR;return nrm(np.sin(2*np.pi*np.cumsum(f*(1+1.1*(t/.18)**2))/SR)*np.exp(-t/.045)*np.minimum(1,t/.003))
for i in range(7):put(A+1.2+i*.9,kap(620+40*(i%3)),.55,.3)
put(A+2.8,sv(.5,500,2000,600),.4)
for q,a in ((B,8.2),(N_,8.4)):put(q+.4,pop(520),.45,-.3);put(q+1.1,sv(.6,500,1800,700,.6),.4,-.3);put(q+a,pop(680),.5)
put(Z+.7,pop(520),.45,-.3);put(Z+3.7,sv(.7,500,1800,600,.5),.45);put(Z+4.1,pop(660),.45,.3)
n=int(6.5*SR);u=np.arange(n)/SR;x=sosfilt(butter(2,[45,190],'band',fs=SR,output='sos'),rg.standard_normal(n))*(1+.5*np.sin(2*np.pi*13*u))
put(C+.2,nrm(x)*np.minimum(1,np.minimum(u/1.2,(6.5-u)/1.5)),.45,-.3)
put(C+4,pop(560),.45,.3)
put(D+.7,tuk(75,.4),.9,-.3)
for i in range(6):put(D+4.8+i*.9,kap(560+40*(i%3)),.5)
put(D+5.6,pop(480),.45,.3)
for i in range(3):put(E+1.9+i*.75-.6,sv(.6,500,1800,700,.6),.4,-.4);put(E+1.95+i*.75,tuk(105),.8,-.4)
put(E+3.9,sv(2.2,400,1500,900,.5),.35,.3);put(E+4,pop(740),.5,.3)
for i,a in enumerate((2.4,4.6,8.6,10.8)):put(T+a+.35,tuk(110+i*10,.2),.7,-.4+i*.27)
for i in range(3):put(S_+.8+i*.5,pop(440+i*130),.45)
put(S_+3.3,pop(620),.6,.2)
put(H+3,sv(1,500,2200,900,.5),.4);put(H+3.6,pop(620),.5);put(H+5.2,pop(700),.5);put(H+6.7,pop(780),.5)
put(I+.7,pop(520),.4);put(I+2,pop(700),.5)
wavfile.write('/tmp/claude-0/s/087486114843/scratchpad/ref11/zv.wav',SR,(np.clip(L/np.abs(L).max()*.22,-1,1)*32767).astype(np.int16))
