"""Проба 3D-ролика «Машина у ворот». Сцена строится кодом, Cycles рисует кадры.
python scena.py ПАПКА шаг(доля) от до [ширина] [проб]"""
import bpy, math, sys, os
from mathutils import Vector, Matrix
R=math.radians
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=bpy.context.collection
def lin(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return [x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v]+[1]
MT={}
def mat(h,r=.6,metal=0,alpha=False):
    k=(h,r,metal,alpha)
    if k in MT:return MT[k]
    m=bpy.data.materials.new(h);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(h);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
    MT[k]=m;return m
WH,BL,DB,OR,WD,WD2,DK,GR,SK,CAR=[mat(x) for x in('#EEF1F5','#1E63B4','#14365F','#F0702A','#D9A566','#BD8646','#26303C','#9AA6B4','#E8B08C','#D6A878')]
TR=mat('#F4F6F9',.45);GLASS=mat('#22384F',.15);FL=mat('#C9D1DB',.7);SNOW=mat('#F7FAFE',.8);GND=mat('#DCE8F5',.85);INN=mat('#B9C6D4');STEEL=mat('#8793A1',.35,.6)
def fin(o,m,par=None,bev=0,seg=3,smooth=True):
    o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE'
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
        o.modifiers.new('w','WEIGHTED_NORMAL') if bev else None
    if par:o.parent=par
    return o
def box(x,y,z,w,d,h,m,par=None,bev=.03,rot=None):
    """x,y — центр, z — низ"""
    me=bpy.data.meshes.new('b');W,D,H=w/2,d/2,h/2
    v=[(-W,-D,-H),(W,-D,-H),(W,D,-H),(-W,D,-H),(-W,-D,H),(W,-D,H),(W,D,H),(-W,D,H)]
    me.from_pydata(v,[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);o=bpy.data.objects.new('b',me);C.objects.link(o)
    o.location=(x,y,z+H)
    if rot:o.rotation_euler=[R(a) for a in rot]
    return fin(o,m,par,min(bev,min(w,d,h)*.45))
def cyl(x,y,z,r,h,m,par=None,ax='z',bev=.02,n=40,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z));o=bpy.context.object
    if ax=='y':o.rotation_euler=(R(90),0,0)
    if ax=='x':o.rotation_euler=(0,R(90),0)
    return fin(o,m,par,bev)
def sph(x,y,z,r,m,par=None,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r,location=(x,y,z));o=bpy.context.object;o.scale=sc;return fin(o,m,par)
def emp(x=0,y=0,z=0,par=None):
    o=bpy.data.objects.new('e',None);C.objects.link(o);o.location=(x,y,z);o.parent=par;return o
def poly(pts,m,par,th=.02):
    """плоская фигура на передней (−y) стороне: точки x,z"""
    me=bpy.data.meshes.new('p');n=len(pts);v=[(a,0,b) for a,b in pts]+[(a,th,b) for a,b in pts]
    me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)])
    o=bpy.data.objects.new('p',me);C.objects.link(o);return fin(o,m,par,smooth=False)
def tube(pts,m,par=None,w=.06,t=.012):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';s=cu.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for q,p in zip(s.bezier_points,pts):q.co=p;q.handle_left_type=q.handle_right_type='AUTO'
    cu.bevel_depth=w/2;cu.bevel_resolution=3
    o=bpy.data.objects.new('c',cu);C.objects.link(o);cu.materials.append(m);o.parent=par;return o
# ---------- земля и склад
G=-1.15
box(0,0,G-1,400,400,1,GND,bev=0)
box(-7.5,0.5,G,15,13,1.13,WH,bev=.06); box(-7.5,.5,-.03,14.8,12.8,.03,FL,bev=0)
box(-7.5,7.1,G,15.2,.28,5.93,WH,bev=.05)                         # задняя стена
box(-.005,4.75,G,.28,4.9,5.9,WH,bev=.05); box(0,.215,3.35,.27,4.17,1.39,WH,bev=.02); box(0,-2.12,G,.3,.5,5.9,WH,bev=.05)  # портал ворот
box(-.05,.0,3.2,.34,3.7,.16,OR,bev=.03)
for y in(-1.78,1.78):box(-.02,y,G+.4,.4,.16,3.9,DK,bev=.05)
for x in(-11,-6.2):box(x,6.94,2.1,3.2,.08,1.5,GLASS,bev=.03);box(x,6.92,2.0,3.4,.1,.1,WH);box(x,6.92,3.6,3.4,.1,.1,WH)
for x in range(-15,16):pass
def line(x,y,w,d,m=OR):box(x,y,0,w,d,.012,m,bev=0)
line(-5.2,-3.4,4.6,.1);line(-5.2,-.6,4.6,.1);line(-7.45,-2,.1,2.7);line(-2.95,-2,.1,2.7)       # зона приёмки
# стеллажи
def carton(x,y,z,w,d,h,par=None,m=CAR):
    box(x,y,z,w,d,h,m,par,.025);box(x,y,z+h-.004,w*1.004,.09,.008,mat('#B98A55'),par,0);box(x,y-d/2-.001,z+h*.75,.09,.006,h*.5*.5,mat('#B98A55'),par,0)
for k,x0 in enumerate((-13.2,-9.2,-5.2)):
    for x in(0,1.8,3.6):
        for y in(5.6,6.7):box(x0+x,y,0,.1,.1,3.3,BL,bev=.015)
    for z in(.12,1.2,2.3):
        for y in(5.6,6.7):box(x0+1.8,y,z,3.6,.08,.12,OR,bev=.015)
        box(x0+1.8,6.15,z+.08,3.6,1.1,.05,GR,bev=.01)
        for j in range(4):
            if (k*7+j*3+int(z*2))%5==0:continue
            h=.55+.12*((j+k)%3);carton(x0+.48+j*.88,6.1,z+.13,.7,.75,h,None,CAR if (j+k)%3 else mat('#C9D8E8'))
# поддоны
def pallet(x,y,z=0,par=None):
    for i in range(5):box(x-.5+i*.25,y,z+.11,.2,1.1,.03,WD2,par,.008)
    for j in(-.48,0,.48):box(x,y+j,z,1.2,.12,.11,WD2,par,.01)
for (x,y,n) in((-6.3,-2.7,2),(-4.6,-1.4,1),(-11.6,2.6,2),(-9.9,3.0,2)):
    pallet(x,y)
    for l in range(n):
        for i in(-.29,.29):
            for j in(-.27,.27):carton(x+i,y+j,.145+l*.46,.55,.52,.45)
# ёлки и снег снаружи
def elka(x,y,s):
    cyl(x,y,G+.25*s,.12*s,.5*s,WD2)
    for i,(r,h) in enumerate(((1,1.5),(.78,1.3),(.52,1.1))):cyl(x,y,G+(1.05+i*.8)*s,r*s,h*s,mat('#2F7D8C'),None,'z',.05,24,.05);
    cyl(x,y,G+2.85*s,.3*s,.7*s,SNOW,None,'z',.04,24,.02)
for a in((3.2,7.2,1.1),(5.6,8.6,1.35),(8.4,7.4,1),(11.2,9,1.3),(14.5,7.8,1.1),(17.5,9.6,1.3)):elka(*a)
for a in((4.4,7.8,1.5,.35),(9.8,8.2,2.2,.45),(15.8,8.8,2.4,.4),(2,-5.2,1.3,.25),(12.5,-5.6,2.2,.35)):sph(a[0],a[1],G,a[2],SNOW,None,(1,.7,a[3]))
# ---------- фура, зад в x=.25
T=emp()
box(4.3,0,-.16,8.1,2.5,.16,DK,T,.03)
box(4.3,1.24,0,8.1,.06,2.65,TR,T,.02);box(8.3,0,0,.08,2.5,2.65,TR,T,.02)
box(4.3,1.2,0.02,7.9,.02,2.55,INN,T,0);box(8.24,0,.02,.02,2.4,2.55,INN,T,0)
for i in range(8):box(.9+i,1.18,.05,.06,.03,2.5,TR,T,.01)
FADE=bpy.data.materials.new('fade');FADE.use_nodes=True;nt=FADE.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin('#F4F6F9');b.inputs['Roughness'].default_value=.45
FADEO=FADE.copy();FADEO.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#1E63B4')
hide=[box(4.3,-1.24,0,8.1,.06,2.65,FADE,T,.02),box(4.3,0,2.65,8.14,2.56,.07,FADE,T,.02),box(4.3,-1.275,.55,8.1,.012,.5,FADEO,T,0)]
for z in(0,2.6):box(4.3,-1.25,z-.03,8.1,.07,.07,STEEL,T,.01)
for y in(-1.25,1.25):box(.27,y,0,.08,.08,2.65,STEEL,T,.01)
wheels=[]
def wheel(x,y,s=1):
    e=emp(x,y,G+.5,T);cyl(0,0,0,.5,.34*s,DK,e,'y',.06);sd=-1 if y<0 else 1
    cyl(0,sd*.15*s,0,.29,.08,WH,e,'y',.02);cyl(0,sd*.19*s,0,.1,.06,GR,e,'y',.015)
    for k in range(6):cyl(.19*math.cos(k*math.pi/3),sd*.19*s,.19*math.sin(k*math.pi/3),.03,.04,DK,e,'y',.005,12)
    wheels.append(e)
for x in(1.7,2.8):
    for y in(-1.05,1.05):wheel(x,y,1.2)
    box(x,0,G+.4,.14,2,.14,DK,T)
for x in(8.2,10.75):
    for y in(-1.05,1.05):wheel(x,y)
box(8.9,0,G+.45,4.6,.9,.22,DK,T);box(5.2,-1.0,G+.45,2.6,.06,.45,GR,T,.02);box(6.6,-.7,G,.1,.1,1,DK,T);box(6.6,.7,G,.1,.1,1,DK,T)
CB=BL
box(10.35,0,G+.75,2.1,2.4,1.25,CB,T,.12);box(10.2,0,G+1.9,1.8,2.34,1.55,CB,T,.2)
box(11.02,0,G+2.15,.22,2.1,.95,GLASS,T,.06,(0,-8,0))
for y in(-1.18,1.18):box(10.45,y,G+2.15,.85,.05,.8,GLASS,T,.03)
box(10.3,-1.205,G+1.0,1.1,.02,.9,mat('#2B73C6'),T,.02);box(11.38,0,G+.5,.16,2.42,.5,OR,T,.05);box(11.42,0,G+1.05,.05,1.6,.5,DK,T,.02)
for y in(-.95,.95):box(11.43,y,G+.62,.08,.34,.2,mat('#FFF3C8',.2),T,.03)
box(9.9,0,G+3.35,1.3,2.2,.5,CB,T,.2)
box(.2,0,G+.45,.12,2.4,.22,OR,T,.03)
for y in(-.95,.95):box(.14,y,G+.5,.04,.3,.12,mat('#D6362B',.3),T,.02)
# двери и пломба
D1=emp(.24,-1.22,0,T);D2=emp(.24,1.22,0,T)
for D,sg in((D1,1),(D2,-1)):
    box(0,sg*.6,.03,.07,1.19,2.58,TR,D,.02)
    for q in(.38,.92):cyl(-.06,sg*q,1.3,.022,2.4,STEEL,D);box(-.08,sg*q,1.02,.05,.1,.12,STEEL,D,.01)
    box(-.09,sg*(.78),1.06,.03,.4,.045,STEEL,D,.01)
SEAL=emp(-.1,.92+.2,1.0,D1)
cyl(-.05,0,-.02,.085,.05,OR,SEAL,'x',.012);tube([(-.02,-.1,.1),(-.06,0,.13),(-.02,.03,.0)],STEEL,SEAL,.014)
# груз
def crate(x,y=0,s=(1.15,1.25,1.1),rot=None):
    e=emp(x,y,0,T);w,d,h=s;box(0,0,.06,w-.06,d-.06,h-.08,WD,e,.01)
    for a in(-1,1):
        for b in(-1,1):
            box(a*(w/2-.06),b*(d/2-.02),.04,.12,.05,h-.02,WD2,e,.01);box(0,b*(d/2-.02),.04 if a<0 else h-.1,w,.052,.12,WD2,e,.01)
            box(a*(w/2-.02),0,.04 if b<0 else h-.1,.05,d,.12,WD2,e,.01)
    for a in(-.3,.3):box(a,0,0,.12,d,.05,WD2,e,.01)
    if rot:e.rotation_euler=[R(q) for q in rot]
    return e
def strap(e,x,w=1.15,d=1.25,h=1.1):
    for y,dd in((-d/2-.025,.02),(d/2+.025,.02)):box(x,y,0,.09,dd,h+.04,OR,e,.005)
    box(x,0,h+.02,.09,d+.07,.02,OR,e,.005);box(x,-d/2-.05,.5,.13,.05,.16,STEEL,e,.01)
F=-.625-.012
c1=crate(1.05);strap(c1,-.3);box(.12,F,.42,.46,.012,.32,SNOW,c1,0)
for i,w in enumerate((.03,.015,.04,.02,.03,.015,.035)):box(-.04+i*.053,F-.008,.48,w,.004,.2,DK,c1,0)
c2=crate(2.6);strap(c2,0)
for a in(-.3,.3):poly([(a-.05,.3),(a+.05,.3),(a+.05,.58),(a+.14,.58),(a,.82),(a-.14,.58),(a-.05,.58)],DK,c2).location.y=F-.01
c3=crate(4.15);p=poly([(-.34,.42),(-.2,.5),(-.26,.74),(-.05,.66),(.06,.86),(.14,.64),(.36,.7),(.24,.5),(.38,.34),(.12,.36),(.02,.2),(-.08,.36),(-.3,.26),(-.2,.4)],mat('#1B1410',.9),c3);p.location.y=F-.008
cyl(.03,F-.03,.52,.13,.1,BL,c3,'y',.02);cyl(.03,F-.08,.52,.05,.06,STEEL,c3,'y',.01)
for (x,z,w,r) in((-.27,.62,.3,38),(.27,.36,.26,-30),(.2,.78,.24,64)):box(x,F-.05,z,w,.025,.05,WD2,c3,.005,(8,r,12))
for (x,y,r) in((-.2,-.85,20),(.18,-.92,70),(.32,-.8,-35)):box(x,y,0,.16,.05,.03,WD2,c3,.005,(0,0,r))
c4=crate(5.65);strap(c4,0);
c5=crate(7.2,.05,rot=(0,-13,6));c5.location.z=.27;c5.location.x=7.15
box(6.62,.05,0,.24,1.0,.2,WD2,T,.02)
tube([(7.95,-.95,2.2),(7.9,-1.0,1.6),(7.82,-1.02,1.1),(7.78,-1.05,.5),(7.6,-1.1,.05),(7.2,-1.08,.03),(6.95,-1.02,.04)],OR,T,.08);box(7.95,-.95,2.15,.1,.06,.14,STEEL,T,.02)
tube([(7.55,-.5,1.28),(7.7,-.66,1.0),(7.72,-.72,.7),(7.66,-.74,.5)],OR,T,.08)
# ---------- люди
def man(x,y,rz,jac,vest,helm,pose):
    e=emp(x,y,0);e.rotation_euler=(0,0,R(rz));P={}
    for s in(-1,1):
        L=emp(0,s*.11,.86,e);cyl(0,0,-.4,.1,.8,DB,L,'z',.03,20,.12);box(.05,0,-.86,.3,.15,.13,DK,L,.05);P['l%d'%s]=L
    b=box(0,0,.8,.32,.5,.68,vest or jac,e,.13);sph(0,0,1.42,.23,jac if not vest else vest,e,(.72,1.12,.62))
    if vest:
        for z in(.95,1.13):box(0,0,z,.335,.515,.06,SNOW,e,.02)
    else:sph(0,0,1.43,.24,OR,e,(.72,1.12,.5))
    for s in(-1,1):
        A=emp(0,s*.3,1.43,e);cyl(0,0,-.17,.075,.4,jac,A,'z',.03,20,.09);B=emp(0,0,-.34,A);cyl(0,0,-.15,.06,.34,jac,B,'z',.03,20,.07);sph(0,0,-.35,.075,SK,B);P['a%d'%s]=A;P['b%d'%s]=B
    cyl(0,0,1.58,.075,.12,SK,e);H=emp(0,0,1.6,e);sph(0,0,.16,.17,SK,H,(1,.92,1.12));sph(.165,0,.14,.03,SK,H)
    for s in(-1,1):sph(.153,s*.06,.19,.018,DK,H)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=.2,location=(0,0,.21));o=bpy.context.object;o.scale=(1.03,1,.95)
    import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.001],context='VERTS');bm.to_mesh(o.data);bm.free()
    fin(o,helm,H);cyl(.05,0,.215,.225,.025,helm,H,'z',.01)
    P['h']=H
    if pose=='pl':
        for s in(-1,1):P['a%d'%s].rotation_euler=(R(s*-6),R(-38),0);P['b%d'%s].rotation_euler=(R(s*18),R(-62),0)
        t=emp(.46,0,1.2,e);t.rotation_euler=(0,R(-32),0);box(0,0,0,.34,.27,.02,DB,t,.008);box(0,0,.02,.3,.23,.008,SNOW,t,0);P['t']=t
        for i in range(4):box(-.09+i*.06,0,.028,.012,.17,.002,GR,t,0)
    if pose=='vod':
        P['a1'].rotation_euler=(R(-14),R(-30),0);P['b1'].rotation_euler=(R(28),R(-80),0);P['a-1'].rotation_euler=(R(6),R(4),0);P['b-1'].rotation_euler=(0,R(-14),0)
    return e,P
kl,KP=man(-2.35,-1.95,34,BL,None,WH,'pl')
vo,VP=man(-3.3,1.75,-26,mat('#3C4A5C'),OR,OR,'vod')
gr,GP=man(-9.2,3.9,0,BL,OR,WH,'')
# погрузчик
K=emp(-10.3,-.9,0);K.rotation_euler=(0,0,R(-14))
box(0,0,.28,1.5,1.0,.55,OR,K,.1);box(-.55,0,.75,.5,1.0,.4,OR,K,.12);box(.1,0,.8,.5,.5,.12,DK,K,.04);box(-.16,0,.85,.1,.5,.5,DK,K,.04)
for x,y in((-.6,-.46),(-.6,.46),(.62,-.46),(.62,.46)):box(x,y,.7,.06,.06,1.62,DK,K,.02,(0,6 if x<0 else -6,0))
box(0,0,2.3,1.3,1.02,.06,DK,K,.03)
for x,y in((-.55,-.5),(-.55,.5),(.55,-.5),(.55,.5)):cyl(x,y,.26,.26,.2,DK,K,'y',.04);cyl(x,y+(.1 if y>0 else -.1),.26,.12,.03,WH,K,'y',.01)
for y in(-.3,.3):box(.92,y,.05,.09,.09,2.1,STEEL,K,.015);box(1.5,y,.1,1.1,.12,.04,STEEL,K,.01)
box(.98,0,.3,.05,.8,.35,DK,K,.02)
pl=emp(1.55,0,.16,K);pallet(0,0,0,pl)
for i in(-.29,.29):
    for j in(-.27,.27):carton(i,j,.145,.55,.52,.45,pl)
dr,DP=man(0,0,0,BL,OR,WH,'');dr.parent=K;dr.location=(.02,0,.2);dr.scale=(.92,)*3
for s_ in(-1,1):DP['l%d'%s_].rotation_euler=(0,R(-68),0);DP['a%d'%s_].rotation_euler=(R(s_*-4),R(-42),0);DP['b%d'%s_].rotation_euler=(R(s_*14),R(-34),0)
box(.5,0,.8,.12,.5,.42,OR,K,.04);cyl(.47,0,1.36,.17,.03,DK,K,'z',.012);cyl(.5,0,1.25,.025,.3,DK,K)
# ---------- свет и камера
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=lin('#DDE9F7');w.node_tree.nodes['Background'].inputs[1].default_value=.72
su=bpy.data.lights.new('s','SUN');su.energy=2.5;su.angle=R(9);su.color=(1,.95,.88);so=bpy.data.objects.new('s',su);C.objects.link(so);so.rotation_euler=(R(44),R(-8),R(-38))
cam=bpy.data.cameras.new('c');cam.lens=70;co=bpy.data.objects.new('c',cam);C.objects.link(co);S.camera=co;cam.clip_end=500
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=3;cy.diffuse_bounces=2;cy.denoising_quality='BALANCED';cy.denoising_prefilter='FAST';cy.glossy_bounces=2;cy.transparent_max_bounces=6
cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;S.render.use_persistent_data=True;S.view_settings.view_transform='Standard';S.view_settings.exposure=-.12;S.render.image_settings.file_format='PNG'
# ---------- время
def ez(t,a,b):
    u=max(0,min(1,(t-a)/(b-a)));return u*u*u*(u*(6*u-15)+10)
KEY=[ # t, цель x y z, азимут, наклон, расстояние
 (0,(-1.2,.6,.4),-128,31,47),(5.2,(-1.6,.4,.5),-133,29,40),(7.4,(-.3,-.35,1.1),-160,16,15.5),(9.4,(-.3,-.35,1.1),-160,16,15.5),(12.4,(4.0,-.1,1.15),-103,23,25),(18.4,(4.0,-.1,1.15),-103,23,25),(21.4,(-.6,.6,.4),-129,30,44),(24,(-.6,.6,.4),-129,30,44)]
def st(t):
    i=max(k for k in range(len(KEY)-1) if KEY[k][0]<=t);a,b=KEY[i],KEY[i+1];u=ez(t,a[0],b[0]);L=lambda p,q:p+(q-p)*u
    tg=Vector([L(p,q) for p,q in zip(a[1],b[1])]);az,el,ds=[R(L(a[k],b[k])) if k<4 else L(a[k],b[k]) for k in(2,3,4)]
    ps=tg+Vector((math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)))*ds
    co.location=ps;co.rotation_euler=(tg-ps).to_track_quat('-Z','Y').to_euler()
    dx=15*(1-(lambda u:1-(1-u)**3)(max(0,min(1,t/4.6))));T.location.x=dx
    for q in wheels:q.rotation_euler=(0,dx/.5,0)
    o=ez(t,9.6,11.2);D1.rotation_euler=(0,0,R(118*o));D2.rotation_euler=(0,0,R(-118*o))
    f=ez(t,10.4,12.0)*(1-ez(t,18.8,20.4)*0)
    for m in(FADE,FADEO):m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=1-f
    for h in hide:h.hide_render=f>.995
    SEAL.scale=(1,1,1) if t<9.5 else (0.001,)*3
    KP['h'].rotation_euler=(0,R(16-10*ez(t,1,3)),R(-18*ez(t,1,2.4)+12*ez(t,5,6)))
    VP['b1'].rotation_euler=(R(28),R(-80-7*math.sin(t*5)*(t<5.2)),0)
    s=ez(t,0,5.2);K.location=(-11.6+1.9*s,-.9-.47*s,0)
    g=ez(t,.2,4.8);gr.location=(-9.6+3.4*g,4.35,0);wk=math.sin(t*7)*28*(0<g<1)*min(1,min(t*2,(4.9-t)*2) if t<4.9 else 0)
    for a,v in(('l1',wk),('l-1',-wk),('a1',-wk*.8),('a-1',wk*.8)):GP[a].rotation_euler=(R(4 if a=='a-1' else -4 if a=='a1' else 0),R(v),0)
if __name__=='__main__':
    out,tt=sys.argv[1],sys.argv[2];W=int(sys.argv[3]);cy.samples=int(sys.argv[4]);S.render.resolution_x=W;S.render.resolution_y=W*9//16;os.makedirs(out,exist_ok=True)
    fr=[float(x) for x in tt.split(',')] if ',' in tt else None
    if fr is None:
        a,b=map(int,tt.split('-'));fr=[k/25 for k in range(a,b)]
    import time
    for t in fr:
        f='%s/%04d.png'%(out,round(t*25))
        if os.path.exists(f):continue
        q=time.time();st(t);S.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True);print('КАДР',round(t,2),round(time.time()-q,1),flush=True)
