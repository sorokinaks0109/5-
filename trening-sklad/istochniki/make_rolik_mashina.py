"""Ролик «Подпись ставят последней» (блок «Машина у ворот»). Движок: trening-krd-svet/istochniki/make_rolik2.py.
python3 make_rolik_mashina.py  ->  rolik_mashina.html;  запись: bash tools/rolik.sh rolik_mashina.html 96 - rolik-mashina kollazh"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); K = '../../trening-krd-svet/istochniki/'
sys.path.insert(0, os.path.join(H, K)); sys.dont_write_bytecode = True
import make_rolik2 as E
DUR = 96
m = open(os.path.join(H, 'mashina.html'), encoding='utf-8').read()
defs = m[m.index('<linearGradient id="sky"'):m.index('</defs>')]
defs = re.sub(r'<image id="drv"[^>]*/>', '', defs)
s = '<svg width="0" height="0" style="position:absolute"><defs>' + defs + '</defs></svg>\n'
s += '''<style>.card{background:#EAF2FB;border-radius:22px;overflow:hidden;border:5px solid #fff;box-shadow:0 18px 34px #0006}.card svg{display:block;width:100%;height:100%}
.shag{width:330px;height:104px;border-radius:20px;display:flex;align-items:center;gap:18px;padding:0 22px;font-weight:800;font-size:32px;color:#fff;border:3px solid #ffffff66;background:#0A2A5799}
.shag i{font-style:normal;width:56px;height:56px;border-radius:50%;background:#ffffff33;display:flex;align-items:center;justify-content:center;font-size:29px;flex:none}
.shag.a{background:#F36F21;border-color:#fff}.shag.a i{background:#fff;color:#F36F21}.shag.g{background:#1E9E62;border-color:#fff}.shag.g i{background:#fff;color:#1E9E62}
.ruk{font-weight:700;color:#B3261E;font-size:31px;line-height:1.2}.zona{border-radius:26px;border:6px dashed;background:#0A2A5766}
.wh{background:#fff;color:#0A2A57;border-radius:20px;box-shadow:0 14px 28px #0005;font-weight:800;line-height:1.18;padding:18px 26px}</style>
<svg class="deco" style="left:0;top:0;width:1600px;height:900px" viewBox="0 0 1600 900"><text class="bp-t" x="60" y="56" style="font-size:17px;letter-spacing:.2em">ПРИЁМКА ГРУЗА · ПОРЯДОК ДЕЙСТВИЙ</text></svg>
'''
BASE = s   # стили и рисунки, общие для всех роликов склада
def box(t, x, y, w, h, html, anim='fade', cls='', st=''):
    return '<div class="el %s" data-t="%s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div class="%s" style="width:100%%;height:100%%;%s">%s</div></div>\n' % (anim, t, x, y, w, h, cls, st, html)
def crop(vb): return '<svg viewBox="%s" preserveAspectRatio="xMidYMid slice"><use href="#sc"/></svg>' % vb
def pers(t, x, y, w, h, n, anim='fromR'): return box(t, x, y, w, h, '<img class="st" src="%srolik3/p_%s.png" alt="">' % (K, n), anim)
def wh(t, x, y, w, html, size=34, anim='pop', st=''): return '<div class="el %s" data-t="%s" style="left:%dpx;top:%dpx;width:%dpx"><div class="wh" style="font-size:%dpx;%s">%s</div></div>\n' % (anim, t, x, y, w, size, st, html)
RED = '<span style="color:#C93A27">%s</span>'

# 0. Водитель торопит
s += box('0.3-9', 60, 120, 1060, 480, crop('296 70 1000 452'), 'fromL', 'card')
s += pers('1.4-9', 1130, 250, 420, 590, 'proveryayushchiy')
s += wh('2.2-9', 60, 650, 800, '«Подпиши скорее, мне ещё<br>триста километров ехать!»', 42, 'pop')
s += E.stamp('5.6-9', 500, 270, 'Подпись ставят<br>последней', 54, -4)
# шаги слева
SH = ['Осмотреть', 'Снять', 'Записать', 'Подписать']; ST = [9.2, 24, 36, 51]; EN = [24, 36, 51, 60]
for i, n in enumerate(SH):
    y = 170 + i * 140
    if i: s += box('9.2-%s' % ST[i], 60, y, 330, 104, '<i>%d</i>%s' % (i + 1, n), 'fade', 'shag')
    s += box('%s-%s' % (ST[i], EN[i]), 60, y, 330, 104, '<i>%d</i>%s' % (i + 1, n), 'fade', 'shag a')
    if i < 3: s += box('%s-60' % EN[i], 60, y, 330, 104, '<i>✓</i>%s' % n, 'fade', 'shag g')
# 1. Осмотреть
VB = '296 70 1000 452'
s += box('9.5-24', 440, 100, 1100, 497, crop(VB), 'fromR', 'card')
pts = [('Пломба', 325, 306, 34), ('Крепление', 984, 338, 78), ('Упаковка', 742, 280, 70), ('Знаки на таре', 448, 206, 60), ('Число мест', 690, 300, 0), ('Маркировка', 451, 336, 46)]
for i, (n, cx, cy, r) in enumerate(pts):
    t0 = [13.2, 14.1, 15.0, 15.9, 19.0, 21.0][i]
    ring = '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#D9432F" stroke-width="8"/>' % (cx, cy, r) if r else ''.join('<circle cx="%d" cy="%d" r="23" fill="#0A2A57" stroke="#fff" stroke-width="4"/><text x="%d" y="%d" fill="#fff" font-family="Manrope" font-weight="800" font-size="27" text-anchor="middle">%d</text>' % (a, b, a, b + 9, k + 1) for k, (a, b) in enumerate([(395, 385), (420, 245), (625, 385), (870, 390), (975, 385)]))
    s += box('%s-24' % t0, 445, 105, 1090, 487, '<svg viewBox="%s" preserveAspectRatio="xMidYMid slice" style="display:block;width:100%%;height:100%%">%s</svg>' % (VB, ring), 'fade')
    s += box('%s-24' % t0, 440 + (i % 3) * 375, 632 + (i // 3) * 104, 350, 84, n, 'pop', 'wh', 'font-size:32px;display:flex;align-items:center;justify-content:center;padding:0')
# 2. Снять
for t0, x, vb, a, b in [(26.4, 440, '830 180 240 200', 'В кузове', 'Видно, как груз ехал'), (31, 1000, '560 200 250 208', 'В зоне приёмки', 'Со всех сторон, крупно')]:
    s += box('%s-36' % t0, x, 130, 540, 450, crop(vb), 'pop', 'card', 'border-width:12px')
    s += box('%s-%s' % (t0, t0 + .35), 0, 0, 1600, 900, '', 'fade', '', 'background:#fff')
    s += wh('%s-36' % (t0 + .5), x, 620, 540, '%s<div style="font-size:27px;font-weight:700;color:#51647A;margin-top:6px">%s</div>' % (a, b), 38, 'fromB', 'text-align:center')
# 3-4. Накладная
def L(y, t, v): return '<text x="44" y="%d" font-size="21" font-weight="600" fill="#5D6E82">%s</text><text x="44" y="%d" font-size="28" font-weight="800" fill="#0A2A57">%s</text>' % (y, t, y + 32, v)
s += box('36.3-60', 440, 100, 600, 720, '<svg viewBox="0 0 600 720" font-family="Manrope"><rect width="600" height="720" fill="#fff"/><text x="44" y="66" font-size="35" font-weight="800" fill="#0A2A57">Транспортная накладная</text><path d="M44 90H556" stroke="#F36F21" stroke-width="6"/>' + L(130, 'Груз', 'Насосное оборудование') + L(204, 'Грузовых мест', '6') + '<text x="44" y="288" font-size="21" font-weight="600" fill="#5D6E82">Замечания</text><path d="M44 346H556M44 400H556M44 454H556M44 508H556" stroke="#C9D6E4" stroke-width="2"/><text x="44" y="580" font-size="21" font-weight="600" fill="#5D6E82">Водитель</text><text x="320" y="580" font-size="21" font-weight="600" fill="#5D6E82">Склад</text><path d="M44 662H280M320 662H556" stroke="#0A2A57" stroke-width="3"/></svg>', 'fromL', 'card')
for t0, y, tx in [(39.4, 402, 'Ремень лопнул, ящик сместился'), (40.8, 456, 'Пробит угол ящика'), (42.2, 510, 'Приехало 5 мест вместо 6')]:
    s += box('%s-60' % t0, 488, y, 530, 44, tx, 'fade', 'ruk', 'font-size:29px')
s += wh('38.4-51', 1090, 150, 450, 'Каждое замечание<br>вносим в накладную', 38, 'fromR')
s += wh('46-51', 1090, 330, 450, 'Водитель не согласен?<br>' + '<span style="color:#B84E0C">Составляем акт</span>', 38, 'fromR')
s += box('46.8-51', 1200, 536, 222, 290, '<svg viewBox="0 0 230 300" font-family="Manrope"><rect width="230" height="300" fill="#fff"/><text x="115" y="58" font-size="34" font-weight="800" fill="#0A2A57" text-anchor="middle">Акт</text><path d="M24 78H206" stroke="#F36F21" stroke-width="5"/><path d="M24 112H206M24 142H190M24 172H206M24 202H160" stroke="#9FB4CA" stroke-width="7"/><path d="M24 262H100M130 262H206" stroke="#0A2A57" stroke-width="3"/></svg>', 'pop', 'card')
for t0, x, d in [(52.4, 485, 'M8 50C30 -10 44 6 34 46S70 14 82 26 74 58 104 34 140 44 190 22'), (53.4, 762, 'M6 40C24 4 50 2 40 34S20 66 62 30 98 20 92 44 132 30 200 28')]:
    s += '<div class="el draw fade" data-t="%s-60" style="left:%dpx;top:700px;width:230px;height:70px"><svg viewBox="0 0 230 70" style="width:100%%;height:100%%"><path d="%s" fill="none" stroke="#1673D1" stroke-width="6" stroke-linecap="round"/></svg></div>\n' % (t0, x, d)
s += wh('51.4-60', 1090, 150, 450, 'Теперь можно<br>подписать', 44, 'fromR', 'border-left:12px solid #1E9E62')
s += wh('55-60', 1090, 360, 450, 'Подпись<br>' + RED % 'без замечаний' + '<br>означает: груз приехал целым и полностью', 36, 'fromR', 'border-left:12px solid #D9432F')
# 5. Куда поставить
def yash(x, y, w, h, bad=False):
    p = '<rect x="%d" y="%d" width="%d" height="%d" fill="url(#wd)" stroke="#9A6830" stroke-width="4"/><rect x="%d" y="%d" width="%d" height="%d" fill="url(#pl)"/>' % (x, y, w, h, x, y, w, h)
    if bad: p += '<path d="M%d %dl-22 36 24 16-14 34 36-8 10 30 22-12V%dZ" fill="#33261A" stroke="#7A4E20" stroke-width="5"/>' % (x + w - 56, y, y)
    return p
s += E.lab('60.3-76', 60, 92, 'Куда поставить груз и кому написать?', 46, 'fromT')
for t0, x, cvet, usl, zon, kto, n, ys in [
    (62.6, 60, '#F2B632', 'Не сошлось количество', 'Карантин', 'Ответственный<br>за закупку', 'nachalnik', yash(20, 90, 130, 110) + yash(170, 110, 100, 90)),
    (69.2, 820, '#FF7A66', 'Повреждён груз или упаковка', 'Зона брака', 'Специалист<br>по качеству', 'master', yash(50, 40, 190, 160, True))]:
    s += box('%s-76' % t0, x, 210, 720, 620, '', 'fade', 'zona', 'border-color:%s' % cvet)
    s += box('%s-76' % t0, x + 30, 240, 660, 80, usl, 'pop', 'wh', 'font-size:37px;display:flex;align-items:center;justify-content:center;padding:0')
    s += box('%s-76' % (t0 + 1.4), x + 40, 350, 330, 74, zon, 'pop', 'tag', 'background:%s;color:#0A2A57;font-size:36px;text-transform:none;letter-spacing:0;padding:0;display:flex;align-items:center;justify-content:center' % cvet)
    s += box('%s-76' % (t0 + 1.4), x + 50, 440, 310, 220, '<svg viewBox="0 0 290 205" style="width:100%%;height:100%%">%s</svg>' % ys, 'fromB')
    s += wh('%s-76' % (t0 + 3.4), x + 40, 690, 330, kto, 33, 'fromB')
    s += pers('%s-76' % (t0 + 3.2), x + 390, 350, 310, 465, n, 'fromR')
# 6. Повредили при разгрузке
s += E.lab('76.3-89', 60, 92, 'Груз повредили при разгрузке', 46, 'fromT')
s += box('76.8-89', 60, 210, 640, 620, '<svg viewBox="0 0 640 620"><rect width="640" height="620" fill="url(#sky)"/><rect y="520" width="640" height="100" fill="#A9B8C8"/><path d="M320 0V120" stroke="#33475E" stroke-width="10"/><path d="M320 120l-16 20 16 26 18-14" fill="none" stroke="#F36F21" stroke-width="14"/><path d="M320 160L170 300M320 160L470 270" stroke="#F36F21" stroke-width="9"/><g transform="rotate(-7 320 360)">' + yash(160, 290, 320, 200) + '<path d="M250 292l26 52-22 34 34 42-18 66" fill="none" stroke="#33261A" stroke-width="9"/></g></svg>', 'fromL', 'card')
s += E.stamp('78.6-89', 210, 400, 'Стоп', 96, -8)
for t0, y, tx in [(78.6, 220, 'Останавливаем работу'), (81.4, 368, 'Сразу звоним<br>руководителю объекта'), (85, 562, 'Он собирает<br>комиссию')]:
    s += wh('%s-89' % t0, 750, y, 470, tx, 37, 'fromR', 'border-left:12px solid #F36F21')
s += pers('77.6-89', 1240, 300, 330, 530, 'kladovshchik')
# 7. Итог
for i, n in enumerate(SH):
    x = 60 + i * 380; last = i == 3
    s += box('%s-96' % [89.4, 90.4, 91.4, 93.2][i], x, 250, 340, 330, '<div style="width:120px;height:120px;border-radius:50%%;background:%s;color:#fff;font-size:64px;display:flex;align-items:center;justify-content:center">%d</div>%s' % ('#1E9E62' if last else '#F36F21', i + 1, n), 'pop', 'wh', 'font-size:45px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px')
s += E.lab('93.8-96', 380, 660, 'Подпись ставят последней', 60, 'pop')

def write(name, title, body, dur):
    out = (E.HEAD % {'title': title} + body + E.TAIL % {'dur': dur}).replace('url(fonts/', 'url(%sfonts/' % K)
    out = out.replace('t<b)', 't<b||b>=%s&&t>=a)' % dur)   # последняя сцена остаётся на экране
    assert '—' not in body
    open(os.path.join(H, name), 'w', encoding='utf-8').write(out); print(name, dur, 'с')

if __name__ == '__main__':
    write('rolik_mashina.html', 'Подпись ставят последней', s, DUR)
