import json,subprocess
st=json.load(open('seg/starts.json'))
G='../golosa/'
# (файл, начало в файле, конец, к какому клипу, сдвиг от начала клипа)
R=[("rasskazchik",0.0,4.85,"01",0.5),("mitya",0,2.7,"03_shirokij",0.0),("rasskazchik",5.25,9.75,"04",0.3),
   ("snegovik",0,2.3,"06",1.5),("rasskazchik",10.2,11.8,"08",0.2),("rasskazchik",12.05,13.85,"09",0.4),
   ("rasskazchik",14.15,18.0,"11",0.3),("rasskazchik",18.25,21.35,"13",0.5),("snegovik",3.35,4.9,"15",1.0),
   ("snegovik",5.95,9.48,"16",0.8),("rasskazchik",21.55,23.7,"20a",0.8),("rasskazchik",24.2,28.9,"22",0.2)]
inp=[];fl=[]
for k,(f,a,b,c,o) in enumerate(R):
    inp+=['-i',G+f+'.mp3'];t=st[c]+o;ms=int(t*1000)
    fl.append(f"[{k+1}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={b-a-0.1}:d=0.1,adelay={ms}|{ms}[v{k}]")
    print(f,c,round(t,2),'->',round(t+b-a,2))
mix=''.join(f'[v{k}]' for k in range(len(R)))+f"amix=inputs={len(R)}:normalize=0,loudnorm=I=-16:TP=-1.5,apad[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','../vechnyj_snegovik_chernovik.mp4']+inp+['-filter_complex',';'.join(fl)+';'+mix,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','../vechnyj_snegovik_s_golosom.mp4'],check=True)
