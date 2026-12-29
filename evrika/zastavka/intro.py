import subprocess, math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1920, 1080, 25, 7.0
CLIP = "/home/user/5-/evrika/zastavka/ev_anim.mp4"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/5-/evrika/zastavka/zastavka_proba.mp4"
FD = "/tmp/claude-0/s/382825812274/scratchpad/gpnfont/"
BLUE, DBLUE, ORANGE, YEL, LBLUE, WHITE = (11, 74, 154), (6, 44, 104), (242, 107, 33), (255, 196, 46), (120, 190, 255), (255, 255, 255)

def ease_out_back(x, s=1.70158):
    x = max(0, min(1, x)); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def ease_out(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def ease_in(x): x = max(0, min(1, x)); return x ** 3
def ease_io(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

# --- load and key the character clip (24 fps, 1440x1440) ---
p = subprocess.run(["ffmpeg", "-v", "error", "-i", CLIP, "-vf", "scale=1000:1000", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
raw = np.frombuffer(p.stdout, np.uint8).reshape(-1, 1000, 1000, 3)
def key(fr):
    f = fr.astype(np.int16); r, g, b = f[..., 0], f[..., 1], f[..., 2]
    d = g - np.maximum(r, b)                       # green dominance
    a = np.clip(1 - (d - 30) / 50, 0, 1)           # soft key
    g2 = np.minimum(g, np.maximum(r, b) + 10)      # despill
    out = np.dstack([r, g2, b, (a * 255).astype(np.int16)]).astype(np.uint8)
    im = Image.fromarray(out, "RGBA")
    al = im.split()[3].filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8)); im.putalpha(al)
    return im
_kc = {}
def ev_frame(k):
    k = max(0, min(len(raw) - 1, k))
    if k not in _kc: _kc[k] = key(raw[k])
    return _kc[k]

# --- confetti ---
rnd = random.Random(4)
CONF = []
for i in range(46):
    ang = rnd.uniform(-math.pi, math.pi); sp = rnd.uniform(380, 900)
    CONF.append(dict(kind=rnd.choice(["dot", "ring", "plus", "tri", "squig"]), col=rnd.choice([ORANGE, YEL, LBLUE, WHITE, ORANGE]),
                     ang=ang, sp=sp, size=rnd.uniform(14, 34), t0=1.05 + rnd.uniform(0, 0.25), rot=rnd.uniform(0, 360), vr=rnd.uniform(-200, 200)))
ORIGIN = (1500, 560)
def draw_conf(d, t):
    for c in CONF:
        dt = t - c["t0"]
        if dt < 0: continue
        e = ease_out(min(1, dt / 1.1)); dist = c["sp"] * e
        x = ORIGIN[0] + math.cos(c["ang"]) * dist; y = ORIGIN[1] + math.sin(c["ang"]) * dist * 0.8 + 18 * math.sin(t * 2 + c["sp"])
        s = c["size"] * min(1, dt * 6); a = math.radians(c["rot"] + c["vr"] * t)
        if t > 6.4: s *= max(0, 1 - (t - 6.4) / 0.3)
        if s <= 1: continue
        if c["kind"] == "dot": d.ellipse((x - s / 2, y - s / 2, x + s / 2, y + s / 2), fill=c["col"])
        elif c["kind"] == "ring": d.ellipse((x - s / 2, y - s / 2, x + s / 2, y + s / 2), outline=c["col"], width=max(3, int(s / 6)))
        elif c["kind"] == "plus":
            for aa in (a, a + math.pi / 2):
                d.line((x - math.cos(aa) * s / 2, y - math.sin(aa) * s / 2, x + math.cos(aa) * s / 2, y + math.sin(aa) * s / 2), fill=c["col"], width=max(4, int(s / 5)))
        elif c["kind"] == "tri":
            pts = [(x + math.cos(a + k * 2.094) * s / 1.6, y + math.sin(a + k * 2.094) * s / 1.6) for k in range(3)]; d.polygon(pts, fill=c["col"])
        else:
            pts = [(x + (k - 3) * s / 4 * math.cos(a) - math.sin(k * 1.4) * s / 4 * math.sin(a), y + (k - 3) * s / 4 * math.sin(a) + math.sin(k * 1.4) * s / 4 * math.cos(a)) for k in range(7)]
            d.line(pts, fill=c["col"], width=max(4, int(s / 6)), joint="curve")

def blob(d, cx, cy, r, t, col, seed, wob=0.08):
    pts = []
    for k in range(90):
        a = 2 * math.pi * k / 90
        rr = r * (1 + wob * math.sin(3 * a + t * 2.1 + seed) + wob * 0.6 * math.sin(5 * a - t * 1.7 + seed * 2))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)

# --- title ---
fT = ImageFont.truetype(FD + "GPN_DIN_Condensed-Bold.ttf", 128)
fE = ImageFont.truetype(FD + "GPN_DIN-Bold.ttf", 150)
TITLE = "ИДЕИ СНАБЖЕНИЯ"
def letters(text, font, x0, y0):
    d = ImageDraw.Draw(Image.new("RGB", (4, 4))); out = []; x = x0
    for ch in text:
        out.append((ch, x, y0)); x += d.textlength(ch, font=font)
    return out, x
L1, L1end = letters(TITLE, fT, 130, 300)
EVRI = "ЭвриWeek’а"
ev_img = Image.new("RGBA", (1000, 220), (0, 0, 0, 0)); de = ImageDraw.Draw(ev_img)
de.text((10, 10), EVRI, font=fE, fill=ORANGE + (255,))
ev_img = ev_img.crop(ev_img.getbbox())

def frame(t):
    c = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(c)
    # 1) circle wipe: orange dot -> blue fill
    if t < 0.75:
        r0 = 40 * ease_out_back(min(1, t / 0.25), 3)
        r1 = 2300 * ease_io(max(0, (t - 0.2) / 0.55))
        if r1 > 0: d.ellipse((W / 2 - r1, H / 2 - r1, W / 2 + r1, H / 2 + r1), fill=BLUE)
        if r1 < 2000: d.ellipse((W / 2 - r0, H / 2 - r0, W / 2 + r0, H / 2 + r0), fill=ORANGE)
        rr = r1 * 0.85
        if rr > 30: d.ellipse((W / 2 - rr, H / 2 - rr, W / 2 + rr, H / 2 + rr), outline=LBLUE, width=10)
    else:
        c.paste(BLUE, (0, 0, W, H))
    # 2) background blobs behind Evrika
    for (dx, dy, R, col, sd, t0) in [(140, 40, 470, DBLUE, 1.0, 0.55), (-40, 80, 380, ORANGE, 2.3, 0.7), (60, -20, 300, YEL, 3.7, 0.85)]:
        if t > t0:
            r = R * ease_out_back(min(1, (t - t0) / 0.5), 1.4)
            if t > 6.35: r *= max(0, 1 - ease_in((t - 6.35) / 0.35))
            if r > 2: blob(d, ORIGIN[0] + dx, ORIGIN[1] + dy, r, t, col, sd)
    # 3) confetti
    draw_conf(d, t)
    # 4) Evrika pops up from bottom
    if t >= 0.95:
        k = int((t - 0.95) * 24)
        im = ev_frame(k)
        x = min(1, (t - 0.95) / 0.5); e = ease_out_back(x, 1.3)
        y = 80 + (1 - e) * 900
        if t > 6.35: y += ease_in((t - 6.35) / 0.4) * 1000
        c.paste(im, (int(ORIGIN[0] - 500), int(y)), im)
    # 5) title letters drop
    for i, (ch, x, y) in enumerate(L1):
        t0 = 1.6 + i * 0.05; dt = t - t0
        if dt < 0: continue
        e = ease_out_back(min(1, dt / 0.35), 2.0); yy = y - (1 - e) * 120
        if t > 6.3: yy -= ease_in((t - 6.3 - i * 0.01) / 0.35) * 700
        a = int(255 * min(1, dt * 5))
        d.text((x, yy), ch, font=fT, fill=WHITE)
    # orange underline bar
    if t > 2.3:
        w = (L1end - 150) * ease_out(min(1, (t - 2.3) / 0.4)); yb = 455
        if t > 6.3: w *= max(0, 1 - ease_in((t - 6.3) / 0.3))
        d.rounded_rectangle((150, yb, 150 + max(8, w), yb + 14), 7, fill=ORANGE)
    # 6) ЭвриWeek'а pops
    if t > 2.7:
        x = min(1, (t - 2.7) / 0.45); s = max(0.05, ease_out_back(x, 2.4))
        if t > 6.25: s *= max(0.01, 1 - ease_in((t - 6.25) / 0.3))
        im = ev_img.resize((max(1, int(ev_img.width * s)), max(1, int(ev_img.height * s))), Image.BICUBIC)
        # white pill behind
        pw, ph = int((ev_img.width + 80) * s), int((ev_img.height + 50) * s)
        cx, cy = 150 + (ev_img.width + 80) / 2, 600
        d.rounded_rectangle((cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2), int(ph / 2), fill=WHITE)
        c.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2 - 8 * s)), im)
        # sparkle rays
        if 2.9 < t < 6.3:
            ph2 = (t - 2.9) * 3
            for k in range(3):
                a = -0.9 + k * 0.45; r0 = 30 + 10 * math.sin(ph2 * 3 + k); bx, by = cx + pw / 2 + 10, cy - ph / 2 + 10
                d.line((bx + math.cos(a) * r0, by + math.sin(a) * r0, bx + math.cos(a) * (r0 + 34), by + math.sin(a) * (r0 + 34)), fill=YEL, width=9)
    # 7) outro: orange circle wipe from Evrika's bulb
    if t > 6.45:
        r = 2400 * ease_in((t - 6.45) / 0.55)
        d.ellipse((ORIGIN[0] - r, 640 - r, ORIGIN[0] + r, 640 + r), fill=ORANGE)
    return c

if __name__ == "__main__":
    if len(sys.argv) > 2:
        for t in [float(x) for x in sys.argv[2].split(",")]: frame(t).save(f"/tmp/claude-0/s/382825812274/scratchpad/intro_{t:.1f}.jpg")
        sys.exit()
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): pr.stdin.write(frame(n / FPS).tobytes())
    pr.stdin.close(); pr.wait(); print(OUT)
