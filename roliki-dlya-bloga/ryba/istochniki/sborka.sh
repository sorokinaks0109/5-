#!/bin/bash
# Собирает ролик «Кто сжёг рыбу?»: bash sborka.sh рабочая_папка
# Получатся polny.mp4 (1920x1080) и pochta.mp4 (1600x900, до 19 МБ). Проба куска: CHASTI="0 1,1 2" bash sborka.sh папка
set -e
H=$(cd "$(dirname "$0")" && pwd); W=${1:?укажите рабочую папку}; mkdir -p "$W"; W=$(cd "$W" && pwd); cd "$W"
export TMP_R=$(mktemp -d "$W/tmp.XXXX")
IFS=, read -ra C <<< "${CHASTI:-0 24,24 44,44 63,63 86}"
[ -f golos.wav ] || ffmpeg -y -v error -i "$H/golos.mp3" -ar 44100 golos.wav </dev/null
python3 "$H/ryba.py" vremya shtrihi.json
python3 "$H/zvuk.py" golos.wav shtrihi.json zvuk.wav
: > spisok.txt; P=()
for i in "${!C[@]}"; do python3 "$H/ryba.py" video "chast$i.mp4" ${C[$i]} & P+=($!); echo "file chast$i.mp4" >> spisok.txt; done
for p in "${P[@]}"; do wait $p; done
ffmpeg -y -v error -f concat -i spisok.txt -c copy kartinka.mp4 </dev/null
O="-map 0:v -map 1:a -shortest -r 50 -c:v libx264 -profile:v main -bf 0 -refs 2 -g 100 -pix_fmt yuv420p -preset fast -c:a aac -ar 48000 -movflags +faststart"
Z="volume=-2.5dB,alimiter=limit=0.7:level=false"
ffmpeg -y -v error -i kartinka.mp4 -i zvuk.wav $O -af $Z -crf 19.5 -b:a 192k polny.mp4 </dev/null
ffmpeg -y -v error -i kartinka.mp4 -i zvuk.wav $O -af $Z -vf scale=1600:900:flags=lanczos -crf 24 -maxrate 1620k -bufsize 3300k -b:a 128k pochta.mp4 </dev/null
ls -l polny.mp4 pochta.mp4
