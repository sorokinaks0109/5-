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
A,B,N_,Z,C,D,E,T,S_,H,I=(Q[k] for k in 'ABNZCDETSHI')
def kap(f=900):
    t=np.arange(int(.18*SR))/SR;return nrm(np.sin(2*np.pi*np.cumsum(f*(1+1.1*(t/.18)**2))/SR)*np.exp(-t/.045)*np.minimum(1,t/.003))
air=lambda t,g=.4,pan=0:put(t,sv(.55,500,1900,650,.55),g,pan)
# смены сцен: круг и рывок дышат, мозаика щёлкает квадратами
for q in (B,T,I,C,D,S_):put(q-.5,sv(1,350,2600,400,.5),.8)
for q in (Z,H):put(q-.6,sv(.6,400,1500,600,.5),.5,-.3);put(q-.1,sv(.7,500,2200,500,.5),.6,.3)
def moz(t,d):
    for i in range(16):put(t+i*d/16,pop(420+int(rg.integers(0,9))*70,.07),.2,float(rg.uniform(-.6,.6)))
moz(N_-.5,1);moz(E-.5,1);moz(H+2.4,1.3)
for i in range(9):put(A+.55+i*.9,kap(620+40*(i%3)),.55,.3)
put(A+2.5,sv(1.5,300,1200,500,.4),.45);air(A+5.4);air(A+7.1)
for q,a in ((B,9.3),(N_,10.35)):
    for i in range(6):put(q+i*.09,pop(460+i*50,.08),.3,-.5+i*.2)
    put(q+2,sv(.9,400,1900,600,.5),.55);put(q+a,tuk(105,.25),.8);put(q+a+.3,pop(700),.4)
put(Z+.9,pop(460),.5,-.4);put(Z+2.25,sv(.9,400,1700,700,.6),.55);put(Z+3.1,tuk(90,.35),1.1,.3);air(Z+2.6,.3,.3)
n=int(9*SR);u=np.arange(n)/SR;x=sosfilt(butter(2,[45,190],'band',fs=SR,output='sos'),rg.standard_normal(n))*(1+.5*np.sin(2*np.pi*13*u))
put(C+.2,nrm(x)*np.minimum(1,np.minimum(u/1.2,(9-u)/1.5)),.45,-.3);air(C+2);air(C+6.9,.4,.4)
put(D+.75,tuk(62,.5),1.4,-.3);put(D+6.3,sv(.8,300,1300,700,.6),.5);put(D+8.2,sv(1.2,900,1400,300,.3),.5)
for i in range(4):put(D+7.35+i*.9,kap(560+40*(i%3)),.55)
air(D+1.9);air(D+9,.4,.4)
for i in range(4):put(E+2-.1+i*.75,sv(.6,500,1800,700,.6),.4,-.4);put(E+2.75+i*.75,tuk(105),.8,-.4)
for i in range(18):put(E+5.1+i*.17,pop(420+(i*5%7)*60,.08),.28,.2+.03*i)
air(E+.75,.4,.4);air(E+7.9,.4,.4)
for a,b in ((2.75,5.7),(6.3,9.8),(10.7,14),(14.6,18.7)):put(T+a,sv(.5,500,2000,700,.6),.5);put(T+a+.3,tuk(115,.25),.8);put(T+b,sv(.6,1600,900,400,.3),.4);put(T+b+.6,tuk(130,.15),.5)
for i in range(3):put(S_+2.5+i*.65,tuk(100+i*20,.25),.8,.1+i*.2);put(S_+2.6+i*.65,pop(440+i*130),.4)
put(S_+5.4,sv(1,600,1900,900,.6),.4,.3);put(S_+6.5,tuk(110),.7,.3)
air(H+.6);air(H+2.6)
for i in range(2):put(H+5+i*1.75,pop(620),.45,-.3);put(H+5.55+i*1.75,pop(860),.5,-.3)
put(I+.1,tuk(80,.4),1,.3)
for i in range(6):put(I+.75+i*.13,pop(480+i*60,.08),.35,.3)
air(I+.6);air(I+3.1)
wavfile.write('/tmp/claude-0/s/087486114843/scratchpad/ref11/zv.wav',SR,(np.clip(L/np.abs(L).max()*.22,-1,1)*32767).astype(np.int16))
