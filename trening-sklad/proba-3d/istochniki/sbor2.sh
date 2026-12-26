cd /tmp/claude-0/s/087486114843/scratchpad/b3d; mkdir -p all2 ov2
python3 - <<'P'
import os
S=[(0,0,130),(6.96,130,187),(10.5,240,312),(22.6,460,537)]
for n in range(800):
    v=n/25;q=[s for s in S if v>=s[0]-1e-6][-1];k=min(q[2]-1,q[1]+round((v-q[0])*25))
    f='fr/%04d.png'%k
    if 130<=n<174:f='wv/%02d.png'%(n-130)
    assert os.path.exists(f),f
    l='all2/%04d.png'%n
    if os.path.lexists(l):os.remove(l)
    os.symlink('../'+f,l)
P
for r in "0 270" "270 535" "535 800"; do node ov2.cjs $r & done; wait
D=/home/user/5-/trening-sklad/proba-3d
ffmpeg -v error -y -framerate 25 -i all2/%04d.png -framerate 25 -i ov2/%04d.png -i ../asr/c.wav -filter_complex "[0][1]overlay=format=auto,format=yuv420p[v];[2]afade=t=out:st=29.3:d=0.08,apad=whole_dur=32[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -t 32 -movflags +faststart $D/Машина_у_ворот_с_озвучкой.mp4
ffprobe -v error -show_entries format=duration,size -of csv $D/Машина_у_ворот_с_озвучкой.mp4
