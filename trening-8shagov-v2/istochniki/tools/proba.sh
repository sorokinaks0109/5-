#!/bin/bash
# сборка пробы: упражнения -> снимки «до/после» -> итоговый файл
cd "$(dirname "$0")/.." && python3 -B make_deck.py proba >/dev/null && NODE_PATH=$(npm root -g) node tools/sceny.cjs && python3 -c "
import glob,os
from PIL import Image
for f in glob.glob('img/k_scena*.png'): Image.open(f).convert('RGB').save(f[:-3]+'webp',quality=88,method=6); os.remove(f)" && python3 -B make_deck.py proba
