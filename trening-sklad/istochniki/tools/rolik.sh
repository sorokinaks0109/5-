#!/bin/bash
# Ролик из анимации одной командой: покадровая съёмка без потерь + голос + сжатие один раз.
# bash tools/rolik.sh страница.html секунд голос.wav имя kollazh|foto [crf для почты, обычно 31]
#   голос: wav, mp3 или видео с голосом; "-" если без звука
# Результат: media/имя.mp4 (для почты) и media_hq/имя.mp4 (для показа), оба 1600x900
set -e
cd "$(dirname "$0")/.."
P=$1; D=$2; G=$3; N=$4; T=$5; C=${6:-31}; [ -n "$T" ] || { sed -n 2,5p tools/rolik.sh; exit 1; }
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT; mkdir -p media media_hq
for k in 0 1 2 3; do a=$(python3 -c "print(round($D*30*$k/4)/30)"); b=$(python3 -c "print(round($D*30*($k+1)/4)/30)"); node tools/zapis_pokadrovo.cjs "$P" "$W/$k.mkv" "$D" "$a" "$b" & echo "file $W/$k.mkv" >> "$W/l.txt"; done; wait
TUNE=""; [ "$T" = kollazh ] && TUNE="-tune animation"
A="-an"; IN=""; [ "$G" != "-" ] && { IN="-i $G"; A="-map 0:v -map 1:a -af apad -c:a aac -ac 1"; }
sz() { ffmpeg -y -v error -f concat -safe 0 -i "$W/l.txt" $IN $A $3 -vf "scale=1600:900:flags=lanczos,tpad=stop_mode=clone:stop_duration=1" -c:v libx264 -preset slower -profile:v high -pix_fmt yuv420p -crf $1 $TUNE -g 300 -movflags +faststart -t "$D" "$2/$N.mp4"; }
[ "$G" != "-" ] && { L="-b:a 64k"; B="-b:a 96k"; }
sz "$C" media "$L" & sz 24 media_hq "$B" & wait
ls -la "media/$N.mp4" "media_hq/$N.mp4" | awk '{printf "%.1f МБ %s\n",$5/1048576,$9}'
