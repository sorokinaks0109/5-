"""Ролик «Груз завис: кому писать» (блок «Почему груз завис?»). python3 make_rolik_zavis.py -> rolik_zavis.html"""
import os
import make_rolik_mashina as M
from make_rolik_mashina import box, wh, pers, yash, E, H
DUR = 84
z = open(os.path.join(H, 'zavis.html'), encoding='utf-8').read()
s = M.BASE.replace('ПРИЁМКА ГРУЗА · ПОРЯДОК ДЕЙСТВИЙ', 'ОПРИХОДОВАНИЕ · КОМУ ПИСАТЬ')
s += '<svg width="0" height="0" style="position:absolute"><defs>' + z[z.index('<g id="g0">'):z.index('</defs>')] + '</defs></svg>\n'
ic = lambda i: '<use href="#g%d"/>' % i
F = 'font-family="Manrope" font-weight="800"'
# 0. На складе есть, в системе нет
s += box('0.3-9', 60, 130, 700, 540, '<svg viewBox="0 0 700 540"><rect width="700" height="540" fill="url(#sky)"/><rect y="440" width="700" height="100" fill="#A9B8C8"/><rect x="110" y="410" width="480" height="30" fill="#C98F4C"/><path d="M130 440h60v22h-60zM320 440h60v22h-60zM510 440h60v22h-60z" fill="#9A6830"/><g transform="translate(140 40) scale(3.500)">%s</g></svg>' % ic(0), 'fromL', 'card')
s += wh('1.2-9', 60, 700, 700, 'На складе груз есть', 44, 'fromB', 'text-align:center')
rows = ''.join('<g transform="translate(40 %d)"><rect width="620" height="86" rx="14" fill="%s"/><text x="28" y="56" font-size="33" fill="%s" %s>%s</text><text x="592" y="56" font-size="31" fill="%s" text-anchor="end" %s>%s</text></g>' % (130 + i * 100, bg, c, F, a, c2, F, b) for i, (a, b, bg, c, c2) in enumerate([('Фланцы', '60 штук', '#EAF2FB', '#0A2A57', '#0A2A57'), ('Арматура', '12 тонн', '#EAF2FB', '#0A2A57', '#0A2A57'), ('Задвижки', 'не найдены', '#FDE3DF', '#A5281A', '#A5281A')]))
s += box('2.6-9', 840, 130, 700, 540, '<svg viewBox="0 0 700 540"><rect width="700" height="540" fill="#fff"/><rect width="700" height="90" fill="#0A2A57"/><text x="40" y="58" font-size="35" fill="#fff" %s>Остатки в системе</text>%s</svg>' % (F, rows), 'fromR', 'card')
s += wh('3.6-9', 840, 700, 700, 'В системе его нет', 44, 'fromB', 'text-align:center;color:#A5281A')
s += E.stamp('6.4-9', 400, 540, 'Завис', 84, -5)
# 1. Что не сходится
s += E.lab('9.2-21', 60, 92, 'Главный вопрос: что не сходится?', 50, 'fromT')
for i, (n, r) in enumerate([('Накладная', ['12 штук', 'Подписи есть']), ('УПД', ['12 штук', 'Подписи есть']), ('Документы<br>о качестве', ['12 паспортов', 'Штамп есть']), ('Данные<br>в системе', ['12 штук', 'Счёта-фактуры нет'])]):
    x = 60 + i * 380; t0 = [13.6, 15, 16.2, 17.8][i]
    s += box('%s-21' % t0, x, 230, 345, 520, '<div style="height:116px;display:flex;align-items:center;font-size:37px;border-bottom:6px solid #F36F21">%s</div>' % n + ''.join('<div style="margin-top:34px;font-size:33px;%s">%s</div>' % ('background:#FDE3DF;color:#A5281A;border-radius:14px;padding:12px 14px;margin-left:-14px;margin-right:-14px' if i == 3 and j else '', v) for j, v in enumerate(r)) + '<div style="margin-top:34px;display:grid;gap:18px"><p style="height:9px;background:#D6E4F3;width:%d%%"></p><p style="height:9px;background:#D6E4F3;width:78%%"></p><p style="height:9px;background:#D6E4F3"></p></div>' % (95 - i * 8), 'fromB', 'wh', 'padding:22px 30px')
s += box('19.4-21', 1190, 220, 365, 540, '', 'fade', '', 'border:9px solid #D9432F;border-radius:28px')
# 2-5. Кому писать
s += E.lab('21.2-59', 60, 84, 'Кому писать?', 50, 'fromT')
ST = [21.6, 31.3, 40.3, 49.3, 59]
for i, (why, n, who, c) in enumerate([('Не то количество,<br><span style="white-space:nowrap">нет счёта-фактуры,</span><br><span style="white-space:nowrap">ошибка в документах</span>', 'nachalnik', 'Ответственный<br>за закупку', '#1673D1'), ('Груз повреждён, нет&nbsp;паспорта или&nbsp;маркировки', 'master', 'Специалист<br>по качеству', '#1673D1'), ('Забирали сами, и&nbsp;что-то случилось в&nbsp;дороге', 'logist', 'Специалист<br>по доставке', '#1673D1'), ('Всё сходится', 'kladovshchik', 'Кладовщик: приход<br>за 3 рабочих дня', '#1E9E62')]):
    x = 60 + i * 380; t0 = ST[i]
    s += box('%s-59' % t0, x, 200, 345, 640, '', 'fade', 'zona', 'border:4px solid #ffffff88')
    s += box('%s-%s' % (t0, ST[i + 1]), x - 6, 194, 357, 652, '', 'fade', '', 'border:9px solid #F36F21;border-radius:32px')
    s += box('%s-59' % (t0 + .3), x + 18, 218, 309, 184, '<span>%s</span>' % why, 'pop', 'wh', 'font-size:%dpx;line-height:1.3;display:flex;align-items:center;padding:0 16px' % (25 if i < 3 else 36))
    s += pers('%s-59' % (t0 + 2.6), x + 22, 418, 300, 310, n, 'fromB')
    s += box('%s-59' % (t0 + 3.2), x + 18, 730, 309, 92, '<span>%s</span>' % who, 'pop', 'tag', 'background:%s;font-size:28px;text-transform:none;letter-spacing:0;line-height:1.18;padding:0;display:flex;align-items:center;justify-content:center;text-align:center' % c)
# 6. Пока вопрос не решён
s += E.lab('59.2-72', 60, 92, 'Пока вопрос не решён', 50, 'fromT')
for t0, x, cv, zon, why, ys in [(61.6, 60, '#F2B632', 'Карантин', 'Не сошлось количество<br>или документы', yash(20, 60, 130, 110) + yash(170, 80, 100, 90)), (63.8, 560, '#FF7A66', 'Зона брака', 'Повреждение<br>или нет паспорта', yash(50, 20, 190, 160, True))]:
    s += box('%s-72' % t0, x, 210, 460, 620, '', 'fade', 'zona', 'border-color:%s' % cv)
    s += box('%s-72' % (t0 + .3), x + 40, 245, 380, 84, zon, 'pop', 'tag', 'background:%s;color:#0A2A57;font-size:42px;text-transform:none;letter-spacing:0;padding:0;display:flex;align-items:center;justify-content:center' % cv)
    s += box('%s-72' % (t0 + .6), x + 60, 370, 340, 240, '<svg viewBox="0 0 290 200" style="width:100%%;height:100%%">%s</svg>' % ys, 'fromB')
    s += box('%s-72' % (t0 + 1), x + 30, 660, 400, 130, '<span>%s</span>' % why, 'pop', 'wh', 'font-size:31px;display:flex;align-items:center;justify-content:center;text-align:center;padding:0')
s += box('66.6-72', 1070, 210, 470, 620, '<div style="font-size:88px;color:#0B5CAD">МХ-1</div><div style="font-size:35px;border-top:6px solid #F36F21;margin-top:14px;padding-top:20px">Принимаем<br>на ответственное<br>хранение</div><div style="margin-top:46px;display:grid;gap:24px"><p style="height:10px;background:#D6E4F3"></p><p style="height:10px;background:#D6E4F3;width:80%"></p><p style="height:10px;background:#D6E4F3;width:92%"></p></div>', 'fromR', 'wh', 'padding:34px 40px')
# 7. Итог
for i, n in enumerate(['Найти, что<br>не сходится', 'Написать тому,<br>кто поможет', 'Сделать это<br>сегодня']):
    s += box('%s-84' % [73.4, 75.8, 79][i], 60 + i * 510, 230, 460, 350, '<div style="width:120px;height:120px;border-radius:50%%;background:%s;color:#fff;font-size:64px;display:flex;align-items:center;justify-content:center">%d</div><span>%s</span>' % ('#1E9E62' if i == 2 else '#F36F21', i + 1, n), 'pop', 'wh', 'font-size:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;text-align:center')
s += E.lab('81-84', 420, 670, 'Груз сам себя не сдвинет', 56, 'pop')
if __name__ == '__main__': M.write('rolik_zavis.html', 'Груз завис: кому писать', s, DUR)
