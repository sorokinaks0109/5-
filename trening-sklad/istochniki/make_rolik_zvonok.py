"""Ролик «Когда можно выдать без заказа» (блок «Звонок на склад»). python3 make_rolik_zvonok.py -> rolik_zvonok.html"""
from rolik_stil import *
DUR = 94
F = 'font-family="Manrope" font-weight="700"'
TR = '<svg viewBox="0 0 24 24" style="width:100%;height:100%"><path fill="#fff" d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.100.4 2.300.6 3.600.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.600 21 3 13.400 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.300.2 2.500.6 3.600.1.4 0 .8-.2 1z"/></svg>'
# 0. Звонок
s = fon('0-9.2', 'nachalnik_shir')
s += box('0.3-9', 80, 90, 96, 96, TR, 'pop zv', '', 'background:#22A866;border-radius:50%;padding:24px;box-shadow:0 0 0 12px rgba(34,168,102,.25)')
s += zag('0.5-9', 210, 100, 'Звонит начальник цеха', '', 10, 500)
s += wh('1.8-9', 80, 230, 580, '«Срочно! Выдай без заказа, потом оформим!»', 40)
s += wh('4.8-9', 80, 430, 580, ln('✕', 'Заказа в системе нет', 'x'), 33, 'fromL')
s += zag('6.4-9', 80, 590, '', 'Выдать<br>или отказать?', 70, 640)
# 1. Пять случаев
s += fon('9-45.2', 'uchet', 'dim')
s += zag('9.2-45', 60, 60, 'Первый вопрос', 'Есть ли этот случай в списке?', 54)
ST = [15, 20.6, 25, 32, 38, 45]
for i, (n, a) in enumerate([('Система или связь не работает<br>дольше одной смены', 'sboy'), ('Авария на производственном<br>объекте', 'avariya'), ('Срок проекта на контроле ПАО «Газпром»,<br>и это записано в протоколе', 'srok'), ('Скоро остановится завоз<br>на автономное месторождение', 'zimnik'), ('Продажа неликвидов и вторичных ресурсов,<br>по которым пересматривают цену', 'nelikvid')]):
    y = 200 + i * 128
    s += box('%s-45' % ST[i], 60, y, 780, 112, '<i class="nm">%d</i><span>%s</span>' % (i + 1, n), 'fromL', 'wh ln', 'font-size:29px;line-height:1.3;padding:0 26px')
    s += box('%s-%s' % (ST[i], ST[i + 1]), 57, y - 3, 786, 118, '', 'fade', '', 'border:4px solid #FF9A57;border-radius:25px')
    s += pic('%s-%s' % (ST[i] + .2, ST[i + 1] + .2), 890, 200, 650, 624, a, '85% 45%' if a == 'avariya' else '50% 45%', 'fade')
# 2. Нет в списке
s += fon('45-54.2', 'zvonok_shir')
s += zag('45.2-54', 80, 100, 'Случая в списке нет', 'Отказываем', 76, 640)
for t0, y, n in [(48, 280, '«Срочно!»'), (49.6, 410, '«Начальник разрешил»'), (51, 540, '«Завтра оформим»')]:
    s += wh('%s-54' % t0, 80, y, 560, ln('✕', n, 'x'), 36, 'fromL')
s += wh('52-54', 80, 680, 560, 'Это не дает права выдать груз'.replace('дает', 'даёт'), 28, 'fade', 'k')
# 3. Документы
s += fon('54-68.2', 'soglas', 'dim')
s += zag('54.2-68', 60, 70, 'Второй вопрос', 'Случай в списке есть. А документы?', 54)
def dok(t, x, h, sub):
    return box(t, x, 220, 470, 400, '<div style="font-size:34px;font-weight:700;border-bottom:3px solid #FF9A57;padding-bottom:18px;line-height:1.2">%s</div><div style="font-size:27px;font-weight:500;color:#51647A;margin-top:20px;line-height:1.35">%s</div><div style="margin-top:34px;display:grid;gap:20px">%s</div>' % (h, sub, ''.join('<p style="height:6px;border-radius:3px;background:#E1EAF4;width:%d%%"></p>' % w for w in (100, 84, 93, 60))), 'fromB', 'wh', 'padding:30px 36px')
s += dok('56.6-68', 60, 'Письменное<br>обращение', 'К руководителю складского хозяйства')
s += dok('58.8-68', 560, 'Служебная<br>записка', 'С причиной отгрузки без заказа')
s += kart('60.8-68', 1060, 220, 480, 400, 'soglas', 230, '<p style="color:#0A2A57;font-weight:600">Записку согласует зам. гендиректора по закупкам</p>', '50% 50%')
s += wh('57.6-68', 60, 660, 970, '<span class="by">Для неликвидов и вторичных ресурсов</span>Нужна заявка на вывоз или график отгрузки', 28, 'fade')
s += wh('64.6-68', 1060, 660, 480, 'Чего-то не хватает?<small>Кладовщик ждёт документ</small>', 32, 'fromR', 'r')
# 4. Выдаём
s += fon('68-82.2', 'vydacha_shir', 'full', '50% 50%;left:12%')
s += zag('68.2-82', 80, 90, 'Всё на месте', 'Выдаём груз', 70, 640)
for t0, y, n, c in [(70, 240, 'Оформляем накладную или другой документ выдачи', ''), (72.4, 410, 'Сразу делаем запись в&nbsp;журнале', ''), (76, 580, 'Закрываем в системе до&nbsp;последнего рабочего дня месяца отгрузки', 'v')]:
    s += wh('%s-82' % t0, 80, y, 590, ln({240: 1, 410: 2, 580: 3}[y], n, c), 31, 'fromL')
cal = ''.join('<rect x="%d" y="%d" width="58" height="48" rx="10" fill="%s"/>' % (30 + (d % 7) * 66, 116 + (d // 7) * 62, '#1E9E62' if d == 32 else '#FDEFEA' if d % 7 > 4 else '#EFF5FB') for d in range(33))
s += box('74.6-82', 1190, 560, 350, 308, '<svg viewBox="0 0 520 458"><rect width="520" height="458" fill="#fff"/><text x="30" y="66" font-size="34" fill="#0A2A57" %s>Месяц отгрузки</text><path d="M30 90H490" stroke="#FF9A57" stroke-width="3"/>%s<path d="M309 387l12 13 22-26" stroke="#fff" stroke-width="6" fill="none"/></svg>' % (F, cal), 'fromR', 'pc')
# 5. Итог
s += fon('82-94', 'vydacha', 'dim')
s += zag('82.4-94', 60, 70, 'Запомним', 'Три вопроса, и только потом ответ', 58)
for i, (q, a, c, n, p) in enumerate([('Случай есть<br>в списке?', 'Нет: отказать', '#FDEDEA;color:#B3361F', 'uchet', '50% 25%'), ('Документы<br>на месте?', 'Нет: ждать', '#FFF3E0;color:#9A5B00', 'soglas', '50% 50%'), ('Запись<br>в журнале?', 'Есть: выдаём', '#E4F5EC;color:#157347', 'zvonok_k', '50% 100%;transform-origin:45% 100%;scale:1.5')]):
    s += kart('%s-94' % [84.6, 87, 89.4][i], 60 + i * 510, 230, 460, 580, n, 280, '<b style="margin-top:20px">%s</b><div style="background:%s;border-radius:14px;padding:12px 20px;font-size:28px;font-weight:600;margin-top:6px">%s</div>' % (q, c, a), p, i + 1)
if __name__ == '__main__': write('rolik_zvonok.html', 'Когда можно выдать без заказа', s, DUR)
