import sys,re
s=open('s5/anim.py').read();i=s.index("for f in range(a,z,st):\n    p=")
s=s[:i]+"""S.render.resolution_x=1600;S.render.resolution_y=900;cy.samples=5;S.render.use_border=True;S.render.use_crop_to_border=True
for f in KF:
    go(f/25);M=[c] if SC!='H' else [H1,H2,H3]
    import bpy_extras
    bpy.context.view_layer.update()
    xs=[bpy_extras.object_utils.world_to_camera_view(S,co,q.A.matrix_world@q.b(n).head) for q in M for n in('RightHandMiddle1','LeftHandMiddle1','Head')]
    S.render.border_min_x=max(0,min(v.x for v in xs)-.06);S.render.border_max_x=min(1,max(v.x for v in xs)+.06);S.render.border_min_y=max(0,min(v.y for v in xs)-.09);S.render.border_max_y=min(1,max(v.y for v in xs)+.12)
    S.render.filepath=os.path.abspath('s5/kr/%s%03d.png'%(SC,f));bpy.ops.render.render(write_still=True)
"""
KF=[int(x) for x in sys.argv[2].split(',')];sys.argv=['x',sys.argv[1],'0','1'];exec(s)
