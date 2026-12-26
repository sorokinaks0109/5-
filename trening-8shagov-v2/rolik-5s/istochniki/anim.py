"""python s5/anim.py СЦЕНА от до [шаг]  |  python s5/anim.py still имя,имя"""
import sys,os
SC=sys.argv[1];ARG=sys.argv[2:];BY={'A','B','s_table','s_draw','s_box','s_truck','s_motor'}
key=ARG[0].split(',')[0] if SC=='still' else SC;STT='bylo' if key in BY else 'stalo'
os.environ['MAN']='0';os.environ['EX']='-.2' if STT=='bylo' else '-.08'
sys.argv=['x',STT,'-','0','0','8'];exec(open('s5/u2.py').read())
cl=lambda x:max(0,min(1,x));sm=lambda t,a,d:(lambda u:u*u*(3-2*u))(cl((t-a)/d));ex=lambda t,a,d:1-2**(-10*cl((t-a)/d)) if t<a+d else 1.
def bk(t,a,d):
    u=cl((t-a)/d);q=u-1;return 0 if u<=0 else 1+2.4*q**3+1.4*q*q
mix=lambda a,b,u:a+(b-a)*u;mv=lambda a,b,u:Vector(a).lerp(Vector(b),u)
def camera(cp,tg,lens=44,roll=0):
    cp,tg=Vector(cp),Vector(tg);co.location=cp;co.rotation_euler=(tg-cp).to_track_quat('-Z','Y').to_euler();cam.lens=lens
def hide(e,v=True):
    e.hide_render=v
    for q in e.children:hide(q,v)
def reg(n,f=lambda e:True):return [e for k,e in REG if k==n and f(e)]
DN={-1:VNIZ['Right'],1:VNIZ['Left']}
LAD=(12,15,18,22);OTK=(14,18,22,26)
def P(tors=(0,0,0),head=(0,0,0),r=None,l=None,rc=LAD,lc=LAD,rb=0.,lb=0.,lico=0,loc=(0,0),rz=0):
    f=lambda q:tuple(tuple(map(float,x)) for x in q)
    return dict(tors=tors,head=head,r=f(r or DN[-1]),l=f(l or DN[1]),rc=rc,lc=lc,rb=rb,lb=lb,lico=lico,loc=loc,rz=rz)
def lp(a,b,u):
    f=lambda x,y:tuple(f(p,q) for p,q in zip(x,y)) if isinstance(x,tuple) else mix(x,y,u);return {k:f(a[k],b[k]) for k in a}
def pose(c,p,W=None,pole=(-.6,.3,-1)):
    for b in c.pb:b.matrix_basis=Matrix.Identity(4)
    c.up();c.root.location=(*p['loc'],0);c.root.rotation_euler=(0,0,R(p['rz']));c.tors(*p['tors']);c.head(*p['head'])
    u,f,h,n=p['r']
    if W is not None:
        U,F=c.ik('Right',W[0],pole);u=Vector(u).normalized().lerp(U,W[1]);f=Vector(f).normalized().lerp(F,W[1])
    c.arm('Right',u,f,h,n,p['rc'],p['rb']);c.arm('Left',*p['l'],p['lc'],p['lb']);c.lico(p['lico'])
ISH=P((3,2,3),(3,5,9),((-.80,-.46,.40),(.46,-.36,.80),(.90,-.12,.26),(.1,-.35,-1)),((.34,.02,-.94),(.55,-.80,.16),(.62,-.76,.08),(-.15,.1,1)),rc=(8,8,10,14),lc=OTK,lico=1.1,loc=(.02,.75),rz=6)
FR={}
def scena(n):
    def w(f):FR[n]=f;return f
    return w
NM={}
if SC=='A':
    c=Chel()
    def go(t):
        q=dict(ISH);y=5-19*math.sin(t*2.6-.3);q['head']=(y,6+4*math.sin(t*3),7);q['tors']=(3-y*.25,2,3);pose(c,q)
        u=sm(t,0,3.1);camera(mv((-.9,-7.2,2.7),(.35,-3.6,1.95),u),mv((.0,1,1.1),(-.12,.75,1.38),u),44)
if SC=='B':
    c=Chel();rn=random.Random(8);IT=[]
    KEEP={'kanistra':[(1.72,1.95,0)],'telezhka':[(-3.0,1.25,0)],'metla':[]}
    slots=[(-1.62,1.95,0),(-1.62,1.95,.44),(-2.2,2.0,0),(-2.2,2.0,.44),(-1.62,1.35,0),(-.42,2.1,.25)];ks=iter(slots)
    for n,e in REG:
        if e.parent or n in('pogruzchik','gruzovik','metla','bak') or e.location.y>3:continue
        l0,r0=e.location.copy(),e.rotation_euler.copy();to=None
        if n=='korobka_z':to=next(ks,None)
        elif KEEP.get(n):to=KEEP[n][0]
        if n=='printer':continue
        IT.append((n,e,l0,r0,to,rn.uniform(0,.55),rn.uniform(.55,1.25),(rn.uniform(-1,1),rn.uniform(-1,1),rn.uniform(-1.6,1.6)),rn.uniform(0,.45)))
    def go(t):
        for n,e,l0,r0,to,d,h,sp,d2 in IT:
            a=.1+d;u=bk(t,a,.9)*(1 if n not in('motor',) else .75);tt=max(0,t-a)
            z=l0.z+(max(h,1.0-l0.z*.4) if l0.z<.8 else .55)*u+.05*math.sin(t*2.6+d*9)*cl(tt);L=Vector((l0.x*1.06,l0.y,z)) if u else l0.copy();ro=Vector(r0)+Vector(sp)*(1-math.exp(-tt*.9))*1.3
            if to:
                v=sm(t,2.45+d2,.75);L=L.lerp(Vector(to),v);L.z+=.35*math.sin(math.pi*v);ro=ro.lerp(Vector((0,0,0 if n!='kanistra' else .4)),v)
                if n=='telezhka':ro.z=mix(ro.z,0,v)
            elif n!='motor':
                v=cl((t-3.95-d2*1.5)/.7);v=v**2.4;sg=1 if l0.x>-.3 else -1;L+=Vector((sg*7.5,-1.5,2.6))*v;ro+=Vector((2,3*sg,2))*v
            else:L.z=l0.z+.75*u+.05*math.sin(t*2.4)
            e.location=L;e.rotation_euler=ro
        y=16*math.sin(t*1.7);q=lp(ISH,P((0,-3,0),(y,-9,0),lico=0,loc=(.02,.75),rz=6),sm(t,.15,.6));pose(c,q)
        u=t/5.7;camera(mv((-1.1,-8.2,2.8),(.55,-7.7,2.75),sm(u,0,1)),(.0,1,1.22),43)
if SC=='D':
    T0=[e for n,e in REG if e.parent==PG];T0.sort(key=lambda e:e.location.x);DT=[(e,e.location.copy(),e.rotation_euler.copy()) for e in T0]
    def go(t):
        for i,(n,a,b) in enumerate(SLOT):
            a.scale=(max(.001,bk(t,.02+i*.07,.4)),1,max(.001,bk(t,.02+i*.07,.4)));k=max(.001,bk(t,2.55+i*.13,.4));b.scale=(k,1,k)
        for i,(e,l,ro) in enumerate(DT):
            u=ex(t,.45+i*.3,.75);v=1-u;e.location=l+Vector((v*(i-2.5)*.25,-v*2.0,-v*1.5+math.sin(math.pi*u)*.12));e.rotation_euler=(ro.x+v*2.5,ro.y+v*4*(-1)**i,ro.z+v*3);hide(e,t<.45+i*.3)
        u=t/4;camera(mv((-.75,-.75,2.15),(1.05,-.55,1.8),sm(u,0,1)),mv((.25,2.5,1.86),(.42,2.5,1.82),u),44,0)
if SC=='E':
    for e in reg('pogruzchik')+reg('gruzovik'):hide(e)
    s_=glb('skaner',.3,0,0,0);A0,B0=Vector((3.2,1.95,1.78)),Vector((.62,2.17,1.0))
    def go(t):
        u=sm(t,.55,1.35);p=A0.lerp(B0,u);p.z+=.55*math.sin(math.pi*u)**.8;p.y-=.45*math.sin(math.pi*u);w=max(0,t-1.9);p.z+=.05*abs(math.sin(w*11))*math.exp(-w*6)
        s_.location=p;s_.rotation_euler=(math.sin(math.pi*u)*-.5,0,u*6.283);s_.scale=(mix(.36,.32,u),)*3
        v=sm(t,.65,1.4);camera(mv((1.9,-1.9,2.0),(.15,-.35,1.62),v),mv((2.95,2.1,1.72),(.66,2.1,1.06),v),44)
if SC=='F':
    br=reg('metla')[0];rn=random.Random(3);DU=[mat('#8C7B66'),mat('#A9977E'),mat('#5F666F')];PT=[]
    for i in range(170):
        e=box(0,0,0,rn.uniform(.02,.07),rn.uniform(.02,.05),rn.uniform(.006,.02),DU[i%3],None,.003);PT.append((e,rn.uniform(-2.0,2.2),rn.uniform(-1.2,.6),rn.uniform(0,.45),rn.uniform(0,6)))
    for i in range(7):e=paper(0,0,.01,0);PT.append((e,rn.uniform(-1.6,1.6),rn.uniform(-1.0,.4),rn.uniform(.05,.4),rn.uniform(0,6)))
    for e in reg('pogruzchik'):hide(e)
    def go(t):
        N=4;u=cl((t-.1)/3.1);k=u*N;i=min(N-1,int(k));w=k-i;s1=lambda x:x*x*(3-2*x);x=-2.7+6.0*(i+s1(w))/N;x=mix(x,x,1)
        br.location=(x,-.25,.02+.16*math.sin(math.pi*w)*0);br.rotation_euler=(R(6),R(mix(-16,20,s1(w))),R(90));br.scale=(1.6,)*3
        for e,x0,y0,g,a in PT:
            q=max(x0,min(x+.22+g,9));d=q-x0;e.location=(q,y0*(1-.35*cl(d/2)),.004+.05*abs(math.sin(d*7+a))*cl(d*4)*(1 if d<9 else 0));e.rotation_euler=(0,0,a+d*2.2)
        camera(mv((-1.3,-4.7,1.75),(.5,-4.5,1.6),sm(t,0,3.8)),mv((-.9,.2,.52),(.6,.2,.5),sm(t,0,3.6)),40)
if SC=='G':
    box(5.3,-1,0,.3,8,4.6,WALL,bev=.02);box(5.13,-1,0,.03,8,1.0,WALLB,bev=0);box(5.12,-1,1.0,.03,8,.05,OR,bev=0)
    n0=len(bpy.data.objects);e0=emp(1.78,-.62,.001);b=set(bpy.data.objects);luzha(0,0,.2);[setattr(o,'parent',e0) for o in bpy.data.objects if o not in b];KP=[]
    for i in range(3):
        k=emp(0,0,0);sph(0,0,0,.028,OIL,k,(1,1,1.25));cyl(0,0,.045,.02,.06,OIL,k,'z',.001,24,.001);KP.append(k)
    def go(t):
        g=0
        for i,k in enumerate(KP):
            a=1.0+i*.75;w=t-a;z=.62-4.9*max(0,w)**2;h=t<a-.45 or z<.02;k.location=(1.78,-.62,max(z,.02));q=bk(t,a-.45,.45);k.scale=(max(q,.01),)*3;hide(k,h);g+=ex(t,a+.35,.5)*(.27+.08*i)
        e0.scale=(max(g,.001),)*2+(1,);u=sm(t,0,3.7);camera(mv((-.6,-3.6,1.15),(.95,-2.5,.62),u),mv((2.3,-.1,.75),(1.95,-.5,.32),u),42)
if SC=='H':
    def kaska(c,m):
        me=c.M.data;me.materials.append(m);k=len(me.materials)-1
        for f in me.polygons:
            if f.center.z>.903 or (f.center.z>.893 and f.center.y<-.07):f.material_index=k
    for e in reg('pogruzchik'):hide(e)
    H1,H2,H3=Chel(),Chel(),Chel();kaska(H1,nm('k1','#F0641A',.35));kaska(H3,nm('k2','#1673D1',.35))
    ZH=lambda w,k=1.:((.26,-.10,-.95),(.34,-.90,.22+.10*w),(.30,-.93,.16+.10*w),(-.35,.1,1))
    ZR=lambda w:tuple((-q[0],q[1],q[2]) for q in ZH(w))
    def go(t):
        w=math.sin(t*5.2);v=math.sin(t*4.6+1)
        pose(H1,lp(P((6,0,0),(22,4,0),loc=(-.85,.75),rz=38),P((8,2,0),(24,-2,4),l=ZH(w),lc=OTK,loc=(-.85,.75),rz=38),sm(t,.2,.55)-sm(t,1.7,.6)))
        k=sm(t,1.65,.6);pose(H2,lp(P((0,0,0),(-20,4,0),loc=(.05,1.05),rz=0),P((0,-2,0),(6,-5,0),r=ZR(v),l=ZH(-v),rc=OTK,lc=OTK,loc=(.05,1.05),rz=0),k-.0))
        pose(H3,lp(P((-6,0,0),(-22,5,0),loc=(1.0,.75),rz=-38),P((-6,3,0),(-20,-5,-4),r=((-.16,-.05,-.98),(-.02,-.93,.26-.10*w),(.02,-.96,.18-.10*w),(.35,.1,1)),rc=OTK,loc=(1.0,.75),rz=-38),sm(t,2.4,.55)))
        u=sm(t,0,3.9);camera(mv((-1.0,-4.6,1.9),(.6,-4.2,1.75),u),(.05,.9,1.28),44)
if SC=='I':
    for o in bpy.data.objects:
        if o.parent is None and o.type in('MESH','CURVE','FONT') and o.location.y>2.4:o.hide_render=True
    for e in(PG,F):hide(e)
    for e in reg('gruzovik')+reg('metla')+reg('bak')+reg('konus')+reg('korobka_z',lambda e:e.parent is None):hide(e)
    hide(SH)
    for o in bpy.data.objects:
        if o.type=='FONT' and o.location.z>.9 and o.location.z<1 and o.parent is None:o.hide_render=True
    box(0,-7.2,0,18,.3,4.6,WALL);box(0,-7.0,0,18,.05,1.2,WALLB,bev=0);box(0,-6.97,1.2,18,.05,.06,OR,bev=0)
    for k in range(5):
        x=-5.4+k*2.5;z0=random.Random(k)
        for sx in(-1.1,1.1):
            for y in(-6.2,-5.5):box(x+sx,y,0,.08,.08,3.0,BL,bev=.01)
        for z in(.15,1.05,1.95):
            box(x,-5.85,z,2.2,.75,.06,OR,bev=.01)
            for i in range(3):kor(.6,x-.72+i*.72,-5.85,z+.06,180)
    for q in reg('pogruzchik'):q.location=(-2.6,-3.0,0);q.rotation_euler=(0,0,R(150))
    # док ближе к краю
    for o in bpy.data.objects:
        if o.parent is None and abs(o.location.x-.62)<.01 and 2<o.location.y<2.3 and o.location.z<1.1:o.location.y-=.2;o.location.x-=.02
    s_=glb('skaner',.3,.6,1.98,.99,180);c=Chel();DK_=Vector((.6,1.95,1.09))
    area(.4,4.6,2.6,1.6,55,(.3,1.4,1.4),'#FFF6EC')
    LC=dict(loc=(.28,1.40),rz=180);LV=((.26,.02,-.96),(.14,-.42,-.90),(.10,-.40,-.92),(-1,-.2,0))
    ST0=P((0,0,0),(18,2,0),**LC);ST1=P((-6,6,0),(-22,18,0),**LC);RD=((-.3,-.1,-.95),(0,-.9,.3),(.04,-1,0),(1,0,0))
    MD=P((-4,6,0),(-20,20,0),r=RD,rc=(20,22,24,26),rb=.15,**LC);GR_=P((-10,12,0),(-14,22,0),r=((-.3,-.3,-.8),(0,-.95,-.1),(0,-1,0),(1,0,0)),rc=(24,26,28,30),rb=.25,**LC)
    ZH_=dict(GR_);ZH_['rc']=(62.,68.,72.,76.);ZH_['rb']=1.
    UP=P((3,0,0),(-4,4,0),r=((-.3,-.3,-.8),(.2,-.9,.3),(.46,-.88,.14),(.88,.46,0)),rc=(62.,68.,72.,76.),rb=1.,**LC)
    def go(t):
        q=lp(ST0,ST1,sm(t,.9,.45));q=lp(q,MD,sm(t,1.35,.55));q=lp(q,GR_,sm(t,1.9,.65));q=lp(q,ZH_,sm(t,2.5,.3));q=lp(q,UP,sm(t,2.95,.7))
        if t>3.7:q['head']=(q['head'][0],q['head'][1]+6*math.sin((t-3.7)*9)*math.exp(-(t-3.7)*2.2),0)
        c.root.location=(*q['loc'],0);c.root.rotation_euler=(0,0,R(180));c.up();Mi=c.A.matrix_world.inverted();h,n=Vector((0,-1,0)),Vector((1,0,0))
        Wg=Mi@Vector((.6,1.941,1.08))-c.hvat('Right',h,n);Wm=Vector((-.235,-.13,.66));Wu=Vector((-.13,-.225,.665))
        W=Wm.lerp(Wg+n*-.03,sm(t,1.9,.6));W=W.lerp(Wg,sm(t,2.4,.25));W=W.lerp(Wu,sm(t,2.95,.7));pose(c,q,(W,sm(t,1.35,.55)))
        if t>2.8:
            v_ruku(c,s_,.3);p1,e1=s_.location.copy(),s_.rotation_euler.to_quaternion();v=sm(t,2.8,.2);s_.location=Vector((.6,1.98,.99)).lerp(p1,v);s_.rotation_euler=Quaternion((0,0,1),R(180)).slerp(e1,v).to_euler()
        else:s_.location=(.6,1.98,.99);s_.rotation_euler=(0,0,R(180))
        u=sm(t,1.2,2.4);camera(mv((-.35,4.7,1.75),(1.15,3.75,1.72),u),mv((.3,1.5,1.25),(.32,1.5,1.3),u),46)
        cam.dof.use_dof=True;cam.dof.aperture_fstop=1.6;cam.dof.focus_distance=(co.location-Vector((.3,1.5,1.3))).length
if SC=='J':
    for o in list(bpy.data.objects):
        if o.type in('MESH','CURVE','FONT'):o.hide_render=True
    asf=noise(nm('asf','#7D8A9C',.8),'#8492A6','#94A2B6',2,.03);box(0,0,-.3,80,7,.3,asf,bev=0);box(0,25,-.32,120,43,.3,SNOW,bev=0);box(0,-20,-.32,120,33,.3,SNOW,bev=0)
    for k in range(14):box(-26+k*4,0,.0,1.8,.12,.004,SNOW,bev=0)
    box(-4,13,0,34,8,6,nm('zd','#E9F0FA',.7),bev=.05);box(-4,8.95,0,34,.1,1.3,WALLB,bev=0);box(-4,8.93,1.3,34,.1,.09,OR,bev=0);box(-4,8.9,5.5,34,.2,.5,OR,bev=.03)
    for k in range(6):box(-17+k*5.2,8.9,0,3,.1,3.4,mat('#C9D4E2'),bev=.02);box(-17+k*5.2,8.88,3.4,3.3,.16,.2,OR,bev=.02)
    def ela(x,y,s):
        cyl(x,y,.2*s,.1*s,.5*s,WD2)
        for i,(r_,h) in enumerate(((.95,1.4),(.74,1.2),(.5,1.0))):cyl(x,y,(1+i*.7)*s,r_*s,h*s,mat('#2F8F6B'),None,'z',.04,28,.04)
    for x,y,s in((-12,6.6,1.5),(9.5,7,1.7),(14,8,1.9),(19,7.5,1.6),(-7.4,7.2,1.2)):ela(x,y,s)
    tr=glb('gruzovik',6.4,0,0,0,90)
    import bmesh
    for o in list(tr.children):
        o.data=o.data.copy();bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>.424 or (v.co.x>.193 and v.co.y>.19) or (v.co.x<-.171 and v.co.y>.19)],context='VERTS');bm.to_mesh(o.data);bm.free()
    for sx in(-.077,.095):box(sx,.413,.185,.168,.012,.352,nm('dver','#EEF2F7',.4),tr,.002)
    sk=bpy.data.materials.new('sk');sk.use_nodes=True;nt=sk.node_tree;em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=lin('#8EC3F7');em.inputs[1].default_value=1.15;nt.links.new(em.outputs[0],nt.nodes['Material Output'].inputs['Surface']);box(0,40,-5,200,.2,60,sk,bev=0);
    S.render.use_motion_blur=True;S.render.motion_blur_shutter=.45
    def go(t):
        x=-9+15.5*sm(t,-.35,2.6)+max(0,t-1.4)**2*3;tr.location=(x,-.2,.02*abs(math.sin(t*15)));tr.rotation_euler=(0,0,R(90));camera(mv((3.2,-9.5,1.7),(5.2,-8.6,1.9),t/2.8),(mix(-4.2,4.6,sm(t,-.1,2.3)),0,1.55),34)
        if t<3:
            tr.keyframe_insert('location',frame=int(round(t*25)));co.keyframe_insert('location',frame=int(round(t*25)));co.keyframe_insert('rotation_euler',frame=int(round(t*25)))
if SC=='still':
    CM={'s_table':((-.35,-.05,1.95),(.4,2.15,1.0),38),'s_draw':((.35,-.1,1.35),(1.1,1.75,.52),40),'s_box':((-2.0,-1.9,1.25),(-1.45,1.4,.52),40),'s_truck':((-2.3,-2.6,1.75),(-2.95,3.2,1.35),38),'s_motor':((-.75,-2.35,.85),(-1.0,-.25,.36),44),
        's_board':((.0,-.35,1.9),(.38,2.5,1.84),40),'s_nokey':((.0,-.35,1.9),(.38,2.5,1.84),40),'s_std':((1.25,.35,1.85),(1.78,2.5,1.72),42)}
    if key=='s_truck':
        for e in reg('stul')+reg('telezhka')+reg('bak')+[e for n,e in REG if n=='korobka_z' and e.parent is None and e.location.x<-2]:hide(e)
    cy.samples=10;cy.denoising_quality='FAST'
    for n in ARG[0].split(','):
        if n=='s_nokey':
            k=[e for q,e in REG if e.parent==PG and abs(e.location.x+.62)<.01];[hide(e) for e in k]
        camera(*CM[n]);S.render.resolution_x=1600;S.render.resolution_y=900;S.render.filepath=os.path.abspath('s5/st/%s.png'%n);bpy.ops.render.render(write_still=True)
    sys.exit()
a,z=int(ARG[0]),int(ARG[1]);st=int(ARG[2]) if len(ARG)>2 else 1;TEST=len(ARG)>3
S.render.use_persistent_data=True;cy.samples=4 if TEST else 10;S.render.resolution_x=640 if TEST else 1440;S.render.resolution_y=360 if TEST else 810;S.render.fps=25;d='s5/%s/%s'%('pt' if TEST else 'pf',SC);os.makedirs(d,exist_ok=True)
import time
if SC=='J':
    for f in range(0,76):go(f/25)
    for q in(tr,co):
        for cu in ([] if not q.animation_data else [cu for l in q.animation_data.action.layers for s in l.strips for b in s.channelbags for cu in b.fcurves]):
            for k in cu.keyframe_points:k.interpolation='LINEAR'
def kach(w,h,sp,bo,dq):
    S.render.resolution_x=w;S.render.resolution_y=h;cy.samples=sp;cy.max_bounces=bo;cy.diffuse_bounces=min(bo,2);cy.glossy_bounces=2;cy.transparent_max_bounces=2;cy.caustics_reflective=cy.caustics_refractive=False;cy.denoising_quality=dq;cy.denoising_prefilter='FAST' if dq!='HIGH' else 'ACCURATE'
if os.environ.get('BENCH'):
    go(1.)
    for q_ in((1440,810,4,3,'FAST'),(1280,720,4,3,'FAST'),(1280,720,3,2,'FAST'),(1280,720,4,3,'BALANCED')):
        for rep in(0,1):
            kach(*q_);q=time.time();S.render.filepath=os.path.abspath('s5/pt/b_%d_%d_%d_%s.png'%(q_[0],*q_[2:]));bpy.ops.render.render(write_still=True);print('к',q_,round(time.time()-q,1),flush=True)
    sys.exit()
if not TEST:kach(*((1440,810,4,3,'FAST') if SC=='I' else (1280,720,4,3,'FAST') if SC in 'AH' else (1280,720,3,2,'FAST')))
for f in range(a,z,st):
    p=os.path.abspath('%s/%04d.png'%(d,f))
    if os.path.exists(p) and not TEST:continue
    q=time.time()
    if SC=='J':S.frame_set(f);cam.lens=34
    else:go(f/25)
    e=time.time();S.render.filepath=p;bpy.ops.render.render(write_still=True);print('к',SC,f,round(e-q,2),round(time.time()-e,2),flush=True)
