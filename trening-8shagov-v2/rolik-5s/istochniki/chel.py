exec(open('s5/ruka.py').read())
UG_X=obhvat()
KOZHA=[(.67,.345,.235,1),(.59,.23,.15,1)];KESH={}
from mathutils import Quaternion
class Chel:
    P='/home/user/5-/trening-8shagov-v2/rolik-5s/modeli/chelovek_rig.glb'
    def __init__(s,x=0,y=0,rz=0,h=1.8):
        b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=s.P);nw=[o for o in bpy.data.objects if o not in b]
        s.A=[o for o in nw if o.type=='ARMATURE'][0];s.M=[o for o in nw if o.type=='MESH' and o.parent==s.A][0]
        for o in nw:
            if o.type=='MESH' and o!=s.M:bpy.data.objects.remove(o,do_unlink=True)
        for m in s.M.data.materials:
            n=m.node_tree.nodes.get('Principled BSDF')
            for l in list(n.inputs['Roughness'].links):m.node_tree.links.remove(l)
            for l in list(n.inputs['Metallic'].links):m.node_tree.links.remove(l)
            n.inputs['Roughness'].default_value=.55;n.inputs['Metallic'].default_value=0
        s.root=bpy.data.objects.new('chel',None);S.collection.objects.link(s.root);s.A.parent=s.root;s.root.location=(x,y,0);s.root.rotation_euler=(0,0,R(rz));s.root.scale=(h,)*3
        s.pb=s.A.pose.bones;s.novye_kisti()
    def lico(s,a=1):
        """озадаченное лицо: уголки рта вниз, брови домиком"""
        me=s.M.data
        if not me.shape_keys:
            s.M.shape_key_add(name='b');k=s.M.shape_key_add(name='gr');P=np.empty(len(me.vertices)*3);k.data.foreach_get('co',P);P=P.reshape(-1,3);z=0*P[:,0];X=np.abs(P[:,0]-.0005)
            mw=np.array(s.M.matrix_world)[:3,:3]
            fr=np.clip((-.028-P[:,1])/.012,0,1)
            for x0,z0,d,sx,sz in((.026,.829,-.0105,.010,.011),(0,.8245,.0042,.013,.009),(.013,.8905,.0065,.010,.0065),(.043,.886,-.0045,.009,.007)):z+=d*np.exp(-((X-x0)/sx)**2-((P[:,2]-z0)/sz)**2)
            P[:,2]+=z*fr;k.data.foreach_set('co',P.ravel())
        me.shape_keys.key_blocks['gr'].value=a
    def b(s,n):return s.pb['mixamorig:'+n]
    def up(s):bpy.context.view_layer.update()
    def rot(s,n,q):
        p=s.b(n);h=p.head.copy();p.matrix=Matrix.Translation(h)@q.to_matrix().to_4x4()@Matrix.Translation(-h)@p.matrix;s.up()
    def aim(s,n,d,tw=0):
        p=s.b(n);c=(p.tail-p.head).normalized();d=Vector(d).normalized();s.rot(n,c.rotation_difference(d))
        if tw:s.rot(n,Quaternion(d,R(tw)))
    KH=dict(Right=((-.291,-.029,.446),(.018,-.047,0)),Left=((.291,-.029,.450),(-.018,-.047,0)))
    def novye_kisti(s):
        """убирает прежние кисти (шесть пальцев, неверные суставы) и ставит новые"""
        me=s.M.data;s.fr={};nm={g.index:g.name.split(':')[-1] for g in s.M.vertex_groups}
        W=np.array([sum(g.weight for g in v.groups if 'Hand' in nm[g.group]) for v in me.vertices])
        im=[n.image for n in me.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and n.image.name.startswith('Color')][0];w,h=im.size;px=np.empty(w*h*4,np.float32);im.pixels.foreach_get(px);px=px.reshape(h,w,4)
        uv=np.empty(len(me.loops)*2);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);cl_=px[(np.clip(uv[:,1]%1,0,.9999)*h).astype(int),(np.clip(uv[:,0]%1,0,.9999)*w).astype(int),:3]
        P=np.array([v.co[:] for v in me.vertices]);kill=[]
        for p in me.polygons:
            li=list(p.loop_indices);vi=list(p.vertices)
            if W[vi].mean()>.3 and cl_[li].mean(0)[0]>cl_[li].mean(0)[2]*1.12 and P[vi][:,2].mean()<.51 and abs(P[vi][:,0]).mean()>.2:kill.append(p.index)
        import bmesh
        bm=bmesh.new();bm.from_mesh(me);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.faces[i] for i in kill],context='FACES')
        # мелкие обрывки у манжеты
        bm.to_mesh(me);bm.free()
        mt=bpy.data.materials.get('kozha')
        if not mt:
            mt=bpy.data.materials.new('kozha');mt.use_nodes=True;nt=mt.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.52;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.02,.008,.005);b.inputs['Subsurface Scale'].default_value=.5
            at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='rum';mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(at.outputs['Fac'],mx.inputs[0]);mx.inputs[6].default_value=KOZHA[0];mx.inputs[7].default_value=KOZHA[1];nt.links.new(mx.outputs[2],b.inputs['Base Color'])
        for sd in('Right','Left'):
            H=Vector(s.A.data.bones['mixamorig:'+sd+'Hand'].head_local);m,c=s.KH[sd];h_=(Vector(m)-H).normalized();c=Vector(c);c=(c-h_*c.dot(h_)).normalized();n=c.cross(h_) if sd=='Right' else h_.cross(c)
            s.fr[sd]=s.A.data.bones['mixamorig:'+sd+'Hand'].matrix_local.to_3x3().inverted()@Matrix((h_,c,n)).transposed()
            o=bpy.data.objects.new('kist_'+sd,bpy.data.meshes.new('kist_'+sd));S.collection.objects.link(o);o.parent=s.A;o.data.materials.append(mt);setattr(s,'k'+sd,o);s.kesh={}
    def osi(s,side):
        """h вдоль ладони к пальцам, c поперёк к указательному, n куда смотрит ладонь"""
        m=s.b(side+'Hand').matrix.to_3x3().normalized()@s.fr[side];return m.col[0].copy(),m.col[2].copy(),m.col[1].copy()
    def kist(s,side,f,h,n):
        """направить кисть вдоль h ладонью к n; половину поворота берёт предплечье"""
        h=Vector(h).normalized();n=Vector(n);n=(n-h*n.dot(h)).normalized()
        def ugol():
            a,b,_=s.osi(side);s.rot(side+'Hand',a.rotation_difference(h));a,b,_=s.osi(side);b=(b-h*b.dot(h)).normalized();return math.atan2(b.cross(n).dot(h),b.dot(n))
        q=ugol();s.rot(side+'ForeArm',Quaternion(Vector(f).normalized(),q*.6));s.rot(side+'Hand',Quaternion(h,ugol()))
    def pal(s,side,curl,thumb):
        """curl: четыре угла либо 4x3 угла по суставам; thumb: 0 свободно, 1 раскрыт, 2 обхват"""
        ug={}
        for f,a in zip(FN,curl):ug[f]=tuple(a) if isinstance(a,(tuple,list)) else (a*.8,a*1.2,a*.8)
        A,B,k=(BOL0,BOLO,thumb) if thumb<=1 else (BOLO,BOLX,thumb-1);th=[tuple(p+(q-p)*k for p,q in zip(x,y)) for x,y in zip(A,B)]
        o=getattr(s,'k'+side);ke=str([[round(x,2) for x in ug[f]] for f in FN])+str([[round(x,3) for x in y] for y in th])
        if ke not in KESH:KESH[ke]=forma(cepi(ug,th))
        v,fc,ru=KESH[ke];h,n,c=s.osi(side);v=v@np.array((h,c,n))+np.array(s.b(side+'Hand').head)
        if side=='Left':fc=fc[:,::-1]
        me=bpy.data.meshes.new('kist_'+side);me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel().astype(np.float32));me.loops.add(len(fc)*3);me.loops.foreach_set('vertex_index',fc.ravel());me.polygons.add(len(fc));me.polygons.foreach_set('loop_start',np.arange(len(fc))*3);me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(fc),bool))
        a=me.attributes.new('rum','FLOAT','POINT');a.data.foreach_set('value',ru.astype(np.float32));me.materials.append(bpy.data.materials['kozha']);old=o.data;o.data=me;bpy.data.meshes.remove(old)
    def arm(s,side,u,f,h,n,curl=(12,15,18,22),thumb=0):
        s.aim(side+'Arm',u);s.aim(side+'ForeArm',f);s.kist(side,f,h,n);s.pal(side,curl,thumb)
    def ik(s,side,W,pole):
        """направления плеча и предплечья, чтобы запястье пришло в W (оси фигуры)"""
        A=s.b(side+'Arm').head;l1=(s.b(side+'ForeArm').head-A).length;l2=(s.b(side+'Hand').head-s.b(side+'ForeArm').head).length
        d=Vector(W)-A;L=min(d.length,(l1+l2)*.985);e=d.normalized();x=(l1*l1-l2*l2+L*L)/(2*L);r=math.sqrt(max(0,l1*l1-x*x));p=Vector(pole);p=(p-e*p.dot(e)).normalized();E=A+e*x+p*r;return (E-A).normalized(),(A+e*L-E).normalized()
    def hvat(s,side,h,n):
        """сдвиг от запястья к середине рукоятки в кулаке"""
        return Vector(h).normalized()*RH[0]+Vector(n).normalized()*RH[1]
    def head(s,yaw=0,pitch=0,roll=0,neck=.35):
        for n,k in(('Neck',neck),('Head',1-neck)):
            for ax,a in(((0,0,1),yaw),((1,0,0),pitch),((0,1,0),roll)):s.rot(n,Quaternion(ax,R(a*k)))
    def tors(s,yaw=0,pitch=0,roll=0):
        for n in('Spine','Spine1'):
            for ax,a in(((0,0,1),yaw),((1,0,0),pitch),((0,1,0),roll)):s.rot(n,Quaternion(ax,R(a/2)))
VNIZ=dict(Right=((-.24,.06,-.95),(-.10,-.20,-.97),(-.05,-.14,-1),(1,-.1,0)),Left=((.24,.06,-.95),(.10,-.20,-.97),(.05,-.14,-1),(-1,-.1,0)))
XV=tuple(UG_X[f] for f in FN)
RU=Vector((0,.095,.33));RO=Vector((0,-.31,.951)).normalized()     # середина и ось рукоятки у сканера
def os_skanera():
    """столбцы: оси n,h,c кисти в осях сканера"""
    c=RO;n=Vector((1,0,0));h=n.cross(c);return n,h,c
def poza_ishchet(c):
    c.tors(-14,7,2);c.head(-22,11,4);c.arm('Right',*VNIZ['Right']);c.arm('Left',*VNIZ['Left'])
def derzhit(c,W=(-.12,-.235,.62),h=(.42,-.9,.02),n=(.9,.42,0)):
    u,f=c.ik('Right',W,(-.6,.3,-1));c.arm('Right',u,f,h,n,XV,2)
def v_ruku(c,e,L=None):
    """поставить сканер e в правый кулак"""
    L=L or SM;h,n,k=c.osi('Right');H=c.b('RightHand').head;q=H+c.hvat('Right',h,n);M=c.A.matrix_world;m3=M.to_3x3().normalized()
    K=Matrix((n,h,k)).transposed();N,h0,c0=os_skanera();B=m3@K@Matrix((N,h0,c0));e.rotation_euler=B.to_euler();e.scale=(L*SX,L,L);e.location=M@q-B@(RU*L)
def poza_skaner(c):
    c.tors(-4,0,0);c.head(-12,8,-3);derzhit(c);c.arm('Left',*VNIZ['Left'])
