#!/bin/bash
# рисунки новых практик: svg -> webp
cd "$(dirname "$0")/.." && NODE_PATH=$(npm root -g) node tools/risunki_praktika.cjs "$@" && python3 -c "
import glob,os
from PIL import Image
for f in glob.glob('img/k_*.png'): Image.open(f).save(f[:-3]+'webp',quality=90,method=6); os.remove(f)"
