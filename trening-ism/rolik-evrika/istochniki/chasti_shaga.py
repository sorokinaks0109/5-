import numpy as np
from PIL import Image,ImageDraw,ImageFilter
try:
    import cv2
except ImportError: cv2=None
print('cv2',bool(cv2))
S='/tmp/claude-0/s/087486114843/scratchpad/evr/'
a=Image.open('kladovshik_idet_1.webp').convert('RGBA')
P=dict(
 ruka=[(255,400),(300,384),(345,392),(372,440),(379,500),(358,545),(318,575),(296,622),(288,712),(262,722),(240,800),(240,965),(190,1005),(110,960),(120,800),(140,690),(160,600),(205,490)],
 noga=[(294,770),(297,870),(340,955),(400,1050),(452,1142),(470,1200),(498,1290),(530,1370),(552,1440),(585,1520),(610,1610),(760,1590),(880,1500),(870,1430),(720,1425),(700,1360),(660,1280),(625,1150),(600,1050),(548,935),(552,880),(562,770)],
 dal=[(576,730),(576,560),(584,470),(583,415),(640,420),(720,640),(800,860),(790,930),(690,920),(645,800),(600,750),(577,735)])
def m(p,b=1.2):
    k=Image.new('L',(a.width*2,a.height*2));ImageDraw.Draw(k).polygon([(x*2,y*2) for x,y in p],fill=255);return k.resize(a.size,3).filter(ImageFilter.GaussianBlur(b))
def cut(k):
    o=np.array(a).copy();o[...,3]=(o[...,3].astype(float)*np.array(k)/255).astype(np.uint8);return Image.fromarray(o)
R={n:cut(m(p)) for n,p in P.items()}
# корпус: всё выше низа жилета, без рук; под рукой подложка цвета жилета
t=np.array(a).astype(float);k=np.ones(t.shape[:2]);yy=np.arange(t.shape[0])[:,None]
k*=1-np.array(m(P['ruka'],.8))/255.;k*=1-np.array(m(P['dal'],.8))/255.
niz=Image.new('L',a.size);ImageDraw.Draw(niz).polygon([(0,0),(900,0),(900,812),(570,812),(540,813),(500,820),(440,817),(296,801),(0,800)],fill=255);k*=np.array(niz.filter(ImageFilter.GaussianBlur(.8)))/255.
k[470:,572:]=0;t[...,3]*=k
pod=Image.new('RGBA',a.size);d=ImageDraw.Draw(pod)
d.polygon([(268,410),(300,384),(350,380),(395,480),(395,600),(298,640),(296,560),(290,480)],fill='#E8700F');d.line([(268,410),(288,470),(296,560),(298,640)],fill='#5A2410',width=5)
pod.alpha_composite(Image.fromarray(t.astype(np.uint8)));R['korpus']=pod
# дальняя нога: та же, темнее и без кармана
n=np.array(R['noga']);n[:822,:,:3]=(58,63,99);R['noga']=Image.fromarray(n.copy())
mk=Image.new('L',a.size);ImageDraw.Draw(mk).polygon([(378,965),(490,925),(550,1070),(450,1115)],fill=255);bl=np.array(Image.fromarray(n[...,:3]).filter(ImageFilter.GaussianBlur(26)));w=np.array(mk.filter(ImageFilter.GaussianBlur(7)))[...,None]/255.;n[...,:3]=(n[...,:3]*(1-w)+bl*w)
if cv2 is not None:
    mk=Image.new('L',a.size);ImageDraw.Draw(mk).polygon([(378,965),(490,925),(550,1070),(450,1115)],fill=255)
    rgb=cv2.inpaint(n[...,:3].copy(),np.array(mk),9,cv2.INPAINT_TELEA);rgb=np.array(Image.fromarray(rgb));bl=cv2.GaussianBlur(rgb,(0,0),12);w=np.array(mk.filter(ImageFilter.GaussianBlur(5)))[...,None]/255.
    n[...,:3]=(rgb*(1-w)+bl*w)
n[...,:3]=(n[...,:3]*.74).astype(np.uint8);R['noga2']=Image.fromarray(n)
R['dal']=Image.fromarray(np.dstack([(np.array(R['dal'])[...,:3]*.86).astype(np.uint8),np.array(R['dal'])[...,3]]))
z=np.array(R['dal']);kr=(z[...,0].astype(int)>z[...,2].astype(int)+8)&(np.arange(z.shape[0])[:,None]<560);z[kr,:3]=(62,88,128)
niz2=Image.new('RGBA',a.size);ImageDraw.Draw(niz2).polygon([(500,410),(560,395),(590,425),(612,520),(618,630),(592,652),(552,625),(520,560)],fill=(62,88,128,255));niz2.alpha_composite(Image.fromarray(z));R['dal']=niz2
W=Image.new('RGBA',(900*6,1620),'#DCE8F3')
for i,q in enumerate(['korpus','ruka','dal','noga','noga2']):
    c=Image.new('RGBA',(1024,2048));c.paste(R[q],(0,0));c.save(f'shag_{q}.webp',quality=93,method=6);W.alpha_composite(R[q],(900*i,0))
W.convert('RGB').resize((2160,648)).save(S+'parts.jpg')
def g(n,box,step,k):
    a=Image.open(n+'.webp').convert('RGBA').crop(box);w=Image.new('RGBA',a.size,'#DCE8F3');w.alpha_composite(a);w=w.convert('RGB').resize((int(a.width*k),int(a.height*k)));d=ImageDraw.Draw(w)
    for v in range((box[0]//step+1)*step,box[2],step):d.line([((v-box[0])*k,0),((v-box[0])*k,w.height)],fill='#5577cc');d.text(((v-box[0])*k+2,1),str(v),fill='black')
    for v in range((box[1]//step+1)*step,box[3],step):d.line([(0,(v-box[1])*k),(w.width,(v-box[1])*k)],fill='#5577cc');d.text((1,(v-box[1])*k+1),str(v),fill='black')
    return w.resize((640,640))
W=Image.new('RGB',(1920,640))
for i,(q,b) in enumerate([('kladovshik_stol',(500,270,850,620)),('kladovshik_zaputalsya',(880,200,1140,460)),('kladovshik_kryuchok',(900,200,1160,460))]):W.paste(g(q,b,20,2),(640*i,0))
W.save(S+'faces.jpg')
