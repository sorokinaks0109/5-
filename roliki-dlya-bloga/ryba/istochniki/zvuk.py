"""python3 zvuk.py голос.wav штрихи.json выход.wav: голос, тихий маркер под линиями, шорох листа и лёгкий ход стрелки градусника."""
import json,sys,numpy as np
from scipy.signal import butter,sosfilt,resample_poly
from scipy.io import wavfile
SR=48000;D=86.0;q=np.arange(27.65,29.75,.01);q=q[np.sin(2*np.pi*.75*q+.6)>.25];ZV=[float(x) for i,x in enumerate(q) if i==0 or x-q[i-1]>.05];N=int(D*SR);R=np.random.default_rng(4)
sr,v=wavfile.read(sys.argv[1]);v=v.astype(float)/32768;v=v if v.ndim>1 else np.c_[v,v];v=resample_poly(v,160,147,axis=0) if sr==44100 else v
v=v[:N];f=int(.25*SR);v[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None]**2;V=np.zeros((N,2));V[:len(v)]=v
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
base=bp(R.normal(size=N),1100,4800);low=bp(R.normal(size=N),200,650);y=np.zeros((N,2))
def put(i,s,p=.5):
    n=min(len(s),N-i);y[i:i+n,0]+=s[:n]*np.cos(p*np.pi/2)*1.3;y[i:i+n,1]+=s[:n]*np.sin(p*np.pi/2)*1.3
for a,b,L,X in json.load(open(sys.argv[2])):
    i=int(a*SR);n=int((b-a)*SR)
    if n<900:continue
    t=np.arange(n)/SR;w=1+.35*np.sin(2*np.pi*(3.1+R.random())*t+R.random()*6);env=np.minimum(1,t/min(.05,t[-1]*.25))*np.minimum(1,(t[-1]-t)/min(.09,t[-1]*.35))
    put(i,(base[i:i+n]*.55+low[i:i+n]*.8)*w*env*min(1.2,(L/(b-a)/1500)**.5),.5+.25*(X/1920-.5))
for t0 in(30.3,41.2,50.35,69.1,73.95): # лист
    n=int(.8*SR);t=np.linspace(0,1,n);s=bp(R.normal(size=n),500,3800)*np.sin(np.pi*t**.7)**2;put(int((t0-.05)*SR),s*1.3)
n=int(1.3*SR);t=np.arange(n)/SR;tik=np.zeros(n)
for q in np.linspace(0,1,17)**.8*1.15:
    i=int(q*SR);m=min(n-i,900);tik[i:i+m]+=np.sin(2*np.pi*(1500+500*q)*np.arange(m)/SR)*np.exp(-np.arange(m)/130)*.5
put(int(64.85*SR),tik*.8,.62)
for q,(t0,p) in enumerate([(9.75,.8),(10.95,.2),(63.75,.25),(74.4,.25),(30.25,.4),(33.45,.45),(37.45,.6),(41.15,.4),(44.2,.5),(47.35,.6),(75.95,.35),(76.15,.5),(77.85,.65),(78.3,.75),(80.1,.85)]): # мягкий хлопок, когда рисунок выскакивает
    n=int(.13*SR);t=np.arange(n)/SR;put(int(t0*SR),.55*np.sin(2*np.pi*(330+22*(q%6))*(t+2.2*t*t))*np.minimum(1,t/.006)*np.exp(-t/.03),p)
for t0,g in((17.35,1),(17.62,.45),(41.66,1),(42.03,.4),(82.55,1),(82.82,.45),(84.1,.6)): # тарелка с рыбой приземляется
    n=int(.25*SR);t=np.arange(n)/SR;put(int(t0*SR),g*(.9*np.sin(2*np.pi*(95-90*t)*t)*np.exp(-t/.05)+.12*np.sin(2*np.pi*2100*t)*np.exp(-t/.04)))
for t0,d,a,b,g in((13.6,1.1,180,900,.8),(44.25,.9,180,900,.6),(81.1,.95,180,900,.8),(26.95,.65,250,1300,.8),(33.45,.65,250,1300,.8),(37.55,.7,200,1500,.8),(47.9,.65,250,1300,.8),(59.45,.7,250,1800,.7)): # дым, краска, волна, влёт в духовку
    n=int(d*SR);t=np.linspace(0,1,n);put(int(t0*SR),g*bp(R.normal(size=n),a,b)*np.sin(np.pi*t**.8)**2)
for t0 in(29.75,32.95,36.95,40.65,43.7,46.85): # предмет летит на косточку
    n=int(.45*SR);t=np.linspace(0,1,n);put(int(t0*SR),.4*bp(R.normal(size=n),500,2800)*np.sin(np.pi*t)**2)
for q in range(6): # лупа останавливается на картинке
    n=int(.3*SR);t=np.linspace(0,1,n);put(int((55.02+q*.62)*SR),.3*bp(R.normal(size=n),600,2600)*np.sin(np.pi*t)**2);n=int(.09*SR);t=np.arange(n)/SR;put(int((55.3+q*.62)*SR),.22*np.sin(2*np.pi*1250*t)*np.exp(-t/.014))
for t0 in(7.7,8.68,9.62): # взмах камеры
    n=int(.42*SR);t=np.linspace(0,1,n);put(int(t0*SR),.6*bp(R.normal(size=n),350,2400)*np.sin(np.pi*t)**2)
for t0 in ZV: # гудит телефон
    n=int(.62*SR);t=np.arange(n)/SR;put(int(t0*SR),.16*(np.sin(2*np.pi*148*t)+.5*np.sin(2*np.pi*296*t))*(.6+.4*np.sin(2*np.pi*24*t))*np.sin(np.pi*t/t[-1])**.5,.3)
for q in range(5): # тикает таймер
    n=int(.03*SR);t=np.arange(n)/SR;put(int((42.0+q*.4)*SR),.3*np.sin(2*np.pi*(1900 if q%2 else 1600)*t)*np.exp(-t/.005),.45)
for q,h in enumerate((1319,1568,1976,2637)): # блеск у золотистой рыбы
    n=int(.9*SR);t=np.arange(n)/SR;put(int((72.2+q*.11)*SR),.15*np.sin(2*np.pi*h*t)*np.minimum(1,t/.008)*np.exp(-t/.25),.4+.07*q)
rms=lambda x:np.sqrt((x**2).mean());act=V[np.abs(V).max(1)>.03];a=y[np.abs(y).max(1)>1e-4]
y*=rms(act)*10**(-25/20)/rms(a);O=V+y;wavfile.write(sys.argv[3],SR,O.astype(np.float32));print('эффекты тише голоса на',round(20*np.log10(rms(act)/rms(y[np.abs(y).max(1)>1e-5])),1),'дБ')
