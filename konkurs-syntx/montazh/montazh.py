import subprocess,os
from PIL import Image,ImageFilter,ImageDraw,ImageFont,ImageEnhance
K='../klipy/'
# (файл, начало, конец, кроп, затемнение_в_начале, затемнение_в_конце)
PL=[("01",0,3.5),("01a",0,4.0),("02",0,4.0),("03_shirokij",0,2.7,"crop=553:983:99:230"),("04",0,5.0),
    ("05",0,4.0),("06",0,5.0),("07",0,4.0,None,None,"white"),("08",0,2.2,None,"white"),("08a",0,4.0,None,None,"black"),("TITLE","Март"),
    ("09",0,4.0,None,"black"),("10",0,4.0,None,None,"black"),("TITLE","Апрель"),("11",0,4.0,None,"black"),("12",0,2.8),("12a",0,4.0),("13",0,5.0),("14",0,5.0),
    ("15",0,4.0),("XF",0.7),("16",0,4.5),("17",0,5.0,None,None,"white"),("19",0,4.0,None,"white"),
    ("20",0,4.5,None,None,"black"),("TITLE","Лето"),("20a",0,4.5,None,"black","black"),("TITLE","Следующая зима"),("21a_cut",0,2.55,None,"black"),("21",0,4.0),("22",0,2.5)]
os.makedirs('seg',exist_ok=True);lst=[];t=0;starts={};xf=None
for i,s in enumerate(PL):
    if s[0]=="XF": xf=s[1];continue
    if s[0]=="TITLE":
        im=Image.new('RGB',(720,1280),(10,18,42));dd=ImageDraw.Draw(im);FT=ImageFont.truetype('shrifty/Neucha.ttf',104)
        w=dd.textlength(s[1],font=FT);dd.text(((720-w)/2,580),s[1],font=FT,fill=(255,250,238))
        im.save(f'seg/t{i}.png');o=f'seg/{i:02d}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','1.6','-i',f'seg/t{i}.png','-vf','fps=24,fade=in:st=0:d=0.4,fade=out:st=1.2:d=0.4,format=yuv420p,setsar=1','-c:v','libx264','-crf','17',o],check=True)
        lst.append(o);t+=1.6;continue
    f,a,b=s[:3];crop=s[3] if len(s)>3 else None;fin=s[4] if len(s)>4 else None;fout=s[5] if len(s)>5 else None
    d=b-a;vf=[]
    if crop: vf.append(crop)
    vf+= ["scale=720:1280:force_original_aspect_ratio=increase","crop=720:1280","fps=24","format=yuv420p"]
    if fin: vf.append(f"fade=in:st=0:d=0.35:color={fin}")
    if fout: vf.append(f"fade=out:st={d-0.35}:d=0.35:color={fout}")
    vf.append('format=yuv420p,setsar=1')
    o=f'seg/{i:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(d),'-i',K+f+'.mp4','-an','-vf',','.join(vf),'-c:v','libx264','-crf','17','-r','24',o],check=True)
    lst.append(o);starts[f]=t;t+=d
    if xf:
        p=lst[-2];pd=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
        m=f'seg/{i:02d}x.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-i',o,'-filter_complex',f'[0][1]xfade=transition=fade:duration={xf}:offset={pd-xf},format=yuv420p,setsar=1','-c:v','libx264','-crf','17','-r','24',m],check=True)
        lst[-2:]=[m];t-=xf;starts[f]-=xf;xf=None
# финальная карточка
os.system(f"ffmpeg -v error -y -sseof -0.05 -i {K}22.mp4 -frames:v 1 seg/last.png")
im=Image.open('seg/last.png').convert('RGB').filter(ImageFilter.GaussianBlur(14))
im=ImageEnhance.Brightness(im).enhance(0.45);d=ImageDraw.Draw(im)
F=ImageFont.truetype('shrifty/Neucha.ttf',104)
for k,line in enumerate(["Вечный","снеговик"]):
    w=d.textlength(line,font=F);d.text(((720-w)/2,400+k*112),line,font=F,fill='white')
lg=Image.open('logo_big.png');lg=lg.resize((440,int(440*lg.height/lg.width)));im.paste(lg,((720-440)//2,720),lg)
im.save('seg/karta.png')
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','3.5','-i','seg/karta.png','-vf','fps=24,fade=in:st=0:d=0.6,format=yuv420p,setsar=1','-c:v','libx264','-crf','17','seg/99.mp4'],check=True)
open('seg/list.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in lst))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg/list.txt','-vf','setpts=N/24/TB,fps=24','-c:v','libx264','-crf','16','seg/all.mp4'],check=True)
def ts(x): return f"0:{int(x//60):02d}:{x%60:05.2f}"
T=[]
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,Inter ExtraBold,64,&H00FFFFFF,&H00FFFFFF,&H00402010,&H80000000,0,0,0,0,100,100,2,0,1,4,2,8,40,40,200,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+''.join(f"Dialogue: 0,{ts(a)},{ts(b)},T,,0,0,0,,{{\\fad(300,300)}}{x}\n" for x,a,b in T)
open('seg/t.ass','w').write(ass)
total=t
subprocess.run(['ffmpeg','-v','error','-y','-i','seg/all.mp4','-i','logo_big.png','-filter_complex',
 f"[1]scale=150:-1,format=rgba,colorchannelmixer=aa=0.85[l];[0][l]overlay=W-w-14:20[b];movie=seg/99.mp4,setpts=PTS-STARTPTS[c];[b][c]concat=n=2:v=1:a=0",
 '-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','../vechnyj_snegovik_chernovik.mp4'],check=True)
import json;json.dump(starts,open('seg/starts.json','w'))
print('total',round(total+3.5,1))
