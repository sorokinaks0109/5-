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
    def arm(s,side,u,f,h,tw=(0,0,0),curl=20,thumb=10):
        s.aim(side+'Arm',u,tw[0]);s.aim(side+'ForeArm',f,tw[1]);s.aim(side+'Hand',h,tw[2]);sg=1 if side=='Left' else -1
        for i in(1,2,3):
            for fn in('Index','Middle','Ring','Pinky'):
                ax=(s.b(side+'HandIndex1').head-s.b(side+'HandPinky1').head).normalized();c=curl if not isinstance(curl,dict) else curl[fn];s.rot(side+'Hand%s%d'%(fn,i),Quaternion(ax,R(sg*c)))
            ax=(s.b(side+'HandIndex1').head-s.b(side+'HandPinky1').head).normalized();s.rot(side+'HandThumb%d'%i,Quaternion(ax,R(sg*thumb)))
    def head(s,yaw=0,pitch=0,roll=0,neck=.35):
        for n,k in(('Neck',neck),('Head',1-neck)):
            for ax,a in(((0,0,1),yaw),((1,0,0),pitch),((0,1,0),roll)):s.rot(n,Quaternion(ax,R(a*k)))
    def tors(s,yaw=0,pitch=0,roll=0):
        for n in('Spine','Spine1'):
            for ax,a in(((0,0,1),yaw),((1,0,0),pitch),((0,1,0),roll)):s.rot(n,Quaternion(ax,R(a/2)))
    def palm(s,side):
        """точка ладони и оси: вдоль пальцев, поперёк (к указательному)"""
        h=s.b(side+'Hand').head;i,p,m=[s.b(side+'Hand%s1'%q).head for q in('Index','Pinky','Middle')];return (h+m)/2*1.0,(m-h).normalized(),(i-p).normalized()
def poza_ishchet(c):
    c.tors(3,2,3);c.head(3,5,9)
    c.arm('Right',(-.8,-.25,.45),(.62,-.05,.9),(.75,.0,.45),(0,0,0),18,0)
    c.arm('Left',(.5,-.15,-.85),(.62,-.7,.12),(.7,-.6,.2),(0,70,40),10,-5)
def poza_skaner(c):
    c.tors(-4,0,0);c.head(-12,8,-3)
    c.arm('Right',(-.35,-.1,-.93),(.22,-.92,.22),(.1,-.95,.15),(0,0,20),45,14)
    c.arm('Left',(.3,.05,-.95),(.12,-.2,-.97),(.05,-.2,-.97),(0,0,0),18,5)
