# звук к бумажному ролику: голос + тихая музыка + бумага и скотч; python3 zvuk_bumaga.py голос.wav выход.wav
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly
DB=-14;SR=48000;D=78.4;N=int(D*SR);sr,v=wavfile.read(sys.argv[1]);v=v.astype(float);v=v.mean(1) if v.ndim>1 else v;v/=np.abs(v).max()
if sr!=SR:v=resample_poly(v,SR,sr)
v=np.pad(v,(0,max(0,N-len(v))))[:N];fx=np.zeros((N,2));sk=np.zeros((N,2));mu=np.zeros((N,2));R=np.random.default_rng(3)
T=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def add(b,t,x,g,pan=0):
    i=int(t*SR);x=x[:max(0,N-i)];b[i:i+len(x),0]+=x*g*(1-max(0,pan));b[i:i+len(x),1]+=x*g*(1+min(0,pan))
nr=lambda x:x/np.abs(x).max()
def vzh(d=.5,a=400,b=3200):t=T(d);return nr(bp(R.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2)
def skotch(d=.55,v0=70,v1=150):# отмотка ленты: частые щелчки отлипания с неровным шагом, тон чуть растёт
    n=int(d*SR);x=np.zeros(n+2400);p=0.
    m=np.arange(700)/SR
    while p<d:
        u=p/d;f=(1500+900*u)*(1+.12*R.normal());g=(.45+.55*R.random())*(.7+.3*np.sin(2*np.pi*3.1*p+1))
        x[int(p*SR):int(p*SR)+700]+=g*(np.sin(2*np.pi*f*m)*.5+.8*R.normal(size=700))*np.exp(-m*(700+500*R.random()));p+=(1/(v0+(v1-v0)*u))*(.65+.7*R.random())
    x=bp(x[:n],700,6200);t=T(d)[:n];return nr(x*np.minimum(1,t*18)*np.minimum(1,(d-t)*22))
def otryv():t=T(.16);return nr(bp(R.normal(size=len(t)),1300,7500)*(R.random(len(t))**2)*np.minimum(1,t*220)*np.exp(-t*26))
def shlep():t=T(.25);return nr(np.sin(2*np.pi*(95*t+5*(1-np.exp(-t*40))))*np.exp(-t*20)+.5*bp(R.normal(size=len(t)),500,3500)*np.exp(-t*50))
def buh():t=T(.5);return nr(np.sin(2*np.pi*(52*t+6*(1-np.exp(-t*25))))*np.exp(-t*9)+.3*bp(R.normal(size=len(t)),150,1200)*np.exp(-t*30))
def kart(d=.8):t=T(d);return nr(bp(R.normal(size=len(t)),180,1700)*(.4+.6*np.abs(np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**1.2)
def gul(d=1.2):t=T(d);return nr(bp(R.normal(size=len(t)),50,300)*(.65+.35*np.sin(2*np.pi*8*t))*np.sin(np.pi*t/d))
def hlop(f=500):t=T(.11);return np.sin(2*np.pi*(f*t+1300*t*t))*np.exp(-t*32)
def klik():t=T(.035);return np.sin(2*np.pi*2100*t)*np.exp(-t*160)
def zvon(f):t=T(1.2);return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-t*6))*np.exp(-t*4)*np.minimum(1,t/.004)
for t in(.1,48.5,74.95):add(fx,t,kart(),.3)
for t in(48.95,75.55):add(fx,t,buh(),.32)
for t,d in((3.35,.55),(9.75,.55),(12.0,.4),(15.05,.55),(16.95,.4),(19.0,.4),(20.95,.55),(25.15,.45),(29.1,.55),(33.5,.45),(36.0,.55),(38.9,.45),(42.6,.55),(45.3,.45),(47.2,.45),(50.45,.55),(53.75,.55),(61.2,.55),(64.2,.55),(66.45,.55),(75.6,.55),(75.95,.55)):add(sk,t,skotch(d),.8,-.15);add(sk,t+d,otryv(),.75,.25);add(fx,t+d,shlep(),.12,.2)
for t,q in((.75,-.3),(3.1,.4),(17.55,.2),(20.75,.3),(28.35,.3),(31.6,-.2),(35.5,-.2),(37.3,.2),(41.45,-.2),(46.7,.4),(49.25,.2),(53.1,-.3),(66.15,-.2)):add(fx,t,vzh(1.1,250,1500),.09,q)
for t in(5.95,28.15,52.25):add(fx,t-.3,vzh(.6,300,2400),.2)
for t in(14.8,35.35,66.0):
    for i in range(4):add(sk,t-.47+i*.06,skotch(.3),.5,.4*(-1)**i)
    for i in range(3):add(sk,t+.1+i*.07,skotch(.3,150,80),.4,.4*(-1)**i)
for t in(20.55,41.25):add(fx,t-.6,gul(),.36)
add(fx,59.25,vzh(1.2,200,2000),.24);add(sk,7.7,skotch(1.8,95,45),.9);add(sk,9.5,otryv(),.3);add(sk,16.75,skotch(1.45,80,130),.7);add(sk,18.2,otryv(),.5);[add(sk,t-.45,skotch(.95,45,75),.45,q) for t,q in((20.55,.1),(41.25,.1))];add(sk,59.3,skotch(1.1,50,110),.45);add(sk,23.7,skotch(1.0,60,120),.5,.35);[add(sk,t,otryv(),.45,q) for t,q in((25.95,-.3),(26.5,.3),(27.05,0),(67.85,-.3),(71.05,.3))]
for i in range(10):add(fx,12.3+i*.17,hlop(420+i*40),.12,.3*(-1)**i)
def shag():t=T(.13);return nr(bp(R.normal(size=len(t)),120,900)*np.exp(-t*38))
for i in range(13):
    t=7.7+i/1.75/1.0;k=[(7.55,9.45,0),(9.45,11.45,1),(11.45,13.1,0),(13.1,14.95,1)];h=[x for x in k if t<x[1]]
    if h:u=(t-h[0][0])/(h[0][1]-h[0][0]);add(fx,t,shag(),.16*(1-.8*(1-u if h[0][2] else u)),.15*(-1)**i)
for i in range(26):add(fx,17.35+2.1*i/26,hlop(480+i*26)[:2400],.05)
add(fx,16.7,gul(2.6),.2);add(fx,19.45,buh(),.3);add(fx,19.45,zvon(523),.1)
for i,t in enumerate((25.9,26.45,27.0)):add(fx,t+.2,shlep(),.25,(-.3,.3,.3)[i]);add(fx,t+.2,zvon((523,659,784)[i]),.08)
for t in(67.8,71.0):add(fx,t+.2,shlep(),.22);add(fx,t+.2,zvon(659),.06)
add(fx,24.5,hlop(620),.2,.3)
for t in(50.85,64.9,73.2):add(fx,t,hlop(700),.14);[add(fx,t+i*.07,zvon(f),.07,.2*(-1)**i) for i,f in enumerate((784,988,1175,1568))]
for t in(54.3,71.3):add(fx,t,hlop(560),.14,.3);add(fx,t+.1,zvon(1175),.07,.3)
for t in(56.95,58.3):add(fx,t,klik(),.35,.2);add(fx,t+.05,hlop(600),.1,.2)
add(fx,58.75,zvon(1047),.1)
# музыка: щипок, мягкий бас и щётка, 104 удара в минуту
b=60/104;H=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)];f0=lambda n:261.63*2**(n/12)
def shch(f):t=T(.8);return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*16))*np.exp(-t*6)*np.minimum(1,t/.003)
def bas(f):t=T(.6);return np.tanh(1.6*np.sin(2*np.pi*f*t))*np.exp(-t*4.5)*np.minimum(1,t/.006)
def bar():t=T(.3);return np.sin(2*np.pi*(58*t+4*(1-np.exp(-t*30))))*np.exp(-t*13)
def shchet():t=T(.09);return bp(R.normal(size=len(t)),5000,11000)*np.exp(-t*55)
k=0
while k*b/2<D-1.6:
    t=k*b/2+.1;h=H[(k//16)%4];tih=(20.9<t<21.9)
    if not tih:
        o=(0,2,1,2,0,1,2,1)[k%8];add(mu,t,shch(f0(h[o]+(12 if k%8 in(3,6) else 0))),.05 if k%2==0 else .032,.35*(-1)**k)
        if k%8 in(0,3,6):add(mu,t,bas(f0(h[0]-24)),.075)
        if k%4==0 and t>2.5:add(mu,t,bar(),.14)
        if k%2==1 and t>5.9:add(mu,t,shchet(),.03,.2)
        if k%8==4 and t>8:add(mu,t,shchet(),.06,-.1)
    k+=1
add(mu,D-1.75,sum(shch(f0(n)) for n in(0,4,7,12)),.06)
e=np.sqrt(np.convolve(v**2,np.ones(6000)/6000,'same'));du=(1-.5*np.clip(e/.06,0,1))[:,None]
a=np.abs(sk).max(1)>.02;va=np.sqrt(np.convolve(v**2,np.ones(9600)/9600,'same'));gv=np.sqrt((v[va>.03]**2).mean())*.8;sk*=gv*10**(DB/20)/np.sqrt((sk[a]**2).mean());sk*=(1.25-.4*np.clip(e/.06,0,1))[:,None]
for w,z in(('заголовок',(3.35,3.9)),('пол',(7.8,9.3)),('полосы',(14.35,15.2)),('150 км',(16.8,18.1))):q=slice(int(z[0]*SR),int(z[1]*SR));print(w,'скотч к голосу, дБ',round(20*np.log10(np.sqrt((sk[q]**2).mean())/gv),1))
print('пик',round(float(np.abs(sk).max()),3))
y=v[:,None]*.8+sk+fx*.75*(1-.35*np.clip(e/.06,0,1))[:,None]+mu*1.15*du;y[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None];y*=min(1,.93/np.abs(y).max()) if len(sys.argv)<4 else 1
wavfile.write(sys.argv[2],SR,(y*32000).astype('int16'));print('музыка к голосу, дБ',round(20*np.log10(np.sqrt((mu*du*1.15)[int(5*SR):int(12*SR)].std())**2/ (v[int(5*SR):int(12*SR)]*.8).std()),1))
