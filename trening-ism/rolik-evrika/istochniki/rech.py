# форма рта по голосу: открытие и ширина губ, 60 отсчётов в секунду; rech.py голос.wav выход.js
import sys,numpy as np
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d as G
sr,x=wavfile.read(sys.argv[1]);x=x.astype(float).mean(1)/32768 if x.ndim>1 else x/32768.
F=60;n=int(.04*sr);N=int(len(x)/sr*F);w=np.hanning(n);fr=np.fft.rfftfreq(n,1/sr);E=np.zeros((N,5))
for i in range(N):
    c=int(i/F*sr);s=x[max(0,c-n//2):c-n//2+n] if c>=n//2 else x[:n]
    if len(s)<n:continue
    P=np.abs(np.fft.rfft(s*w))**2;E[i]=[P[(fr>=a)&(fr<b)].sum() for a,b in((150,450),(450,1100),(1100,1800),(1800,3000),(3500,8000))]
tot=E[:,:4].sum(1);db=10*np.log10(tot+1e-9);hi=np.percentile(db,92);lo=hi-26;amp=np.clip((db-lo)/(hi-lo),0,1)
f1=E[:,1]/(E[:,0]+E[:,1]+1e-9);fp=(E[:,3]+.6*E[:,2])/(E[:,1]+E[:,2]+E[:,3]+1e-9)
sip=E[:,4]/(tot+E[:,4]+1e-9)
op=amp**1.2*(.35+.75*f1)*(1-.75*np.clip(sip*2.2,0,1));op=np.clip(op,0,1)
r=lambda v,a,b:np.clip((v-np.percentile(v[amp>.4],a))/(np.percentile(v[amp>.4],b)-np.percentile(v[amp>.4],a)),0,1)
sh=(r(np.log(fp+1e-4),10,90)*2-1)*np.clip(amp*1.6,0,1)
op=G(op,2.1);sh=G(sh,4);ud=G(amp,14)
op=np.clip(op/np.percentile(op,97),0,1)
print('кадров',N,'открытие',np.percentile(op,[10,50,90]).round(2),'смен в сек',round(((np.diff(np.sign(np.diff(op)))!=0).sum()/2)/(N/F),1))
j=lambda v:'['+','.join('%d'%round(q*100) for q in v)+']'
open(sys.argv[2],'w').write('const RO='+j(op)+',RS='+j(sh)+',RU='+j(ud)+';')
