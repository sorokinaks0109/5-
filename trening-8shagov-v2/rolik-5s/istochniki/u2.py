"""Участок для ролика 5С. python s5/uch.py bylo|stalo файл ширина высота проб"""
import sys,os,glob,random
import numpy as np
_s=open('scena.py').read();exec(_s[:_s.index('# ---------- земля и склад')])
exec(_s[_s.index('def carton'):_s.index('for k,x0 in enumerate((-13.2')])
ST=sys.argv[1];OUT=sys.argv[2];WW,HH,SMP=int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);B=ST=='bylo'
rnd=random.Random(4)
OLD='/home/user/5-/trening-8shagov-v2/istochniki/modeli/';NEW='/home/user/5-/trening-8shagov-v2/rolik-5s/modeli/'
def noise(m,c1,c2,sc=3,bump=.05,det=6,r=None):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det
    tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    k=nt.nodes.new('ShaderNodeValToRGB');k.color_ramp.elements[0].position=.35;k.color_ramp.elements[1].position=.68;k.color_ramp.elements[0].color=lin(c1);k.color_ramp.elements[1].color=lin(c2)
    nt.links.new(n.outputs['Fac'],k.inputs['Fac']);nt.links.new(k.outputs['Color'],b.inputs['Base Color'])
    if bump:
        q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;nt.links.new(n.outputs['Fac'],q.inputs['Height']);nt.links.new(q.outputs['Normal'],b.inputs['Normal'])
    return m
def nm(k,h,r=.6,mt=0):
    m=mat(h,r,mt).copy();m.name=k;return m
POL=noise(nm('pol','#C4CDD8',.32),'#BFD0E6','#D3E1F2',1.6,.02) if not B else noise(nm('pol','#C4CDD8',.55),'#A3B1C4','#C6D2E2',2.1,.05)
WALL=nm('stena','#E3ECF8',.8);WALLB=nm('niz','#1673D1',.6)
WOOD=noise(nm('stol','#D9A566',.45),'#CF9A5C','#E2B47A',5,.03);WOOD.node_tree.nodes['Texture Coordinate'];
FNT=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf')
def txt(s,x,y,z,h,m,par=None,rx=90,rz=0,al='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=FNT;c.size=h;c.align_x=al;c.align_y='CENTER';c.extrude=.001;c.materials.append(m)
    o=bpy.data.objects.new('t',c);C.objects.link(o);o.location=(x,y,z);o.rotation_euler=(R(rx),0,R(rz));o.parent=par;return o
CACHE={};REG=[];SLOT=[]
def have(n):return os.path.exists(NEW+n+'.glb') or os.path.exists(OLD+n+'.glb')
def glb(n,L,x,y,z=0,rz=0,rx=0,ry=0,par=None,ax=None,alt=None):
    """L — длина самой длинной стороны; низ в точке z"""
    p=NEW+n+'.glb'
    if not os.path.exists(p):p=OLD+n+'.glb'
    if not os.path.exists(p):
        if alt:return glb(alt,L,x,y,z,rz,rx,ry,par)
        e=emp(x,y,z,par);box(0,0,0,L*.5,L*.5,L,GR,e);print('нет модели',n);return e
    if n not in CACHE:
        b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=p);nw=[q for q in bpy.data.objects if q not in b];ms=[q for q in nw if q.type=='MESH'];bpy.context.view_layer.update()
        V=[];F=[];
        for q in ms:q.data.transform(q.matrix_world)
        bm=[q.data for q in ms];P=np.array([v.co[:] for d in bm for v in d.vertices]);lo,hi=P.min(0),P.max(0);k=1/max(hi-lo)
        for d in bm:
            d.transform(Matrix.Scale(k,4)@Matrix.Translation(Vector((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))));[setattr(f,'use_smooth',True) for f in d.polygons]
        for q in nw:bpy.data.objects.remove(q,do_unlink=True)
        CACHE[n]=(bm,(hi-lo)*k)
    e=emp(x,y,z,par);e.rotation_euler=(R(rx),R(ry),R(rz));e.scale=(L,)*3
    for d in CACHE[n][0]:o=bpy.data.objects.new(n,d);C.objects.link(o);o.parent=e
    REG.append((n,e));return e
# ---------- помещение
box(0,0,-.3,14,12,.3,POL,bev=0)
GX0,GX1,GZ=-4.25,-1.75,2.75
box(-5.7,2.75,0,2.9,.3,4.2,WALL,bev=.02);box((GX1+7)/2,2.75,0,7-GX1,.3,4.2,WALL,bev=.02);box((GX0+GX1)/2,2.75,GZ,GX1-GX0+.06,.3,4.2-GZ,WALL,bev=.02)
box((GX1+7)/2,2.59,0,7-GX1,.03,1.0,WALLB,bev=0);box((GX1+7)/2,2.585,1.0,7-GX1,.03,.05,mat('#F0702A'),bev=0)
for x in(GX0,GX1):box(x,2.6,0,.12,.14,GZ,DK,bev=.02)
box((GX0+GX1)/2,2.6,GZ-.02,GX1-GX0+.12,.14,.14,OR,bev=.02);box((GX0+GX1)/2,2.72,GZ-.36,GX1-GX0,.05,.36,GR,bev=.01)
for i in range(3):box((GX0+GX1)/2,2.69,GZ-.33+i*.11,GX1-GX0,.03,.012,STEEL,bev=0)
box(-3,8,-.35,30,10.6,.05,SNOW,bev=0);box(-3,14,-1,40,.2,9,nm('nebo','#CFE2FA',1),bev=0)
glb('gruzovik',6.4,-3.0,6.5,-.3,180,alt=None) if have('gruzovik') else (box(-3,6.2,.15,2.3,6,2.5,WH,bev=.05),box(-3,3.2,-.3,2.2,.3,.4,DK))
# колонна и трубы для глубины
box(4.55,2.3,0,.34,.34,4.2,WALL,bev=.02);box(4.55,2.3,0,.36,.36,1.0,mat('#F2B21B'),bev=.02)
for i in range(4):box(4.55,2.11,.08+i*.25,.365,.01,.1,DK,bev=0,rot=(0,25,0))
tube([(-1.6,2.52,3.55),(2,2.52,3.55),(6.6,2.52,3.55)],STEEL,None,.07);tube([(-1.6,2.5,3.72),(2,2.5,3.72),(6.6,2.5,3.72)],OR,None,.045)
# ---------- верстак
TX,TY=.35,2.12;T=emp(TX,TY,0)
box(0,0,.88,2.5,.8,.06,WOOD,T,.012)
for x in(-1.18,1.18):
    for y in(-.33,.33):box(x,y,0,.07,.07,.88,DB,T,.01)
box(0,.33,.2,2.36,.04,.06,DB,T,.01);box(-.6,0,.22,1.15,.7,.03,GR,T,.008)
box(.72,.02,.12,.84,.7,.74,BL,T,.015)
for i in range(3):
    op=[.34,.0,.22][i] if B else 0;z=.14+i*.235
    d=emp(.72,-.34-op,z,T);box(0,0,0,.79,.025,.215,mat('#2B73C6'),d,.008);box(0,-.035,.13,.3,.03,.022,STEEL,d,.008)
    if op:
        for s in(-.37,.37):box(s,op/2,.02,.015,op,.14,STEEL,d,.003)
        box(0,op/2,.02,.74,op,.01,STEEL,d,0)
        for q in range(7):box(rnd.uniform(-.28,.28),op*rnd.uniform(.25,.8),.03+.02*q,rnd.uniform(.1,.22),rnd.uniform(.05,.12),rnd.uniform(.03,.07),[OR,SNOW,CAR,GR,DK][q%5],d,.006,(rnd.uniform(-20,20),rnd.uniform(-20,20),rnd.uniform(0,90)))
    if not B:box(0,-.014,.03,.44,.006,.075,SNOW,d,0);txt(['Документы','Расходники','Инструмент'][i],0,-.019,.068,.058,DB,d)
# перфощит
PG=emp(TX,2.56,1.28);box(0,0,0,2.3,.03,1.12,nm('shchit','#DDE6F1',.6),PG,.008)
v=[];f=[]
for i in range(44):
    for j in range(21):
        x,z=-1.1+i*.0512,.05+j*.0512;k=len(v);v+=[(x-.007,-.0165,z-.007),(x+.007,-.0165,z-.007),(x+.007,-.0165,z+.007),(x-.007,-.0165,z+.007)];f.append((k,k+1,k+2,k+3))
me=bpy.data.meshes.new('d');me.from_pydata(v,[],f);o=bpy.data.objects.new('d',me);C.objects.link(o);o.parent=PG;me.materials.append(mat('#7F8EA3'))
for x in(-1.16,1.16):box(x,0,-.01,.03,.05,1.14,BL,PG,.006)
for z in(-.02,1.12):box(0,0,z,2.35,.05,.03,BL,PG,.006)
def slot(x,z,w,h,t):
    a=emp(x,-.021,z,PG);poly([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],mat('#9CC3EE'),a,.002)
    b=emp(x,-.024,z-h/2-.055,PG);box(0,0,-.03,w*.95,.006,.06,SNOW,b,0);txt(t,0,-.006,0,.05 if len(t)<8 else .04,DB,b);SLOT.append((t,a,b))
# простые инструменты
def molotok(e):cyl(0,0,.15,.013,.3,WOOD,e,'z',.004,16);cyl(0,0,.3,.022,.12,STEEL,e,'x',.006,20)
def klyuch(e):
    box(0,-.0,.05,.03,.012,.22,STEEL,e,.005)
    for z in(.03,.29):
        for s in(-1,1):box(s*.022,0,z-.0,.018,.014,.05,STEEL,e,.005,(0,s*14*(1 if z>.1 else -1),0))
def nozh(e):
    for s in(-1,1):box(s*.02,0,.12,.022,.008,.2,STEEL,e,.003,(0,s*8,0));bpy.ops.mesh.primitive_torus_add(major_radius=.034,minor_radius=.01,location=(s*.045,0,.06),rotation=(R(90),0,0));q=bpy.context.object;fin(q,OR,e)
def ruletka(e):cyl(0,0,.05,.05,.04,mat('#F2B21B'),e,'y',.01);box(.05,0,0,.03,.02,.03,DK,e,.003)
def tool(fn,x,y,z,par=None,r=(0,0,0),s=1):e=emp(x,y,z,par);REG.append(('tool',e));fn(e);e.rotation_euler=[R(a) for a in r];e.scale=(s,)*3;return e
def skan_dock(par,x,y,z):box(x,y,z,.2,.18,.05,DK,par,.012);box(x,y-.06,z+.05,.12,.04,.03,OR,par,.008)
def paper(x,y,z,rz,par=None,rx=0,w=.21):
    e=emp(x,y,z,par);REG.append(('paper',e));e.rotation_euler=(R(rx),0,R(rz));box(0,0,0,w,w*1.4,.003,SNOW,e,0)
    for i in range(5):box(-.02,-w*.5+i*w*.23,.003,w*.7*(1 if i%2 else .75),.008,.001,mat('#8FA2B8'),e,0)
    return e
# ---------- стеллаж
RX=3.2;SH=emp(RX,2.2,0)
for x in(-1.05,1.05):
    for y in(-.3,.3):box(x,y,0,.06,.06,2.45,BL,SH,.008)
LV=[.15,.78,1.4,2.02]
for z in LV:
    box(0,0,z,2.1,.62,.03,GR,SH,.005)
    for y in(-.31,.31):box(0,y,z-.04,2.1,.035,.08,OR,SH,.008)
def yash(x,y,z,m,par,w=.3,d=.42,h=.2,fill=None):
    e=emp(x,y,z,par);box(0,0,0,w,d,.012,m,e,.004)
    for s in(-1,1):box(s*(w/2-.007),0,0,.014,d,h,m,e,.005)
    box(0,d/2-.007,0,w,.014,h,m,e,.005);box(0,-d/2+.007,0,w,.014,h*.55,m,e,.005)
    if fill:
        for i in range(9):box(rnd.uniform(-w*.32,w*.32),rnd.uniform(-d*.32,d*.32),.02+.015*i,.07,.05,.05,fill,e,.008,(rnd.uniform(-30,30),rnd.uniform(-30,30),rnd.uniform(0,90)))
    return e
def kor(L,x,y,z,rz=0,rx=0,ry=0,par=None):return glb('korobka_z',L,x,y,z,rz,rx,ry,par) if have('korobka_z') else (lambda e:(carton(0,0,0,L*.95,L*.75,L*.68,e),setattr(e,'rotation_euler',(R(rx),R(ry),R(rz))),e)[2])(emp(x,y,z,par))
YEL=mat('#F2B21B');BL2=mat('#2B73C6')
if B:
    kor(.55,-.68,0,LV[0]+.03,8,par=SH);kor(.5,.02,-.06,LV[0]+.03,-14,par=SH);glb('motor',.45,.68,-.02,LV[0]+.03,60,par=SH)
    kor(.5,-.7,.02,LV[1]+.03,-12,par=SH);yash(-.15,-.05,LV[1]+.03,YEL,SH,fill=STEEL).rotation_euler[2]=.35;glb('vetosh',.3,.2,-.1,LV[1]+.03,par=SH);kor(.5,.66,.02,LV[1]+.03,22,par=SH)
    kor(.46,-.72,0,LV[2]+.03,15,par=SH);kor(.34,-.25,-.05,LV[2]+.03,-30,par=SH);glb('konus',.42,.25,0,LV[2]+.03,0,par=SH);yash(.72,0,LV[2]+.03,BL2,SH,fill=OR).rotation_euler[2]=-.3
    kor(.6,-.55,0,LV[3]+.03,-9,par=SH);kor(.45,.1,0,LV[3]+.03,25,par=SH);kor(.4,.12,0,LV[3]+.37,-20,ry=7,par=SH);kor(.5,.72,0,LV[3]+.03,-16,rx=0,par=SH)
else:
    for i in range(3):kor(.56,-.7+i*.7,0,LV[0]+.03,0,par=SH)
    for i in range(5):yash(-.82+i*.41,-.05,LV[1]+.03,[BL2,YEL,OR,BL2,YEL][i],SH,.34,.46,.24,[STEEL,OR,SNOW,YEL,BL2][i])
    for i in range(3):kor(.5,-.7+i*.7,0,LV[2]+.03,0,par=SH)
    for i in range(2):kor(.5,-.7+i*.7,0,LV[3]+.03,0,par=SH)
    for k,z in enumerate(LV):
        for i in range(3):box(-.7+i*.7,-.332,z-.036,.4,.006,.074,SNOW,SH,0);txt('%s-%d'%('АБВГ'[k],i+1),-.7+i*.7,-.337,z+.001,.062,DB,SH)
# ---------- погрузчик
FX,FY=2.6,-.2
if have('pogruzchik'):glb('pogruzchik',2.35,FX,FY,.0,-35 if B else -8)
else:box(FX,FY,.2,1,1.6,1.1,OR,bev=.1)
OIL=nm('maslo','#15120F',.18)
def luzha(x,y,s):
    n=40;ph=[rnd.uniform(0,6.28) for _ in range(4)];p=[]
    for i in range(n):a=i/n*6.283;q=s*(1+.16*math.sin(2*a+ph[0])+.1*math.sin(3*a+ph[1])+.06*math.sin(5*a+ph[2]));p.append((x+q*1.35*math.cos(a),y+q*.8*math.sin(a),.004))
    me=bpy.data.meshes.new('l');me.from_pydata(p,[],[tuple(range(n))]);o=bpy.data.objects.new('l',me);C.objects.link(o);me.materials.append(OIL)
def razm(x,y,w,d,m=YEL,t=.07):
    for s in(-1,1):box(x+s*w/2,y,0,t,d+t,.004,m,bev=0);box(x,y+s*d/2,0,w-t,t,.004,m,bev=0)
# ---------- предметы по состояниям
if B:
    luzha(1.75,-1.05,.3);luzha(2.25,-1.35,.1)
    # стол
    kor(.42,-.95,2.2,.94,14);kor(.34,-.93,2.2,1.24,-22);glb('korobka',.42,-.35,2.16,.94,25);glb('printer',.34,1.32,2.2,.94,-32,alt='yashchik')
    glb('skotch',.24,.3,1.92,.94,120,rx=0,alt='vetosh');glb('shurupovert',.27,.72,1.95,1.0,40,rx=90,alt='vetosh');glb('perchatki',.36,.62,2.3,.94,20);glb('vetosh',.26,1.0,1.95,.94)
    for i in range(9):paper(rnd.uniform(-.6,1.3),rnd.uniform(1.82,2.15),.942+i*.003,rnd.uniform(-60,60))
    tool(molotok,.05,1.9,.97,None,(90,0,70));tool(klyuch,.95,2.25,.965,None,(90,0,20))
    # щит: полупустой, криво висит
    tool(klyuch,-.75,-.035,.62,PG,(0,12,0));tool(nozh,.35,-.035,.55,PG,(0,-16,0));paper(-.25,-.02,.75,0,PG,90).rotation_euler=(R(90),R(9),0);paper(.8,-.02,.72,0,PG,90).rotation_euler=(R(90),R(-12),0)
    # пол
    kor(.62,-1.45,1.75,0,18);kor(.55,-1.4,1.72,.44,-15);kor(.5,-1.95,1.2,0,40);glb('korobka',.6,-1.1,.85,0,-20);glb('korobka',.55,1.35,.95,0,35,rx=0)
    kor(.46,-2.35,.25,0,-25);glb('stul',1.0,-2.15,-.75,0,35,alt='bak');glb('motor',.6,-1.05,-.25,0,-40);glb('konus',.55,1.05,.15,.1,20,rx=0,ry=80)
    glb('kanistra',.42,1.3,-.55,0,25,alt='bak');glb('metla',1.45,1.62,1.62,.02,0,rx=-14,ry=-6);glb('perchatki',.42,-.35,-.9,0,30);glb('vetosh',.34,.75,-1.0,0,40);glb('skoba_or',.28,.1,-.45,0,60,rx=90)
    for i in range(11):paper(rnd.uniform(-2.2,1.2),rnd.uniform(-1.4,1.1),.004+i*.0005,rnd.uniform(0,180))
    glb('telezhka',1.25,-3.35,.75,0,-60,alt='bak');glb('bak',.75,-2.75,2.05,0,10);kor(.4,-2.72,2.02,.62,20,rx=10);kor(.5,-.15,2.1,.25,10)
else:
    glb('printer',.36,1.28,2.22,.94,0,alt='yashchik');box(1.28,2.22,.94,.44,.42,.004,mat('#9CC3EE'),bev=0)
    skan_dock(None,.62,2.2,.94);0
    box(-.35,2.15,.94,.62,.46,.004,mat('#9CC3EE'),bev=0);paper(-.47,2.15,.946,0);paper(-.22,2.15,.946,0)
    for x,t in((.62,'Сканер'),(1.28,'Этикетки'),(-.35,'Документы')):box(x,1.79,.945,.3,.06,.003,SNOW,bev=0);txt(t,x,1.79,.952,.045,DB,rx=0)
    IT=[(-.92,.72,.2,.4,'Молоток',lambda x,z:tool(molotok,x,-.05,z-.17,PG)),(-.62,.72,.16,.4,'Ключ',lambda x,z:tool(klyuch,x,-.04,z-.17,PG)),(-.34,.72,.2,.34,'Ножницы',lambda x,z:tool(nozh,x,-.04,z-.14,PG,(0,0,0),1.1)),(.05,.74,.36,.34,'Шуруповёрт',lambda x,z:glb('shurupovert',.27,x,-.09,z-.13,0,par=PG,alt='vetosh')),(.48,.74,.34,.34,'Скотч',lambda x,z:glb('skotch',.26,x,-.09,z-.11,0,par=PG,alt='vetosh')),(.9,.74,.3,.34,'Рулетка',lambda x,z:tool(ruletka,x,-.05,z-.07,PG,(0,0,0),1.5))]
    for x,z,w,h,t,fn in IT:slot(x,z,w,h,t);fn(x,z)
    for i in range(3):yash(-.75+i*.36,-.11,.06,[BL2,OR,YEL][i],PG,.3,.2,.14,STEEL)
    # стандарт на стене
    F=emp(TX+1.485,2.56,1.42) ;box(0,0,0,.52,.03,.78,OR,F,.01);box(0,-.02,.03,.46,.006,.72,SNOW,F,0);txt('СТАНДАРТ',0,-.026,.69,.06,OR,F);
    im=nm('foto','#FFFFFF',.4);it=im.node_tree.nodes.new('ShaderNodeTexImage');it.image=bpy.data.images.load(os.path.abspath('s5/foto.png'));im.node_tree.links.new(it.outputs[0],im.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    me=bpy.data.meshes.new('f');me.from_pydata([(-.21,-.027,.31),(.21,-.027,.31),(.21,-.027,.56),(-.21,-.027,.56)],[],[(0,1,2,3)]);uv=me.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];SNIM=bpy.data.objects.new('f',me);C.objects.link(SNIM);SNIM.parent=F;me.materials.append(im)
    for i in range(4):box(-.17,-.026,.2-i*.045,.025,.004,.025,mat('#41A33A'),F,0);box(.03,-.026,.205-i*.045,.32*(1 if i%2 else .8),.004,.012,mat('#8FA2B8'),F,0)
    # разметка и места
    razm(FX,FY,1.75,2.3);txt('ПОГРУЗЧИК',FX-.3,FY-1.34,.006,.15,DB,rx=0);razm(-3.0,1.25,.85,1.4);txt('ТЕЛЕЖКА',-2.95,.42,.006,.17,DB,rx=0)
    glb('telezhka',1.25,-3.0,1.25,0,0,alt='bak');razm(-1.42,2.2,.5,.55,BL2,.05);glb('bak',.62,-1.42,2.2,0,0)
    for s in(-1,1):box(-1.2,-.75+s*.55,0,5.0,.08,.004,BL,bev=0)
    txt('ПРОХОД',-1.9,-.75,.006,.3,BL,rx=0)
    for i in range(3):
        for k in range(2):kor(.62,-3.55+i*.62,4.5,.72+k*.5,180)
    for i in range(3):kor(.56,-.6+i*.0,2.1,.25,0) if i==0 else 0
    glb('metla',1.35,1.86,2.4,.0,0);glb('konus',.5,4.05,1.45,0,0)
# ---------- человек
exec(open('s5/chel.py').read())
if os.environ.get('MAN')=='0':c=None
elif B:c=Chel(.02,.75,6);poza_ishchet(c);c.lico(1.15)
else:
    c=Chel(.05,.95,10);poza_skaner(c);bpy.context.view_layer.update()
    pc,al,ac=c.palm('Right');Mw=c.root.matrix_world;pc=Mw@pc;az=8+5
    SL=.3;e=glb('skaner',SL,0,0,0,az,-8);off=Vector((.0,.13,.3))*SL;e.location=pc+Vector((.035,-.02,.0))-(e.rotation_euler.to_matrix()@off)
# ---------- свет и камера
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;g=w.node_tree.nodes['Background'];g.inputs[0].default_value=lin('#DCE8FA');g.inputs[1].default_value=.55
su=bpy.data.lights.new('s','SUN');su.energy=3.0;su.angle=R(7);so=bpy.data.objects.new('s',su);C.objects.link(so);so.rotation_euler=(R(42),R(-8),R(-32))
def area(x,y,z,s,e,tg,c='#FFFFFF'):
    l=bpy.data.lights.new('a','AREA');l.size=s;l.energy=e;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=(x,y,z);o.rotation_euler=(Vector(tg)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
area(-1,-3.5,4.6,3,130,(0,2,1),'#FFF4E6');area(1.5,-6,2.6,2.5,90,(.1,.8,1.4),'#FFF8F0');area(-3,3.4,2.4,2,60,(-2,0,0))
cam=bpy.data.cameras.new('c');cam.lens=44;co=bpy.data.objects.new('c',cam);C.objects.link(co);S.camera=co
cp,tg=Vector((-.6,-8.3,2.95)),Vector((.1,1.0,1.1));co.location=cp;co.rotation_euler=(tg-cp).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=SMP;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.adaptive_threshold=.03
VAR=os.environ.get('VAR','a')
S.view_settings.view_transform='Standard';S.view_settings.look='None';S.view_settings.exposure=float(os.environ.get('EX','-.24' if B else '-.08'))
KART=set(m for k in('korobka_z','korobka') if k in CACHE for d in CACHE[k][0] for m in d.materials)|set(m for m in bpy.data.materials if m.name.startswith('chelovek') or 'tripo_mat' in m.name and 0)
SAT=float(os.environ.get('SAT','1.22'))
# сочность: насыщенность на всех материалах
for m in bpy.data.materials:
    if not m.use_nodes:continue
    nt=m.node_tree;b=nt.nodes.get('Principled BSDF')
    if not b:continue
    q=b.inputs['Base Color'];h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=1.05 if m in KART else SAT
    if q.links:l=q.links[0].from_socket;nt.links.new(l,h.inputs['Color'])
    else:h.inputs['Color'].default_value=q.default_value[:]
    nt.links.new(h.outputs['Color'],q)
if __name__=='__main__' and OUT!='-':
    S.render.resolution_x=WW;S.render.resolution_y=HH;S.render.filepath=os.path.abspath(OUT);bpy.ops.render.render(write_still=True)
