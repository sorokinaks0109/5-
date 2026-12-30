"""python3 zvuk.py vremya.json zvuk.wav: тихий скрип маркера по листу, по времени каждой линии."""
import json,sys,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;R=np.random.default_rng(4);J=json.load(open(sys.argv[1]));D=25.6;N=int(D*SR);y=np.zeros((N,2))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
base=bp(R.normal(size=N),900,5200);low=bp(R.normal(size=N),220,700)
for a,b,k,L,X in J:
    i,j=int(a*SR),min(N,int(b*SR));n=j-i
    if n<200:continue
    t=np.arange(n)/SR;v=min(1.5,(L/(b-a)/1500)**.5)
    f={'l':5,'h':0,'t':9}[k];w=1+.45*np.sin(2*np.pi*f*t+R.random()*6)
    if k=='h':w=.35+np.abs(np.sin(np.pi*min(11,L/260/(b-a))*t))
    env=np.minimum(1,t/.012)*np.minimum(1,(t[-1]-t)/.03);g=(base[i:j]*.8+low[i:j]*.9)*w*env*v*(.75 if k=='h' else 1)
    tap=np.zeros(n);m=min(n,1400);tap[:m]=low[i:i+m]*np.exp(-np.arange(m)/260)*3.2
    p=.5+.28*(X/1920-.5);s=g+tap;y[i:j,0]+=s*np.cos(p*np.pi/2)*1.3;y[i:j,1]+=s*np.sin(p*np.pi/2)*1.3
y*=.16/np.abs(y).max()*1.6;wavfile.write(sys.argv[2],SR,(y*32767).astype('int16'));print('пик',round(float(np.abs(y).max()),2))
