# наклейки с белой каймой: python3 nakleyki.py [имя ...]
import cv2,numpy as np,sys,os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../art/')
N={'lenta':'evrika2_lenta','pokaz':'evrika2_pokaz','lupa':'evrika2_lupa','ideya':'evrika2_ideya','stol':'kladovshik_stol','put':'kl_put','spina':'kladovshik_spina','licom':'kladovshik_licom','polka':'kladovshik_polka','kryuchok':'kladovshik_kryuchok','stolkr':'stol_kryuchok'}
E=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
for n in sys.argv[1:] or N:
    a=cv2.imread(A+N[n]+'.webp',-1)
    if a is None:print('нет',N[n]);continue
    k=max(a.shape)/2048;a=a.astype('float32');p=int(60*k)+4;a[...,:3]*=a[...,3:]/255
    a=cv2.copyMakeBorder(a,p,0 if (a[-3:,:,3]>128).any() else p,p,p,cv2.BORDER_CONSTANT,value=0);al=a[...,3]/255
    if n=='lenta':a=a[:,:-p];al=al[:,:-p]
    q=cv2.dilate(al,E(int(36*k)|1));q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,E(int(60*k)|1));q=np.maximum(np.clip((cv2.GaussianBlur(q,(0,0),6*k)-.5)*6+.5,0,1),al)
    d=(q<.5).astype('uint8');m,lb,st,_=cv2.connectedComponentsWithStats(d,connectivity=4)
    for i in range(1,m):
        x,y,w,h,s=st[i]
        if s<.012*d.size and x>0 and y>0 and x+w<d.shape[1] and y+h<d.shape[0]:q=np.maximum(q,cv2.GaussianBlur(cv2.dilate((lb==i).astype('float32'),E(9)),(0,0),1.5))
    r=np.dstack([(a[...,:3]+248*(q-al)[...,None])/np.maximum(q,.004)[...,None],q*255]);r=np.clip(r,0,255).astype('uint8')
    cv2.imwrite(A+'nakleyka_'+n+'.webp',r,[cv2.IMWRITE_WEBP_QUALITY,92]);print(n,r.shape)
