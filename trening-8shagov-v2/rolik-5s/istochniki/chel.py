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
        s.pb=s.A.pose.bones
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
    def osi(s,side):
        """h вдоль ладони к пальцам, c поперёк к указательному, n куда смотрит ладонь"""
        H=s.b(side+'Hand').head;i,p,m=[s.b(side+'Hand%s1'%q).head for q in('Index','Pinky','Middle')]
        h=(m-H).normalized();c=(i-p);c=(c-h*c.dot(h)).normalized();n=c.cross(h) if side=='Right' else h.cross(c);return h,n,c
    def kist(s,side,f,h,n):
        """направить кисть вдоль h ладонью к n; половину поворота берёт предплечье"""
        h=Vector(h).normalized();n=Vector(n);n=(n-h*n.dot(h)).normalized()
        def ugol():
            a,b,_=s.osi(side);s.rot(side+'Hand',a.rotation_difference(h));a,b,_=s.osi(side);b=(b-h*b.dot(h)).normalized();return math.atan2(b.cross(n).dot(h),b.dot(n))
        q=ugol();s.rot(side+'ForeArm',Quaternion(Vector(f).normalized(),q*.6));s.rot(side+'Hand',Quaternion(h,ugol()))
    def pal(s,side,curl,thumb):
        """curl: углы сгиба к ладони (указательный, средний, безымянный, мизинец); thumb: 0 свободно, 1 обхват"""
        h,n,c=s.osi(side);ax=h.cross(n).normalized()
        for fn,a in zip(('Index','Middle','Ring','Pinky'),curl):
            for i,k in((1,.9),(2,1.15),(3,.8)):s.rot(side+'Hand%s%d'%(fn,i),Quaternion(ax,R(a*k)))
        if thumb>0:
            for i,(a,b,d) in((1,(.45,.80,.40)),(2,(.80,.50,.15)),(3,(.95,-.05,-.1))):
                p=s.b(side+'HandThumb%d'%i);o=(p.tail-p.head).normalized() if i<3 else p.matrix.to_3x3().col[1].normalized();t=(h*a+n*b+c*d).normalized();s.rot(side+'HandThumb%d'%i,o.rotation_difference(o.lerp(t,thumb).normalized()))
    def arm(s,side,u,f,h,n,curl=(12,15,18,22),thumb=0):
        s.aim(side+'Arm',u);s.aim(side+'ForeArm',f);s.kist(side,f,h,n);s.pal(side,curl,thumb)
    def ik(s,side,W,pole):
        """направления плеча и предплечья, чтобы запястье пришло в W (оси фигуры)"""
        A=s.b(side+'Arm').head;l1=(s.b(side+'ForeArm').head-A).length;l2=(s.b(side+'Hand').head-s.b(side+'ForeArm').head).length
        d=Vector(W)-A;L=min(d.length,(l1+l2)*.985);e=d.normalized();x=(l1*l1-l2*l2+L*L)/(2*L);r=math.sqrt(max(0,l1*l1-x*x));p=Vector(pole);p=(p-e*p.dot(e)).normalized();E=A+e*x+p*r;return (E-A).normalized(),(A+e*L-E).normalized()
    def hvat(s,side,h,n,off=(.050,.021)):
        """сдвиг от запястья к середине рукоятки в кулаке"""
        return Vector(h).normalized()*off[0]+Vector(n).normalized()*off[1]
    def head(s,yaw=0,pitch=0,roll=0,neck=.35):
        for n,k in(('Neck',neck),('Head',1-neck)):
            for ax,a in(((0,0,1),yaw),((1,0,0),pitch),((0,1,0),roll)):s.rot(n,Quaternion(ax,R(a*k)))
    def tors(s,yaw=0,pitch=0,roll=0):
        for n in('Spine','Spine1'):
            for ax,a in(((0,0,1),yaw),((1,0,0),pitch),((0,1,0),roll)):s.rot(n,Quaternion(ax,R(a/2)))
    def palm(s,side):
        """точка ладони и оси: вдоль пальцев, поперёк (к указательному)"""
        h=s.b(side+'Hand').head;i,p,m=[s.b(side+'Hand%s1'%q).head for q in('Index','Pinky','Middle')];return (h+m)/2*1.0,(m-h).normalized(),(i-p).normalized()
VNIZ=dict(Right=((-.24,.06,-.95),(-.10,-.20,-.97),(-.05,-.14,-1),(1,-.1,0)),Left=((.24,.06,-.95),(.10,-.20,-.97),(.05,-.14,-1),(-1,-.1,0)))
def poza_ishchet(c):
    c.tors(3,2,3);c.head(3,5,9)
    c.arm('Right',(-.80,-.46,.40),(.46,-.36,.80),(.90,-.12,.26),(.1,-.35,-1),(8,8,10,14))
    c.arm('Left',(.34,.02,-.94),(.55,-.80,.16),(.62,-.76,.08),(-.15,.1,1),(14,18,22,26))
def derzhit(c,W=(-.10,-.235,.60),h=(.42,-.9,.12),n=(.9,.42,0)):
    u,f=c.ik('Right',W,(-.6,.3,-1));c.arm('Right',u,f,h,n,(62,68,72,76),1)
def v_ruku(c,e,L):
    """поставить сканер e в правый кулак"""
    h,n,k=c.osi('Right');H=c.b('RightHand').head;q=H+c.hvat('Right',h,n);M=c.A.matrix_world;m3=M.to_3x3().normalized();B=Matrix((m3@n,-(m3@h),m3@k)).transposed();e.rotation_euler=B.to_euler();e.scale=(L,)*3;e.location=M@q-B@(Vector((0,.13,.3))*L)
def poza_skaner(c):
    c.tors(-4,0,0);c.head(-12,8,-3);derzhit(c);c.arm('Left',*VNIZ['Left'])
