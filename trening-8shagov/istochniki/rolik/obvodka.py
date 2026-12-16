"""Ровная белая обводка наклеек: контур предмета расширяется на R px и заливается белым.
    python3 obvodka.py a.png b.png ...   (перезаписывает файлы)
birefnet при удалении фона местами съедает белый контур нейросети, отсюда обрывы.
"""
import sys
from PIL import Image, ImageFilter, ImageDraw

R = 11  # толщина обводки, px (на картинке до 640 px)

def obvodka(path):
    im = Image.open(path).convert("RGBA")
    pad = R + 6
    big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    big.paste(im, (pad, pad))
    a = big.getchannel("A").point(lambda v: 255 if v > 90 else 0)
    a = a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))      # закрыть мелкие щели
    m = a.filter(ImageFilter.MaxFilter(2 * R + 1))
    m = m.filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.GaussianBlur(1))
    # залить замкнутые дырки (например, стекло лупы): всё, что не достижимо снаружи, становится белым
    f = m.copy(); ImageDraw.floodfill(f, (0, 0), 128)
    m = f.point(lambda v: 0 if v == 128 else 255)
    white = Image.new("RGBA", big.size, (255, 255, 255, 0)); white.putalpha(m)
    # внутри предмета: убрать полупрозрачные «дыры», подложив белый
    out = Image.alpha_composite(white, big)
    out = out.crop(out.getchannel("A").getbbox())
    out.thumbnail((640, 640), Image.LANCZOS)
    out.save(path, optimize=True)

if __name__ == "__main__":
    for p in sys.argv[1:]:
        obvodka(p); print("ok", p)
