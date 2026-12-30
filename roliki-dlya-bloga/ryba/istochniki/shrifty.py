# шрифт Caveat (свободная лицензия) из соседней папки в вид, который понимает сборщик
from fontTools.ttLib import TTFont
import os
h=os.path.dirname(os.path.abspath(__file__))
for k in('cyrillic','latin'):
    f=TTFont(f'{h}/../../dudl-5-pochemu/istochniki/shrifty/caveat-{k}-700-normal.woff2');f.flavor=None;f.save(f'{h}/caveat-{k}.ttf')
