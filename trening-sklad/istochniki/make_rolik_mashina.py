"""Ролик «Подпись ставят последней» (блок «Машина у ворот»). Вид: rolik_stil.py.
python3 make_rolik_mashina.py  ->  rolik_mashina.html;  запись: bash tools/rolik.sh rolik_mashina.html 96 - rolik-mashina kollazh"""
import os, re
from rolik_stil import *
DUR = 96
m = open(os.path.join(H, 'mashina.html'), encoding='utf-8').read()
sc = re.sub(r'<image id="drv"[^>]*/>', '', m[m.index('<g id="sc">'):m.index('</defs>', m.index('<g id="sc">'))]).replace('ART_kuzov_1', art('kuzov_1'))
s = '<svg width="0" height="0" style="position:absolute"><defs>' + sc + '</defs></svg>\n'
def crop(vb): return '<svg viewBox="%s" preserveAspectRatio="xMidYMid slice"><use href="#sc"/></svg>' % vb
F = 'font-family="Manrope"'
# 0. Водитель торопит
s += fon('0-9.2', 'vorota', 'half', '50% 30%')
s += zag('0.3-9', 80, 110, 'Приёмка груза', 'Машина<br>у ворот', 78, 560)
s += wh('2.2-9', 80, 370, 560, '<span class="by">Водитель</span>«Подпиши скорее, мне ещё триста километров ехать!»', 36)
s += wh('5.6-9', 80, 640, 560, 'Подпись ставят последней', 38, 'fromB', 'k')
# шаги слева
s += fon('9-60.2', 'uchet', 'dim')
SH = ['Осмотреть', 'Снять', 'Записать', 'Подписать']; ST = [9.2, 24, 36, 51]; EN = [24, 36, 51, 60]
s += zag('9.2-60', 60, 78, 'Порядок приёмки', '', 10, 330)
for i, n in enumerate(SH):
    y = 130 + i * 112
    if i: s += box('9.2-%s' % ST[i], 60, y, 310, 92, '<i>%d</i>%s' % (i + 1, n), 'fade', 'shag')
    s += box('%s-%s' % (ST[i], EN[i]), 60, y, 310, 92, '<i>%d</i>%s' % (i + 1, n), 'fade', 'shag a')
    if i < 3: s += box('%s-60' % EN[i], 60, y, 310, 92, '<i>✓</i>%s' % n, 'fade', 'shag g')
# 1. Осмотреть
VB = '0 60 1180 533'
s += box('9.5-24', 420, 80, 1120, 506, crop(VB), 'fromR', 'pc')
pts = [('Пломба', 46, 302, 30), ('Крепление', 1022, 252, 134), ('Упаковка', 563, 320, 88), ('Знаки на таре', 370, 320, 88), ('Число мест', 0, 0, 0), ('Маркировка', 145, 297, 34)]
for i, (n, cx, cy, r) in enumerate(pts):
    t0 = [13.2, 14.1, 15.0, 15.9, 19.0, 21.0][i]
    ring = '<circle class="rn" cx="%d" cy="%d" r="%d" fill="none" stroke="#FF8A3D" stroke-width="6"/>' % (cx, cy, r) if r else ''.join('<circle cx="%d" cy="%d" r="24" fill="#fff"/><text x="%d" y="%d" fill="#0A2A57" %s font-weight="700" font-size="26" text-anchor="middle">%d</text>' % (a, 208, a, 217, F, k + 1) for k, a in enumerate([174, 370, 540, 767, 960]))
    s += box('%s-24' % t0, 420, 80, 1120, 506, '<svg viewBox="%s" preserveAspectRatio="xMidYMid slice" style="display:block;width:100%%;height:100%%">%s</svg>' % (VB, ring), 'fade')
    s += box('%s-24' % t0, 420 + (i % 3) * 380, 622 + (i // 3) * 104, 360, 84, '<i class="nm v" style="width:42px;height:42px;font-size:22px">✓</i>' + n, 'pop', 'wh', 'font-size:29px;display:flex;align-items:center;gap:16px;padding:0 24px')
# 2. Снять
s += box('26.4-36', 420, 110, 540, 610, '<div class="pi" style="height:420px">%s</div><div class="tx"><b>В кузове</b><p>По снимку видно, как груз ехал</p></div>' % crop('850 112 300 236').replace('<svg', '<svg style="width:100%;height:100%;display:block"'), 'pop', 'kt')
s += kart('31-36', 1000, 110, 540, 610, 'zapis', 420, '<b>В зоне приёмки</b><p>Груз снимают со всех сторон</p>', '45% 30%')
for t0 in (26.4, 31): s += box('%s-%s' % (t0, t0 + .3), 0, 0, 1600, 900, '', 'fade', '', 'background:rgba(255,255,255,.7)')
# 3-4. Накладная
def L(y, t, v): return '<text x="44" y="%d" font-size="19" font-weight="500" fill="#5D6E82">%s</text><text x="44" y="%d" font-size="26" font-weight="600" fill="#0A2A57">%s</text>' % (y, t, y + 32, v)
s += box('36.3-60', 420, 80, 600, 720, '<svg viewBox="0 0 600 720" %s><rect width="600" height="720" fill="#fff"/><text x="44" y="70" font-size="32" font-weight="700" fill="#0A2A57">Транспортная накладная</text><path d="M44 92H556" stroke="#FF9A57" stroke-width="3"/>' % F + L(132, 'Груз', 'Насосное оборудование') + L(206, 'Грузовых мест', '6') + '<text x="44" y="288" font-size="19" font-weight="500" fill="#5D6E82">Замечания</text><path d="M44 346H556M44 400H556M44 454H556M44 508H556" stroke="#D5E0EC" stroke-width="1.500"/><text x="44" y="580" font-size="19" font-weight="500" fill="#5D6E82">Водитель</text><text x="320" y="580" font-size="19" font-weight="500" fill="#5D6E82">Склад</text><path d="M44 662H280M320 662H556" stroke="#8FA5BC" stroke-width="1.500"/></svg>', 'fromB', 'pc')
for t0, y, tx in [(39.4, 384, 'Ремень лопнул, ящик сместился'), (40.8, 438, 'Пробит угол ящика'), (42.2, 492, 'Приехало 5 мест вместо 6')]:
    s += box('%s-60' % t0, 468, y, 530, 44, tx, 'fade', '', 'font-size:27px;font-weight:600;color:#1558B0;font-style:italic')
s += wh('38.4-51', 1070, 110, 470, 'Каждое замечание вносим в накладную', 34, 'fromR', 'k')
s += wh('46-51', 1070, 290, 470, 'Водитель не согласен?<small>Тогда вместе с ним составляем акт</small>', 34, 'fromR', 'k')
s += box('46.8-51', 1180, 480, 240, 310, '<svg viewBox="0 0 240 310" %s><rect width="240" height="310" fill="#fff"/><text x="120" y="58" font-size="32" font-weight="700" fill="#0A2A57" text-anchor="middle">Акт</text><path d="M28 78H212" stroke="#FF9A57" stroke-width="3"/><path d="M28 114H212M28 144H196M28 174H212M28 204H160" stroke="#C9D8E8" stroke-width="5"/><path d="M28 268H104M136 268H212" stroke="#8FA5BC" stroke-width="2"/></svg>' % F, 'pop', 'pc')
for t0, x, d in [(52.4, 465, 'M8 50C30 -10 44 6 34 46S70 14 82 26 74 58 104 34 140 44 190 22'), (53.4, 742, 'M6 40C24 4 50 2 40 34S20 66 62 30 98 20 92 44 132 30 200 28')]:
    s += '<div class="el draw fade" data-t="%s-60" style="left:%dpx;top:680px;width:230px;height:70px"><svg viewBox="0 0 230 70" style="width:100%%;height:100%%"><path d="%s" fill="none" stroke="#1673D1" stroke-width="4.500" stroke-linecap="round"/></svg></div>\n' % (t0, x, d)
s += wh('51.4-60', 1070, 110, 470, 'Теперь можно подписать', 36, 'fromR', 'g')
s += wh('55-60', 1070, 270, 470, 'Подпись без замечаний<small>Она означает, что груз приехал целым и в полном количестве</small>', 34, 'fromR', 'r')
# 5. Куда поставить
s += fon('60-76.2', 'hranenie', 'dim')
s += zag('60.3-76', 60, 66, 'После приёмки', 'Куда поставить груз и кому написать?', 52)
for t0, x, n, usl, zon, kto, a in [(62.6, 60, 'karantin', 'Не сошлось количество', 'Карантин', 'ответственному<br>за закупку', 'nachalnik'), (69.2, 820, 'brak', 'Повреждён груз или упаковка', 'Зона брака', 'специалисту<br>по качеству', 'master')]:
    s += kart('%s-76' % t0, x, 200, 720, 630, n, 350, '', '50% 60%')
    s += box('%s-76' % t0, x + 34, 570, 660, 110, '<p style="font-weight:500;font-size:28px;color:#51647A">%s</p><b style="font-weight:700;font-size:44px;color:#0A2A57">%s</b>' % (usl, zon), 'fade')
    s += box('%s-76' % (t0 + 3.4), x + 34, 700, 650, 110, av(a) + '<span>Пишем %s</span>' % kto, 'fromB', 'ln', 'font-size:28px;font-weight:600;color:#0A2A57;line-height:1.25;border-top:1px solid #DCE7F3')
# 6. Повредили при разгрузке
s += fon('76-89.2', 'razgruzka')
s += zag('76.3-89', 80, 90, 'Особый случай', 'Груз повредили<br>при разгрузке', 60, 700)
for t0, y, z, tx in [(78.6, 300, 1, 'Останавливаем работу'), (81.4, 440, 2, 'Сразу звоним руководителю объекта'), (85, 610, 3, 'Он собирает комиссию, и она осматривает груз')]:
    s += wh('%s-89' % t0, 80, y, 580, ln(z, tx), 32, 'fromL')
# 7. Итог
s += fon('89-96', 'vorota', 'dim')
s += zag('89.2-96', 60, 70, 'Запомним порядок', 'Подпись ставят последней', 60)
for i, (n, a, p) in enumerate(zip(SH, ['vorota', 'zapis', 'zapis', 'vydacha'], ['30% 20%', '50% 50%;transform-origin:22% 30%;scale:1.7', '50% 50%;transform-origin:52% 72%;scale:1.7', '50% 60%'])):
    s += kart('%s-96' % [89.4, 90.4, 91.4, 93.2][i], 60 + i * 380, 260, 340, 480, a, 290, '<b style="margin-top:22px">%s</b>' % n, p, i + 1, 'pop', 'v' if i == 3 else '')
if __name__ == '__main__': write('rolik_mashina.html', 'Подпись ставят последней', s, DUR)
