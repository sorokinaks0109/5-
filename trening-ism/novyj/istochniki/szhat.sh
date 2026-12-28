#!/bin/bash
# Лёгкие ролики для вшивания в тренинг, по разделу «Как сжать ролики без потери качества»
# из trening-krd-svet/Инструкция_как_собрать_тренинг.md: H.264, veryslow, tune animation, звук моно 64.
# Размер 1600x900 оставлен: здесь ролики идут на весь экран, а не в рамке.
# Источник всегда полный ролик, уже сжатый mp4 повторно не жмём.
# bash szhat.sh имя исходник.mp4 crf папка
set -e
ffmpeg -v error -y -i "$2" -c:v libx264 -preset veryslow -tune animation -profile:v high -crf "$3" -g 300 -threads 2 -pix_fmt yuv420p -c:a aac -b:a 64k -ac 1 -movflags +faststart "$4/$1.mp4" </dev/null
