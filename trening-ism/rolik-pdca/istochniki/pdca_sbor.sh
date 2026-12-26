cd /tmp/claude-0/s/087486114843/scratchpad/b3d; mkdir -p pa
for r in "0 420" "420 840" "840 1260" "1260 1675"; do node pv.cjs f $r & done; wait
ls pa | wc -l; D=/home/user/5-/trening-ism/rolik-pdca
ffmpeg -v error -y -framerate 25 -i pa/%04d.jpg -i golos.wav -vf format=yuv420p -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -t 67 -movflags +faststart $D/Ролик_Цикл_PDCA.mp4; ffprobe -v error -show_entries format=duration,size -of csv $D/Ролик_Цикл_PDCA.mp4
