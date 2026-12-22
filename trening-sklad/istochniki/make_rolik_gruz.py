"""Вступительный ролик «Груз, которого нет». python3 make_rolik_gruz.py -> rolik_gruz.html"""
import os
import make_rolik_mashina as M
from make_rolik_mashina import box, wh, pers, crop, E, H, K
DUR = 74
z = open(os.path.join(H, 'zavis.html'), encoding='utf-8').read()
s = M.BASE.replace('ПРИЁМКА ГРУЗА · ПОРЯДОК ДЕЙСТВИЙ', 'ИСТОРИЯ ОДНОГО НАСОСА')
s += '<svg width="0" height="0" style="position:absolute"><defs>' + z[z.index('<g id="g0">'):z.index('</defs>')] + '</defs></svg>\n'
F = 'font-family="Manrope" font-weight="800"'
obj = lambda t, x, y, w, h, n, a: box(t, x, y, w, h, '<img src="%srolik3/o_%s.png" alt="" style="width:100%%;height:100%%;object-fit:contain">' % (K, n), a)
def polka(n):   # стеллаж: n насосов в ящиках на средней полке
    b = lambda x, y, w=130, h=96: '<rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="#DDB071" stroke="#9A6830" stroke-width="4"/><path d="M%d %dh%d" stroke="#B07C3F" stroke-width="4"/>' % (x, y, w, h, x, y + h // 2, w)
    pump = lambda x, y: '<rect x="%d" y="%d" width="150" height="132" rx="8" fill="#fff" stroke="#1673D1" stroke-width="4"/><g transform="translate(%d %d) scale(1.1)"><use href="#g1"/></g>' % (x, y, x + 9, y + 8)
    empty = '<rect x="414" y="222" width="150" height="132" rx="8" fill="#FDE3DF" stroke="#D9432F" stroke-width="5" stroke-dasharray="14 10"/><text x="489" y="312" font-size="66" fill="#D9432F" text-anchor="middle" %s>?</text>' % F
    return ('<svg viewBox="0 0 700 540"><rect width="700" height="540" fill="url(#sky)"/><rect y="500" width="700" height="40" fill="#A9B8C8"/>'
            + b(110, 74) + b(270, 74) + b(470, 74) + pump(166, 222) + (pump(414, 222) if n == 2 else empty) + b(110, 398) + b(330, 398) + b(490, 398)
            + '<g fill="#0B5CAD"><rect x="60" y="30" width="22" height="476"/><rect x="618" y="30" width="22" height="476"/></g><g fill="#F36F21"><rect x="60" y="170" width="580" height="18"/><rect x="60" y="354" width="580" height="18"/><rect x="60" y="494" width="580" height="14"/></g></svg>')
# 1. Понедельник
s += E.lab('0.3-17', 60, 92, 'Понедельник, вечер', 50, 'fromT')
s += obj('0.8-17', 50, 210, 720, 400, 'fura', 'fromL')
s += pers('3.4-17', 770, 330, 360, 500, 'proveryayushchiy', 'fromB')
s += pers('7.6-17', 1180, 330, 370, 500, 'kladovshchik', 'fromR')
s += wh('4.4-17', 780, 200, 420, '«Подпиши скорее!»', 37, 'pop')
s += box('9.4-17', 90, 640, 600, 190, '<div style="font-size:36px">Транспортная накладная</div><div style="font-size:32px;font-weight:700;margin-top:12px">Груз принят без замечаний</div><svg viewBox="0 0 300 50" style="width:280px;height:48px;margin-top:6px"><path d="M10 36Q40 -6 58 30T110 24T150 30T230 16L290 20" fill="none" stroke="#0B5CAD" stroke-width="6" stroke-linecap="round"/></svg>', 'fromB', 'wh', 'padding:20px 30px')
s += wh('13-17', 1220, 200, 330, 'Угол ящика пробит', 34, 'pop', 'color:#A5281A;border-left:12px solid #D9432F')
# 2. На складе есть, в системе нет
s += E.lab('17.2-29', 60, 92, 'Вторник', 50, 'fromT')
s += box('17.6-29', 60, 210, 700, 540, polka(2), 'fromL', 'card')
s += box('20-29', 840, 210, 700, 250, '<div style="font-size:40px">Насосы в системе</div><div style="margin-top:26px;background:#FDE3DF;color:#A5281A;border-radius:16px;padding:22px 28px;font-size:42px">Не найдены</div>', 'fromR', 'wh', 'padding:30px 38px')
s += wh('23.4-29', 840, 500, 700, 'В документах поставщика ошибка', 36, 'fromR', 'border-left:12px solid #F36F21')
s += wh('25.4-29', 840, 640, 700, '«Её исправит кто-то другой»', 42, 'pop')
# 3. Звонок
s += E.lab('29.2-43', 60, 92, 'Через две недели', 50, 'fromT')
s += pers('29.8-43', 60, 260, 470, 570, 'nachalnik', 'fromL')
s += wh('32-43', 540, 220, 560, '«Выдай насос без заказа!<br>Завтра всё оформим»', 38, 'pop')
s += pers('37.6-43', 1130, 330, 410, 500, 'kladovshchik', 'fromR')
s += obj('39.4-43', 610, 440, 440, 390, 'pogruzchik', 'fromR')
# 4. Проверка
s += E.lab('43.2-57', 60, 92, 'Через месяц пришла проверка', 50, 'fromT')
s += box('43.8-57', 60, 210, 620, 478, polka(1), 'fromL', 'card')
for t0, y, a, b in [(46, 210, 'На стеллаже', 'Насоса нет'), (48.8, 380, 'В системе', 'Насоса не было'), (51.8, 550, 'В накладной', 'Груз приехал целым')]:
    s += box('%s-57' % t0, 730, y, 480, 140, '<div style="font-size:28px;color:#51647A">%s</div><div style="font-size:37px;margin-top:6px;color:%s">%s</div>' % (a, '#0A2A57' if 'целым' in b else '#A5281A', b), 'fromB', 'wh', 'padding:22px 30px')
s += pers('44.6-57', 1235, 300, 325, 530, 'logist')
# 5. Груз, которого нет
s += box('57.2-74', 200, 120, 1200, 190, '<div class="stamp" style="font-size:92px;transform:rotate(-2deg);display:inline-block">Груз, которого нет</div>', 'pop', '', 'display:flex;align-items:center;justify-content:center')
for i, (n, q) in enumerate([('У ворот?', 'Когда подписали накладную'), ('В документах?', 'Когда никто не исправил ошибку'), ('На выдаче?', 'Когда отдали насос без&nbsp;заказа')]):
    s += box('%s-74' % [65, 66.6, 68.2][i], 60 + i * 510, 400, 460, 300, '<div style="font-size:52px;color:#0B5CAD">%s</div><div style="font-size:33px;font-weight:700;margin-top:18px">%s</div>' % (n, q), 'fromB', 'wh', 'padding:34px;display:flex;flex-direction:column;justify-content:center;text-align:center;border-top:14px solid #F36F21')
s += E.lab('62.6-74', 415, 755, 'Где мы потеряли этот груз?', 54, 'pop')
if __name__ == '__main__': M.write('rolik_gruz.html', 'Груз, которого нет', s, DUR)
