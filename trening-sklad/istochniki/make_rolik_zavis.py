"""Ролик «Груз завис: кому писать» (блок «Почему груз завис?»). python3 make_rolik_zavis.py -> rolik_zavis.html"""
from rolik_stil import *
DUR = 84
# 0. На складе есть, в системе нет
s = fon('0-9.2', 'zavis_shir')
s += zag('0.3-9', 80, 90, 'Оприходование', 'Груз завис', 78, 640)
s += wh('1.2-9', 80, 240, 580, ln('✓', 'На складе груз есть', 'v'), 34, 'fromL')
row = lambda a, b, bad='': '<div style="display:flex;justify-content:space-between;padding:12px 18px;border-radius:12px;margin-top:8px;font-size:27px;font-weight:600;background:%s;color:%s"><span>%s</span><span>%s</span></div>' % (('#FDEDEA', '#B3361F') + (a, b) if bad else ('#F1F6FC', '#0A2A57') + (a, b))
s += wh('2.6-9', 80, 370, 580, '<span class="by">Остатки в системе</span>' + row('Фланцы', '60 штук') + row('Арматура', '12 тонн') + row('Задвижки', 'не найдены', 1), 27, 'fromL')
s += wh('3.6-9', 80, 680, 580, ln('✕', 'В системе его нет', 'x'), 34, 'fromL')
# 1. Что не сходится
s += fon('9-21.2', 'uchet', 'dim')
s += zag('9.2-21', 60, 70, 'Главный вопрос', 'Что именно не сходится?', 60)
for i, (n, r) in enumerate([('Накладная', ['12 штук', 'Подписи есть']), ('УПД', ['12 штук', 'Подписи есть']), ('Документы<br>о качестве', ['12 паспортов', 'Штамп есть']), ('Данные<br>в системе', ['12 штук', 'Счёта-фактуры нет'])]):
    bad = lambda j: i == 3 and j
    s += box('%s-21' % [13.6, 15, 16.2, 17.8][i], 60 + i * 380, 240, 340, 520, '<div style="height:100px;display:flex;align-items:center;font-size:33px;font-weight:700;border-bottom:3px solid #FF9A57">%s</div>' % n + ''.join('<div class="ln" style="margin-top:26px;gap:12px;font-size:%dpx;font-weight:600;white-space:nowrap%s"><i class="nm %s" style="width:36px;height:36px;font-size:19px">%s</i>%s</div>' % (25 if bad(j) else 28, ';color:#B3361F' if bad(j) else '', 'x' if bad(j) else 'v', '✕' if bad(j) else '✓', v) for j, v in enumerate(r)) + '<div style="margin-top:40px;display:grid;gap:18px">' + ''.join('<p style="height:6px;border-radius:3px;background:#E1EAF4;width:%d%%"></p>' % w for w in (95 - i * 8, 78, 100, 60 + i * 9)) + '</div>', 'fromB', 'wh', 'padding:20px 26px')
s += box('19.4-21', 1194, 234, 352, 532, '', 'fade', '', 'border:4px solid #FF7A66;border-radius:28px')
# 2-5. Кому писать
s += fon('21-59.2', 'hranenie', 'dim')
s += zag('21.2-59', 60, 60, 'Следующий шаг', 'Кому написать?', 54)
ST = [21.6, 31.3, 40.3, 49.3, 59]
for i, (why, n, who, c) in enumerate([('Не то количество, нет&nbsp;счёта-фактуры, ошибка в&nbsp;документах', 'nachalnik', 'Ответственный<br>за закупку', ''), ('Груз повреждён, нет&nbsp;паспорта или&nbsp;маркировки', 'master', 'Специалист<br>по качеству', ''), ('Забирали сами, и&nbsp;что-то случилось в&nbsp;дороге', 'logist', 'Специалист<br>по доставке', ''), ('Все документы сходятся', 'kladovshchik', 'Кладовщик: приход за&nbsp;3&nbsp;рабочих дня', 'v')]):
    x = 60 + i * 380; t0 = ST[i]
    s += box('%s-59' % t0, x, 190, 340, 650, '', 'fromB', 'kt')
    s += box('%s-59' % t0, x + 26, 214, 290, 140, '<span class="by" style="display:block;font-size:17px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#C4530E;margin-bottom:8px">%s</span>%s' % ('Если всё хорошо' if c else 'Если', why), 'fade', '', 'font-size:24px;font-weight:500;line-height:1.32;color:#2C4260')
    s += box('%s-59' % (t0 + 2.6), x, 384, 340, 330, '<img src="%srolik3/p_%s.png" alt="" style="position:absolute;left:0;right:0;margin:auto;bottom:0;height:315px;width:300px;object-fit:contain;object-position:50%% 100%%">' % (K, n), 'fade', '', 'position:relative;background:radial-gradient(circle at 50% 38%,#fff,#CFE2F6 62%,#A9CBEE)')
    s += box('%s-59' % (t0 + 3.2), x, 714, 340, 126, '<span>%s</span>' % who, 'fade', '', 'border-radius:0 0 24px 24px;background:%s;color:#fff;font-size:27px;font-weight:600;line-height:1.25;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 14px' % ('#1B8D58' if c else 'linear-gradient(90deg,#0B4A92,#1565BC)'))
    s += box('%s-%s' % (t0, ST[i + 1]), x - 6, 184, 352, 662, '', 'fade', '', 'border:4px solid #FF9A57;border-radius:29px')
# 6. Пока вопрос не решён
s += fon('59-72.2', 'uchet', 'dim')
s += zag('59.2-72', 60, 70, 'До ответа', 'Пока вопрос не решён, груз стоит отдельно', 54)
for t0, x, n, zon, why in [(61.6, 60, 'karantin', 'Карантин', 'Не сошлось количество или документы'), (63.8, 570, 'brak', 'Зона брака', 'Есть повреждение или нет паспорта')]:
    s += kart('%s-72' % t0, x, 220, 470, 590, n, 350, '<b>%s</b><p>%s</p>' % (zon, why), '50% 60%')
s += box('66.6-72', 1080, 220, 460, 590, '<span class="by" style="font-size:18px">Форма</span><div style="font-size:78px;font-weight:700;color:#0B5CAD;line-height:1.1">МХ-1</div><div style="font-size:30px;font-weight:500;border-top:3px solid #FF9A57;margin-top:18px;padding-top:22px;line-height:1.36">Склад принимает груз на&nbsp;ответственное хранение</div><div style="margin-top:44px;display:grid;gap:22px"><p style="height:6px;border-radius:3px;background:#E1EAF4"></p><p style="height:6px;border-radius:3px;background:#E1EAF4;width:80%"></p><p style="height:6px;border-radius:3px;background:#E1EAF4;width:92%"></p><p style="height:6px;border-radius:3px;background:#E1EAF4;width:64%"></p></div>', 'fromR', 'wh', 'padding:36px 40px')
# 7. Итог
s += fon('72-84', 'karantin', 'dim')
s += zag('72.4-84', 60, 70, 'Запомним три действия', 'Груз сам себя не сдвинет', 60)
for i, (n, a, p) in enumerate([('Найти, что<br>не сходится', 'uchet', '50% 25%'), ('Написать тому,<br>кто поможет', 'zapis', '60% 80%'), ('Сделать это<br>сегодня', 'zvonok_k', '50% 25%')]):
    s += kart('%s-84' % [73.4, 75.8, 79][i], 60 + i * 510, 240, 460, 530, a, 310, '<b style="margin-top:20px">%s</b>' % n, p, i + 1, 'pop', 'v' if i == 2 else '')
if __name__ == '__main__': write('rolik_zavis.html', 'Груз завис: кому писать', s, DUR)
