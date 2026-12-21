"""Сцены тренажёра с героем Андреем: nano-banana/edit по опорной картинке img/geroj.png.
Запуск: python3 sceny.py [имя ...]  (без имён — все, которых ещё нет)"""
import os, sys, urllib.request, fal_client
from concurrent.futures import ThreadPoolExecutor
os.environ.setdefault('FAL_KEY', 'proxy-injected')
H = os.path.dirname(os.path.abspath(__file__))
STIL = ("Same flat editorial illustration style as the reference: clean modern vector, soft shading, subtle paper grain, palette of deep navy blue, sky blue, "
        "warm light grey and white with small orange accents. Wide horizontal 4:3 scene with a full background. "
        "Absolutely NO text, NO letters, NO numbers, NO logos anywhere.")
HERO = "The man from the reference image (same face, same hair, same navy work jacket with orange stripes) "
S = {
 'start':  "stands at the receiving gate of a big warehouse holding a ringing phone, looking worried; behind him several delivery trucks wait in a queue and pallets of goods pile up unopened.",
 'ljudi':  "stands frustrated next to four new storekeepers (two women and two men of different ages and faces, wearing grey work uniforms, not like him) who idly wait with crossed arms beside a tall pile of unsigned paper documents; nothing is moving.",
 'vinovat': "angrily points his finger at two storekeepers; the storekeepers look scared and hide papers behind their backs.",
 'w5h1':   "calmly talks with two storekeepers at the receiving area, holding a clipboard and writing notes; small round speech bubbles with simple pictograms (a clock, a map pin, a person) float around.",
 'hrono':  "holds a stopwatch and a clipboard and carefully watches a storekeeper unloading boxes from a truck at the receiving zone.",
 'mnenie': "sits in an office listening to a talkative manager who gestures confidently; nothing on the desk but coffee cups.",
 'ryba':   "and two colleagues stand at a whiteboard covered with sticky notes arranged along a fish skeleton diagram; he points at the fish head.",
 'edo':    "looks disappointed at a big expensive new computer server being installed while a pile of paper documents still lies untouched next to it.",
 'matrica': "places colourful sticky notes onto a large board divided into four squares; one note in the top-left square is highlighted.",
 'plan':   "fills in a big wall planning board with coloured horizontal bars and small avatar magnets, a calendar beside it.",
 'mesyac': "looks thoughtfully at a wall monitor with a simple line chart that went down but stopped above a green target line; he rubs his chin.",
 'ochered': "holds a stopwatch and watches a queue of five different storekeepers (men and women of different ages and faces, in grey work uniforms, clearly not like him) with boxes and papers waiting at a closed door of a quality inspection room.",
 'otchet': "proudly presents a chart to his boss in an office, while through the window the same trucks still wait in a queue at the gate.",
 'standart': "hands a neat bound regulation document to colleagues from other warehouses; floor markings and a clear visual board are visible in the receiving zone.",
 'otkat':  "stands in a messy receiving zone half a year later: the floor markings faded, papers piled up again, trucks waiting again; he looks upset.",
 'final':  "smiles and gives a thumbs up in a tidy warehouse receiving zone; trucks are being unloaded quickly, goods flow smoothly onto shelves.",
}
ref = None
def one(k):
    out = os.path.join(H, 'img', k + '.jpg')
    if os.path.exists(out) and len(sys.argv) == 1: return k, 'есть'
    for _ in range(2):
        try:
            r = fal_client.subscribe('fal-ai/nano-banana/edit', arguments={'prompt': HERO + S[k] + ' ' + STIL, 'image_urls': [ref], 'num_images': 1, 'aspect_ratio': '4:3'})
            urllib.request.urlretrieve(r['images'][0]['url'], out); return k, 'ok'
        except Exception as e: err = str(e)[:200]
    return k, 'ОШИБКА ' + err
ref = fal_client.upload_file(os.path.join(H, 'img', 'geroj.png'))
with ThreadPoolExecutor(6) as ex:
    for k, st in ex.map(one, sys.argv[1:] or list(S)): print(k, st, flush=True)
