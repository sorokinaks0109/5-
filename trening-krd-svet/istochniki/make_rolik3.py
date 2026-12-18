"""Ролик-коллаж «Один день склада» (кейс: заблокирован путь к эвакуационному выходу).
Использует движок make_rolik2.py (стиль чертежа, надписи варианта А). Результат: rolik_sklad.html"""
import os
import make_rolik2 as E

H = E.H
DUR = 36
R3 = 'rolik3/'


def st(t, x, y, w, h, name, anim='pop', r=0, cls=''):
    """наклейка из rolik3; если файла ещё нет, рисуется пунктирная заглушка"""
    p = os.path.join(H, R3, name)
    inner = ('<img class="st" src="%s%s" alt="">' % (R3, name) if os.path.exists(p) else
             '<div style="width:100%%;height:100%%;border:3px dashed #ffffffaa;border-radius:20px;color:#fff;font:700 18px Manrope;display:flex;align-items:center;justify-content:center">%s</div>' % name)
    return ('<div class="el %s %s" data-t="%s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;--r:%sdeg;--r0:%sdeg">%s</div>\n'
            % (anim, cls, t, x, y, w, h, r, r - 18, inner))


def pallet(t, x, y, anim='pop'):
    """поддон с коробками, вид сверху"""
    return ('<svg class="el %s" data-t="%s" style="left:%dpx;top:%dpx;width:58px;height:58px;--r:0deg;--r0:-25deg" viewBox="0 0 58 58">'
            '<rect x="2" y="2" width="54" height="54" rx="4" fill="#D89A5B" stroke="#7A4A1E" stroke-width="3"/>'
            '<path d="M2 29 H56 M29 2 V56" stroke="#7A4A1E" stroke-width="2.5"/>'
            '<rect x="2" y="2" width="54" height="54" rx="4" fill="url(#plenka)" opacity=".35"/></svg>\n' % (anim, t, x, y))


# ---------- план склада (вид сверху) ----------
plan = '''<svg class="deco" style="left:0;top:0;width:1600px;height:900px;z-index:3" viewBox="0 0 1600 900">
 <defs><pattern id="plenka" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="4" height="8" fill="#fff"/></pattern>
 <marker id="arG" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#3BD47E"/></marker>
 <marker id="arR" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#FF6B5A"/></marker></defs>
 <rect x="330" y="130" width="760" height="680" fill="#0A3D7D66" stroke="#fff" stroke-width="5"/>
 <path d="M330 560 V720" stroke="#0D4F9F" stroke-width="9"/><path d="M330 560 L300 580 M330 720 L300 700" stroke="#fff" stroke-width="3"/>
 <text x="250" y="790" fill="#fff" opacity=".85" font-family="Manrope" font-weight="700" font-size="18">ворота</text>
 <rect x="350" y="560" width="250" height="230" fill="none" stroke="#FFB37E" stroke-width="3" stroke-dasharray="12 9"/>
 <text x="362" y="550" fill="#FFB37E" font-family="Manrope" font-weight="800" font-size="18" letter-spacing="1.5">ЗОНА ПРИЁМКИ</text>
 <g fill="#ffffff22" stroke="#fff" stroke-width="2.5">
  <rect x="640" y="160" width="330" height="58"/><rect x="640" y="260" width="330" height="58"/><rect x="640" y="360" width="330" height="58"/><rect x="640" y="460" width="330" height="58"/>
 </g>
 <g stroke="#ffffff66" stroke-width="1.5"><path d="M700 160 V218 M760 160 V218 M820 160 V218 M880 160 V218 M940 160 V218 M700 260 V318 M760 260 V318 M820 260 V318 M880 260 V318 M940 260 V318 M700 360 V418 M760 360 V418 M820 360 V418 M880 360 V418 M940 360 V418 M700 460 V518 M760 460 V518 M820 460 V518 M880 460 V518 M940 460 V518"/></g>
 <text x="760" y="550" fill="#fff" opacity=".7" font-family="Manrope" font-weight="700" font-size="16">стеллажи</text>
 <path d="M1090 190 V270" stroke="#3BD47E" stroke-width="10"/>
 <rect x="1100" y="200" width="56" height="60" rx="6" fill="#1E9E62"/><path d="M1116 252 l8-14 l-6-6 l10-10 l8 6 l6-6" stroke="#fff" stroke-width="4" fill="none"/><circle cx="1136" cy="214" r="5" fill="#fff"/>
</svg>
'''
# путь эвакуации: зелёный (свободен) и красный (заблокирован)
PATH = 'M620 690 H1040 V230 H1078'
green = ('<svg class="el fade" data-t="%s" style="left:0;top:0;width:1600px;height:900px;z-index:4" viewBox="0 0 1600 900">'
         '<path d="' + PATH + '" stroke="#3BD47E" stroke-width="7" fill="none" stroke-dasharray="18 12" marker-end="url(#arG)"/></svg>\n')
red = ('<svg class="el fade" data-t="%s" style="left:0;top:0;width:1600px;height:900px;z-index:4" viewBox="0 0 1600 900">'
       '<path d="' + PATH + '" stroke="#FF6B5A" stroke-width="7" fill="none" stroke-dasharray="18 12" marker-end="url(#arR)"/></svg>\n')

s = E.deco('', 'ПУТИ ЭВАКУАЦИИ', 'Лист 04').replace('<svg class="deco" style="left:0;top:0;width:1600px;height:900px" viewBox="0 0 1600 900"></svg>\n', '')
s = s.replace('История метода', 'Кейс')
s = '<svg class="deco" style="left:0;top:0;width:1600px;height:900px" viewBox="0 0 1600 900"><text class="bp-t" x="70" y="60" style="font-size:16px;letter-spacing:.2em">ПЛАН СКЛАДА · ВИД СВЕРХУ</text></svg>\n' + s + plan

# --- время суток
for t, txt in [('1-7.6', '08:00'), ('7.6-14.2', '09:30'), ('14.2-20.2', '10:00'), ('20.2-23', '14:00'), ('23-27', '16:00'), ('27-31', '16:30'), ('31-36', 'Утро · 09:30')]:
    s += E.tag(t, 1165, 100, txt, 'var(--navy)', 34, 'fade', 0)
# --- путь
s += green % '2.4-15.2,27.6-31'
s += red % '15.2-27.6,33.4-36'
# --- сцена 0: обычный склад
s += E.lab('0.4-7.6', 1165, 190, 'Обычный склад', 38, 'fromR')
s += E.lab('3-7.6', 1165, 290, 'Путь к эвакуационному<br>выходу <span style="color:#7BE3A8">свободен</span>', 30, 'fromR')
# --- сцена 1: три машины
for k, (y, tt) in enumerate([(110, '8'), (300, '8.6'), (490, '9.2')]):
    s += st('%s-20.2,31.6-36' % tt, 30, y, 270, 180, 'o_fura.png', 'fromL', 0)
s += E.lab('8.4-14.2', 1165, 190, 'Пришли сразу<br>три машины', 36, 'fromR')
for k, (x, y) in enumerate([(370, 580), (440, 580), (510, 580), (370, 650), (440, 650), (510, 650), (370, 720), (440, 720), (510, 720)]):
    s += pallet('%.1f-27' % (10 + k * .18), x, y)
    s += pallet('%.1f-36' % (32.2 + k * .1), x, y)
s += E.lab('11.4-14.2', 1165, 320, 'Зона приёмки<br><span style="color:#FF8C7A">забита</span>', 34, 'fromR')
# --- сцена 2: поддоны в проход
aisle = [(640, 662), (720, 662), (800, 662), (880, 662), (1012, 560), (1012, 470), (1012, 380)]
for k, (x, y) in enumerate(aisle):
    t0 = 14.8 + k * .35 if k < 4 else 20.6 + (k - 4) * .35
    s += pallet('%.1f-27' % t0, x, y)
    s += pallet('%.1f-36' % (33.4 + k * .12), x, y)
s += st('14.4-20.2', 1240, 470, 260, 250, 'o_pogruzchik.png', 'fromR', 0)
s += E.lab('14.8-20.2', 1165, 190, 'Поддоны ставят<br>туда, где есть место:<br><span style="color:#FF8C7A">в проход</span>', 30, 'fromR')
# --- сцена 3: к обеду
s += E.lab('20.6-23', 1165, 190, 'К обеду проход<br><span style="color:#FF8C7A">заставлен</span>', 38, 'fromR')
# --- сцена 4: проверка АПК
s += st('23.2-27', 1250, 330, 300, 380, 'p_proveryayushchiy.png', 'fromR', 0)
s += E.stamp('24.4-27', 1170, 180, 'Заблокирован путь<br>к эвакуационному<br>выходу', 26, -4)
# --- сцена 5: коррекция
s += E.lab('27.2-31', 1165, 190, 'Коррекция:<br>поддоны убрали', 38, 'fromR')
s += E.lab('28.6-31', 1165, 340, 'проход <span style="color:#7BE3A8">свободен</span>', 34, 'fromR')
# --- сцена 6: следующее утро
s += E.lab('31.4-36', 1165, 190, 'Снова<br>три машины', 38, 'fromR')
s += E.lab('33.8-36', 1165, 320, 'И всё <span style="color:#FF8C7A">сначала</span>', 44, 'pop')

# ---- подгонка под озвучку golos/sklad.wav (46 с): старое время -> время в записи
A3 = [(0, 0), (0.4, 0.3), (1, 1), (2.4, 2.4), (3, 4.0), (7.6, 9.2), (8, 10.4), (8.4, 10.6), (8.6, 11.0), (9.2, 11.6), (10, 13.2), (11.4, 13.6),
      (14.2, 17.5), (14.4, 17.7), (14.8, 18.0), (15.2, 19.0), (20.2, 23.2), (20.6, 23.5), (23, 27.3), (23.2, 27.9), (24.4, 32.7), (27, 34.9),
      (27.2, 35.0), (28.6, 36.3), (31, 38.1), (31.4, 38.7), (31.6, 39.4), (32.2, 40.4), (33.4, 41.4), (33.8, 42.5), (36, 45.4)]
s = E.remap(s, A3)
DUR = 45.4
open(os.path.join(H, 'rolik_sklad.html'), 'w', encoding='utf-8').write(E.HEAD % {'title': 'Один день склада'} + s + E.TAIL % {'dur': DUR})
print('rolik_sklad.html', DUR, 'с')
