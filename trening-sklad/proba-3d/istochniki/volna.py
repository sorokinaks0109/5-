s=open('scena.py').read();s=s[:s.index("if __name__")]
exec(s)
cy.samples=8;S.render.resolution_x=1600;S.render.resolution_y=900;os.makedirs('wv',exist_ok=True)
for j in range(44):
    st(5.16);VP['b1'].rotation_euler=(R(28),R(-80-7*math.sin((5.2+j/25)*5)),0)
    S.render.filepath=os.path.abspath('wv/%02d.png'%j);bpy.ops.render.render(write_still=True)
print('ГОТОВО')
