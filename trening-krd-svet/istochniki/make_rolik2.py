"""Собирает два исторических ролика-коллажа: rolik_ishikawa.html и rolik_ono.html.
Общий движок (стиль чертежа, фото-полароиды, скотч, анимация по таймлайну) + сцены каждого ролика.
Время появления каждого элемента задаёт data-t="начало-конец" в секундах."""
import os
H = os.path.dirname(os.path.abspath(__file__))

HEAD = r'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<style>
@font-face{font-family:'Manrope';font-weight:400 800;src:url(fonts/manrope-cyr.woff2) format('woff2');unicode-range:U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:'Manrope';font-weight:400 800;src:url(fonts/manrope-lat.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+2190-21FF}
:root{--blue:#0B4EA2;--navy:#0A2A57;--orange:#F36F21;--red:#D9432F;--paper:#FBFAF6;--ok:#1E9E62}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%%;background:#071a38;overflow:hidden;font-family:'Manrope','Segoe UI',Arial,sans-serif}
#cv{position:absolute;left:50%%;top:50%%;width:1600px;height:900px;overflow:hidden;transform-origin:center;
 background:
  linear-gradient(#ffffff14 1px,transparent 1px) 0 0/100px 100px,
  linear-gradient(90deg,#ffffff14 1px,transparent 1px) 0 0/100px 100px,
  linear-gradient(#ffffff08 1px,transparent 1px) 0 0/20px 20px,
  linear-gradient(90deg,#ffffff08 1px,transparent 1px) 0 0/20px 20px,
  radial-gradient(1000px 650px at 50%% 42%%,#1767C2 0%%,#0D4F9F 55%%,#0A3D7D 100%%)}
#cv:before{content:'';position:absolute;inset:0;opacity:.35;mix-blend-mode:soft-light;pointer-events:none;z-index:1;
 background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .6 0'/></filter><rect width='100%%' height='100%%' filter='url(%%23n)'/></svg>")}
.deco{position:absolute;z-index:2;pointer-events:none}
.bp{stroke:#fff;fill:none;stroke-width:2;opacity:.2}.bp.thin{stroke-width:1.2;opacity:.16}
.bp-t{fill:#fff;opacity:.3;font:600 18px 'Manrope'}
.stampbox{right:26px;bottom:24px;border:1.5px solid #ffffff59;color:#ffffffb0;font:600 13px 'Manrope';display:grid;grid-template-columns:auto auto;background:#0A3D7D99}
.stampbox div{padding:6px 12px;border:1px solid #ffffff33}.stampbox .h{grid-column:1/3;font-size:15px;color:#fff;letter-spacing:.04em}
.tape{position:relative}
.tape:before,.tape:after{content:'';position:absolute;top:-14px;width:84px;height:28px;background:#F4E9C8d9;box-shadow:0 2px 4px #0003;z-index:3}
.tape:before{left:-20px;transform:rotate(-24deg)}.tape:after{right:-20px;transform:rotate(20deg)}
.tape1:before{left:50%%;margin-left:-42px;transform:rotate(-3deg)}.tape1:after{display:none}
.el{position:absolute;z-index:5;opacity:0;transition:opacity .45s,transform .7s cubic-bezier(.2,1.3,.4,1);will-change:transform}
.el.on{opacity:1}
.pop{transform:scale(.3) rotate(var(--r0,-20deg))}.pop.on{transform:scale(1) rotate(var(--r,0deg))}
.fromL{transform:translateX(-800px) rotate(-12deg)}.fromL.on{transform:translateX(0) rotate(var(--r,0deg))}
.fromR{transform:translateX(800px) rotate(12deg)}.fromR.on{transform:translateX(0) rotate(var(--r,0deg))}
.fromT{transform:translateY(-700px) rotate(-6deg)}.fromT.on{transform:translateY(0) rotate(var(--r,0deg))}
.fromB{transform:translateY(700px)}.fromB.on{transform:translateY(0) rotate(var(--r,0deg))}
.fade{transform:rotate(var(--r,0deg))}
.on.float{animation:fl 3.4s ease-in-out infinite .7s}
@keyframes fl{0%%,100%%{translate:0 0}50%%{translate:0 -10px}}
img.st{display:block;width:100%%;height:100%%;object-fit:contain;filter:drop-shadow(0 14px 16px #0006)}
/* фото-полароид */
.ph{background:#fff;padding:14px 14px 0;box-shadow:0 18px 34px #0007}
.ph .im{overflow:hidden;background:#ddd}
.ph img{display:block;width:100%%;height:100%%;object-fit:cover;filter:sepia(.18) contrast(1.05)}
.ph.col img{filter:none}
.ph.cont img{object-fit:contain;background:#fff}
.ph .cap{font:700 21px/1.25 'Manrope';color:var(--navy);padding:10px 4px 14px;text-align:center}
.el.on.kb img{animation:kb 9s ease-out forwards}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.09)}}
/* бумажные надписи */
.lab{background:var(--paper);color:var(--navy);font-weight:800;padding:16px 26px;box-shadow:0 10px 22px #0005;line-height:1.15;
 clip-path:polygon(0 4%%,3%% 0,20%% 3%%,40%% 0,62%% 4%%,80%% 1%%,100%% 3%%,99%% 30%%,100%% 60%%,98%% 100%%,75%% 97%%,50%% 100%%,25%% 96%%,2%% 100%%,0 70%%,1%% 35%%)}
.lab small{display:block;font-size:.6em;font-weight:700;color:#4A5E78;margin-top:6px}
.tag{color:#fff;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:12px 24px;border-radius:8px;box-shadow:0 10px 22px #0005}
.stamp{color:var(--red);border:7px solid var(--red);border-radius:14px;padding:8px 22px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;background:#fffffff2;text-align:center;line-height:1.1}
.q{color:#fff;font-weight:800;font-size:40px;text-shadow:0 6px 14px #0006}
/* рисуемые линии */
.draw path,.draw line{stroke-dasharray:1400;stroke-dashoffset:1400;transition:stroke-dashoffset 1.3s ease}
.draw.on path,.draw.on line{stroke-dashoffset:0}
.cross:after{content:'';position:absolute;inset:-8px;background:linear-gradient(170deg,transparent 46%%,var(--red) 46%% 53%%,transparent 53%%);opacity:0;transition:opacity .3s}
.cross.x:after{opacity:1}
.hl{box-shadow:0 0 0 6px var(--orange),0 18px 34px #0007!important}
#ui{position:absolute;left:0;right:0;bottom:0;height:56px;display:flex;align-items:center;gap:14px;padding:0 20px;z-index:20;background:linear-gradient(transparent,#0008);opacity:0;transition:.3s}
#cv:hover #ui{opacity:1}
#ui button{width:40px;height:40px;border-radius:50%%;border:0;background:var(--orange);color:#fff;font-size:18px;cursor:pointer}
#bar{flex:1;height:6px;background:#ffffff40;border-radius:3px;cursor:pointer;position:relative}
#bar i{position:absolute;left:0;top:0;bottom:0;background:var(--orange);border-radius:3px}
#tm{color:#fff;font:600 14px 'Manrope';min-width:90px;text-align:right}
body.rec #ui{display:none}
/* --- строгие варианты надписей --- */
body.sa .tape:before,body.sa .tape:after,body.sb .tape:before,body.sb .tape:after,body.sc .tape:before,body.sc .tape:after{display:none}
body.sa .lab{clip-path:none;background:#0A2A57b3;color:#fff;font-weight:700;border:2px solid #ffffffcc;box-shadow:none;padding:14px 24px;position:relative;--red:#FF8C7A}
body.sa .lab:before{content:'';position:absolute;left:-9px;top:-9px;right:-9px;bottom:-9px;pointer-events:none;
 background:linear-gradient(#fff,#fff) 0 0/18px 2px,linear-gradient(#fff,#fff) 0 0/2px 18px,linear-gradient(#fff,#fff) 100%% 100%%/18px 2px,linear-gradient(#fff,#fff) 100%% 100%%/2px 18px;background-repeat:no-repeat}
body.sa .el{--r:0deg!important;--r0:0deg!important}
body.sa .ph{padding:8px;border:none;box-shadow:0 0 0 2px #ffffffcc,0 18px 34px #0006;background:#0A2A57}
body.sa .ph .cap{color:#fff;font-weight:600;font-size:18px;padding:8px 4px 2px;text-align:left}
body.sb .lab{clip-path:none;background:#fff;border-radius:12px;border-left:8px solid var(--orange);box-shadow:0 14px 30px #0006;padding:14px 24px}
body.sb .el{--r:0deg!important;--r0:0deg!important}
body.sb .ph{padding:10px 10px 0;border-radius:6px}
body.sc .lab{clip-path:none;background:#0A2A57f0;color:#fff;font-weight:700;border-radius:0;box-shadow:0 14px 30px #0006;padding:14px 26px 12px;border-bottom:5px solid var(--orange);--red:#FF8C7A}
body.sc .el{--r:0deg!important;--r0:0deg!important}
body.sc .ph{padding:0;box-shadow:0 18px 34px #0007}
body.sc .ph .cap{background:#0A2A57;color:#fff;font-weight:600;font-size:18px;text-align:left;padding:8px 14px}
</style></head><body class="sa">
<div id="cv">
'''

TAIL = r'''
 <div id="ui"><button id="pp">❚❚</button><button id="rs">↺</button><div id="bar"><i></i></div><div id="tm"></div></div>
</div>
<script>
(function(){
const cv=document.getElementById('cv'),DUR=%(dur)s;
function fit(){const k=Math.min(innerWidth/1600,innerHeight/900);cv.style.transform=`translate(-50%%,-50%%) scale(${k})`}
addEventListener('resize',fit);fit();
const params=new URLSearchParams(location.search);if(params.has('rec'))document.body.classList.add('rec');if(params.get('style'))document.body.className=(params.has('rec')?'rec ':'')+'s'+params.get('style');
const R=s=>s.split(',').map(p=>p.split('-').map(Number));
const els=[...document.querySelectorAll('.el')].map(e=>({e,r:R(e.dataset.t)}));
const xs=[...document.querySelectorAll('[data-x]')].map(e=>({e,r:R(e.dataset.x)}));
const inR=(t,rs)=>rs.some(([a,b])=>t>=a&&t<b);
let t=0,playing=false,last=0;
function render(){els.forEach(({e,r})=>e.classList.toggle('on',inR(t,r)));xs.forEach(({e,r})=>e.classList.toggle('x',inR(t,r)));
 document.querySelector('#bar i').style.width=(t/DUR*100)+'%%';
 const f=s=>Math.floor(s/60)+':'+String(Math.floor(s%%60)).padStart(2,'0');document.getElementById('tm').textContent=f(t)+' / '+f(DUR)}
function loop(now){if(!playing)return;t+=(now-last)/1000;last=now;if(t>=DUR){t=DUR;playing=false;render();upd();return}render();requestAnimationFrame(loop)}
function play(){if(t>=DUR)t=0;playing=true;last=performance.now();requestAnimationFrame(loop);upd()}
function pause(){playing=false;upd()}
function upd(){document.getElementById('pp').textContent=playing?'❚❚':'▶'}
function seek(x){t=Math.max(0,Math.min(DUR,x));const all=document.querySelectorAll('.el,.el *');all.forEach(e=>e.style.transition='none');render();void cv.offsetWidth;all.forEach(e=>e.style.transition='')}
document.getElementById('pp').onclick=()=>playing?pause():play();
document.getElementById('rs').onclick=()=>{seek(0);play()};
document.getElementById('bar').onclick=e=>{const b=e.currentTarget.getBoundingClientRect();seek((e.clientX-b.left)/b.width*DUR)};
cv.addEventListener('click',e=>{if(e.target.closest('#ui'))return;playing?pause():play()});
window.__seek=x=>{pause();seek(x)};window.__play=()=>{seek(0);play()};
render();upd();if(!params.has('noauto'))setTimeout(play,400);
})();
</script>
</body></html>'''


def ph(t, x, y, w, h, src, cap='', anim='pop', r=0, cls='', extra=''):
    capd = '<div class="cap">%s</div>' % cap if cap else '<div style="height:14px"></div>'
    return ('<div class="el %s ph tape1 %s" data-t="%s" style="left:%dpx;top:%dpx;width:%dpx;--r:%sdeg;--r0:%sdeg" %s>'
            '<div class="im" style="height:%dpx"><img src="%s" alt=""></div>%s</div>\n'
            % (anim, cls, t, x, y, w, r, r - 18, extra, h, src, capd))


def lab(t, x, y, html, size=40, anim='fromR', r=0, tape=True, extra=''):
    return ('<div class="el %s %s" data-t="%s" style="left:%dpx;top:%dpx;--r:%sdeg;--r0:%sdeg;%s"><div class="lab" style="font-size:%dpx">%s</div></div>\n'
            % (anim, 'tape' if tape else '', t, x, y, r, r - 20, extra, size, html))


def tag(t, x, y, text, color='var(--orange)', size=30, anim='pop', r=0):
    return ('<div class="el %s" data-t="%s" style="left:%dpx;top:%dpx;--r:%sdeg;--r0:%sdeg"><div class="tag" style="background:%s;font-size:%dpx">%s</div></div>\n'
            % (anim, t, x, y, r, r + 20, color, size, text))


def stamp(t, x, y, text, size=34, r=-6):
    return ('<div class="el pop" data-t="%s" style="left:%dpx;top:%dpx;--r:%sdeg;--r0:%sdeg"><div class="stamp" style="font-size:%dpx">%s</div></div>\n'
            % (t, x, y, r, r - 30, size, text))


def fish(t, x, y, scale, head, bones, times, color='#fff', headcol='var(--orange)', size=26):
    """Рыбья кость: хребет рисуется, голова, кости с подписями по очереди. bones: [(подпись, верх/низ, позиция)]"""
    a, b = t
    s = '<div class="el fade" data-t="%s-%s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">\n' % (a, b, x, y, int(900 * scale), int(480 * scale))
    s += ('<svg class="el draw" data-t="%s-%s" style="left:0;top:0;width:100%%;height:100%%;overflow:visible" viewBox="0 0 900 480">'
          '<path d="M20 240 H700" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M680 222 L705 240 L680 258" stroke="%s" stroke-width="7" fill="none"/></svg>\n') % (times[0], b, color, color)
    s += ('<div class="el pop" data-t="%s-%s" style="left:%dpx;top:%dpx;--r:0deg"><div class="tag" style="background:%s;font-size:%dpx;letter-spacing:.02em;text-transform:none;padding:14px 22px">%s</div></div>\n'
          % (times[1], b, int(712 * scale), int(240 * scale) - 30, headcol, int(size * 1.1), head))
    for k, (name, side, px) in enumerate(bones):
        tt = times[2 + k]
        y1 = 40 if side == 'up' else 440
        x1 = px - 120
        s += ('<svg class="el draw" data-t="%s-%s" style="left:0;top:0;width:100%%;height:100%%;overflow:visible" viewBox="0 0 900 480">'
              '<path d="M%d %d L%d 240" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/></svg>\n') % (tt, b, x1, y1, px, color)
        ly = int((y1 - (60 if side == 'up' else -6)) * scale)
        s += ('<div class="el pop" data-t="%s-%s" style="left:%dpx;top:%dpx;--r:0deg"><div class="lab" style="font-size:%dpx;padding:10px 18px;white-space:nowrap">%s</div></div>\n'
              % (tt, b, int((x1 - 70) * scale), ly, size, name))
    return s + '</div>\n'


def deco(lines, stamp_h, sheet):
    return ('<svg class="deco" style="left:0;top:0;width:1600px;height:900px" viewBox="0 0 1600 900">%s</svg>\n'
            '<div class="deco stampbox"><div class="h">%s</div><div>ООО «Газпромнефть-Снабжение»</div><div>%s</div><div>История метода</div><div>Обучение</div></div>\n'
            % (lines, stamp_h, sheet))


# ======================= РОЛИК 1: ИСИКАВА =======================
I = 'rolik2/'
s1 = deco('<path class="bp" d="M120 450 H1380 M1350 430 L1385 450 L1350 470"/>'
          '<path class="bp thin" d="M300 150 L420 450 M560 150 L680 450 M820 150 L940 450 M300 750 L420 450 M560 750 L680 450 M820 750 L940 450"/>'
          '<text class="bp-t" x="70" y="60" style="font-size:16px;letter-spacing:.2em">СХЕМА ПРИЧИН И СЛЕДСТВИЙ · ИСИКАВА</text>',
          'ДИАГРАММА ИСИКАВЫ', 'Лист 02')
# сцена 0: 1943, Исикава, завод, путаница причин
s1 += tag('0.3-11.6', 120, 70, '1943 · Япония', 'var(--orange)', 40, 'fromL', -2)
s1 += ph('0.9-11.6', 120, 180, 380, 410, I + 'is_portret.jpg', 'Каору Исикава, 1915–1989', 'fromL', -3)
s1 += lab('2.6-11.6', 560, 200, 'Молодой инженер', 44, 'fromR', 2)
s1 += lab('4.4-11.6', 560, 320, 'металлургический завод<br>Kawasaki Steel', 36, 'fromR', -1)
s1 += lab('6.6-11.6', 560, 480, 'качество продукции<br><span style="color:var(--red)">всё время скачет</span>', 40, 'pop', 2)
for k, (w, x, y) in enumerate([('сырьё?', 1130, 130), ('станок?', 1330, 250), ('замер?', 1120, 380), ('рабочий?', 1320, 520), ('метод?', 1080, 640), ('печь?', 1340, 720)]):
    s1 += '<div class="el pop float" data-t="%.1f-11.6" style="left:%dpx;top:%dpx;--r:%ddeg"><div class="q">%s</div></div>\n' % (8.6 + k * .35, x, y, (-1) ** k * 8, w)
# сцена 1: рисует схему
s1 += lab('11.8-27', 110, 60, 'Тогда он рисует простую схему', 40, 'fromL', -1)
s1 += fish(('13.2', '27'), 120, 190, 1.2, 'Качество<br>скачет',
           [('Материалы', 'up', 300), ('Оборудование', 'down', 300), ('Методы работы', 'up', 560), ('Измерения', 'down', 560)],
           ['13.4', '15.4', '19.4', '20.72', '21.9', '23'])
s1 += stamp('24.6-27', 1150, 640, 'Рыбья кость', 40, -6)
# сцена 2: оригинал + большая рыба
s1 += ph('27-35.4', 90, 120, 620, 400, I + 'is_ris31.jpg', 'Так схема выглядит в книге Исикавы', 'fromL', -3, 'cont')
s1 += ph('28.4-35.4', 700, 90, 780, 620, I + 'is_ris35.jpg', 'На заводе рыба обрастает ветками', 'fromR', 2, 'cont kb')
s1 += lab('31-35.4', 140, 610, 'от размера детали', 34, 'pop', -3)
s1 += lab('32.4-35.4', 360, 720, 'до опыта рабочего', 34, 'pop', 2)
# сцена 3: каждый мастер, книга для мастеров
s1 += lab('35.6-48.6', 100, 70, 'Качеством занимается <span style="color:var(--orange)">каждый мастер</span>', 44, 'fromL', -1)
s1 += ph('36.6-48.6', 100, 200, 560, 400, I + 'is_sobranie.jpg', 'Обсуждение плана цеха, Япония, 1964', 'pop', -3, 'kb')
s1 += ph('40.6-48.6', 740, 190, 300, 450, I + 'is_guide.jpg', 'Guide to Quality Control', 'fromR', 4, 'col')
s1 += ph('41.6-48.6', 1080, 170, 420, 430, I + 'is_masteram.jpg', '«...foreman, group leader<br>and circle leader...»', 'fromR', -2, 'cont')
s1 += lab('43.2-48.6', 260, 715, 'для мастеров, бригадиров<br>и руководителей кружков качества', 34, 'fromB', 1)
# сцена 4: 1988
s1 += ph('48.8-53', 560, 40, 420, 620, I + 'is_kniga88.jpg', 'Москва, 1988', 'pop', -3, 'col')
s1 += tag('49.6-53', 1060, 300, 'Перевели и у нас', 'var(--orange)', 36, 'fromR', 3)
# сцена 5: работает до сих пор
s1 += lab('53.2-66', 110, 60, 'Рыбья кость работает до сих пор', 44, 'fromL', -1)
s1 += ('<div class="el pop cross" data-t="54.8-66" data-x="56.4-66" style="left:1080px;top:80px;--r:4deg;--r0:-20deg"><div class="stamp" style="font-size:40px">Кто виноват?</div></div>\n')
s1 += fish(('57.2', '66'), 120, 220, 1.08, 'Проблема',
           [('Персонал', 'up', 220), ('Материалы', 'up', 420), ('Методы', 'up', 620), ('Техника', 'down', 220), ('Контроль', 'down', 420), ('Среда', 'down', 620)],
           ['57.4', '58.4', '59', '59.5', '60', '60.5', '61', '61.5'], size=24)
s1 += lab('60.6-66', 1060, 230, 'разложить проблему<br>по полочкам', 36, 'fromR', 2)
s1 += tag('62.6-66', 1060, 600, 'Давайте попробуем!', 'var(--orange)', 36, 'pop', -2)

# ======================= РОЛИК 2: ТОЁДА, ОНО, 5 ПОЧЕМУ =======================
s2 = deco('<circle class="bp" cx="260" cy="700" r="120"/><circle class="bp thin" cx="260" cy="700" r="70"/><circle class="bp" cx="470" cy="760" r="80"/>'
          '<path class="bp thin" d="M140 700 H380 M260 580 V820 M600 200 H1500 M600 230 H1500 M600 260 H1500 M600 290 H1500"/>'
          '<text class="bp-t" x="70" y="60" style="font-size:16px;letter-spacing:.2em">ТКАЦКИЙ СТАНОК · ПРОИЗВОДСТВЕННАЯ СИСТЕМА TOYOTA</text>',
          'ПЯТЬ «ПОЧЕМУ»', 'Лист 03')
# сцена 0: Тоёда, деревянный станок
s2 += tag('0.3-8.6', 120, 70, 'Япония · конец XIX века', 'var(--orange)', 36, 'fromL', -2)
s2 += ph('0.9-8.6', 140, 170, 360, 470, I + 'to_sakiti.jpg', 'Сакити Тоёда', 'fromL', -3)
s2 += lab('2.6-8.6', 560, 190, 'сын плотника', 44, 'fromR', 2)
s2 += ph('4.4-8.6', 900, 160, 540, 520, I + 'to_stanok_derevo.jpg', 'первый станок из дерева', 'fromR', 3, 'col kb')
# сцена 1: Type G, нить оборвалась, стоп
s2 += ph('8.8-20.2', 90, 110, 760, 600, I + 'to_stanok_g.jpg', 'Автоматический станок Type G, 1924', 'fromL', -2, 'col kb')
s2 += lab('10.4-20.2', 930, 120, 'Нить оборвалась?', 46, 'fromR', 2)
s2 += ('<svg class="el draw" data-t="11.4-20.2" style="left:940px;top:270px;width:560px;height:80px;overflow:visible" viewBox="0 0 560 80">'
       '<path d="M0 40 C90 10 180 70 270 40" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
       '<path d="M300 40 C390 10 470 70 560 40" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></svg>\n')
s2 += '<div class="el pop" data-t="12.6-20.2" style="left:1170px;top:250px;--r:0deg"><div class="q" style="font-size:60px;color:#FFB37E">✂</div></div>\n'
s2 += stamp('13.4-20.2', 1000, 380, 'Стоп!<br><span style="font-size:.6em">станок останавливается сам</span>', 44, -5)
s2 += lab('16.2-20.2', 930, 600, 'Брак не идёт дальше:<br><span style="color:var(--orange)">проблема видна сразу</span>', 36, 'fromB', 1)
# сцена 2: патент, деньги, автомобили
s2 += tag('20.4-32.4', 120, 70, '1929', 'var(--navy)', 40, 'fromL', -2)
s2 += lab('20.8-32.4', 260, 60, 'Патент купила английская фирма Platt Brothers', 36, 'fromR', 1)
s2 += ph('23.4-32.4', 90, 200, 560, 340, I + 'to_tokio.jpg', 'Токио, 1930-е: на улицах американские машины', 'fromL', -3)
s2 += lab('24.6-32.4', 140, 640, 'деньги ушли в автомобили', 36, 'pop', -2)
s2 += ph('27.2-32.4', 720, 190, 780, 490, I + 'to_aa_reklama.jpg', '1936 · первая легковая Toyota AA', 'fromR', 2, 'col kb')
s2 += tag('28.6-32.4', 1240, 140, 'Toyota AA', 'var(--orange)', 36, 'pop', 4)
# сцена 3: Оно, остановка линии, 5 почему
s2 += ph('32.6-49.2', 100, 120, 380, 430, I + 'to_ono.jpg', 'Тайити Оно', 'fromL', -3)
s2 += lab('34.4-49.2', 540, 110, 'Идея станка на всё производство', 38, 'fromR', 1)
s2 += ph('36.6-49.2', 560, 230, 560, 400, I + 'to_andon.jpg', 'Табло над линией: где проблема', 'pop', 2, 'kb')
s2 += lab('39.4-49.2', 1145, 280, 'Что-то не так?<br><span style="color:var(--red)">Линию<br>останавливают</span><br>и разбираются', 34, 'fromR', -2)
s2 += lab('44.6-49.2', 330, 710, 'Правило: спроси <span style="color:var(--orange)">«почему?»</span> пять раз', 46, 'fromB', -1)
# сцена 4: пример Оно, цепочка
s2 += lab('49.4-77.2', 90, 50, 'Станок остановился', 44, 'fromL', -2)
chain = [('Сгорел предохранитель: перегрузка', '51.8'), ('Подшипник плохо смазан', '54.6'), ('Насос плохо качает масло', '57.4'),
         ('Износился вал насоса', '60.2'), ('Нет сетки-фильтра: внутрь попала стружка', '63')]
for k, (txt, tt) in enumerate(chain):
    y = 170 + k * 128; x = 120 + k * 70
    s2 += '<div class="el pop" data-t="%.1f-77.2" style="left:%dpx;top:%dpx;--r:0deg"><div class="tag" style="background:var(--orange);font-size:22px;padding:8px 16px">Почему?</div></div>\n' % (float(tt) - .7, x, y)
    if k == 4: txt = '<span style="color:var(--orange)">%s</span>' % txt
    s2 += lab('%s-77.2' % tt, x + 150, y - 8, txt, 32, 'fromR', 0, False)
s2 += stamp('65-77.2', 1300, 600, 'Корень', 40, -6)
# сцена 5: первый ответ мимо
s2 += ('<div class="el fade" data-t="69.2-77.2" style="left:256px;top:150px;width:676px;height:76px;border:5px solid var(--red);border-radius:16px"></div>\n')
s2 += lab('69.8-77.2', 1000, 150, 'Поменяли только<br>предохранитель?', 36, 'fromR', 2)
s2 += lab('71.6-77.2', 1000, 330, 'через месяц станок<br><span style="color:var(--red)">встанет снова</span>', 36, 'fromR', -2)
# сцена 6: финал
s2 += ph('77.4-84', 160, 110, 380, 560, I + 'to_kniga_ono.jpg', 'Тайити Оно, «Производственная система Toyota»', 'fromL', -3, 'col cont')
s2 += lab('78.2-84', 640, 220, 'Спросим «почему?» пять раз', 52, 'fromR', 1)
s2 += tag('79.8-84', 700, 380, 'про наш барабан', 'var(--orange)', 40, 'pop', -3)

# ---- подгонка ролика 1 под озвучку (golos/ishikawa.wav, 57,4 с): старое время -> время в записи
import re
A1 = [(0, 0), (2.6, 2.6), (4.4, 4.5), (6.6, 7.9), (8.6, 10.6), (11.6, 12.9), (11.8, 13.0), (13.2, 13.5), (15.4, 15.6), (19.4, 20.95), (23, 23.4),
      (24.6, 24.8), (27, 26.9), (28.4, 27.8), (31, 31.2), (35.4, 33.6), (35.6, 33.8), (40.6, 39.2), (43.2, 41.4), (48.6, 43.9), (48.8, 44.0),
      (53, 48.4), (53.2, 48.5), (54.8, 51.2), (56.4, 52.4), (57.2, 53.2), (61.5, 55.6), (62.6, 55.8), (66, 58.4)]
def remap(body, A):
    def f(x):
        for (a0, b0), (a1, b1) in zip(A, A[1:]):
            if a0 <= x <= a1: return b0 + (x - a0) * (b1 - b0) / (a1 - a0)
        return A[-1][1]
    def attr(m): return '%s="%s"' % (m.group(1), ','.join('-'.join('%.2f' % f(float(v)) for v in seg.split('-')) for seg in m.group(2).split(',')))
    return re.sub(r'(data-[tx])="([0-9.,\-]+)"', attr, body)
s1 = remap(s1, A1)

# ---- подгонка ролика 2 под озвучку (golos/ono.wav, 78 с)
A2 = [(0, 0), (0.3, 0.3), (0.9, 1.0), (2.6, 3.1), (4.4, 6.0), (8.6, 8.85), (8.8, 8.9), (10.4, 11.2), (11.4, 12.5), (12.6, 14.2), (13.4, 14.8),
      (16.2, 15.6), (20.2, 19.9), (20.4, 19.95), (20.8, 20.1), (23.4, 22.9), (24.6, 24.4), (27.2, 26.6), (28.6, 28.2), (32.4, 30.6), (32.6, 30.7),
      (34.4, 34.55), (36.6, 36.8), (39.4, 38.6), (44.6, 41.6), (49.2, 47.4), (49.4, 47.5), (51.8, 50.0), (54.6, 53.7), (57.4, 56.25), (60.2, 59.1),
      (63, 62.25), (65, 64.0), (69.2, 66.3), (69.8, 68.4), (71.6, 70.3), (77.2, 72.9), (77.4, 73.0), (78.2, 73.2), (79.8, 75.6), (84, 78.6)]
s2 = remap(s2, A2)

for name, title, dur, body in [('rolik_ishikawa.html', 'Исикава и рыбья кость', 58.4, s1), ('rolik_ono.html', 'Тоёда, Оно и пять почему', 78.6, s2)]:
    open(os.path.join(H, name), 'w', encoding='utf-8').write(HEAD % {'title': title} + body + TAIL % {'dur': dur})
    print(name, dur, 'с')
