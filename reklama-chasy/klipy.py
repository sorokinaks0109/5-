import os,sys,urllib.request,fal_client,concurrent.futures as cf
os.environ.setdefault("FAL_KEY","proxy-injected")
T=(" ONE continuous shot, no cuts, no scene change. High-quality 3D animated film, smooth natural motion. "
   "All characters keep exactly the same faces, outfits, sizes and proportions as in the image. The girl does not wear glasses. No text appears.")
P={
"02":"Gentle snowfall. The girl smiles, shifts her weight, takes her hands out of her pockets and waves happily at the camera, then giggles. Her scarf and pompom sway slightly. Camera slowly pushes in.",
"03":"The fox cub looks at the open glowing book with delight. The portrait of the girl on the page comes alive: she blinks, smiles wider and looks up at the fox. Golden sparkles swirl gently over the pages. The fox's ears twitch. Camera slowly pushes in toward the page.",
"04":"A glowing whirlwind of snowflakes and golden sparkles spins around the girl as she slowly floats down and lands softly on the snow next to the open book, arms open, laughing. The fox cub watches her and wags its tail. Camera almost static.",
"05":"The girl looks up at the big dark clock, puzzled, taps her chin with a finger and tilts her head. Ded Moroz looks at the clock and strokes his beard thoughtfully. The fox cub looks up at the girl. The clock stays dark and its hands do not move. Light snowfall, camera static.",
"06":"The girl presses her palm to the clock face; warm golden light spreads from her hand across the whole clock, the clock begins to glow brighter and brighter and golden sparkles burst out. The girl smiles in wonder, Ded Moroz smiles, the fox cub opens its mouth in joy. Camera static, then very slow push in.",
"07":"Ded Moroz and the girl hug warmly and sway gently, the fox cub hugs the girl and wags its tail, the little red dragon flaps its wings above them and does a happy loop, fireworks burst in the sky. Camera static, very slow push in.",
}
def odin(k):
    out=f"klipy/{k}.mp4"
    if os.path.exists(out): return k+" есть"
    src=f"kadry/{k}.png" if k!="02" else "kadry/02_geroinya_a.png"
    r=fal_client.subscribe("kling/v4/image-to-video",arguments={"prompt":P[k]+T,
        "start_image_url":fal_client.upload_file(src),"duration":5,"resolution":"720p"})
    urllib.request.urlretrieve(r["video"]["url"],out); return k+" ok"
with cf.ThreadPoolExecutor(3) as ex:
    for f in cf.as_completed([ex.submit(odin,k) for k in (sys.argv[1:] or P)]):
        try: print(f.result(),flush=True)
        except Exception as e: print("ОШИБКА",e,flush=True)
