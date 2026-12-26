import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
import subprocess
SR=48000;N=int(85.34*SR);rg=np.random.default_rng(5);L=np.zeros((N,2))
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
A=[0.0, 2.5, 5.95, 9.45, 11.6, 14.75, 18.05, 20.05, 25.7, 30.1, 32.2, 36.25, 39.75, 41.95, 46.0, 50.2, 52.5, 58.0, 61.5, 64.3, 66.75, 70.75, 75.75, 78.5, 81.15]
T=[0,'wl','card','diss','zoom','over','cut','pix','wl','zoom','pix','wl','zoom','pix','wl','zoom','iris','wl','zoom','card','wl','iris','wl','diss','zoom']
for a,k in zip(A,T):
    if k in('wl','wu'):put(a-.1,sv(.75,400,3200,500,.45),1)
    if k=='card':put(a-.05,sv(.5,300,1100,350),.55);put(a+.12,sv(.65,450,2600,450),.8);put(a+.86,tuk(120,.2),.45)
    if k in('diss','iris'):put(a-.05,sv(.8,2600,1500,350,.35),.6)
    if k=='zoom':put(a-.2,sv(.75,250,2800,1200,.62),.9)
    if k=='out':put(a,sv(1.0,3000,900,250,.3),.8);put(a+.7,tuk(80,.35),.6)
    if k=='pix':
        for i in range(16):put(a+i*.034+rg.uniform(0,.012),tik(rg.choice([1500,1900,2400,3000])),.38,rg.uniform(-.6,.6))

P=lambda t,f=560,g=.36,p=0:put(t+.05,pop(f),g,p)
W=lambda t,d=.6,g=.5,p=0:put(t,sv(d,500,2300,600,.5),g,p)
P(1.05,480,.4,.4)
for a in(3.82,4.62):W(a-.06,.5,.8)
for a in(3.12,4.44,5.24):put(a+.04,tuk(150,.16),.45,.5)
for i in range(7):put(6.4+i*.13,tik(1900+(i%2)*500),.45,-.4)
put(7.25,tuk(90,.3),.8,-.4);W(6.9,.5,.5,.4)
for i in range(9):P(12.15+i*.12,480+i*45,.26,-.6+i*.15)
for i in range(5):put(14.95+i*.2,sv(.3,500,1800,400,.6),.5,-.6+.3*i);put(15.13+i*.2,tuk(105+i*8,.18),.5,-.6+.3*i)
W(20.4,1.0,.6);P(22.8,620,.4,-.4);W(23.0,.8,.45)
P(24.36,430,.4,-.4);[W(24.2+i*.3,.6,.55,(-1)**i*.5) for i in range(4)]
W(25.95,.5,.6,.3);P(27.0);put(28.55,tuk(120,.25),.7,.3)
for i in range(6):W(32.8+i*.3,.4,.3,-.5+i*.2);put(33.3+i*.3,tuk(170+i*12,.13),.5,-.5+i*.2)
for i in range(6):P(34.9+i*.13,640+i*50,.2,-.5+i*.2)
W(36.85,1.3,.75);put(38.2,tuk(110,.25),.8);P(38.42)
for i in range(4):put(42.25+i*.78,sv(.6,1800,4200,1500,.45),.4,-.5+i*.33)
for i,a in enumerate((44.7,44.95,45.2)):put(a,tik(3400),.35,i*.4-.4)
for i in range(3):put(47.45+i*.75,pop(880-i*60,.09),.42,.1)
W(47.7,.6,.4,.4);put(49.05,tuk(95,.3),.8,.3)
put(54.33,tik(2600),.9);put(54.38,tik(1700),.9);put(54.36,sv(.25,3000,5000,2500,.2),.5)
W(55.5,.95,.8);put(56.4,tuk(115,.22),.7);P(56.6)
P(58.75,400,.4);W(59.72,.4,.4);put(60.0,tuk(170,.14),.5);P(60.1,760,.4);P(60.4,900,.3)
for i in range(4):P(65.1+i*.3,600+i*70,.36,.4)
for i,f in enumerate((660,880,1320)):P(68.6+i*.08,f,.34)
put(73.85,sv(.5,600,2000,500,.5),.4);[put(73.75+i*.26,tik(2000),.45,.4) for i in range(5)]
P(75.05,880,.4,.4);put(75.8,sv(2.2,90,260,160,.4),.8);P(76.95,760,.4)
W(79.35,1.4,.7);put(81.35,tuk(90,.3),.8);W(82.55,.5,.5);put(83.05,tuk(80,.35),1.0,.3)
for i in range(5):P(84.2+i*.09,560+i*60,.3,-.5+i*.25)
r=rg.standard_normal((int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/SR/.11)[:,None]
w=np.stack([fftconvolve(L[:,c],r[:,c])[:N] for c in(0,1)],1);w*=np.abs(L).max()/np.abs(w).max()*.22
L=L+w
raw=subprocess.run(['ffmpeg','-v','error','-i','../golos5s/a.wav','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout
G=np.frombuffer(raw,np.float32).reshape(-1,2).astype(float);G=np.pad(G,((0,max(0,N-len(G))),(0,0)))[:N]
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
g=float(__import__('sys').argv[1]);L*=g
print('голос',round(db(G),1),'пик голоса',np.abs(G).max(),'пик звуков дБ',round(20*np.log10(np.abs(L).max()),1))
for a,k in list(zip(A,T))[1:]:
    s=slice(int(a*SR),int((a+.5)*SR));print(k,a,'звук',round(db(L[s]),1),'голос',round(db(G[s]),1),end=' | ')
M=G*.92+L;m=np.abs(M).max();print('\nпик итога',m);M=M/max(1,m/.98)
wavfile.write('s5/zv_only.wav',SR,(np.clip(L*4,-1,1)*32767).astype(np.int16));wavfile.write('s5/golos_zv.wav',SR,(M*32767).astype(np.int16))
