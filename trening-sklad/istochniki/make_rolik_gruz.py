"""Вступительный ролик «Груз, которого нет». python3 make_rolik_gruz.py -> rolik_gruz.html"""
from rolik_stil import *
DUR = 74
# 1. Понедельник
s = fon('0-13.2', 'vorota_zast', 'full', '50% 50%;left:6%') + fon('13-17.2', 'zapis', 'half', '70% 40%;transform-origin:70% 6%;scale:2.15')
s += zag('0.3-17', 80, 90, 'История одного насоса', 'Понедельник,<br>вечер', 70, 560)
s += wh('4.4-17', 80, 310, 560, '<span class="by">Водитель</span>«Подпиши скорее!»', 36)
s += wh('9.4-17', 80, 480, 560, '<span class="by">Накладная</span>Груз принят без замечаний<svg viewBox="0 0 300 50" style="display:block;width:220px;height:40px;margin-top:8px"><path d="M10 36Q40 -6 58 30T110 24T150 30T230 16L290 20" fill="none" stroke="#1673D1" stroke-width="5" stroke-linecap="round"/></svg>', 32, 'fromB')
s += wh('13-17', 80, 690, 560, ln('!', 'Утром заметили: угол ящика пробит', 'x'), 30, 'fromB', 'r')
# 2. На складе есть, в системе нет
s += fon('17-29.2', 'polka', 'half', '50% 50%')
s += zag('17.2-29', 80, 90, 'Вторник', 'Насосы стоят<br>на стеллаже', 64, 600)
s += wh('20-29', 80, 300, 560, '<span class="by">Насосы в системе</span><span style="display:block;background:#FDEDEA;color:#B3361F;border-radius:14px;padding:12px 20px;margin-top:4px">Не найдены</span>', 34, 'fromL')
s += wh('23.4-29', 80, 510, 560, 'В документах поставщика нашли ошибку', 32, 'fromL', 'k')
s += wh('25.4-29', 80, 665, 560, '<span class="by">Каждый решил</span>«Её исправит кто-то другой»', 32, 'fromL')
# 3. Звонок
s += fon('29-37.6', 'nachalnik_shir')
s += fon('37.4-43.2', 'vydacha_shir', 'full', '50% 50%;left:12%')
s += zag('29.2-43', 80, 110, 'Через две недели', 'Звонит начальник<br>цеха', 64, 700)
s += wh('32-43', 80, 340, 560, '<span class="by">Начальник цеха</span>«Выдай насос без заказа! Завтра всё оформим»', 36)
s += wh('38.4-43', 80, 610, 560, 'Кладовщик отдаёт насос', 34, 'fromB', 'r')
# 4. Проверка
s += fon('43-57.2', 'proverka_shir')
s += zag('43.2-57', 80, 90, 'Через месяц', 'На склад пришла<br>проверка', 64, 700)
for t0, y, a, b, c in [(46, 310, 'На стеллаже', 'Насоса нет', 'x'), (48.8, 460, 'В системе', 'Насоса никогда не было', 'x'), (51.8, 610, 'В накладной', 'Груз приехал целым', 'v')]:
    s += wh('%s-57' % t0, 80, y, 580, ln('✕' if c == 'x' else '✓', '<small style="margin:0">%s</small>%s' % (a, b), c), 34, 'fromB')
# 5. Груз, которого нет
s += fon('57-74', 'polka', 'dim')
s += '<div class="el fromB" data-t="57.2-62.5" style="left:20px;top:340px;width:1560px;text-align:center"><div class="ey" style="margin-bottom:18px">Так появился</div><div class="zg" style="font-size:112px">Груз, которого нет</div></div>\n'
s += zag('62.6-74', 60, 70, 'Груз, которого нет', 'Где мы потеряли этот груз?', 60)
for i, (n, q, a, p) in enumerate([('У ворот?', 'Когда подписали накладную', 'vorota', '50% 22%'), ('В документах?', 'Когда никто не исправил ошибку', 'uchet', '50% 25%'), ('На выдаче?', 'Когда отдали насос без&nbsp;заказа', 'vydacha', '50% 45%')]):
    s += kart('%s-74' % [65, 66.6, 68.2][i], 60 + i * 510, 240, 460, 530, a, 290, '<b style="margin-top:20px">%s</b><p>%s</p>' % (n, q), p, i + 1)
if __name__ == '__main__': write('rolik_gruz.html', 'Груз, которого нет', s, DUR)
