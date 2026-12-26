ZC=1.505
import numpy as np,bmesh
from mathutils import Matrix
def klad2(debug=False):
    o=glb('/home/user/5-/trening-8shagov-v2/istochniki/modeli/kladovshchik.glb');bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    mt=o.data.materials[0];base=o.data.copy()
    def half(yaw,roll,d,good,keep,name,sh=0):
        y,r=R(yaw),R(roll);n=Vector((math.cos(y)*math.cos(r),math.sin(y)*math.cos(r),math.sin(r)))
        if n.dot(Vector(good))-d<0:n=-n;d=-d
        d+=sh
        bm=bmesh.new();bm.from_mesh(base);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004)
        lo,hi=keep
        for co_,no in(((0,0,hi),(0,0,1)),((0,0,lo),(0,0,-1)),(n*d,-n)):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co_,plane_no=no,clear_outer=True)
        # отрезаем всё, что не связано с нужной половиной
        g=bmesh.ops.duplicate(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:]);nv=[q for q in g['geom'] if isinstance(q,bmesh.types.BMVert)];nf=[q for q in g['geom'] if isinstance(q,bmesh.types.BMFace)]
        for v in nv:v.co=v.co-2*(v.co.dot(n)-d)*n
        bmesh.ops.reverse_faces(bm,faces=nf);sm=[v for v in bm.verts if abs(v.co.dot(n)-d)<.004];bmesh.ops.remove_doubles(bm,verts=sm,dist=.004)
        # в свою систему: плоскость x=0, лицом к -y
        up=Vector((0,0,1));up=(up-up.dot(n)*n).normalized();fw=n.cross(up)
        if fw.y>0:fw=-fw
        X=up.cross(fw) ;X=-X if X.x<0 else X
        M=Matrix((X,-fw,up));c=n*d
        for v in bm.verts:v.co=M@(v.co-c)
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();me.materials.append(mt)
        for p in me.polygons:p.use_smooth=True
        q=bpy.data.objects.new(name,me);C.objects.link(q);return q
    b=half(-19,0,None or .004,(.38,-.06,.7),(-.1,1.475),'telo',.014);h=half(13.2,8,.2177,(.2,-.1,1.66),(1.462,2),'golova')
    bpy.data.objects.remove(o);return b,h
def ss(a,b,x):u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def rx(a):return np.array(Matrix.Rotation(R(a),3,'X'))
def ry(a):return np.array(Matrix.Rotation(R(a),3,'Y'))
def rz_(a):return np.array(Matrix.Rotation(R(a),3,'Z'))
class Klad:
    def __init__(s,x=0,y=0,rz=0):
        s.root=emp(x,y,0);s.root.rotation_euler=(0,0,R(rz));s.b,s.h=klad2()
        # каска: убираем отпечатки пальцев
        wm=mat('#EEF2F7',.45);s.h.data.materials.append(wm);me=s.h.data;mv=set()
        for v in me.vertices:
            x_,y_,z_=v.co
            if z_>1.565 and y_>.03:
                B=np.interp(z_,[1.56,1.6,1.66,1.72,1.76,1.8],[.158,.150,.138,.112,.08,.03]);A=np.interp(z_,[1.56,1.6,1.66,1.72,1.76,1.8],[.150,.14,.128,.108,.08,.03]);k=(x_/A)**2+(y_/B)**2
                if k>1:v.co.x/=k**.5;v.co.y/=k**.5;mv.add(v.index)
        im=[i for i in bpy.data.images if i.size[0]>0][0];px=np.array(im.pixels[:]).reshape(im.size[1],im.size[0],-1);uv=me.uv_layers.active.data
        bme=s.b.data;bu=bme.uv_layers.active.data;kd=[]
        for p in bme.polygons:
            if p.center.z<1.40:continue
            u=np.mean([bu[l].uv[:] for l in p.loop_indices],0);q_=px[int(u[1]%1*im.size[1])%im.size[1],int(u[0]%1*im.size[0])%im.size[0],:3]
            if p.center.y<.05 and p.center.z>1.425 and q_[0]>q_[2] and (q_[0]-q_[2])/max(q_[0],.01)<.52:kd.append(p.index)
        bm=bmesh.new();bm.from_mesh(bme);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.faces[i] for i in kd],context='FACES');bm.to_mesh(bme);bm.free();print('тело: убрано',len(kd))
        dl=[]
        for p in me.polygons:
            u=np.mean([uv[l].uv[:] for l in p.loop_indices],0);c_=px[int(u[1]%1*im.size[1])%im.size[1],int(u[0]%1*im.size[0])%im.size[0],:3]
            if (p.center.z<1.545 and c_[0]>c_[2]*2.6 and c_[0]-c_[1]>.17):dl.append(p.index)
            if any(i in mv for i in p.vertices) or (p.center.y>.05 and p.center.z>1.64) or (c_.min()>.55 and c_.max()-c_.min()<.13 and p.center.z>1.57):p.material_index=1
        nb={}
        for e in me.edges:a,b=e.vertices;nb.setdefault(a,[]).append(b);nb.setdefault(b,[]).append(a)
        zone=[v.index for v in me.vertices if v.co.y>.06 and v.co.z>1.61]
        for _ in range(14):
            nw={i:sum((me.vertices[j].co for j in nb[i]),Vector())/len(nb[i]) for i in zone if i in nb}
            for i,c_ in nw.items():me.vertices[i].co=me.vertices[i].co.lerp(c_,.6)
        bm=bmesh.new();bm.from_mesh(me);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.faces[i] for i in dl],context='FACES')
        bm.verts.ensure_lookup_table();seen={};
        for v in bm.verts:
            if v in seen:continue
            st=[v];seen[v]=v.index;c=[v]
            while st:
                for e in st.pop().link_edges:
                    for b in e.verts:
                        if b not in seen:seen[b]=1;st.append(b);c.append(b)
            if len(c)<200:bmesh.ops.delete(bm,geom=c,context='VERTS') if 0 else [setattr(q,'tag',True) for q in c]
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.tag],context='VERTS');bm.to_mesh(me);bm.free();print('голова: убрано',len(dl))
        SKN=mat('#D9A78C',.6);cyl(0,.012,1.475,.062,.15,SKN,s.root,'z',.01,40)
        for q in(s.b,s.h):
            q.parent=s.root;m=q.modifiers.new('s','SUBSURF');m.levels=m.render_levels=1
        s.P=np.array([v.co[:] for v in s.b.data.vertices]);s.Hd=np.array([v.co[:] for v in s.h.data.vertices])
        P=s.P;s.W={}
        for sg in(-1,1):
            x_=P[:,0]*sg;z_=P[:,2];th=.195+np.clip(1.2-z_,0,.2)*.2
            arm=np.where(z_<1.2,(x_>th)*1.,ss(.145,.245,x_));arm[z_<.62]=0;arm=np.where(z_<.99,s.kist(sg),arm)
            S_=np.array([.195*sg,.03,1.35]);E_=np.array([.285*sg,.02,1.12]);H_=np.array([.335*sg,-.005,.915])
            fo=arm*ss(-.055,.055,(P-E_)@((H_-E_)/np.linalg.norm(H_-E_)));ha=arm*ss(-.02,.03,(P-H_)@((H_-E_)/np.linalg.norm(H_-E_)))
            leg=(1-arm)*ss(.86,.74,z_)*(x_>0) if 0 else (1-arm)*(1-ss(.70,.86,z_))*(x_>0);kn=leg*(1-ss(.40,.52,z_))
            s.W[sg]=(arm,fo,ha,leg,kn,S_,E_,H_)
    def kist(s,sg):
        me=s.b.data;ad={}
        for e in me.edges:
            a,b=e.vertices
            if s.P[a,2]<1.0 and s.P[b,2]<1.0:ad.setdefault(a,[]).append(b);ad.setdefault(b,[]).append(a)
        z=np.where((s.P[:,2]<1.0)&(s.P[:,2]>.6),s.P[:,0]*sg,-9);st=[int(z.argmax())];seen=set(st)
        while st:
            for b in ad.get(st.pop(),[]):
                if b not in seen:seen.add(b);st.append(b)
        w=np.zeros(len(s.P));w[list(seen)]=1;print('кисть',sg,len(seen));return w
    def pose(s,a={},hd=(0,0,0),l={}):
        """a[±1]=(плечо 3x3, локоть 3x3, кисть 3x3); l[±1]=(бедро°, колено°)"""
        Q=s.P.copy();s.hand={}
        for sg in(-1,1):
            arm,fo,ha,leg,kn,S_,E_,H_=s.W[sg];Rs,Re,Rh=a.get(sg,(np.eye(3),)*3)
            p1=(s.P-S_)@Rs.T+S_;E1=(E_-S_)@Rs.T+S_;p2=(s.P-E_)@(Re@Rs).T+E1;H1=(H_-E_)@(Re@Rs).T+E1;p3=(s.P-H_)@(Rh@Re@Rs).T+H1;s.hand[sg]=(H1,Rh@Re@Rs)
            q=p1+(p2-p1)*fo[:,None];q=q+(p3-q)*ha[:,None];Q+= (q-s.P)*arm[:,None]
            hp,kn_=l.get(sg,(0,0));C0=np.array([.11*sg,.03,.84]);K0=np.array([.12*sg,.02,.46]);R1=rx(hp);g=(s.P-C0)@R1.T+C0;K1=(K0-C0)@R1.T+C0;g2=(s.P-K0)@(rx(kn_)@R1).T+K1
            q=g+(g2-g)*kn[:,None];Q+=(q-s.P)*leg[:,None]
        s.b.data.vertices.foreach_set('co',Q.ravel());s.b.data.update()
        N0=np.array([0,.02,1.47]);M=rz_(hd[0])@rx(hd[1])@ry(hd[2]);G=(s.Hd-N0)@M.T+N0;lo=(1-ss(1.45,1.50,s.Hd[:,2]))[:,None];s.h.data.vertices.foreach_set('co',(G*(1-lo)+s.Hd*lo).ravel());s.h.data.update()
def planshet(par,c,ax):
    t=emp(*c,par);t.rotation_euler=ax;box(0,0,-.01,.34,.23,.018,DB,t,.008);box(0,0,.009,.305,.195,.004,SNOW,t,0)
    for i,(w,m) in enumerate(((.2,BL),(.16,GR),(.18,GR),(.12,GR))):b_=box(-.01-(.2-w)/2,.062-i*.035,.013,w,.014 if i else .024,.002,m,t,0)
    cyl(.095,-.062,.014,.017,.002,OR,t,'z',0,24);return t
