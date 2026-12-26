import sys,os
_s=open('scena.py').read()
exec(_s[:_s.index('# ---------- земля и склад')]);exec(_s[_s.index('# ---------- люди'):_s.index('kl,KP=')])
box(0,0,-1,60,60,1,mat('#DCE6F2',.7),bev=0)
def light():
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=lin('#D5E3F7');w.node_tree.nodes['Background'].inputs[1].default_value=.55
    su=bpy.data.lights.new('s','SUN');su.energy=2.6;su.angle=R(8);so=bpy.data.objects.new('s',su);C.objects.link(so);so.rotation_euler=(R(45),R(-10),R(-35))
light()
def glb(p,h=1.8,x=0,y=0,rz=0):
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=p);o=[q for q in bpy.data.objects if q not in b and q.type=='MESH'][0]
    bpy.context.view_layer.objects.active=o;[q.select_set(q==o) for q in bpy.data.objects];bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    z=[v.co.z for v in o.data.vertices];k=h/(max(z)-min(z));o.scale=(k,)*3;o.location=(x,y,-min(z)*k);o.rotation_euler=(0,0,R(rz));return o
cam=bpy.data.cameras.new('c');cam.lens=70;co=bpy.data.objects.new('c',cam);C.objects.link(co);S.camera=co
def look(tg,az,el,d):
    tg=Vector(tg);az,el=R(az),R(el);ps=tg+Vector((math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)))*d;co.location=ps;co.rotation_euler=(tg-ps).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=4;cy.samples=24;S.view_settings.view_transform='Standard'
def shot(f,w,h):S.render.resolution_x=w;S.render.resolution_y=h;S.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True)
