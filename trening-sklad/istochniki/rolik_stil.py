"""Общий вид роликов склада: иллюстрации во весь экран, белые карточки, спокойный шрифт, мягкое движение.
Движок: trening-krd-svet/istochniki/make_rolik2.py. Время каждого элемента: «начало-конец» в секундах."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); K = '../../trening-krd-svet/istochniki/'
sys.path.insert(0, os.path.join(H, K)); sys.dont_write_bytecode = True
import make_rolik2 as E
remap = E.remap   # подгонка под голос: remap(s, [(старое время, новое время), ...])
CSS = '''<style>
#cv{background:radial-gradient(1100px 800px at 80% 35%,#1B62B5,rgba(27,98,181,0) 65%),linear-gradient(130deg,#0F4D9A,#0B3F80 45%,#0A2A57)}#cv:before{display:none}
.el{transition:opacity .55s ease,transform .8s cubic-bezier(.2,.8,.3,1)}
.pop{transform:translateY(22px) scale(.96)}.pop.on{transform:none}.fromL{transform:translateX(-70px)}.fromL.on{transform:none}.fromR{transform:translateX(70px)}.fromR.on{transform:none}
.fromT{transform:translateY(-36px)}.fromT.on{transform:none}.fromB{transform:translateY(46px)}.fromB.on{transform:none}
.fon{z-index:3;inset:0;overflow:hidden;transition:opacity .8s}.fon img{position:absolute;object-fit:cover}.fon.on img{animation:zm 16s ease-out both}@keyframes zm{from{transform:scale(1.02)}to{transform:scale(1.09)}}
.fon.full img{inset:0;width:100%;height:100%}.fon.full:after{content:'';position:absolute;inset:0;background:linear-gradient(97deg,rgb(8,48,108) 14%,rgba(9,56,124,.95) 24%,rgba(10,62,136,.88) 32%,rgba(12,69,148,.76) 38%,rgba(13,76,160,.57) 43.5%,rgba(15,83,172,.36) 48.5%,rgba(17,90,182,.18) 53%,rgba(19,96,192,.06) 57.5%,rgba(20,98,194,0) 62%)}
.fon.half img{right:0;top:0;width:1000px;height:900px}.fon.half:after{content:'';position:absolute;inset:0;background:linear-gradient(97deg,rgb(8,48,108) 0,rgb(10,62,136) 36%,rgba(11,66,143,.93) 41%,rgba(12,70,150,.76) 46%,rgba(14,78,163,.5) 51%,rgba(16,86,176,.26) 57%,rgba(18,92,186,.09) 63%,rgba(18,92,186,0) 70%)}
.fon.dim img{inset:-20px;width:calc(100% + 40px);height:calc(100% + 40px);filter:blur(7px)}.fon.dim:after{content:'';position:absolute;inset:0;background:linear-gradient(130deg,rgba(13,72,146,.9),rgba(10,42,87,.93))}
.ey{color:#FFC79F;font-weight:700;font-size:19px;letter-spacing:.16em;text-transform:uppercase;white-space:nowrap}
.zg{color:#fff;font-weight:700;line-height:1.12;letter-spacing:-.015em}
.wh{background:#fff;color:#0A2A57;border-radius:22px;box-shadow:0 18px 40px rgba(4,20,48,.28);font-weight:600;line-height:1.28;padding:22px 30px}.wh small{display:block;font-size:.66em;font-weight:500;color:#51647A;margin-top:5px;line-height:1.35}
.wh.k{border-left:6px solid #FF9A57}.wh.r{border-left:6px solid #E4604E}.wh.g{border-left:6px solid #2BA56B}
.wh .by{display:block;font-size:19px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#C4530E;margin-bottom:8px}
.ln{display:flex;align-items:center;gap:20px}.nm{flex:none;width:52px;height:52px;border-radius:50%;background:#FFF1E7;color:#D9560D;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center;font-style:normal}.nm.x{background:#FDE9E6;color:#C93A27}.nm.v{background:#E4F5EC;color:#1E9E62}
.pc{background:#DCE9F6;border-radius:22px;overflow:hidden;box-shadow:0 18px 40px rgba(4,20,48,.32);position:relative}.pc>img{width:100%;height:100%;object-fit:cover;display:block}.pc svg{display:block;width:100%;height:100%}
.kt{background:#fff;border-radius:24px;overflow:hidden;box-shadow:0 18px 40px rgba(4,20,48,.3);display:flex;flex-direction:column;color:#0A2A57}.kt .pi{flex:none;overflow:hidden;background:#DCE9F6;position:relative}.ob{width:100%;height:100%;overflow:hidden}.kt .ob>img{width:100%;height:100%;object-fit:cover;display:block}.kt .tx{flex:1;padding:24px 30px;display:flex;flex-direction:column;justify-content:center;gap:10px}
.kt b{font-weight:700;font-size:38px;line-height:1.16}.kt p{font-weight:500;font-size:27px;line-height:1.34;color:#2C4260}.kt .nm{position:absolute;left:24px;bottom:-1px;transform:translateY(50%);width:60px;height:60px;font-size:28px;background:#F36F21;color:#fff;border:4px solid #fff}.kt .nm.v{background:#1E9E62}.kt .pi.n{overflow:visible}
.av{flex:none;width:92px;height:92px;border-radius:50%;overflow:hidden;background:#D3E6F9;border:3px solid #fff;box-shadow:0 4px 14px rgba(10,42,87,.22);position:relative}.av img{position:absolute;left:50%;top:5px;height:148px;transform:translateX(calc(-50% + var(--fx,0px)))}
.shag{width:100%;height:100%;border-radius:18px;display:flex;align-items:center;gap:18px;padding:0 22px;font-weight:600;font-size:30px;color:#fff;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08)}.shag i{font-style:normal;width:46px;height:46px;border-radius:50%;background:rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center;font-size:23px;font-weight:700;flex:none}
.shag.a{background:#fff;color:#0A2A57;border-color:#fff;box-shadow:0 14px 30px rgba(4,20,48,.3)}.shag.a i{background:#F36F21;color:#fff}.shag.g i{background:#2BA56B}
.lg{position:absolute;right:46px;top:40px;height:40px;z-index:6}
.on.zv{animation:zv 1.2s infinite}@keyframes zv{0%,55%,100%{rotate:0deg}65%{rotate:-9deg}75%{rotate:9deg}85%{rotate:-5deg}}
.rn{animation:rn 1.6s ease-in-out infinite}@keyframes rn{50%{opacity:.45}}
</style>
'''
art = lambda n: 'art/hd/%s.webp' % n
def box(t, x, y, w, h, html, anim='fade', cls='', st=''):
    return '<div class="el %s" data-t="%s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div class="%s" style="width:100%%;height:100%%;%s">%s</div></div>\n' % (anim, t, x, y, w, h, cls, st, html)
def fon(t, n, vid='full', pos='50% 50%'): return '<div class="el fon %s" data-t="%s"><img src="%s" alt="" style="object-position:%s"></div>\n' % (vid, t, art(n), pos)
def zag(t, x, y, ey, html, size=58, w=1400): return '<div class="el fromB" data-t="%s" style="left:%dpx;top:%dpx;width:%dpx">%s<div class="zg" style="font-size:%dpx">%s</div></div>\n' % (t, x, y, w, '<div class="ey" style="margin-bottom:12px">%s</div>' % ey if ey else '', size, html)
def wh(t, x, y, w, html, size=34, anim='pop', cls='', st=''): return '<div class="el %s" data-t="%s" style="left:%dpx;top:%dpx;width:%dpx"><div class="wh %s" style="font-size:%dpx;%s">%s</div></div>\n' % (anim, t, x, y, w, cls, size, st, html)
def pic(t, x, y, w, h, n, pos='50% 40%', anim='pop'): return box(t, x, y, w, h, '<img src="%s" alt="" style="object-position:%s">' % (art(n), pos), anim, 'pc')
def kart(t, x, y, w, h, n, hp, html, pos='50% 35%', num='', anim='pop', cls=''):
    return box(t, x, y, w, h, '<div class="pi %s" style="height:%dpx"><div class="ob"><img src="%s" alt="" style="object-position:%s"></div>%s</div><div class="tx">%s</div>' % ('n' if num else '', hp, art(n), pos, '<i class="nm %s">%s</i>' % (cls, num) if num else '', html), anim, 'kt')
FX = dict(kladovshchik=9, master=4, nachalnik=0, logist=0, proveryayushchiy=-6)
def av(n): return '<span class="av" style="--fx:%dpx"><img src="%sassets/p_%s.webp" alt=""></span>' % (FX[n], K, n)
ln = lambda z, html, cls='': '<div class="ln"><i class="nm %s">%s</i><span>%s</span></div>' % (cls, z, html)
def write(name, title, body, dur):
    out = (E.HEAD % {'title': title} + CSS + '<img class="lg" src="../../trening-8shagov-v2/istochniki/img/logo.svg" alt="" style="display:none">\n' + body + E.TAIL % {'dur': dur}).replace('url(fonts/', 'url(%sfonts/' % K)
    out = out.replace('t<b)', 't<b||b>=%s&&t>=a)' % dur)   # последняя сцена остаётся на экране
    assert '—' not in body
    open(os.path.join(H, name), 'w', encoding='utf-8').write(out); print(name, dur, 'с')
