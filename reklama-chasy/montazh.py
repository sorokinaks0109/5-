import subprocess,sys
VK=len(sys.argv)>1 and sys.argv[1]=="vk"
# фото от мамы: неподвижный кадр с медленным приближением
subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-loop","1","-t","2.7","-i","kadry/01_foto_a.png","-vf",
 "scale=1440:2560,zoompan=z='1+0.0009*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=30,format=yuv420p",
 "-c:v","libx264","-crf","18","klipy/01.mp4"],check=True)
# финальная карточка: размытый кадр объятий
from PIL import Image,ImageFilter,ImageEnhance,ImageDraw,ImageFont
subprocess.run(["ffmpeg","-v","error","-y","-ss","3.9","-i","klipy/07.mp4","-frames:v","1","klipy/07_kadr.png"],check=True)
im=Image.open("klipy/07_kadr.png").convert("RGB").resize((720,1280)).filter(ImageFilter.GaussianBlur(16));im=ImageEnhance.Brightness(im).enhance(0.5)
d=ImageDraw.Draw(im);F=ImageFont.truetype("shrifty/YesevaOne-Regular.ttf",62);F2=ImageFont.truetype("shrifty/YesevaOne-Regular.ttf",46)
y=380
for txt,fnt,col in [("Мультфильм,",F,"white"),("где главный герой",F,"white"),("ваш ребёнок",F,(255,216,112)),("",F,"white"),("Пришлите фото",F2,"white"),("и напишите «сказка»",F2,"white")]+([("в сообщения",F2,"white"),("сообщества",F2,"white")] if VK else [("в директ",F2,"white")]):
    w=d.textlength(txt,font=fnt);d.text(((720-w)/2,y),txt,font=fnt,fill=col,stroke_width=3,stroke_fill=(20,10,40));y+=fnt.size+22
im.save("klipy/karta.png")
subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-loop","1","-t","3.2","-i","klipy/karta.png","-vf","format=yuv420p","-c:v","libx264","-crf","18","klipy/08.mp4"],check=True)
K=["01","02","03","04","05","06","07","08"]
D=[2.6,3.2,3.4,3.2,2.6,3.0,3.8,3.2]; S=[0,0.2,0.4,0.6,0.8,0.6,0.3,0]; X=0.4
TR=["fadewhite","fade","fade","fade","fade","fade","fade"]
tot=sum(D)-X*(len(D)-1)
ins=[];f=[]
for i,(d,s) in enumerate(zip(D,S)):
    ins+=["-i",f"klipy/{K[i]}.mp4"]
    f.append(f"[{i}:v]trim={s}:{s+d},setpts=PTS-STARTPTS,fps=30,scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1,format=yuv420p[v{i}]")
cur="v0";t=0
for i in range(1,len(D)):
    t+=D[i-1]-X
    f.append(f"[{cur}][v{i}]xfade=transition={TR[i-1]}:duration={X}:offset={t:.2f}[x{i}]");cur=f"x{i}"
st=[0]
for d in D[:-1]: st.append(st[-1]+d-X)
def ts(x): return f"0:{int(x//60):02d}:{x%60:05.2f}"
Y="{\\c&H0070D8FF&}"
ev=[(0.2,st[1]+0.1,"T","Пришлите фото\\Nвашего ребёнка"),
    (st[1]+0.3,st[2]+0.1,"T","и он станет героем\\N"+Y+"новогодней сказки"),
    (st[2]+0.3,st[4]+0.1,"T","Волшебная книга\\Nоживит его портрет"),
    (st[4]+0.3,st[6]+0.1,"V","Вместе с Дедом Морозом\\Nон спасёт "+Y+"Новый год")]
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,Yeseva One,58,&H00FFFFFF,&H00FFFFFF,&H20140A28,&H80000000,0,0,0,0,100,100,1,0,1,5,4,2,30,30,230,1
Style: V,Yeseva One,58,&H00FFFFFF,&H00FFFFFF,&H20140A28,&H80000000,0,0,0,0,100,100,1,0,1,5,4,8,30,30,150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+"\n".join(f"Dialogue: 0,{ts(a)},{ts(b)},{sty},,0,0,0,,{{\\fad(300,250)}}{x}" for a,b,sty,x in ev)+"\n"
open("tekst.ass","w",encoding="utf-8").write(ass)
fc=";".join(f)+f";[{cur}]fade=t=out:st={tot-0.5:.2f}:d=0.5,ass=tekst.ass:fontsdir=shrifty[v]"
subprocess.run(["ffmpeg","-v","error","-y"]+ins+["-f","lavfi","-t",f"{tot:.2f}","-i","anullsrc=r=48000:cl=stereo",
  "-filter_complex",fc,"-map","[v]","-map",f"{len(D)}:a","-c:v","libx264","-profile:v","high","-pix_fmt","yuv420p","-crf","19",
  "-c:a","aac","-shortest","-movflags","+faststart",("rils_chasy_reklama_vk.mp4" if VK else "rils_chasy_reklama.mp4")],check=True)
print(round(tot,2),[round(x,1) for x in st])
