cd /tmp/claude-0/s/087486114843/scratchpad/b3d; mkdir -p all
for n in $(seq 0 599); do k=$n; [ $n -ge 186 ] && [ $n -lt 240 ] && k=186; [ $n -ge 312 ] && [ $n -lt 460 ] && k=311; [ $n -ge 537 ] && k=536
f=$(printf %04d $n); s=fr/$(printf %04d $k).png; [ -f $s ] || { echo НЕТ $s; exit 1; }; ln -sf ../$s all/$f.png; done
D=/home/user/5-/trening-sklad/proba-3d; mkdir -p $D
ffmpeg -v error -y -framerate 25 -i all/%04d.png -framerate 25 -i ov/%04d.png -filter_complex "[0][1]overlay=format=auto,format=yuv420p" -c:v libx264 -crf 17 -preset medium -movflags +faststart $D/Проба_3D_Машина_у_ворот.mp4
ffprobe -v error -show_entries stream=width,height,duration -show_entries format=size -of csv $D/*.mp4
