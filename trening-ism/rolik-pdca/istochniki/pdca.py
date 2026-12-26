import sys,os,math,time
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scena.py')).read()
exec(_s[:_s.index('# ---------- земля и склад')]);exec(_s[_s.index('# ---------- люди'):_s.index('kl,KP=')])
COL={'P':'#EE6416','D':'#12A4E6','C':'#4FB24A','A':'#F2BE0A'};VI=mat('#7F5CC0',.5);YE=mat(COL['A'],.5);GRN=mat(COL['C'],.5);SKY=mat(COL['D'],.5);ORR=mat(COL['P'],.5);PAP=mat('#F7F9FC',.6);NAV=mat('#0B2C7A',.5)
FB=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
def text(t,x,y,z,size,m,par=None,rot=(90,0,0),ex=.05,al='CENTER'):
    cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.font=FB;cu.size=size;cu.extrude=ex;cu.bevel_depth=.012 if ex>.03 else 0;cu.align_x=al;cu.align_y='BOTTOM' if rot[0]==90 else 'CENTER'
    o=bpy.data.objects.new('t',cu);C.objects.link(o);cu.materials.append(m);o.location=(x,y,z);o.rotation_euler=[R(a) for a in rot];o.parent=par;return o
def sector(a0,m,par,r0=2.0,r1=5.0,h=.42,gap=3.0,ch=11,z0=0):
    """сектор кольца со стрелкой, по часовой: от угла a0 к a0-90"""
    N,K=40,8;V=[];F=[]
    def A(i,s):
        t=1-abs(2*s-1);hi=a0-gap/2-ch*t;lo=a0-90+gap/2-ch*t;return R(hi+(lo-hi)*i/N)
    for z in(z0,z0+h):
        for i in range(N+1):
            for k in range(K+1):
                s=k/K;r=r0+(r1-r0)*s;a=A(i,s);V.append((r*math.cos(a),r*math.sin(a),z))
    q=lambda l,i,k:l*(N+1)*(K+1)+i*(K+1)+k
    for i in range(N):
        for k in range(K):
            F.append((q(1,i,k),q(1,i+1,k),q(1,i+1,k+1),q(1,i,k+1))[::1]);F.append((q(0,i,k),q(0,i,k+1),q(0,i+1,k+1),q(0,i+1,k)))
        for k in(0,K):f=(q(0,i,k),q(0,i+1,k),q(1,i+1,k),q(1,i,k));F.append(f if k==0 else f[::-1])
    for k in range(K):
        for i in(0,N):f=(q(0,i,k),q(1,i,k),q(1,i,k+1),q(0,i,k+1));F.append(f if i==0 else f[::-1])
    me=bpy.data.meshes.new('s');me.from_pydata(V,[],F);me.validate();import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new('s',me);C.objects.link(o);fin(o,m,par,.05,3,False);return o
# ---------- круг-площадка
OX_=200
GRD=mat('#0646C4',.8);EM=bpy.data.materials.new('em');EM.use_nodes=True;EM.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);EM.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=lin('#2347C4');EM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1;EM.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0;box(OX_,70,-5,400,1,120,EM,bev=0);box(0,0,-1,600,600,1,GRD,bev=0)
RING=emp();LT={};SE={};DI={};AN={'P':90,'D':0,'C':-90,'A':180}
for k,a in AN.items():
    e=emp(0,0,0,RING);sector(a,mat(COL[k],.5),e);SE[k]=e
    mid=a-45-5;d=emp(3.55*math.cos(R(mid)),3.55*math.sin(R(mid)),.42,e);DI[k]=d;d['ring']=1
    LT[k]=text(k,-1.72,-.62,0,1.25,PAP,d,ex=.13)
HUB=emp(0,0,0,RING);cyl(0,0,.3,1.5,.6,VI,HUB,'z',.1,80);cyl(0,0,.64,1.15,.1,PAP,HUB,'z',.03,80)
# стрелка-круг на ступице
def arc(r,a0,a1,z,m,par,w=.13):
    pts=[(r*math.cos(R(a0+(a1-a0)*i/8)),r*math.sin(R(a0+(a1-a0)*i/8)),z) for i in range(9)];tube(pts,m,par,w);a=R(a1);c=cyl(r*math.cos(a),r*math.sin(a),z,.17,.3,m,par,'z',.01,3,.01);c.rotation_euler=(R(90),0,a+math.pi)
for a in(80,-100):arc(.68,a,a-140,.74,VI,HUB)
def sub(k):
    e=emp(0,0,0,DI[k]);return e
SC={k:sub(k) for k in 'PDCA'}
# --- P: план на доске и мишень
p=SC['P'];
box(.35,.75,.45,2.3,.08,1.55,PAP,p,.03);box(.35,.80,.4,2.42,.06,1.66,NAV,p,.03)
for x in(-.6,1.3):box(x,.85,0,.09,.09,.6,NAV,p,.02)
box(.35,.70,1.72,2.1,.02,.16,ORR,p,.01)
for i in range(3):
    y=1.42-i*.31;cyl(-.52,.695,y+.07,.075,.02,[ORR,SKY,GRN][i],p,'y',.005,24);box(-.05,.70,y+.03,.62,.015,.075,GR,p,.005);box(.62+.18*i,.70,y,.5,.015,.14,[ORR,SKY,GRN][i],p,.02)
T_=emp(1.15,-.35,.62,p);T_.rotation_euler=(0,0,R(-12))
for i,(r,m) in enumerate(((.55,ORR),(.42,PAP),(.29,ORR),(.15,PAP))):cyl(0,-.03*i,0,r,.08,m,T_,'y',.012,60)
for s in(-1,1):box(s*.22,.12,-.62,.06,.06,.5,NAV,T_,.015,(0,s*14,0))
AR=emp(0,0,0,T_);cyl(0,-.55,.0,.022,.85,NAV,AR,'y',.004,16);
for s in(0,90):box(0,-.92,-.075,.012,.2,.15,YE,AR,.002,(0,s,0))
m1,M1=man(-.55,-.2,0,BL,OR,WH,'pl');m1.parent=p;m1.scale=(.62,)*3;m1.rotation_euler=(0,0,R(20))
# --- D: погрузка
d=SC['D'];tk=emp(.4,.35,0,d);tk.scale=(.345,)*3
def wheel2(x,y,par,r=.5):cyl(x,y,r,r,.34,DK,par,'y',.06);sg=-1 if y<0 else 1;cyl(x,y+sg*.17,r,.28,.06,PAP,par,'y',.02)
box(1.2,0,1.0,6.4,2.5,.16,DK,tk,.03);box(1.2,1.22,1.15,6.4,.06,2.5,PAP,tk,.02);box(4.36,0,1.15,.08,2.5,2.5,PAP,tk,.02);box(1.2,0,3.62,6.44,2.5,.06,PAP,tk,.02)
box(5.7,0,.75,2,2.4,1.3,ORR,tk,.12);box(5.6,0,1.95,1.7,2.3,1.5,ORR,tk,.2);box(6.45,0,2.25,.2,2.0,.9,GLASS,tk,.05,(0,-8,0));box(5.8,-1.16,2.25,.8,.05,.75,GLASS,tk,.03);box(4.9,0,.6,3.4,.9,.25,DK,tk)
for x in(-1,.1,3.6,5.9):
    for y in(-1.05,1.05):wheel2(x,y,tk)
for i,x in enumerate((3.4,2.2,1.0)):
    for z in(0,1.05):box(x,.1,1.18+z,1.05,1.3,1.0,WD if (i+int(z))%2 else CAR,tk,.05)
fk=emp(-1.0,-.25,0,d);fk.scale=(.4,)*3
box(0,0,.28,1.5,1.0,.6,YE,fk,.1);box(-.55,0,.75,.5,1.0,.4,YE,fk,.12)
for x in(-.6,.55):
    for y in(-.46,.46):box(x,y,.7,.07,.07,1.6,DK,fk,.02)
box(0,0,2.3,1.4,1.05,.07,DK,fk,.03)
for x in(-.55,.55):
    for y in(-.5,.5):cyl(x,y,.26,.26,.2,DK,fk,'y',.04)
for y in(-.3,.3):box(.92,y,.05,.1,.1,3.0,STEEL,fk,.015)
LF=emp(1.5,0,.12,fk)
for y in(-.3,.3):box(0,y,0,1.1,.12,.05,STEEL,LF,.01)
box(.05,0,.06,1.05,1.05,.95,CAR,LF,.05);box(.05,0,.06,.16,1.06,.955,mat('#B98A55'),LF,0)
dr2,DP2=man(0,0,0,BL,OR,WH,'');dr2.parent=fk;dr2.location=(.0,0,.2);dr2.scale=(.92,)*3
for s_ in(-1,1):DP2['l%d'%s_].rotation_euler=(0,R(-68),0);DP2['a%d'%s_].rotation_euler=(0,R(-42),0);DP2['b%d'%s_].rotation_euler=(0,R(-34),0)
# --- C: столбики и лупа
c=SC['C'];box(.3,.55,0,2.5,.7,.08,PAP,c,.03);BR=[]
for i,(h,m,t) in enumerate(((1.8,GR,'60'),(1.35,SKY,'45'))):
    e=emp(-.25+i*.85,.55,.08,c);box(0,0,0,.56,.5,h,m,e,.04);text(t,0,-.262,h-.42,.32,PAP,e,ex=.012);BR.append(e)
GL=emp(1.32,.55,.08,c)
box(.02,0,0,.5,.46,1.2,mat('#DCE5F2'),GL,.04);text('40',.02,-.242,.78,.32,NAV,GL,ex=.012);box(-.62,-.27,1.19,1.95,.03,.035,ORR,GL,.005)
LU=emp(.62,-.62,.95,c);LU.rotation_euler=(0,R(18),R(0))
bpy.ops.mesh.primitive_torus_add(major_radius=.4,minor_radius=.062,major_segments=64,minor_segments=20);o=bpy.context.object;o.rotation_euler=(R(90),0,0);fin(o,NAV,LU)
box(0,-.05,-1.0,.13,.13,.56,ORR,LU,.05)
gm=bpy.data.materials.new('g');gm.use_nodes=True;gb=gm.node_tree.nodes['Principled BSDF'];gb.inputs['Base Color'].default_value=lin('#CFEBFF');gb.inputs['Alpha'].default_value=.22;gb.inputs['Roughness'].default_value=.1;cyl(0,0,0,.38,.03,gm,LU,'y',0,48)
m3,M3=man(-.75,-.45,0,BL,None,WH,'pl');m3.parent=c;m3.scale=(.62,)*3;m3.rotation_euler=(0,0,R(35))
# --- A: стандарт с галочкой и шестерни
a=SC['A'];BK=emp(.15,.35,0,a);BK.rotation_euler=(R(-10),0,R(6))
box(0,.09,0,1.35,.2,1.85,NAV,BK,.05);box(.03,.07,.05,1.28,.2,1.75,PAP,BK,.02);box(0,-.05,0,1.35,.06,1.85,VI,BK,.03);cyl(0,-.1,1.2,.36,.05,PAP,BK,'y',.012,60)
CH=emp(0,-.14,1.2,BK);box(-.115,0,-.13,.09,.05,.24,GRN,CH,.012,(0,-45,0));box(.07,0,-.17,.09,.05,.42,GRN,CH,.012,(0,40,0))
for i,w_ in enumerate((.8,.6)):box(-.06*i,-.085,.55-i*.17,w_,.02,.07,PAP,BK,.008)
def gear(x,y,z,r,n,m,par):
    e=emp(x,y,z,par);cyl(0,0,0,r,.24,m,e,'y',.02,60);cyl(0,-.03,0,r*.42,.26,PAP,e,'y',.015,40)
    for i in range(n):
        t=2*math.pi*i/n;b=box(0,0,0,r*.36,.23,r*.34,m,e,.03);b.location=(math.cos(t)*r*1.08,0,math.sin(t)*r*1.08);b.rotation_euler=(0,-t,0)
    return e
G1=gear(1.42,.05,.72,.52,10,ORR,a);G2=gear(1.55,.1,1.58,.32,8,SKY,a)
m4,M4=man(-.75,-.4,0,BL,OR,WH,'');m4.parent=a;m4.scale=(.62,)*3;m4.rotation_euler=(0,0,R(30));M4['a-1'].rotation_euler=(R(-10),R(-75),0);M4['b-1'].rotation_euler=(0,R(-20),0)
# ---------- колесо на подъёме (вторая сцена, далеко в стороне)
OX=200;SL=11
H=emp(OX,0,2.6);H.rotation_euler=(0,R(-SL),0)
box(0,.8,-6,60,4.6,6,mat('#1450D2',.7),H,.05);box(0,.8,-.01,60,4.62,.05,PAP,H,.01)
RW=1.75;WHL=emp(0,0,RW,H);WI=emp(0,0,0,WHL);WI.rotation_euler=(R(90),0,0)
kf=RW/5
for k,an in AN.items():
    e=emp(0,0,0,WI);e.scale=(kf,kf,1);sector(an,mat(COL[k],.5),e,h=.8,z0=-.4,ch=11)
    mid=R(an-45-5);text(k,3.5*kf*math.cos(mid),3.5*kf*math.sin(mid),.4,.62,PAP,WI,(0,0,math.degrees(mid)-90),.03)
cyl(0,0,0,.6,.95,VI,WI,'z',.06,60);cyl(0,0,.45,.42,.1,PAP,WI,'z',.02,60)
WG=emp(0,0,0,H);WD_=1.5
me=bpy.data.meshes.new('w');v=[(-1.9,-.75,0),(0,-.75,0),(0,-.75,1.05),(-1.9,.75,0),(0,.75,0),(0,.75,1.05)];me.from_pydata(v,[],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(0,2,5,3)]);wo=bpy.data.objects.new('w',me);C.objects.link(wo);fin(wo,VI,WG,.06,3,False)
# ---------- свет
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=lin('#BFD6FF');w.node_tree.nodes['Background'].inputs[1].default_value=.62
su=bpy.data.lights.new('s','SUN');su.energy=2.7;su.angle=R(10);su.color=(1,.96,.9);so=bpy.data.objects.new('s',su);C.objects.link(so);so.rotation_euler=(R(42),R(-14),R(-30))
cam=bpy.data.cameras.new('c');cam.lens=60;co=bpy.data.objects.new('c',cam);C.objects.link(co);S.camera=co;cam.clip_end=900
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=3;cy.diffuse_bounces=2;cy.denoising_quality='BALANCED';cy.denoising_prefilter='FAST';cy.glossy_bounces=2;cy.transparent_max_bounces=6
cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;S.render.use_persistent_data=True;S.view_settings.view_transform='Standard';S.view_settings.exposure=-.05
def ez(t,a,b):
    u=max(0,min(1,(t-a)/(b-a)));return u*u*u*(u*(6*u-15)+10)
def pop(t,a,d=.7):
    u=max(0,min(1,(t-a)/d));
    if u<=0:return .001
    k=1.9;u-=1;return max(.001,1+u*u*((k+1)*u+k))
CL=((-1.75,-3.2,1.2),-90,21,15.2)
KEY=[(0,(-2.7,-.2,0),-90,62,33,0),(2.8,(-2.7,-.2,0),-90,50,29.5,0)]
# повороты: сектор вперёд (центр сектора на −90)
RT={'P':-90-(90-50),'D':-90-(0-50),'C':-90-(-90-50),'A':-90-(180-50)+360}
T0=[(5.5,7.3,'P'),(13.5,15.1,'D'),(20.0,21.6,'C'),(26.8,28.4,'A')]
prev=KEY[-1]
for a_,b_,k in T0:
    KEY.append((a_,)+KEY[-1][1:]);KEY.append((b_,)+CL+(RT[k],))
KEY.append((34.5,)+KEY[-1][1:]);KEY.append((36.6,(0,-.1,.3),-90,40,23,360))
KEY.append((38.6,)+KEY[-1][1:])
WK0,WK1=38.6,48
def st(t):
    if t<WK0:
        i=max(k for k in range(len(KEY)-1) if KEY[k][0]<=t);A_,B_=KEY[i],KEY[i+1];u=ez(t,A_[0],B_[0]);L=lambda p,q:p+(q-p)*u
        tg=Vector([L(p,q) for p,q in zip(A_[1],B_[1])]);az,el,ds=R(L(A_[2],B_[2])),R(L(A_[3],B_[3])),L(A_[4],B_[4]);RING.rotation_euler=(0,0,R(L(A_[5],B_[5])))
        for i,k in enumerate('PDCA'):
            u1=ez(t,.15+i*.42,.95+i*.42);SE[k].location=(0,0,(1-u1)*9);SE[k].scale=(max(.001,min(1,(t-.1-i*.42)*6)),)*3
            q=pop(t,T0[i][0]+.75);SC[k].scale=(q,)*3
        fin_=ez(t,34.7,36.4)
        for i,k in enumerate('PDCA'):
            DI[k].rotation_euler=(0,0,-RING.rotation_euler[2]);v=ez(t,T0[i][0]+.1,T0[i][0]+1.3);LT[k].location=(-1.72*v,-.62*v-.2*(1-v),0);nx=T0[i+1][0] if i<3 else 99;LT[k].scale=(max(.001,(1.75-.75*v)*(1-ez(t,nx,nx+.6)*(1-fin_))),)*3;LT[k].location.x+=.38*fin_;DI[k].scale=(1-.2*fin_,)*3
        HUB.scale=(pop(t,1.9),)*3
        for i,e in enumerate(BR):e.scale=(1,1,ez(t,21.3+i*.25,22.2+i*.25)+.001)
        GL.scale=(1,1,ez(t,21.8,22.7)+.001);LU.location=(.62-.95*(1-ez(t,21.6,22.8)),-.62,.95)
        AR.location=(0,-2.2*(1-ez(t,7.2,7.7)),0);AR.scale=(1 if t>7.2 else .001,)*3
        fk.location=(-1.75+.75*ez(t,14.3,16.2),-.25+.55*ez(t,14.3,16.2),0);LF.location=(1.5,0,.12+1.05*ez(t,15.2,16.4))
        r_=ez(t,27.6,30.2)*200;G1.rotation_euler=(0,R(r_),0);G2.rotation_euler=(0,R(-r_*1.6+18),0);CH.scale=(pop(t,28.6,.5),)*3
    else:
        s=t-WK0;x=-6.2+9.2*(.5*ez(s,.2,2.4)+.5*ez(s,3.1,5.2));WHL.location=(x,0,RW);WHL.rotation_euler=(0,(x+6.2)/RW-math.radians(0),0)
        wx=x-RW*.62;stp=-6.2-RW*.62+4.6;g=ez(s,2.3,2.9)
        WG.location=(min(x-1.0-3.0*(1-g),x-1.0) if s<3.1 else (-6.2+4.6-1.0)+(4.6)*ez(s,3.1,5.4),0,0);WG.scale=(max(.001,ez(s,2.2,2.5)),)*3
        tg=Vector((OX-.3+x*.25,0,4.0+x*.06));az,el,ds=R(-90),R(7),21
    ps=tg+Vector((math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)))*ds;co.location=ps;co.rotation_euler=(tg-ps).to_track_quat('-Z','Y').to_euler()
if __name__=='__main__':
    out,tt=sys.argv[1],sys.argv[2];W=int(sys.argv[3]);cy.samples=int(sys.argv[4]);S.render.resolution_x=W;S.render.resolution_y=W*9//16;os.makedirs(out,exist_ok=True)
    fr=[float(x) for x in tt.split(',')] if ',' in tt else [k/25 for k in range(*map(int,tt.split('-')))]
    for t in fr:
        f='%s/%04d.png'%(out,round(t*25))
        if os.path.exists(f):continue
        q=time.time();st(t);S.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True);print('КАДР',round(t,2),round(time.time()-q,1),flush=True)
