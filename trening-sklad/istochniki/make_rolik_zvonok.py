"""Ролик «Когда можно выдать без заказа» (блок «Звонок на склад»). python3 make_rolik_zvonok.py -> rolik_zvonok.html"""
import make_rolik_mashina as M
from make_rolik_mashina import box, wh, pers, E
DUR = 94
s = M.BASE.replace('ПРИЁМКА ГРУЗА · ПОРЯДОК ДЕЙСТВИЙ', 'ВНЕСИСТЕМНЫЙ ОТПУСК · КОГДА МОЖНО') + '<style>@keyframes zv{0%,55%,100%{transform:none}65%{transform:rotate(-7deg)}75%{transform:rotate(7deg)}85%{transform:rotate(-4deg)}}.zv{animation:zv 1.1s infinite;transform-origin:center}</style>'
F = 'font-family="Manrope" font-weight="800"'
TR = '<path transform="translate(60 60) scale(13)" fill="#fff" d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.100.4 2.300.6 3.600.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.600 21 3 13.400 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.300.2 2.500.6 3.600.1.4 0 .8-.2 1z"/>'
# 0. Звонок
s += box('0.3-9', 90, 220, 420, 420, '<svg class="zv" viewBox="0 0 430 430" style="width:100%%;height:100%%"><circle cx="215" cy="215" r="205" fill="#22B36F" stroke="#fff" stroke-width="10"/>%s</svg>' % TR, 'pop')
s += pers('1-9', 1115, 210, 470, 620, 'nachalnik')
s += wh('1.8-9', 580, 230, 520, '«Срочно!<br>Выдай без заказа,<br>потом оформим!»', 50, 'pop')
s += wh('4.8-9', 580, 510, 520, 'Заказа в системе нет', 42, 'fromB', 'color:#A5281A;border-left:12px solid #D9432F')
s += E.stamp('6.4-9', 330, 690, 'Выдать или отказать?', 58, -3)
# 1. Пять случаев
s += E.lab('9.2-45', 60, 84, 'Есть ли этот случай в списке?', 50, 'fromT')
ST = [15, 20.6, 25, 32, 38, 45]
S = lambda body: '<svg viewBox="0 0 430 430" style="width:100%;height:100%"><rect width="430" height="430" fill="url(#sky)"/>' + body + '</svg>'
IC = [
 S('<rect x="60" y="80" width="310" height="210" rx="18" fill="#0A2A57"/><rect x="80" y="100" width="270" height="170" fill="#EAF2FB"/><path d="M190 290h50v40h-50z" fill="#33475E"/><rect x="130" y="328" width="170" height="18" rx="8" fill="#33475E"/><path d="M165 135l100 100M265 135L165 235" stroke="#D9432F" stroke-width="24" stroke-linecap="round"/>'),
 S('<path d="M215 60L385 350H45Z" fill="#F2B632" stroke="#0A2A57" stroke-width="14" stroke-linejoin="round"/><path d="M205 150h22l-5 110h-12z" fill="#0A2A57" stroke="#0A2A57" stroke-width="8" stroke-linejoin="round"/><circle cx="216" cy="302" r="16" fill="#0A2A57"/>'),
 S('<rect x="95" y="50" width="240" height="330" rx="10" fill="#fff" stroke="#9FB4CA" stroke-width="4"/><text x="215" y="108" font-size="36" text-anchor="middle" fill="#0A2A57" %s>Протокол</text><path d="M125 130H305" stroke="#F36F21" stroke-width="7"/><path d="M125 172H305M125 206H280" stroke="#C9D6E4" stroke-width="10"/><rect x="118" y="232" width="194" height="56" rx="8" fill="#FFF1E7" stroke="#F36F21" stroke-width="4"/><text x="215" y="270" font-size="29" text-anchor="middle" fill="#B84E0C" %s>Срок</text><path d="M125 330H200M230 330H305" stroke="#0A2A57" stroke-width="5"/>' % (F, F)),
 S('<path d="M0 300Q110 250 220 290T430 270V430H0Z" fill="#fff"/><path d="M150 430L200 285H235L300 430Z" fill="#8FA5BC"/><path d="M218 300v28M222 350v40" stroke="#fff" stroke-width="8"/><g stroke="#1673D1" stroke-width="13" stroke-linecap="round"><path d="M215 55V225M141 98L289 182M289 98L141 182"/><path d="M193 72l22 20 22-20M193 208l22-20 22 20M146 122l28-8-7-28M284 158l-28 8 7 28M284 122l-28-8 7-28M146 158l28 8-7 28" fill="none" stroke-width="9"/></g>'),
 S('<path d="M70 200L200 70H350V220L220 350Z" fill="#1E9E62" stroke="#fff" stroke-width="10" stroke-linejoin="round"/><circle cx="305" cy="115" r="20" fill="#fff"/><g transform="rotate(-45 215 215)"><text x="205" y="242" font-size="58" text-anchor="middle" fill="#fff" %s>Цена</text></g>' % F)]
for i, n in enumerate(['Система или связь не работает<br>дольше одной смены', 'Авария на производственном<br>объекте', 'Срок проекта на контроле ПАО «Газпром»,<br>и это записано в протоколе', 'Скоро остановится завоз<br>на автономное месторождение', 'Продажа неликвидов и вторичных ресурсов,<br>по которым пересматривают цену']):
    y = 200 + i * 128
    s += box('%s-45' % ST[i], 60, y, 930, 112, '<i style="font-style:normal;flex:none;width:68px;height:68px;border-radius:50%%;background:#F36F21;color:#fff;display:flex;align-items:center;justify-content:center;font-size:36px">%d</i><span>%s</span>' % (i + 1, n), 'fromL', 'wh', 'font-size:33px;display:flex;align-items:center;gap:26px;padding:0 26px')
    s += box('%s-%s' % (ST[i] + .2, ST[i + 1]), 1050, 250, 490, 490, IC[i], 'fade', 'card')
# 2. Нет в списке
s += E.lab('45.2-54', 60, 92, 'Случая в списке нет', 50, 'fromT')
for t0, y, n in [(48, 230, '«Срочно!»'), (49.6, 390, '«Начальник разрешил»'), (51, 550, '«Завтра оформим»')]:
    s += wh('%s-54' % t0, 60, y, 760, '<span style="display:flex;align-items:center;gap:26px"><i style="font-style:normal;width:76px;height:76px;border-radius:50%%;background:#D9432F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:44px">✕</i>%s</span>' % n, 50, 'fromL')
s += pers('45.8-54', 1130, 330, 420, 540, 'kladovshchik')
s += E.stamp('46.6-54', 900, 200, 'Отказать', 84, -5)
# 3. Документы
s += E.lab('54.2-68', 60, 92, 'Случай в списке есть. А документы?', 50, 'fromT')
def dok(t, x, h, sub, pech=''):
    return box(t, x, 210, 560, 440, '<div style="font-size:39px;border-bottom:6px solid #F36F21;padding-bottom:16px">%s</div><div style="font-size:28px;font-weight:700;color:#51647A;margin-top:20px">%s</div><div style="margin-top:34px;display:grid;gap:22px"><p style="height:10px;background:#D6E4F3"></p><p style="height:10px;background:#D6E4F3;width:84%%"></p></div>' % (h, sub), 'fromB', 'wh', 'padding:30px 38px')
s += dok('56.6-68', 60, 'Письменное обращение', 'Руководителю складского хозяйства')
s += dok('58.8-68', 680, 'Служебная записка', 'С причиной отгрузки без заказа')
s += E.stamp('60.8-68', 755, 508, 'Согласовано:<br>зам. гендиректора<br>по закупкам', 30, -4)
s += wh('64.6-68', 1290, 240, 260, 'Чего-то<br>не хватает?<br><span style="color:#B84E0C">Ждём</span>', 35, 'fromR', 'padding:20px 24px')
s += wh('57.6-68', 60, 700, 1180, 'Для неликвидов и вторичных ресурсов: заявка на вывоз или график отгрузки', 27, 'fade')
# 4. Выдаём
s += E.lab('68.2-82', 60, 92, 'Всё на месте: выдаём', 50, 'fromT')
for t0, y, c, n in [(70, 220, '#F36F21', 'Оформляем накладную<br>или другой документ выдачи'), (72.4, 400, '#F36F21', 'Сразу делаем запись<br>в журнале'), (76, 580, '#1E9E62', 'Закрываем в системе<br>до последнего рабочего<br>дня месяца отгрузки')]:
    s += wh('%s-82' % t0, 60, y, 780, n, 40, 'fromL', 'border-left:14px solid %s;padding:24px 30px' % c)
cal = ''.join('<rect x="%d" y="%d" width="58" height="50" rx="8" fill="%s"/>' % (30 + (d % 7) * 66, 130 + (d // 7) * 62, '#1E9E62' if d == 32 else '#FDE3DF' if d % 7 > 4 else '#EAF2FB') for d in range(35) if d < 33 or 0)
s += box('74.6-82', 900, 250, 520, 480, '<svg viewBox="0 0 520 480"><rect width="520" height="480" fill="#fff"/><rect width="520" height="96" fill="#D9432F"/><text x="260" y="64" font-size="42" fill="#fff" text-anchor="middle" %s>Месяц отгрузки</text>%s<path d="M309 402l12 13 22-26" stroke="#fff" stroke-width="8" fill="none"/></svg>' % (F, cal), 'fromR', 'card')
# 5. Итог
for i, (q, a, c) in enumerate([('Случай есть<br>в списке?', 'Нет: отказать', '#D9432F'), ('Документы<br>на месте?', 'Нет: ждать', '#F2A516'), ('Запись<br>в журнале?', 'Есть: выдаём', '#1E9E62')]):
    s += box('%s-94' % [84.6, 87, 89.4][i], 60 + i * 510, 200, 460, 480, '<div style="width:120px;height:120px;border-radius:50%%;background:#F36F21;color:#fff;font-size:64px;display:flex;align-items:center;justify-content:center">%d</div><span>%s</span><div style="background:%s;color:#fff;border-radius:18px;padding:14px 26px;font-size:36px">%s</div>' % (i + 1, q, c, a), 'pop', 'wh', 'font-size:47px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;text-align:center')
s += E.lab('91.2-94', 455, 750, 'Три вопроса, потом ответ', 52, 'pop')
if __name__ == '__main__': M.write('rolik_zvonok.html', 'Когда можно выдать без заказа', s, DUR)
