exec(open('sr.py').read());exec(open('kl2.py').read())
bpy.data.objects.remove(bpy.data.objects['Cube'],do_unlink=True) if 'Cube' in bpy.data.objects else 0
S.world.node_tree.nodes['Background'].inputs[0].default_value=lin('#DDE8F8')
o_,_p=man(-1.0,0,-90,BL,None,WH,'pl');o_.scale=(.915,)*3
k=Klad(.0,0,0);A={sg:(rz_(sg*4)@rx(-14)@ry(sg*6),rz_(-sg*20)@rx(-70),np.eye(3)) for sg in(-1,1)}
k.pose(A,(0,8,0));H=k.hand;c=(H[1][0]+H[-1][0])/2;planshet(k.root,(0,c[1]-.10,c[2]+.018),(R(36),0,0))
W=sys.argv[1]
if W=='a':look((-.5,0,.93),-84,7,5.0);cam.lens=62;shot('gl/x0.png',1600,1100)
if W=='b':look((0,0,1.5),-60,2,1.6);shot('gl/x1.png',600,600);look((0,0,1.5),-90,-4,1.6);shot('gl/x3.png',500,600)
