# перекраска двух фонов (без розового) и обрезка полей у предметов: готовые файлы r_*.webp
import cv2,numpy as np,os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../art/')
def hls(n,f):
    a=cv2.imread(A+n+'.webp',1).astype('float32')/255;h,l,s=cv2.split(cv2.cvtColor(a,cv2.COLOR_BGR2HLS));h,l,s=f(h,l,s);r=cv2.cvtColor(cv2.merge([h.astype('float32'),np.clip(l,0,1).astype('float32'),np.clip(s,0,1).astype('float32')]),cv2.COLOR_HLS2BGR);return np.clip(r*255,0,255).astype('uint8')
def zel(h,l,s):
    u=np.where(h>180,h-360,h);return np.clip(158-u*1.75,70,182),l*1.05,s*.74
def fin(h,l,s):
    k=np.clip((h-262)/30,0,1)*np.clip((375-np.where(h<15,h+360,h))/22,0,1);k=np.where(h<15,np.clip((15-h)/15,0,1),k);h2=np.where(h<15,h+360,h);return np.where(k>0,h2*(1-k)+(250-(h2-300)*.12)*k,h)%360,l*1.06,s
cv2.imwrite(A+'r_fon_150.webp',hls('fon_malina',zel),[64,93]);cv2.imwrite(A+'r_fon_final.webp',hls('fon_final',fin),[64,93])
for n in('motok','polosa','gora_korobok','kartochka','klubok','lampochka','noutbuk'):
    a=cv2.imread(A+n+'.webp',-1);y,x=np.where(a[...,3]>40);b=a[max(0,y.min()-3):y.max()+4,max(0,x.min()-3):x.max()+4]
    if n=='motok':b=cv2.resize(b,(max(b.shape[:2]),)*2,interpolation=cv2.INTER_AREA);m=b[b.shape[0]//2,:,3]<128;c=b.shape[1]//2;i=c
        
    if n=='motok':
        while m[i]:i+=1
        print('отверстие, доля диаметра:',round((i-c)/b.shape[1],3))
    if n=='noutbuk':
        w=((b[...,:3].min(2)>248)&(b[...,3]>250)).astype('uint8');k,_,st,_=cv2.connectedComponentsWithStats(w);q=st[1:][st[1:,4].argmax()];H,W=b.shape[:2];print('экран',[round(v,4) for v in(q[0]/W,q[1]/H,(q[0]+q[2])/W,(q[1]+q[3])/H)])
    cv2.imwrite(A+'r_'+n+'.webp',b,[64,92]);print(n,b.shape)
