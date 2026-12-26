import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
import subprocess
SR=48000;N=67*SR;rg=np.random.default_rng(5);L=np.zeros((N,2))
def put(t,x,g,pan=0):
    i=int(t*SR);x=x[:max(0,N-i)];L[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);L[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def nrm(x):return x/np.abs(x).max()
def sv(d,f0,f1,f2,pk=.5):   # мягкий свист воздуха: шум с плывущей частотой
    n=int(d*SR);u=np.arange(n)/n;x=rg.standard_normal(n);out=np.zeros(n);K=9;c=np.geomspace(min(f0,f1,f2),max(f0,f1,f2),K)
    f=np.where(u<pk,f0*(f1/f0)**(u/pk),f1*(f2/f1)**((u-pk)/(1-pk)))
    for q in c:out+=bp(x,q*.75,min(q*1.33,20000))*np.exp(-(np.log(f/q)/.38)**2)
    e=np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**2);return nrm(out*e)
def pop(f=620,d=.12):
    t=np.arange(int(d*SR))/SR;ph=2*np.pi*np.cumsum(f*(1+.5*np.exp(-t/.012)))/SR;return nrm(np.sin(ph)*np.exp(-t/.028)*np.minimum(1,t/.002))
def tuk(f=95,d=.3):
    t=np.arange(int(d*SR))/SR;ph=2*np.pi*np.cumsum(f*(1+.9*np.exp(-t/.02)))/SR;n=sosfilt(butter(2,900,fs=SR,output='sos'),rg.standard_normal(len(t)))*np.exp(-t/.012);return nrm(np.sin(ph)*np.exp(-t/.075)*np.minimum(1,t/.002)+.5*n)
def tik(f):
    t=np.arange(int(.03*SR))/SR;return nrm(np.sin(2*np.pi*f*t)*np.exp(-t/.005)*np.minimum(1,t/.001))
A=[0,2.92,5.2,8.45,11.75,15.85,18.38,19.25,20.35,22.4,24.2,26.2,30.15,31.15,33.95,36.45,38.1,39.1,40.2,45.5,48.6,49.85,51.05,53.65,56.55,58.95,64.35]
T=[0,'wl','card','diss','iris','over','cut','pix','wl','card','wu','iris','zoom','pix','wl','card','zoom','pix','over','diss','zoom','pix','wl','card','diss','wu','out']
for a,k in zip(A,T):
    if k in('wl','wu'):put(a-.1,sv(.75,400,3200,500,.45),1)
    if k=='card':put(a-.05,sv(.5,300,1100,350),.55);put(a+.12,sv(.65,450,2600,450),.8);put(a+.86,tuk(120,.2),.45)
    if k in('diss','iris'):put(a-.05,sv(.8,2600,1500,350,.35),.6)
    if k=='zoom':put(a-.2,sv(.75,250,2800,1200,.62),.9)
    if k=='out':put(a,sv(1.0,3000,900,250,.3),.8);put(a+.7,tuk(80,.35),.6)
    if k=='pix':
        for i in range(16):put(a+i*.034+rg.uniform(0,.012),tik(rg.choice([1500,1900,2400,3000])),.38,rg.uniform(-.6,.6))
for i in range(4):put(15.95+i*.27,sv(.3,500,1800,400,.6),.55,-.6+.4*i);put(15.95+i*.27+.2,tuk(105+i*8,.18),.5,-.6+.4*i)
for i in range(6):put(34.15+i*.13+.33,tuk(140+i*9,.14),.4,.3)
for i,t in enumerate((5.9,6.2,6.6,6.8)):put(t+.08,pop(520+i*70),.38,-.5+.3*i)
for i in range(4):put(36.85+i*.2+.05,pop(700+i*60),.26,.35)
put(3.72,sv(.75,600,2200,700,.6),.5,.4)
put(42.55,pop(480),.35,-.4);put(44.3,pop(560),.35,.4)
import sys
put(40.15,sv(.7,350,2400,500,.45),.8)
put(40.72,tuk(100,.22),.5)
put(18.3,sv(.5,500,2600,900,.5),.6)
put(float(sys.argv[1]),tuk(85,.35),1.0,.3)
r=rg.standard_normal((int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/SR/.11)[:,None]
w=np.stack([fftconvolve(L[:,c],r[:,c])[:N] for c in(0,1)],1);w*=np.abs(L).max()/np.abs(w).max()*.22
L=L+w
raw=subprocess.run(['ffmpeg','-v','error','-i','golos.wav','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout
G=np.frombuffer(raw,np.float32).reshape(-1,2).astype(float);G=np.pad(G,((0,max(0,N-len(G))),(0,0)))[:N]
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
g=float(__import__('sys').argv[2]);L*=g
print('голос',round(db(G),1),'пик голоса',np.abs(G).max(),'пик звуков дБ',round(20*np.log10(np.abs(L).max()),1))
for a,k in list(zip(A,T))[1:]:
    s=slice(int(a*SR),int((a+.5)*SR));print(k,a,'звук',round(db(L[s]),1),'голос',round(db(G[s]),1),end=' | ')
M=G*.92+L;m=np.abs(M).max();print('\nпик итога',m);M=M/max(1,m/.98)
wavfile.write('zv_only.wav',SR,(np.clip(L*4,-1,1)*32767).astype(np.int16));wavfile.write('golos_zv.wav',SR,(M*32767).astype(np.int16))
