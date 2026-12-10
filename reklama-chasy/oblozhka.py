from PIL import Image,ImageDraw,ImageFont,ImageFilter
def make(font,out,sizes=(150,104)):
    bg=Image.open("kadry/07_oblozhka.png").convert("RGB").resize((1080,1920))
    # затемнить верх для читаемости
    grad=Image.new("L",(1080,1920),0);g=ImageDraw.Draw(grad)
    for y in range(760): g.line((0,y,1080,y),fill=int(150*(1-y/760)))
    bg.paste(Image.new("RGB",bg.size,(10,10,40)),(0,0),grad)
    lines=[("Ваш ребёнок",sizes[0],(255,255,255)),("в новогодней сказке",sizes[1],(255,214,110))]
    glow=Image.new("RGBA",bg.size,(0,0,0,0));txt=Image.new("RGBA",bg.size,(0,0,0,0))
    dg=ImageDraw.Draw(glow);dt=ImageDraw.Draw(txt);y=120
    for t,s,c in lines:
        F=ImageFont.truetype(font,s);w=dt.textlength(t,font=F);x=(1080-w)/2
        dg.text((x,y),t,font=F,fill=(255,200,90,255),stroke_width=10,stroke_fill=(255,170,60,255))
        dt.text((x,y),t,font=F,fill=c+(255,),stroke_width=3,stroke_fill=(40,20,60,255));y+=int(s*1.15)
    glow=glow.filter(ImageFilter.GaussianBlur(22))
    im=bg.convert("RGBA");im=Image.alpha_composite(im,glow);im=Image.alpha_composite(im,txt)
    im.convert("RGB").save(out,quality=93)
make("shrifty/MarckScript-Regular.ttf","oblozhka_marck.jpg",(150,104))
make("shrifty/Lobster-Regular.ttf","oblozhka_lobster.jpg",(140,96))
