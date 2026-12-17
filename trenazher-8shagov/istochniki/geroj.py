"""Герой тренажёра: сначала опорная картинка персонажа, потом сцены с ним же (nano-banana/edit по образцу)."""
import os, sys, json, urllib.request, fal_client
os.environ.setdefault('FAL_KEY', 'proxy-injected')
H = os.path.dirname(os.path.abspath(__file__))
STIL = ("Flat editorial illustration, clean modern vector style with soft shading and subtle paper grain, limited palette of deep navy blue (#0B3D7A), "
        "bright sky blue (#0094D9), warm light grey and white, small accents of warm orange (#E07A2E). Calm, professional, friendly. "
        "Absolutely NO text, NO letters, NO numbers, NO logos anywhere in the image.")
GEROJ = ("Andrey, a shift supervisor of a large Russian supply warehouse, about 35 years old, short dark brown hair, light stubble, friendly face, "
         "wearing a navy blue work jacket with orange reflective stripes over a light blue shirt, a badge on the chest")
r = fal_client.subscribe('fal-ai/nano-banana', arguments={'prompt': f"Character reference sheet style, single full-body character standing, front three-quarter view, on a plain white background: {GEROJ}. {STIL}", 'num_images': 1})
urllib.request.urlretrieve(r['images'][0]['url'], os.path.join(H, 'img', 'geroj.png'))
print('ok')
