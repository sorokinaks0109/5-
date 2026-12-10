import json,subprocess,concurrent.futures as cf
G="kadry/02_geroinya_a.png"
ST=("Vertical 9:16 frame from a high-quality 3D animated feature film, same rendering style, lighting and world as the reference scene. "
    "IMPORTANT: the only child in the frame is the girl from IMAGE 1 (brown eyes, light-brown hair in a messy ponytail under a light-blue knitted hat with white pompom, NO glasses, "
    "cream-white puffy jacket with fur hood, light-blue snowflake scarf, light-blue jeans, cream-white fur boots). Do NOT use the blonde girl with glasses from the references, replace her with the girl from image 1. "
    "Fox cub and Ded Moroz must look exactly like in the references. No text, no letters, no logos. ")
S={
"03":(ST+"Scene: the fox cub holds a big open glowing golden magic book with both paws and looks at the page with delight; on the right page there is a glowing magical portrait of the girl from image 1 (head and shoulders, smiling). Golden sparkles swirl around, northern lights in the night sky, snowy fir forest. Composition like image 2.",[G,"refs/lisenok_kniga_portret.jpg"]),
"04":(ST+"Scene: a swirling glowing blue-and-golden whirlwind of snowflakes and sparkles rises from the open magic book lying on the snow; inside the whirlwind the girl from image 1 appears, gently landing on the snow, full body, amazed and happy, arms slightly open. The fox cub from image 2 sits next to the book and looks up at her joyfully. Northern lights, snowy fir forest at night.",[G,"refs/lisenok.jpg"]),
"05":(ST+"Scene: exactly like image 2: Ded Moroz, the girl and the fox cub stand in the snow in front of a huge ornate golden clock that is DARK and NOT glowing, the hands are frozen. The girl looks up at the clock, puzzled, a finger at her chin. Same positions and scale as image 2: Ded Moroz on the left behind, the girl in the middle, the fox cub sitting at the bottom left.",[G,"refs/obshchij_chasy_temnye.png","refs/ded_moroz_list.png"]),
"06":(ST+"Scene: exactly like image 2 but WITHOUT any text: the girl stretches her hand and touches the clock face with her palm, warm golden light bursts from her hand and the whole clock starts to glow brightly, the hands point to twelve. Ded Moroz smiles behind her, the fox cub sits at the bottom left with its mouth open in joy. Same positions and scale as image 2. Absolutely no text in the sky.",[G,"refs/obshchij_chasy.png","refs/ded_moroz_list.png"]),
"07":(ST+"Scene: vertical 9:16 version of image 2 WITHOUT any text: Ded Moroz hugs the girl, the fox cub hugs her from the other side, everyone smiles warmly; fireworks in the night sky, northern lights, snowy village with lights. The little red baby dragon from image 3 (exactly like on that reference sheet, small, about the size of the fox cub) flies happily just above them with its wings spread, a tiny golden flame on its tail tip. Absolutely no text.",[G,"refs/finalnoe_obyatie.png","refs/ogonek_list.png"]),
}
def go(k):
    p,refs=S[k];json.dump({"p":p,"refs":refs,"out":f"kadry/{k}.png"},open(f"j{k}.json","w"))
    return subprocess.run(["python3","gen.py",f"j{k}.json"],capture_output=True,text=True).stdout+k
with cf.ThreadPoolExecutor(5) as ex:
    for f in cf.as_completed([ex.submit(go,k) for k in S]): print(f.result(),flush=True)
