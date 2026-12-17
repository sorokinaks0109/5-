"""Наклейки для нового ролика «8 шагов» (в стиле картинок курса).
Запуск в сессии, где fal.ai доступен через прокси:
    python3 naklejki.py            # все, кроме готовых
    python3 naklejki.py lupa stamp # только указанные (перегенерировать)
nano-banana рисует предмет, birefnet убирает фон -> <имя>.png с прозрачностью, до 640 px.
"""
import io, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
os.environ.setdefault("FAL_KEY", "proxy-injected")
import fal_client
from PIL import Image
import sys as _s; _s.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rolik")); from obvodka import obvodka

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "st")
STYLE = ("Flat editorial vector illustration of a single object as a sticker, clean modern style with soft shading and subtle paper grain, "
         "limited palette of deep navy blue (#0B3D7A), bright sky blue (#0094D9), warm light grey and white, with small accents of warm orange (#E07A2E). "
         "Centered on a plain pure white background. No outline and no border around the object, no shadow on the ground. "
         "The whole object fits inside the frame with wide empty margin on every side. "
         "Absolutely no text, no letters, no numbers, no logos, no writing on any paper.")
ITEMS = {
    "zayavki":  "a tall messy stack of paper forms and folders, some sheets sticking out",
    "zayavka":  "a single paper form sheet with a few blank lines and a paper clip",
    "papki":    "a neat row of office binders and folders",
    "gruzovik": "a delivery truck standing and waiting, with a small hourglass next to it",
    "telefon":  "a classic desk telephone ringing, the handset jumping above it",
    "chasy":    "a classic alarm clock ringing",
    "planshet": "a clipboard with a blank checklist paper and a pen",
    "lupa":     "a large magnifying glass",
    "mishen":   "a round target with an arrow stuck exactly in the bullseye",
    "lampa":    "a glowing light bulb",
    "stikery":  "a bunch of colourful blank sticky notes, yellow, orange, light blue and pink, slightly fanned out",
    "vesy":     "a classic balance scale with two pans",
    "kalendar": "a desk calendar planner with an empty grid, a few days marked with coloured squares, and a pen",
    "standart": "an official document sheet with a round blue seal and a ribbon",
    "noutbuk":  "an open laptop with a screen showing a grid of colourful blank document cards",
    "samolet":  "a white paper airplane flying, with a small motion trail",
    "filialy":  "a small office building with many windows and a flat roof",
    "kubok":    "a shiny gold trophy cup with a blue ribbon",
    "ogon":     "a small bright orange fire flame",
    "ognetush": "a red fire extinguisher",
    "rostok":   "a small green plant pulled out of the soil with long visible roots",
}

def obrezan(im, porog=0.02):
    """True, если непрозрачные пиксели лежат на краю кадра длиннее porog от стороны."""
    a = im.getchannel("A").point(lambda v: 255 if v > 128 else 0)
    w, h = im.size
    for box, n in (((0, 0, 1, h), h), ((w - 1, 0, w, h), h), ((0, 0, w, 1), w), ((0, h - 1, w, h), w)):
        if sum(a.crop(box).histogram()[255:]) > porog * n:
            return True
    return False

def one(name):
    out = os.path.join(H, name + ".png")
    if os.path.exists(out) and len(sys.argv) == 1:
        return name, "уже есть"
    last = ""
    for _ in range(3):   # до трёх попыток, если предмет обрезан краем или сервис ошибся
        try:
            r = fal_client.subscribe("fal-ai/nano-banana", arguments={"prompt": STYLE + " Object: " + ITEMS[name] + ".", "num_images": 1})
            r2 = fal_client.subscribe("fal-ai/birefnet", arguments={"image_url": r["images"][0]["url"]})
            im = Image.open(io.BytesIO(urllib.request.urlopen(r2["image"]["url"]).read())).convert("RGBA")
            if obrezan(im):   # предмет упёрся в край кадра: обводка вышла бы со срезом
                last = "предмет касается края картинки"
                continue
            im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 16 else 0).getbbox())
            im.thumbnail((640, 640), Image.LANCZOS)
            im.save(out, optimize=True)
            obvodka(out)   # ровная белая обводка
            return name, f"ok {os.path.getsize(out)//1024} КБ"
        except Exception as e:
            last = str(e)[:200]
    return name, "ОШИБКА " + last

names = sys.argv[1:] or list(ITEMS)
with ThreadPoolExecutor(5) as ex:
    for n, s in ex.map(one, names):
        print(n, s, flush=True)
