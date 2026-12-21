"""Собирает тренажёр в один HTML (картинки и шрифт внутри) и пакет SCORM 1.2 для системы дистанционного обучения.
Запуск: python3 build.py  ->  ../Тренажёр_8_шагов.html и ../Тренажёр_8_шагов_SCORM.zip"""
import base64, io, json, os, zipfile
from PIL import Image
from syuzhet import INTRO, NODES, STEPS, FINAL

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(H)
FONTS = os.path.join(R, '..', 'trening-8shagov', 'istochniki', 'fonts')

def webp(name):
    im = Image.open(os.path.join(H, 'img', name + '.jpg')).convert('RGB')
    im.thumbnail((960, 960), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=80, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

names = {INTRO['img'], FINAL['img']}
for n in NODES:
    names.add(n['img'])
    for o in n['opts']:
        if o.get('fimg'): names.add(o['fimg'])
IMG = {k: webp(k) for k in sorted(names)}
font = ''
for f, rng in (('manrope-cyr.woff2', 'U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'), ('manrope-lat.woff2', 'U+0000-00FF,U+2000-206F,U+2190-21FF')):
    p = os.path.join(FONTS, f)
    if os.path.exists(p):
        font += ("@font-face{font-family:'Manrope';font-weight:400 800;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}\n"
                 % (base64.b64encode(open(p, 'rb').read()).decode(), rng))

DATA = json.dumps({'intro': INTRO, 'nodes': NODES, 'steps': STEPS, 'final': FINAL}, ensure_ascii=False)

HTML = r'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>8 шагов: смена Андрея</title>
<style>
%(font)s
:root{--navy:#042746;--blue:#00478D;--sky:#0094DF;--orange:#E07A2E;--green:#2E8B3E;--red:#C8372D;--amber:#C98A10;--bg:#EEF3F9;--card:#fff;--ink:#1d2733;--muted:#5d6b7c}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Manrope','Segoe UI',Arial,sans-serif;background:var(--bg);color:var(--ink);min-height:100vh}
header{background:var(--navy);color:#fff;padding:14px 24px;display:flex;align-items:center;gap:22px;flex-wrap:wrap}
header h1{font-size:20px;font-weight:800;white-space:nowrap}
header h1 small{display:block;font-size:12px;font-weight:600;opacity:.7;letter-spacing:.08em;text-transform:uppercase}
.track{display:flex;gap:6px;flex:1;min-width:280px}
.track i{flex:1;height:34px;border-radius:17px;background:#ffffff1f;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:800;font-size:14px;color:#ffffff80;position:relative;transition:.3s}
.track i.done{background:var(--sky);color:#fff}
.track i.act{background:#fff;color:var(--blue);box-shadow:0 0 0 3px var(--orange)}
.track i span{display:none}
.score{background:#ffffff1f;border-radius:20px;padding:7px 14px;font-weight:700;font-size:14px;white-space:nowrap}
main{max-width:1320px;margin:0 auto;padding:24px}
.scene{display:grid;grid-template-columns:1.1fr 1fr;gap:26px;align-items:start}
@media(max-width:900px){.scene{grid-template-columns:1fr}main{padding:14px}}
.pic{position:relative;border-radius:16px;overflow:hidden;background:#dfe7f0;box-shadow:0 12px 30px #0a2a5726;aspect-ratio:4/3}
.pic img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;transition:opacity .5s}
.pic img.out{opacity:0}
.pic .cap{position:absolute;left:14px;top:14px;background:var(--red);color:#fff;font-weight:800;font-size:14px;padding:6px 12px;border-radius:8px;opacity:0;transition:.3s}
.pic .cap.on{opacity:1}
.panel{background:var(--card);border-radius:16px;padding:26px 28px;box-shadow:0 12px 30px #0a2a5714}
.step{font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--sky);margin-bottom:10px}
.txt{font-size:20px;line-height:1.45;margin-bottom:20px}
.opts{display:flex;flex-direction:column;gap:12px}
.opt{display:flex;gap:14px;align-items:flex-start;text-align:left;background:#F4F8FC;border:2px solid #D5E0EC;border-radius:12px;padding:14px 16px;font:600 17px/1.35 'Manrope','Segoe UI',Arial,sans-serif;color:var(--ink);cursor:pointer;transition:.15s}
.opt:hover,.opt:focus-visible{border-color:var(--sky);background:#fff;outline:none;transform:translateX(3px)}
.opt b{flex:none;width:30px;height:30px;border-radius:50%%;background:var(--blue);color:#fff;display:flex;align-items:center;justify-content:center;font-size:15px}
.opt.tried{opacity:.45;text-decoration:line-through}
.fb{border-radius:12px;padding:18px 20px;margin-top:4px;font-size:17px;line-height:1.5;display:none}
.fb.on{display:block;animation:up .35s ease}
@keyframes up{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.fb .tag{display:inline-block;font-weight:800;font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:#fff;padding:5px 12px;border-radius:6px;margin-bottom:10px}
.fb.ok{background:#EAF5EC;border-left:6px solid var(--green)}.fb.ok .tag{background:var(--green)}
.fb.trap{background:#FBECEA;border-left:6px solid var(--red)}.fb.trap .tag{background:var(--red)}
.fb.half{background:#FBF3E2;border-left:6px solid var(--amber)}.fb.half .tag{background:var(--amber)}
.btn{margin-top:16px;background:var(--blue);color:#fff;border:0;border-radius:10px;padding:13px 22px;font:700 17px 'Manrope','Segoe UI',Arial,sans-serif;cursor:pointer}
.btn:hover{background:var(--sky)}
.btn.back{background:#fff;color:var(--blue);border:2px solid var(--blue)}
.hint{margin-top:14px;font-size:13px;color:var(--muted)}
h2{font-size:30px;font-weight:800;color:var(--blue);margin-bottom:14px;line-height:1.15}
.res{display:flex;gap:14px;margin:6px 0 16px;flex-wrap:wrap}
.res div{background:#F4F8FC;border-radius:12px;padding:12px 16px;font-size:14px;color:var(--muted);font-weight:600}
.res div b{display:block;font-size:34px;color:var(--blue);font-weight:800}
.path{list-style:none;display:flex;flex-direction:column;gap:6px;margin:10px 0}
.path li{font-size:15px;display:flex;gap:10px;align-items:baseline}
.path li i{font-style:normal;font-weight:800;width:22px;flex:none}
.path li.g i{color:var(--green)}.path li.r i{color:var(--red)}
.path li small{color:var(--muted)}
</style></head><body>
<header><h1><small>Тренажёр · 8 шагов</small>Смена Андрея</h1><div class="track" id="track"></div><div class="score" id="score">Ловушек обойдено: 0</div></header>
<main><div class="scene">
 <div class="pic"><img id="im1" alt=""><img id="im2" class="out" alt=""><div class="cap" id="cap">Что было бы дальше</div></div>
 <div class="panel" id="panel"></div>
</div></main>
<script>
const IMG=%(img)s;
const D=%(data)s;
// ---- SCORM 1.2: если тренажёр открыт в системе дистанционного обучения, отправляем результат ----
const SC=(function(){let api=null,w=window;for(let i=0;i<10&&w;i++){if(w.API){api=w.API;break}if(w.parent===w)break;w=w.parent}
 if(!api&&window.opener&&window.opener.API)api=window.opener.API;
 if(api)try{api.LMSInitialize('');if(api.LMSGetValue('cmi.core.lesson_status')==='not attempted')api.LMSSetValue('cmi.core.lesson_status','incomplete');api.LMSCommit('')}catch(e){api=null}
 return{done(score,max){if(!api)return;try{api.LMSSetValue('cmi.core.score.min','0');api.LMSSetValue('cmi.core.score.max',String(max));api.LMSSetValue('cmi.core.score.raw',String(score));
  api.LMSSetValue('cmi.core.lesson_status','completed');api.LMSCommit('');api.LMSFinish('')}catch(e){}}}})();
const $=s=>document.querySelector(s);
const track=$('#track');D.steps.forEach((s,k)=>{const i=document.createElement('i');i.innerHTML=(k+1)+'<span>'+s+'</span>';i.title=s;track.appendChild(i)});
let cur=-1,first=[],tried={},front=1;
function pic(name,trap){const a=$('#im1'),b=$('#im2');const show=front===1?b:a,hide=front===1?a:b;
 if((front===1?a:b).dataset.n===name){$('#cap').classList.toggle('on',!!trap);return}
 show.src=IMG[name];show.dataset.n=name;show.classList.remove('out');hide.classList.add('out');front=front===1?2:1;$('#cap').classList.toggle('on',!!trap)}
function steps(st){[...track.children].forEach((i,k)=>{i.classList.toggle('done',k+1<st);i.classList.toggle('act',k+1===st)})}
function score(){$('#score').textContent='Ловушек обойдено: '+first.filter(x=>x===true).length+' из '+D.nodes.length}
function intro(){cur=-1;first=[];tried={};score();steps(0);pic(D.intro.img);
 $('#panel').innerHTML=`<h2>${D.intro.title}</h2><div class="txt">${D.intro.text}</div><button class="btn" id="go">Начать →</button><div class="hint">Около 7 минут. Варианты можно выбирать мышью или клавишами 1, 2, 3.</div>`;
 $('#go').onclick=()=>node(0);$('#go').focus()}
function node(k){cur=k;const n=D.nodes[k];steps(n.step);pic(n.img);
 const L='123';
 $('#panel').innerHTML=`<div class="step">Шаг ${n.step} · ${D.steps[n.step-1]}</div><div class="txt">${n.text}</div><div class="opts" id="opts"></div><div class="fb" id="fb"></div>`;
 const box=$('#opts');n.opts.forEach((o,i)=>{const b=document.createElement('button');b.className='opt'+(tried[n.id+'_'+i]?' tried':'');b.innerHTML=`<b>${L[i]}</b><span>${o.t}</span>`;b.onclick=()=>pick(i);box.appendChild(b)});
 window.scrollTo({top:0,behavior:'smooth'})}
function pick(i){const n=D.nodes[cur],o=n.opts[i];if(first[cur]===undefined)first[cur]=o.kind==='ok';tried[n.id+'_'+i]=1;score();
 $('#opts').style.display='none';const fb=$('#fb');fb.className='fb on '+o.kind;
 const tag={ok:'Верный ход',trap:'Ловушка',half:'Почти'}[o.kind];
 const btn=o.kind==='ok'?`<button class="btn" id="nx">${cur===D.nodes.length-1?'Итоги →':'Дальше →'}</button>`:`<button class="btn back" id="nx">← Вернуться и выбрать иначе</button>`;
 fb.innerHTML=`<span class="tag">${tag}</span><div>${o.fb}</div>${btn}`;
 if(o.fimg)pic(o.fimg,o.kind!=='ok');else $('#cap').classList.remove('on');
 $('#nx').onclick=()=>{if(o.kind==='ok'){cur<D.nodes.length-1?node(cur+1):fin()}else node(cur)};$('#nx').focus()}
function fin(){steps(9);pic(D.final.img);const ok=first.filter(x=>x===true).length,N=D.nodes.length;SC.done(ok,N);
 const lines=D.nodes.map((n,k)=>{const t=n.opts.filter((o,i)=>o.kind!=='ok'&&tried[n.id+'_'+i]).map(o=>o.sum||o.t);
  return `<li class="${first[k]?'g':'r'}"><i>${first[k]?'✓':'✗'}</i><span>Шаг ${n.step}${t.length?` <small>— ловушка: ${t.join('; ')}</small>`:''}</span></li>`}).join('');
 const msg=ok===N?'Чистый проход: ни одной ловушки!':ok>=N-3?'Хороший результат. Посмотрите, где споткнулись, — это частые ошибки и в жизни.':'Ловушек было много — это нормально для первого раза. Пройдите ещё раз через пару дней.';
 $('#panel').innerHTML=`<div class="step">Итоги</div><h2>Проблема решена</h2><div class="txt" style="font-size:17px">${D.final.text}</div>
  <div class="res"><div><b>${ok} из ${N}</b>решений с первого раза</div></div><div class="txt" style="font-size:16px;margin-bottom:6px">${msg}</div>
  <ul class="path">${lines}</ul><button class="btn" id="again">Пройти ещё раз</button>`;
 $('#again').onclick=intro}
addEventListener('keydown',e=>{if(e.target.tagName==='INPUT')return;const k='123'.indexOf(e.key);
 if(k>=0&&$('#opts')&&$('#opts').style.display!=='none'){const b=$('#opts').children[k];if(b)b.click()}});
intro();
</script>
</body></html>'''

page = HTML % {'font': font, 'img': json.dumps(IMG), 'data': DATA}
out = os.path.join(R, 'Тренажёр_8_шагов.html')
open(out, 'w', encoding='utf-8').write(page)

MANIFEST = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="trenazher-8-shagov" version="1.0"
 xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2" xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2"
 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
 xsi:schemaLocation="http://www.imsproject.org/xsd/imscp_rootv1p1p2 imscp_rootv1p1p2.xsd http://www.imsglobal.org/xsd/imsmd_rootv1p2p1 imsmd_rootv1p2p1.xsd http://www.adlnet.org/xsd/adlcp_rootv1p2 adlcp_rootv1p2.xsd">
 <metadata><schema>ADL SCORM</schema><schemaversion>1.2</schemaversion></metadata>
 <organizations default="org1"><organization identifier="org1"><title>8 шагов: смена Андрея</title>
  <item identifier="item1" identifierref="res1"><title>Тренажёр «8 шагов: смена Андрея»</title></item>
 </organization></organizations>
 <resources><resource identifier="res1" type="webcontent" adlcp:scormtype="sco" href="index.html"><file href="index.html"/></resource></resources>
</manifest>
'''
zp = os.path.join(R, 'Тренажёр_8_шагов_SCORM.zip')
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('imsmanifest.xml', MANIFEST)
    z.writestr('index.html', page)
print('Готово:', out, len(page) // 1024, 'КБ;', zp, os.path.getsize(zp) // 1024, 'КБ; картинок', len(IMG), '; шрифт', 'есть' if font else 'НЕТ')
