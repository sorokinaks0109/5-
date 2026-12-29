#!/bin/bash
# Ролики для вшивания в тренинг: VP9 в webm, при том же весе заметно чище H.264. Открывают Chrome, Edge и Яндекс Браузер.
# 1. Кадры: в копии kadry.cjs ролика поставить deviceScaleFactor:1.2 и jpeg quality 96, снять 50 кадров в секунду (выйдет 1920x1080).
# 2. Мастер: собрать из кадров mp4 libx264 -crf 17 -tune animation, звук взять из готового ролика (-c:a copy).
# 3. Сжать этим скриптом. Источник всегда мастер, уже сжатое повторно не жмём.
#   bash szhat.sh pochta мастер.mp4 имя кбит   в ../video     для почты: sistema 360, risk 370, poezd 460, eko 480
#   bash szhat.sh pdca   мастер.mp4 pdca 445   в ../video     объёмный ролик: 1600x900 и 25 кадров, иначе видны кубики
#   bash szhat.sh hd     мастер.mp4 имя        в ../video_hd  лучшее качество, -crf 26
set -e
O=../video; A=72k; F="format=yuv420p"; Q="-b:v ${4:-400}k"
[ "$1" = pdca ] && F="fps=25,scale=1600:900:flags=lanczos,format=yuv420p"
[ "$1" = hd ] && { O=../video_hd; A=160k; Q="-b:v 0 -crf 26"; }
X="-vf $F -c:v libvpx-vp9 $Q -deadline good -row-mt 1 -tile-columns 2 -threads 4 -g 300 -auto-alt-ref 1 -lag-in-frames 25 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
L=$(mktemp -d)
ffmpeg -v error -y -i "$2" $X -cpu-used 4 -pass 1 -passlogfile $L/p -an -f null - </dev/null
ffmpeg -v error -y -i "$2" $X -cpu-used 2 -pass 2 -passlogfile $L/p -c:a libopus -b:a $A "$O/$3.webm" </dev/null
