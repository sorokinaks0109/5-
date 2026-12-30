# лица без рта, картинки без хвостов ленты, яркий склад
import numpy as np,cv2,sys
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
S=sys.argv[1]
def L(n):return np.array(Image.open(n+'.webp').convert('RGBA'))
def W(a,n):Image.fromarray(a).save(n+'.webp',quality=94,method=6)
def rot(a):
    m=Image.new('L',(2048,2048));d=ImageDraw.Draw(m);d.polygon([(914,690),(930,684),(996,682),(1060,692),(1074,700),(1068,716),(1048,746),(1020,766),(990,769),(958,754),(932,728)],fill=255)
    m=np.array(m.filter(ImageFilter.MaxFilter(9)));y,x=slice(600,840),slice(840,1140);p=a[y,x,:3][...,::-1].copy();q=cv2.inpaint(p,m[y,x],14,cv2.INPAINT_TELEA);b=cv2.GaussianBlur(q,(0,0),9);w=cv2.GaussianBlur(m[y,x],(0,0),5)[...,None]/255.
    a[y,x,:3]=(q*(1-w)+b*w)[...,::-1];return a
def zhelt(a,box,grow=5):
    x0,y0,x1,y1=box;h=cv2.cvtColor(a[y0:y1,x0:x1,:3],cv2.COLOR_RGB2HSV);return h
a=rot(L('evrika2_lenta'));m=np.zeros((2048,2048),np.uint8)
# хвост ленты правее кулака
h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV);ye=((h[...,0]>17)&(h[...,0]<32)&(h[...,1]>120)).astype(np.uint8)
ye[:,:1560]=0;ye=cv2.dilate(ye,np.ones((13,13)));ye[:,:1572]=0;ye[:, 1640:]=1;a[...,3]=np.where(ye>0,0,a[...,3]);W(a,'ev_lenta')
W(rot(L('evrika2_pokaz')),'ev_pokaz')
a=L('kladovshik_zaputalsya');h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV);ye=((h[...,0]>14)&(h[...,0]<33)&(h[...,1]>120)).astype(np.uint8);ye[:900]=0;ye[1200:]=0;ye[:,700:]=0;ye=cv2.dilate(ye,np.ones((13,13)));ye[:,:640]=1;ye[:, 705:]=0;a[...,3]=np.where(ye>0,0,a[...,3]);W(a,'kl_put')
f=Image.open('sklad_fon.webp').convert('RGB');f=ImageEnhance.Color(f).enhance(2.6);f=ImageEnhance.Contrast(f).enhance(1.25);g=np.array(f).astype(float);yy=np.linspace(0,1,g.shape[0])[:,None,None];t=np.array([70,190,255.])*(1-yy)+np.array([150,160,255.])*yy;g=g*(.62+.38*t/255.);Image.fromarray(np.clip(g*1.1,0,255).astype(np.uint8)).save('sklad_yarkiy.webp',quality=92)
def pr(n,b,k):
    i=Image.open(n+'.webp').convert('RGBA').crop(b);w=Image.new('RGBA',i.size,'#3B6BFF');w.alpha_composite(i);return w.convert('RGB').resize((640,640))
o=Image.new('RGB',(1920,1280))
for i,(n,b) in enumerate([('ev_lenta',(820,500,1180,860)),('ev_lenta',(1200,1100,1700,1600)),('kl_put',(560,800,1060,1300)),('ev_pokaz',(820,500,1180,860))]):o.paste(pr(n,b,1),(i%3*640,i//3*640))
o.paste(Image.open('sklad_yarkiy.webp').resize((1147,640)),(700,640));o.save(S+'/lica.jpg')
