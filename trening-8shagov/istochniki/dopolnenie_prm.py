"""Дополнение тренинга практиками: визуальное управление, 5С, СОП, связь 8 шагов с PDCA и ПРМ.
Блок потерь сжат: «Три М» — одной строкой, потери 1–8 на двух слайдах, «Пример из практики» убран.
Слайдов остаётся 48 (QR на 2 и 46 не сдвигаются). Запуск один раз: python3 dopolnenie_prm.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, 'slides.html')
s = open(P, encoding='utf-8').read()
assert 'data-title="Визуальное управление"' not in s, 'уже применено'

def sec(n):
    """Текст слайда по старому номеру (от <!-- n --> до следующего комментария-номера)."""
    a = s.index(f'<!-- {n} -->')
    b = s.index(f'<!-- {n + 1} -->') if f'<!-- {n + 1} -->' in s else len(s)
    return a, b

LOGO = '<img class="logo" src="slaidy/logo.svg" alt="">'

VU = f'''<!-- 0 -->
<section class="slide" data-title="Визуальное управление">
  <div class="hd"><h2>Визуальное управление: проблема на виду</h2>{LOGO}</div>
  <div class="body" style="gap:18px">
    <div class="row" style="align-items:stretch">
      <div class="col" style="gap:14px">
        <div class="card term a" style="font-size:22px"><h3>Зачем стенд</h3>Быстро увидеть статусы, успехи и отклонения в работе подразделения. Не отчёт для проверки, а рабочий инструмент команды: физический или электронный.</div>
        <div class="vu3">
          <div class="card f"><b>Цели и показатели</b>план и факт, видно отклонение</div>
          <div class="card f"><b>Проблемы и риски</b>сюда попадает проблема, решение — за 10 рабочих дней</div>
          <div class="card f"><b>Задачи и статусы</b>кто, что, к какому сроку</div>
        </div>
        <div class="band f" style="font-size:23px">Стенд живой, только если его обновляют. Данные недельной давности — это уже история, а не управление</div>
      </div>
      <div class="col" style="flex:0 0 470px;gap:14px">
        <div class="picbox a" data-img="vu" style="min-height:300px;--d:.3s"></div>
        <div class="card fact f" style="font-size:20px"><h3>Связь с 8 шагами</h3><b>Шаг 0:</b> проблема записана в «Проблемы и риски». <b>Шаг 7:</b> статусы мероприятий видны на том же стенде.</div>
      </div>
    </div>
    <div class="src">Практика регулярного менеджмента «Визуальное управление»; <b>[4]</b> «Решение проблем», СУОД «Эталон»</div>
  </div>
</section>

'''

LOSS_A = f'''<!-- 0 -->
<section class="slide" data-title="Потери 1–4">
  <div class="hd"><h2>Потери 1–4</h2><span class="tag">суть · у нас · опыт</span>{LOGO}</div>
  <div class="body" style="padding-top:22px">
    <div class="loss4">
      <div class="l4 a"><div class="picbox" data-img="tsennost"></div><div class="lh"><i>1</i>Перепроизводство</div><p>Сделано больше или раньше, чем нужно клиенту. Оно считал её главной: она порождает остальные.</p><p class="our"><b>У нас:</b> отчёт, который никто не читает; материал на объект «с запасом».</p><p class="exp">СССР: план «по валу» в тоннах и рублях. Toyota: «точно вовремя».</p></div>
      <div class="l4 a" style="--d:.15s"><div class="picbox" data-img="zapasy"></div><div class="lh"><i>2</i>Избыточные запасы</div><p>Замороженные деньги. Запас как вода в реке: прячет камни — проблемы процесса.</p><p class="our"><b>У нас:</b> неликвиды, страховой запас «на всякий случай».</p><p class="exp">Toyota: канбан — пополняют только то, что уже забрали.</p></div>
      <div class="l4 a" style="--d:.3s"><div class="picbox" data-img="kantorovich"></div><div class="lh"><i>3</i>Лишняя транспортировка</div><p>Груз или документ перемещают, а ценности не прибавляется. Каждая перевалка — риск повреждения.</p><p class="our"><b>У нас:</b> груз через промежуточный склад вместо прямой поставки.</p><p class="exp">Канторович: линейное программирование против встречных перевозок, Нобелевская премия 1975.</p></div>
      <div class="l4 a" style="--d:.45s"><div class="picbox" data-img="gastev"></div><div class="lh"><i>4</i>Лишние движения</div><p>Поиск, лишние шаги, неудобное место. Перемещается человек, а не груз.</p><p class="our"><b>У нас:</b> кладовщик ищет инструмент; документ в одной из трёх папок.</p><p class="exp">Гастев, ЦИТ (1921): у инструмента своё место. Сегодня это 5С.</p></div>
    </div>
  </div>
</section>

'''

LOSS_B = f'''<!-- 0 -->
<section class="slide" data-title="Потери 5–8">
  <div class="hd"><h2>Потери 5–8</h2><span class="tag">суть · у нас · опыт</span>{LOGO}</div>
  <div class="body" style="padding-top:22px">
    <div class="loss4">
      <div class="l4 a"><div class="picbox" data-img="zasedanie"></div><div class="lh"><i>5</i>Лишняя обработка</div><p>Работа, за которую клиент не платит: лишние согласования, проверки, точность выше нужной.</p><p class="our"><b>У нас:</b> реестр и в Excel, и в системе; согласование в пять подписей.</p><p class="exp">Маяковский, «Прозаседавшиеся» (1922).</p></div>
      <div class="l4 a" style="--d:.15s"><div class="picbox" data-img="brak"></div><div class="lh"><i>6</i>Дефекты</div><p>Исправление, переделка, повреждения. Чем позже найден дефект, тем он дороже.</p><p class="our"><b>У нас:</b> повреждение МТР при перевалке; ошибка в номенклатуре и возврат.</p><p class="exp">Саратовская система БИП (1955). Toyota: дзидока — стоп при первом дефекте.</p></div>
      <div class="l4 a" style="--d:.3s"><div class="picbox" data-img="ozhidanie"></div><div class="lh"><i>7</i>Ожидания и простои</div><p>Люди, техника, документы ждут. Самая заметная и самая недооценённая потеря.</p><p class="our"><b>У нас:</b> машина ждёт кладовщика; заявка ждёт согласования.</p><p class="exp">Бригадный подряд Злобина (1970): меньше простоев в ожидании смежников.</p></div>
      <div class="l4 a" style="--d:.45s"><div class="picbox" data-img="briz"></div><div class="lh"><i>8</i>Неиспользованный интеллект</div><p>Знания и идеи людей не востребованы. Часто самая дорогая потеря.</p><p class="our"><b>У нас:</b> кладовщик знает, как ускорить приёмку, но его не спросили.</p><p class="exp">БРИЗ на советских заводах; в Toyota система предложений с 1951 года.</p></div>
    </div>
  </div>
</section>

'''

S5 = f'''<!-- 0 -->
<section class="slide" data-title="5С">
  <div class="hd"><h2>5С: сделать потери видимыми</h2>{LOGO}</div>
  <div class="body" style="gap:16px">
    <div class="s5">
      <div class="card f"><i>1</i><b>Сортировка</b>убрать всё лишнее</div>
      <div class="card f"><i>2</i><b>Соблюдение порядка</b>у каждой вещи своё место</div>
      <div class="card f"><i>3</i><b>Содержание в чистоте</b>уборка — это и осмотр</div>
      <div class="card f"><i>4</i><b>Стандартизация</b>правила для первых трёх</div>
      <div class="card f"><i>5</i><b>Совершенствование</b>поддерживать и улучшать</div>
    </div>
    <div class="row" style="align-items:stretch">
      <div class="col" style="gap:12px">
        <div class="card term f" style="font-size:22px"><h3>Это не уборка к проверке</h3>Когда у всего есть своё место, отклонение видно сразу: пустое место — значит, вещь взяли и не вернули, лишняя вещь — значит, что-то пошло не так.</div>
        <div class="card fact f" style="font-size:21px"><h3>Главная цель</h3>Сократить потери — поиск, лишние движения, ошибки и травмы — и создать основу для улучшений.</div>
      </div>
      <div class="col" style="flex:0 0 720px;gap:10px">
        <div class="s5pics"><div class="picbox a" data-img="stol-do"></div><div class="picbox a" data-img="stol-posle" style="--d:.2s"></div></div>
        <div class="chat f" style="font-size:22px"><span class="ic"></span><div>Найдите степлер на каждой картинке. Где быстрее?</div></div>
      </div>
    </div>
  </div>
</section>

'''

SOP = f'''<!-- 0 -->
<section class="slide" data-title="СОП">
  <div class="hd"><span class="stepbadge">ШАГ 8</span><h2 style="margin-left:18px">СОП: закрепляем лучший способ</h2>{LOGO}</div>
  <div class="body" style="gap:16px">
    <div class="row" style="align-items:stretch">
      <div class="col" style="gap:12px">
        <div class="card term a" style="font-size:22px"><h3>Стандартная операционная процедура</h3>Пошаговое описание лучшего способа выполнить повторяющуюся операцию, составленное вместе с исполнителями. Результат не зависит от того, кто работает.</div>
        <div class="band a" style="--d:.15s;font-size:25px;text-align:center">«Пиши, как делаешь. Делай, как написано»</div>
        <div class="card fact f" style="font-size:21px"><h3>СОП живая</h3>Работа идёт не так, как написано? Не работать «как привыкли», а сообщить и обновить СОП. Устаревшую СОП — тоже на стенд как проблему.</div>
      </div>
      <div class="col" style="flex:0 0 640px;gap:10px">
        <div class="sopcard a" style="--d:.25s">
          <div class="sh"><span class="casetag inv">Кейс · центральный склад</span><b>СОП «Приёмка МТР»</b></div>
          <div class="sr"><i>Цель</i>принять МТР за 2 рабочих дня без потерь качества</div>
          <div class="sr"><i>Область</i>центральный склад, все поставки МТР</div>
          <div class="sr"><i>Ответственные</i>кладовщик, инженер ВК, МОЛ, начальник смены</div>
          <div class="sr"><i>Ресурсы</i>зона приёмки, сканер, чек-лист простых позиций</div>
          <div class="sr"><i>Шаги</i>разгрузка → запись на ВК по слоту → проверка → параллельное согласование акта → размещение</div>
          <div class="sr miss"><i>?</i><span class="q">какого раздела не хватает?</span><span class="ans">Контроль результата: срок приёмки каждой поставки — на стенде</span></div>
        </div>
        <div class="chat f" style="font-size:21px"><span class="ic"></span><div>Какого раздела не хватает в этой СОП? Ответ в чат</div></div>
      </div>
    </div>
    <div class="src">Разделы СОП: цель, область применения, ответственные, ресурсы и оборудование, пошаговое описание, контроль результата</div>
  </div>
</section>

'''

PDCA = f'''<!-- 0 -->
<section class="slide" data-title="8 шагов и PDCA">
  <div class="hd"><h2>8 шагов — это цикл PDCA</h2><span class="tag">как это связано с практиками регулярного менеджмента</span>{LOGO}</div>
  <div class="body" style="gap:16px">
    <div class="pdca">
      <div class="card f" style="--c:var(--blue)"><b>P · Планируй</b><span class="st">Шаги 1–6</span>проблема, данные, причины, решения, план<em>Целеполагание · Проведение совещаний</em></div>
      <div class="card f" style="--c:var(--sky)"><b>D · Делай</b><span class="st">Шаг 7</span>реализация мероприятий<em>Делегирование · Обратная связь</em></div>
      <div class="card f" style="--c:var(--cyan)"><b>C · Проверяй</b><span class="st">Шаг 7</span>мониторинг «было – стало»<em>Визуальное управление · Линейный обход · Обсуждение эффективности</em></div>
      <div class="card f" style="--c:var(--orange,#E07A2E)"><b>A · Улучшай</b><span class="st">Шаг 8</span>стандарт и тиражирование<em>СОП · разметка · 5С</em></div>
    </div>
    <div class="band navy f" style="font-size:24px">Практики регулярного менеджмента — это рабочие ритуалы, а 8 шагов — способ решить проблему, которую эти ритуалы помогли увидеть</div>
  </div>
</section>

'''

# --- правки по старым номерам (с конца, чтобы не сдвигались позиции) ---
# 45 «Итоги»: перед ним PDCA
a, b = sec(45); s = s[:a] + PDCA + s[a:]
# 40 «Шаг 8»: после него СОП
a, b = sec(40); s = s[:b] + SOP + s[b:]
# 19 «Пример из практики»: убрать, на его место 5С
a, b = sec(19); s = s[:a] + S5 + s[b:]
# 18 «Как охотиться»: способы и «как не надо»
a, b = sec(18)
t = s[a:b]
old = '<div class="card f" style="font-size:22px"><b>Инструмент ничего не меняет сам.</b> Он делает видимым то, что раньше считалось нормальной работой. Дальше подключаются 5 почему, Исикава, 5С, СОП.</div>'
assert old in t
t = t.replace(old, '<div class="card f" style="font-size:21px"><b>Чем искать:</b> «иди и смотри», хронометраж, карта потока создания ценности, диаграмма «спагетти», фотография рабочего дня, чек-листы. <b>Инструмент делает видимым</b> то, что считалось нормальной работой.</div>\n'
              '        <div class="card warn f" style="font-size:20px"><h3>Как не надо</h3>Искать потери в людях: их начнут прятать. «Сокращение потерь = сокращение людей». Убрать потерю у себя и передать соседям. Решение дороже самой потери.</div>')
t = t.replace('<div class="band f" style="font-size:24px">Сначала убрать потери, потом покупать оборудование. Автоматизированный бардак остаётся бардаком</div>',
              '<div class="band f" style="font-size:22px">Сначала убрать потери, потом покупать оборудование</div>')
s = s[:a] + t + s[b:]
# 14–17: две страницы потерь
a, _ = sec(14); _, b = sec(17); s = s[:a] + LOSS_A + LOSS_B + s[b:]
# 12 «Три М»: убрать
a, b = sec(12); s = s[:a] + s[b:]
# 11 «Ценность и потери»: мура и мури одной строкой
old = '<div class="card f" style="font-size:22px"><b>Потери ≠ затраты.</b> Затраты тратим сознательно и оптимизируем. Потери убираем совсем.</div>'
assert old in s
s = s.replace(old, old + '\n            <div class="card f" style="font-size:20px"><b>Ещё два «М».</b> Мура — неравномерность: то аврал, то простой (в СССР — штурмовщина). Мури — перегрузка людей и техники. Пики снова порождают потери.</div>')
# 9 → после него ВУ
a, b = sec(9); s = s[:b] + VU + s[b:]
# программа (слайд 3)
s = s.replace('<td>Откуда взялась методология: история и НМД компании</td><td>Проблема = возможность</td>',
              '<td>Откуда взялась методология: история и НМД компании</td><td>Проблема = возможность, стенд ВУ</td>')
s = s.replace('<td>Где прячутся проблемы: потери, советский и мировой опыт</td><td>8 видов потерь, три «М»</td>',
              '<td>Где прячутся проблемы: потери, советский и мировой опыт</td><td>8 видов потерь, 5С</td>')
s = s.replace('<td>Шаги 6–8: внедрить, проверить, закрепить</td><td>План, мониторинг, стандарт, отчёт А3</td>',
              '<td>Шаги 6–8: внедрить, проверить, закрепить</td><td>План, мониторинг, СОП, отчёт А3</td>')
# инструменты на шагах
s = s.replace('<tr class="f"><td class="k">0</td><td>Видим проблему</td><td>8 видов потерь, стенд ВУ</td></tr>',
              '<tr class="f"><td class="k">0</td><td>Видим проблему</td><td>8 видов потерь, <b>5С</b>, <b>стенд визуального управления</b></td></tr>')
s = s.replace('<td>План со статусами, «было – стало», СОП, <b>отчёт А3</b> после каждого шага</td>',
              '<td>План со статусами, «было – стало», <b>СОП</b>, <b>отчёт А3</b> после каждого шага</td>')
# перенумеровать комментарии
k = [0]
def rn(m):
    k[0] += 1; return f'<!-- {k[0]} -->\n'
s = re.sub(r'<!-- \d+ -->\n', rn, s)
s2 = re.sub(r'(?m)^<section class="slide', '<!-- @ -->\n<section class="slide', s)  # проверка числа слайдов
n = s.count('<section class="slide')
open(P, 'w', encoding='utf-8').write(s)
print('слайдов:', n, '; комментариев-номеров:', k[0])
