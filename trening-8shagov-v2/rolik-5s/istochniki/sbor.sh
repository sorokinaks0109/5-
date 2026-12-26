cd /tmp/claude-0/s/087486114843/scratchpad/b3d/s5
N=12801; mkdir -p dv; for i in 0 1 2 3; do node r5.cjs f $((N*i/4)) $((N*(i+1)/4)) 150 & done; wait
ls dv | wc -l; O=/home/user/5-/trening-8shagov-v2/rolik-5s/Ролик_5С_Склад_за_пять_шагов.mp4
ffmpeg -v error -y -framerate 150 -i dv/%05d.jpg -i golos_zv.wav -vf "tmix=frames=3:weights='1 1 1',select='not(mod(n-2\,3))',setpts=N/50/TB,format=yuv420p" -r 50 -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -t 85.3 -movflags +faststart $O
ffprobe -v error -show_entries format=duration,size -of csv $O; echo СОБРАНО
