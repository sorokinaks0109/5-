"""Новый ролик «8 шагов» (rolik8.html) на основе анимаций rolik.html.
Что меняется по сравнению с прежним роликом:
- фон-чертёж, как в исторических роликах про Исикаву и «5 почему»;
- новые наклейки в стиле картинок курса (rolik8/st), вместо объёмных иконок;
- перед каждым шагом заставка: большая картинка шага (rolik8/sNN-*.jpg), плашка «Шаг N» и наклейка;
- время сцен берётся из озвучки rolik8/ozvuchka.mp3: SYNC задаёт пары [секунда голоса, секунда анимации],
  во время заставок анимация стоит на границе сцен (на экране только заставка), без «подтормаживания»;
- камера неподвижна, фон статичный: ролик чётче и легче сжимается.
Запуск: python3 make_rolik8.py  ->  rolik8.html ; запись: node tools/zapis_rolika.cjs 122.7 rolik8.html Ролик_8_шагов_без_звука.mp4 16
"""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(H, 'rolik.html'), encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    assert s.count(a) >= 1, 'не найдено: ' + a[:80]
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)

DUR = 122.7

# ---------- стиль: фон-чертёж ----------
rep(""" background:
  radial-gradient(circle,#ffffff1f 1.6px,transparent 2px) 0 0/40px 40px,
  radial-gradient(900px 600px at 28% 30%,#0a66b8 0%,transparent 70%),
  radial-gradient(900px 700px at 85% 80%,#007f93 0%,transparent 70%),
  linear-gradient(160deg,#00478D 0%,#05345f 55%,#042746 100%)}""",
""" background:
  linear-gradient(#ffffff14 1px,transparent 1px) 0 0/100px 100px,
  linear-gradient(90deg,#ffffff14 1px,transparent 1px) 0 0/100px 100px,
  linear-gradient(#ffffff08 1px,transparent 1px) 0 0/20px 20px,
  linear-gradient(90deg,#ffffff08 1px,transparent 1px) 0 0/20px 20px,
  radial-gradient(1000px 650px at 50% 42%,#1767C2 0%,#0D4F9F 55%,#0A3D7D 100%)}""")
# вместо бегущих полос — неподвижное «зерно» бумаги
rep("""#cv:before{content:'';position:absolute;inset:-200px;z-index:1;pointer-events:none;opacity:.12;
 background:repeating-linear-gradient(115deg,transparent 0 180px,#fff 180px 182px,transparent 182px 420px);animation:drift 30s linear infinite}""",
"""#cv:before{content:'';position:absolute;inset:0;opacity:.3;mix-blend-mode:soft-light;pointer-events:none;z-index:1;
 background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .6 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}""")
rep("@keyframes breathe{0%,100%{transform:translateY(0) rotate(0deg)}50%{transform:translateY(-7px) rotate(1.2deg)}}",
    "@keyframes breathe{0%,100%{transform:translateY(0) rotate(0deg)}50%{transform:translateY(-6px) rotate(1deg)}}")
rep("#track{position:absolute;left:0;right:0;bottom:0;height:140px;z-index:8;background:linear-gradient(transparent,#021a30cc 40%);",
    "#track{position:absolute;left:0;right:0;bottom:0;height:140px;z-index:8;background:linear-gradient(transparent,#06264fcc 40%);")
rep("</style></head>", """
/* заставки шагов: картинка-полароид, плашка, наклейка */
.ph{background:#fff;padding:14px 14px 0;box-shadow:0 22px 44px #0008}
.ph .im{overflow:hidden;background:#ddd}
.ph img{display:block;width:100%;height:100%;object-fit:cover}
.ph .cap{font:700 22px/1.25 'Manrope';color:var(--navy);padding:10px 6px 14px;text-align:center}
.ph.tape:before{content:'';position:absolute;left:50%;top:-16px;margin-left:-60px;width:120px;height:32px;background:#F4E9C8d9;box-shadow:0 2px 4px #0003;transform:rotate(-3deg);z-index:3}
.el.on.kb img{animation:kb 6s ease-out forwards}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.07)}}
.lab{display:inline-block;background:#0A2A57d9;color:#fff;font-weight:800;border:2px solid #ffffffcc;padding:12px 26px;position:relative;line-height:1.1}
.lab:before{content:'';position:absolute;left:-9px;top:-9px;right:-9px;bottom:-9px;pointer-events:none;
 background:linear-gradient(#fff,#fff) 0 0/18px 2px,linear-gradient(#fff,#fff) 0 0/2px 18px,linear-gradient(#fff,#fff) 100% 100%/18px 2px,linear-gradient(#fff,#fff) 100% 100%/2px 18px;background-repeat:no-repeat}
#cv.chap #cam>.el:not(.cp){opacity:0!important}
.cp{z-index:9}
.back path{fill:none;stroke:#FFB347;stroke-width:7;stroke-linecap:round}
</style></head>""")

# ---------- наклейки: новые картинки ----------
for old, new in [('lampa', 'lampa'), ('zayavki', 'zayavki'), ('papki', 'papki'), ('gruzovik', 'gruzovik'), ('telefon', 'telefon'),
                 ('planshet', 'planshet'), ('lupa', 'lupa'), ('beseda', 'zayavka'), ('mishen', 'mishen'), ('komanda', 'stikery'),
                 ('kalendar', 'kalendar'), ('standart', 'standart'), ('noutbuk', 'noutbuk'), ('filialy', 'filialy'), ('kubok', 'kubok')]:
    s = s.replace(f'data-src="rolik/{old}.png"', f'data-src="rolik8/st/{new}.png"')

def ph(img, w, h, cap=''):
    c = f'<div class="cap">{cap}</div>' if cap else '<div style="height:14px"></div>'
    return f'<div class="ph tape"><div class="im" style="width:{w}px;height:{h}px"><img src="rolik8/{img}.jpg" alt=""></div>{c}</div>'

# заставка: лампочка -> картинка-панорама
rep('<div class="el pop float" data-t="1.2-6" style="left:1260px;top:470px;width:220px;height:300px;--r:10deg"><img class="st" data-src="rolik8/st/lampa.png" alt=""></div>',
    '<div class="el fromR kb" data-t="2.4-6" style="left:1010px;top:440px;--r:4deg">' + ph('s00-zastavka', 440, 300) + '</div>')
# проблема: человечек -> картинка
rep('<div class="el fromL" data-t="6.2-17" style="left:80px;top:170px;width:240px;height:600px"><img class="st" data-src="rolik/klerk.png" alt=""></div>',
    '<div class="el fromL kb" data-t="6.2-17" style="left:40px;top:190px;--r:-3deg">' + ph('s01-problema', 360, 270, 'Инициатор заявки') + '</div>')

# ---------- тексты под новую озвучку ----------
rep('<div class="el pop" data-t="43.6-45" style="left:110px;top:580px;--r0:-10deg;--r:-1deg"><div class="tag" style="background:var(--green);font-size:24px">формулируем позитивно</div></div>', '')
rep('font-size:22px">сначала количество</div>', 'font-size:22px">мозговой штурм</div>')
rep('font-size:22px">никакой критики</div>', 'font-size:22px">без критики</div>')
rep('font-size:22px">записываем слово в слово</div>', 'font-size:22px">15 идей за полчаса</div>')
rep('data-t="76.8-85" style="left:1090px;top:150px;--r:-1deg"><div class="card" style="--c:var(--red);font-size:24px">Новая ИТ-система<small style="font-size:20px">год работы и большой бюджет</small>',
    'data-t="75.2-85" style="left:1090px;top:150px;--r:-1deg"><div class="card" style="--c:var(--red);font-size:24px">Новая информационная<br>система<small style="font-size:20px">много времени и денег</small>')
s = re.sub(r'\n <div class="el fromR" data-t="79-85"[^\n]*', '', s)          # «Ещё одна проверка»: в озвучке нет
rep('<div class="el pop" data-t="81.3-85" style="left:1090px;top:450px;', '<div class="el pop" data-t="79.5-85" style="left:1090px;top:340px;')
rep('<div class="el slam" data-t="82.4-85" style="left:1150px;top:640px;', '<div class="el slam" data-t="82.4-85" style="left:1150px;top:540px;')
rep("d.classList.toggle('red',(N[k][3]===2&&t>=76.8)||(N[k][3]===3&&t>=79));", "d.classList.toggle('red',N[k][3]===2&&t>=75.2);")
rep("if(N[k][3]===1&&t>=81.3){const z=eb(P(81.3,81.9))", "if(N[k][3]===1&&t>=79.5){const z=eb(P(79.5,80.1))")
s = re.sub(r'\n <div class="el fromB" data-t="90.6-94"[^\n]*', '', s)        # «Если нужны деньги»: в озвучке нет
# шаг 7: «было / стало» под фразы
rep('data-t="100.4-104" style="left:1080px;top:170px;', 'data-t="97.6-104" style="left:1080px;top:170px;')
rep('data-t="101.1-104" style="left:1290px;top:170px;', 'data-t="100-104" style="left:1290px;top:170px;')
# шаг 8: без стрелок-этапов и портала (их нет в озвучке), стандарт и самолётики к филиалам
s = re.sub(r'\n <div class="el fromL" data-t="10[4-6]\.\d-114" style="left:\d+px;top:160px"><div class="chev"[^\n]*', '', s)
rep('<div class="el fromT" data-t="107.4-114" style="left:110px;top:300px;width:230px;height:410px;--r:-4deg">',
    '<div class="el fromT" data-t="104.6-114" style="left:150px;top:170px;width:300px;height:480px;--r:-4deg">')
rep('<div class="el slam" data-t="108.2-114" style="left:80px;top:520px;', '<div class="el slam" data-t="105.4-114" style="left:120px;top:520px;')
s = re.sub(r'\n <div class="el pop" data-t="108.8-114"[^\n]*', '', s)
s = re.sub(r'\n <div class="el fromB" data-t="109.3-114"[^\n]*', '', s)
s = s.replace('data-t="110-114" style="z-index:4">', 'data-t="106.6-114" style="z-index:4">')
s = s.replace('<div class="el pop" data-t="109.6-114" style="left:1040px;', '<div class="el pop" data-t="106.4-114" style="left:1040px;')
s = s.replace('<div class="el pop" data-t="110.8-114" style="left:1360px;', '<div class="el pop" data-t="107.2-114" style="left:1360px;')
s = s.replace('<div class="el pop" data-t="111.2-114" style="left:1360px;', '<div class="el pop" data-t="107.6-114" style="left:1360px;')
s = s.replace('<div class="el pop" data-t="111.6-114" style="left:900px;', '<div class="el pop" data-t="108-114" style="left:900px;')
s = s.replace('<div class="el fromR" data-t="112-114" style="left:1080px;top:280px;', '<div class="el fromR" data-t="108.4-114" style="left:1080px;top:280px;')
rep("P(110.2+k*.4,110.9+k*.4)", "P(106.6+k*.4,107.3+k*.4)")
rep(' <div class="el full" data-t="106.6-114" style="z-index:4">',
    ' <div class="el" data-t="106.2-107.9" id="plane" style="left:0;top:0;width:170px;height:120px;z-index:6"><img class="st" data-src="rolik8/st/samolet.png" alt=""></div>\n <div class="el full" data-t="106.6-114" style="z-index:4">')
# итог: огонь, огнетушитель, росток с корнями и картинка вместо кубка
rep('<div class="el pop float" data-t="115.8-122" style="left:1200px;top:170px;width:260px;height:400px;--r:8deg"><img class="st" data-src="rolik8/st/kubok.png" alt=""></div>',
    '<div class="el pop shake" data-t="114.5-122" style="left:830px;top:60px;width:150px;height:180px;--r:-6deg"><img class="st" data-src="rolik8/st/ogon.png" alt=""></div>\n'
    ' <div class="el fromR kb" data-t="115.6-122" style="left:1060px;top:120px;--r:3deg">' + ph('s10-final', 430, 320, 'Убираем причину') + '</div>\n'
    ' <div class="el pop float" data-t="116.6-122" style="left:1360px;top:480px;width:150px;height:210px;--r:-8deg"><img class="st" data-src="rolik8/st/rostok.png" alt=""></div>')
rep('<div class="el pop" data-t="116.8-122" style="left:330px;top:520px;', '<div class="el pop" data-t="118.6-122" style="left:150px;top:560px;')


# проблема: сетка заявок и грузовик правее, чтобы не наезжать на картинку
s = s.replace('<div class="el" data-t="10.5-17" style="left:440px;top:160px"><div id="grid9"', '<div class="el" data-t="10.5-17" style="left:490px;top:160px"><div id="grid9"')
s = s.replace('<div class="el fromR bob" data-t="13.6-17" style="left:840px;top:290px;', '<div class="el fromR bob" data-t="13.6-17" style="left:900px;top:300px;')
s = s.replace('<div class="el pop" data-t="12.6-17" style="left:450px;top:680px;', '<div class="el pop" data-t="12.6-17" style="left:500px;top:680px;')

# ---------- заставки шагов (время по голосу: data-a) ----------
CH = [  # шаг, начало, конец (с голоса), картинка, наклейка, заголовок
    (1, 18.2, 20.4, 's02-5w1h', 'zayavka', 'Формулировка проблемы'),
    (2, 35.0, 37.6, 's03-dannye', 'noutbuk', 'Сбор информации о проблеме'),
    (3, 49.2, 51.4, 's04-ryba', 'lupa', 'Поиск корневых причин'),
    (4, 62.0, 64.6, 's05-shturm', 'lampa', 'Разработка вариантов решений'),
    (5, 70.3, 72.0, 's06-vybor', 'vesy', 'Выбор оптимального решения'),
    (6, 84.6, 87.0, 's07-plan', 'chasy', 'Разработка плана мероприятий'),
    (7, 92.2, 95.5, 's08-grafik', 'kubok', 'Реализация и мониторинг'),
    (8, 107.6, 110.6, 's09-tirazh', 'standart', 'Стандартизация и тиражирование'),
]
chap = '\n <!-- заставки шагов: время по голосу -->\n'
for n, a, b, img, st, title in CH:
    chap += (f' <div class="el cp fromR kb" data-a="{a}-{b}" style="left:530px;top:70px;--r:-2deg">' + ph(img, 600, 450) + '</div>\n'
             f' <div class="el cp pop" data-a="{a + .25}-{b}" style="left:370px;top:90px;--r0:-25deg;--r:-8deg"><div class="tag" style="background:var(--orange);font-size:34px">Шаг {n}</div></div>\n'
             f' <div class="el cp fromB" data-a="{a + .4}-{b}" style="left:0;top:610px;width:1600px;text-align:center"><div class="lab" style="font-size:44px">{title}</div></div>\n'
             f' <div class="el cp pop float" data-a="{a + .7}-{b}" style="left:1200px;top:300px;width:230px;height:230px;--r0:30deg;--r:6deg"><img class="st" data-src="rolik8/st/{st}.png" alt=""></div>\n')
# шаг 7: «если бы цель не была достигнута» — назад к шагу 1 или 2
chap += (' <div class="el cp fromR" data-a="102.8-107.5" style="left:1080px;top:560px;--r:1deg"><div class="card" style="--c:var(--orange);font-size:28px">Цель не достигнута?<small style="font-size:22px">возвращаемся к шагу 1 или 2</small></div></div>\n'
         ' <div class="el cp" data-a="104.6-107.5" id="backw" style="left:0;top:0"><svg class="back" width="1600" height="900" style="position:absolute;left:0;top:0;overflow:visible"><path id="backp" pathLength="1" d="M1075 640 C 760 700, 480 640, 260 735"/></svg></div>\n')
rep(' <div id="track">', chap + ' <div id="track">')

# ---------- время: голос -> анимация ----------
SYNC = [(0, 0), (7.3, 6.2), (10.2, 8.5), (12.0, 10.6), (13.4, 12.6), (14.8, 13.8), (15.3, 14.8), (18.2, 16.9),
        (18.21, 17.19), (20.4, 17.2), (22.0, 19.8), (23.8, 22.6), (27.4, 26.3), (34.4, 29.7), (35.0, 30.95),
        (35.01, 31.19), (37.6, 31.2), (40.2, 34.0), (41.4, 35.0), (43.6, 38.9), (44.6, 39.6), (45.5, 41.6), (48.6, 44.3), (49.2, 44.95),
        (49.21, 45.19), (51.4, 45.2), (55.4, 50.2), (56.4, 52.1), (61.9, 61.06), (62.0, 61.99),
        (62.01, 62.19), (64.6, 62.2), (70.3, 72.1),
        (70.31, 72.19), (72.0, 72.2), (74.4, 75.2), (77.6, 79.5), (82.4, 82.4), (84.6, 84.95),
        (84.61, 85.19), (87.0, 85.2), (91.9, 90.0), (92.2, 93.9),
        (92.21, 94.19), (95.5, 94.2), (101.3, 102.2), (107.6, 103.95),
        (107.61, 104.19), (110.6, 104.2), (112.3, 105.4), (113.0, 106.4), (115.2, 109.9), (115.21, 114.3),
        (116.6, 115.4), (118.7, 116.8), (DUR, 122)]
for (a0, b0), (a1, b1) in zip(SYNC, SYNC[1:]):
    assert a1 > a0 and b1 >= b0, (a0, a1, b0, b1)
syn = ',\n '.join(','.join(f'[{a},{b}]' for a, b in SYNC[i:i + 8]) for i in range(0, len(SYNC), 8))
s = re.sub(r'/\* Синхрон с озвучкой.*?return x\}\n', '/* Синхрон с озвучкой (rolik8/ozvuchka.mp3): пары [секунда голоса, секунда анимации], между ними — равномерно.\n'
           '   Во время заставок шагов анимация стоит на границе сцен, на экране только заставка. */\n'
           'const SYNC=[' + syn + '];\n'
           'function mapT(x){for(let i=1;i<SYNC.length;i++){const [T0,a0]=SYNC[i-1],[T1,a1]=SYNC[i];if(x<T1||i===SYNC.length-1)return a0+(Math.min(x,T1)-T0)*(a1-a0)/(T1-T0)}return x}\n', s, flags=re.S)
s = s.replace('const cv=document.getElementById(\'cv\'),DUR=123;', f"const cv=document.getElementById('cv'),DUR={DUR};")
s = s.replace('<div id="tm">0:00 / 2:03</div>', '<div id="tm">0:00 / 2:03</div>')
# камера неподвижна
s = re.sub(r'// границы сцен по звуку.*?\n(const SC=.*?\n)function camera\(\)\{.*?\n.*?\n', 'function camera(){}\n', s, flags=re.S)
# элементы по голосу (data-a) и анимации заставок
rep("const els=$$('.el').map(e=>({e,r:R(e.dataset.t)}));",
    "const els=$$('.el').map(e=>({e,r:R(e.dataset.t||e.dataset.a),au:!!e.dataset.a}));")
rep("function render(){t=mapT(T);camera();els.forEach(({e,r})=>e.classList.toggle('on',inR(t,r)));",
    "const CHW=[" + ','.join(f'[{a},{b}]' for _, a, b, *_ in CH) + "];\n"
    "const backp=document.getElementById('backp');\n"
    "function render(){t=mapT(T);camera();els.forEach(({e,r,au})=>e.classList.toggle('on',inR(au?T:t,r)));\n"
    " cv.classList.toggle('chap',CHW.some(([a,b])=>T>=a&&T<b));\n"
    " backp.style.strokeDasharray=1;backp.style.strokeDashoffset=1-eo(cl((T-104.6)/1.2));\n"
    " const bk=T>=104.6&&T<107.5;nodes.forEach((n,k)=>{if(k<2)n.firstChild.style.boxShadow=bk?`0 0 0 ${8+6*Math.sin(T*7)}px #FFB34799`:''});")
# самолётик от стандарта к филиалам
rep("/* 9. линии к филиалам */",
    "/* 9. самолётик от стандарта к филиалам */\nconst plane=$('#plane');A.push(()=>{const q=eio(P(106.2,107.6));plane.style.transform=`translate(${L(380,1000,q)}px,${L(330,330,q)-Math.sin(q*Math.PI)*170}px) rotate(${L(-12,14,q)}deg)`});\n/* 9. линии к филиалам */")
# дорожка шагов: границы шагов в новом времени анимации совпадают со старыми, финал после 114
s = s.replace("<title>8 шагов: история одной заявки</title>", "<title>8 шагов: история одной заявки (новая версия)</title>")
# озвучка для просмотра в браузере
s = s.replace("vo.src='rolik/voice.mp3'", "vo.src='rolik8/ozvuchka.mp3'")
open(os.path.join(H, 'rolik8.html'), 'w', encoding='utf-8').write(s)
print('rolik8.html готов, DUR', DUR)
