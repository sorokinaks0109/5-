# из картинки lodka.webp: пустая лодка и отдельные вещи, которые падают в воду
from PIL import Image,ImageDraw,ImageChops
im=Image.open('../art/lodka.webp').convert('RGBA');o=lambda p:[(x+170,y+130) for x,y in p]
def mask(p):
    m=Image.new('L',(im.width*2,im.height*2),0);ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in o(p)],fill=255);return m.resize(im.size,Image.LANCZOS)
e=im.copy();e.putalpha(ImageChops.subtract(im.getchannel('A'),mask([(468,570),(540,455),(968,455),(985,528),(1064,530),(1064,642),(1000,648),(900,655),(700,658),(560,657),(468,653)])));e.save('../art/lodka_pustaya.webp',quality=92)
for n,p in {'tyuk':[(655,492),(664,478),(700,470),(950,473),(966,488),(961,515),(966,540),(958,562),(800,563),(664,568),(655,550),(661,520)],'kuvshin_zh':[(495,570),(578,570),(578,586),(594,608),(589,640),(580,657),(492,657),(478,630),(476,606),(495,587)],'kuvshin_or':[(607,570),(664,570),(664,588),(690,606),(706,625),(702,657),(604,657),(590,625),(594,602),(607,588)]}.items():
    q=im.copy();q.putalpha(ImageChops.multiply(im.getchannel('A'),mask(p)));q=q.crop(q.getbbox());q.save(f'../art/{n}.webp',quality=92);print(n,q.size)
