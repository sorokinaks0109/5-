(function(){
const $=(s,r)=>(r||document).querySelector(s),$$=(s,r)=>[...(r||document).querySelectorAll(s)];
const im=n=>'<img src="'+(KI[n]||'')+'" alt="">';
const mmss=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');

/* ================= ПОТЕРИ ================= */
const V=['Перепроизводство','Избыточные запасы','Лишняя транспортировка','Лишние движения','Лишняя обработка','Дефекты','Ожидания и простои','Неиспользованный интеллект'];
const S=[
 ['Машина поставщика полдня стоит у ворот, потому что все кладовщики заняты пересчётом прошлой поставки',7,'Машина, водитель и груз ждут.'],
 ['Кладовщик сам ходит с бумажным актом приёмки по кабинетам: сначала к инженеру, потом к начальнику склада',4,'Ходит человек. Он тратит время на дорогу, а ценности это не прибавляет.'],
 ['Длина трубы указана на бирке внутри, под колпаком. Трубу перекладывают, снимают колпак и переписывают бирку',5,'Мы делаем работу, которая клиенту не нужна.',{p:'truba',a:50,b:20,t:'Длину стали писать маркером снаружи ещё при приёмке. Цель: чтобы её наносил завод.',w:'Погрузка трубы'}],
 ['Акт приёмки печатают в трёх экземплярах, хотя в архив уходит один, а остальные выбрасывают',1,'Сделано больше, чем кому-то нужно.'],
 ['В приходный ордер внесли неверное количество, поэтому его переоформляют и заново подписывают',6,'Мы исправляем ошибку и переделываем документ.'],
 ['Чтобы заехать на склад, водитель ходит к диспетчеру и к специалисту по безопасности движения, а они сидят в разных корпусах',4,'Ходит человек, это лишние движения. А машина в это время простаивает: одна потеря тянет другую.',{p:'voditel',a:140,b:120,t:'Пункт регистрации поставили перед въездом, оба специалиста теперь рядом. В графике указан сектор погрузки.',w:'Машина на складе'}],
 ['Принятый груз ставят в карантин в дальнем конце склада, а потом везут обратно к воротам на отгрузку',3,'Груз ездит туда и обратно, а ценности не прибавляется.'],
 ['В зоне хранения годами лежат МТР, закупленные «на всякий случай»',2,'Деньги заморожены, а место занято.'],
 ['Опытный инженер входного контроля полдня переписывает данные из бумажных актов в учётную систему',8,'Специалист делает рутинную работу, а его знания не используются.'],
 ['Кладовщик давно предлагал принимать простые позиции по чек-листу, но его никто не спросил',8,'Идеи сотрудников не востребованы.']];
let pn,pr,pd;
window.init_pot=function(){pn=0;pr=[];potShow()};
function potShow(){const b=$('#pot .pb');pd=false;
 if(pn>=S.length){const ok=pr.filter(x=>x).length;b.innerHTML='<div class="itg"><h3>Группа нашла потери</h3><div class="n">'+ok+' из '+S.length+'</div><p>Восемь ситуаций взяты из приёмки МТР на центральном складе. Этот процесс мы дальше разберём по 8 шагам. Ещё две ситуации взяты из реальных проектов компании, и в обоих потерю уже сократили.</p><button class="gob" style="display:inline-block">Пройти ещё раз</button></div>';$('.gob',b).onclick=window.init_pot;return}
 const s=S[pn],q=s[3];
 b.innerHTML='<div class="sit">'+(q?im(q.p):'')+'<div><small>'+(q?'Пример из нашего проекта':'Центральный склад')+' · '+(pn+1)+' из '+S.length+'</small><b>'+s[0]+'</b></div></div>'+
 '<div class="ln"><span>Какой это вид потерь?</span><div class="pg">'+S.map((_,i)=>'<i class="'+(i<pn?(pr[i]?'ok':'no'):i===pn?'cur':'')+'"></i>').join('')+'</div></div>'+
 '<div class="bs">'+V.map((v,i)=>'<button class="nb"><i>'+(i+1)+'</i>'+v+'</button>').join('')+'</div><div class="an"><div class="t">Напишите номер в чат. Здесь появится ответ.</div></div>';
 $$('.bs button',b).forEach((x,i)=>x.onclick=()=>potAns(i+1))}
function potAns(k){if(pd)return;pd=true;const s=S[pn],q=s[3],g=k===s[1],b=$('#pot .pb');pr[pn]=g;
 $$('.bs button',b).forEach((x,i)=>{x.disabled=true;if(i+1===s[1])x.classList.add('ok');else if(i+1===k)x.classList.add('no')});
 $$('.pg i',b)[pn].className=g?'ok':'no';
 const a=$('.an',b);a.className='an on'+(g?'':' no');
 a.innerHTML='<div class="t"><b>'+(g?'Верно. ':'Правильный ответ: ')+s[1]+', '+V[s[1]-1].toLowerCase()+'</b>'+s[2]+(q?'<em><strong>Как решили.</strong> '+q.t+'</em>':'')+'</div>'+
 (q?'<div class="bars"><small style="font-size:17px;font-weight:700;color:var(--muted)">'+q.w+'</small><div><span>было</span><u data-w="'+190*q.a/Math.max(q.a,q.b)+'"></u><b>'+q.a+' мин</b></div><div><span>стало</span><u data-w="'+190*q.b/q.a+'"></u><b>'+q.b+' мин</b></div></div>':'')+
 '<button class="gob">'+(pn===S.length-1?'Итог':'Дальше')+' →</button>';
 setTimeout(()=>$$('u',a).forEach(u=>u.style.width=u.dataset.w+'px'),60);$('.gob',a).onclick=potNext}
function potNext(){pn++;potShow()}
window.step_pot=function(){if(pn>=S.length)return false;if(!pd)potAns(S[pn][1]);else potNext();return true};
window.key_pot=function(k){if(pn<S.length&&!pd&&k>=1&&k<=8)potAns(k)};

/* ================= 5С: контейнер ================= */
const C=window.KONT,D3=window.K3;let kp,ki,kt0,ktm,T1,T2,busy,els,ktime=[];
const K=()=>$('#kon');
function klater(f,ms){ktime.push(setTimeout(f,ms))}
const th=id=>D3?'<img src="'+KI['t_'+id]+'" alt="">':'';
const pick3=v=>{if(kp!=='s1'&&kp!=='z1'||busy)return;if(v==='zh')return grid('zh');if(typeof v==='number')return grid(v);if(v)tip('Это не он. У нужного стропа жёлтая бирка.')};
let tipT;function tip(t){const e=$('#kon .tip');if(!e)return;e.textContent=t;e.classList.add('on');clearTimeout(tipT);tipT=setTimeout(()=>e.classList.remove('on'),1600)}
window.init_kon=function(){ktime.forEach(clearTimeout);ktime=[];clearInterval(ktm);T1=T2=0;busy=false;show3.z=0;const k=K();k.className=k.className.replace(/\b(op|srt|std|cln|fin)\b/g,'').trim();k.classList.toggle('d3',!!D3);
 $('.pb',k).innerHTML=(D3?'<div class="sc"><div class="k3"></div><div class="tip"></div><div class="how">Мышью можно повернуть контейнер, колёсиком приблизить</div><div class="bl">Закройте глаза</div></div>':'<div class="sc"><img class="fon" src="'+KI.fon+'" alt=""><div class="gz" style="'+C.gz+'">'+'<img style="width:100%;display:block" src="'+KI.gryaz+'" alt=""></div><div class="rz" style="'+C.rz+'"><b>Красный ярлык</b></div><div class="its"></div>'+
 C.lb.map(l=>'<div class="lb" style="left:'+l[1]+'px;top:'+l[2]+'px">'+l[0]+'</div>').join('')+'<div class="em" style="'+C.em+'"></div><img class="mt" style="'+C.mt+'" src="'+KI.metla+'" alt="">'+
 '<div class="gr">'+Array.from({length:18},(_,i)=>'<button data-n="'+(i+1)+'"><span>'+(i+1)+'</span></button>').join('')+'</div><div class="sh a"></div><div class="sh b"></div><div class="bl">Закройте глаза</div></div>')+
 '<div class="ph">'+['1 Сортировка','2 Порядок','3 Чистота','4 Стандарт','5 Совершенствование'].map(x=>'<span>'+x+'</span>').join('')+'</div><div class="sd"></div><div class="res"></div>';
 ansd=false;els={};if(D3){D3.mount($('.k3',k));kp='s0';ki=0;kshow();return}const box=$('.its',k);C.it.forEach((o,n)=>{const d=document.createElement('div');d.className='it';d.innerHTML='<img src="'+KI[o.p]+'" alt="">';d.style.cssText='left:'+o.x+'px;top:'+o.y+'px;width:'+o.w+'px;transform:rotate('+(o.r||0)+'deg);z-index:'+(o.z||n+5);box.appendChild(d);els[o.id]=d});
 $$('.gr button',k).forEach(b=>b.onclick=()=>grid(+b.dataset.n));kp='s0';ki=0;kshow()};
function side(h){$('#kon .sd').innerHTML=h;const g=$('#kon .sd .gob');if(g)g.onclick=()=>window.step_kon()}
function ph(n){$$('#kon .ph span').forEach((s,i)=>s.className=i+1<n?'dn':i+1===n?'cur':'')}
function tick(){const e=$('#kon .ckl span');if(e)e.textContent=mmss((performance.now()-kt0)/1000)}
const QS=[['korobki',1,'Пустые коробки','Это мусор, он только занимает проход.'],['rvany',2,'Строп с оборванным тросом','Работать с ним нельзя, но и молча выбросить нельзя. Вешаем ярлык и убираем отдельно, решает ответственный.'],
 ['lenta',0,'Красные ленточные стропы','Они целые, ими работают каждый день.'],['bezb',2,'Строп без бирки','Мы не знаем, сколько он поднимает и когда его проверяли. Без бирки в работу нельзя.'],
 ['motor',2,'Старый двигатель','Непонятно, чей он и нужен ли. Вешаем ярлык и ищем хозяина.'],['tryap',1,'Рваные перчатки и ветошь','Это мусор. Промасленную ветошь выбрасывают в отдельный бак.'],['skoby',0,'Такелажные скобы','Скобы нужны для работы.']];
const AN=['Нужно для работы','Выбросить','Красный ярлык'];
const PL=['Крюк на рейке','Ящик','Полка стеллажа','Кронштейн на стене'];
const PQ=[['Канатные стропы с бирками',0,'zh_visit','Стропы висят ровно и не путаются. Бирки видны, и трос легко осмотреть.',['zh','sin1','sin2','zel1','zel2']],
 ['Ленточные стропы',1,'lenta_rovno','В ящике ленты сухие и чистые, их не протрёт о железо.',['lenta']],
 ['Скобы и конусы',2,'skoby_rovno','Мелочь лежит на полке на уровне рук. Её видно всю сразу.',['skoby','konusy']],
 ['Лестница',3,'lestnica','На кронштейне она не падает и не лежит в проходе.',['lest']]];
function go(id,o){const d=els[id];if(o.p)setTimeout(()=>d.firstChild.src=KI[o.p],350);d.style.left=o.x+'px';d.style.top=o.y+'px';d.style.width=o.w+'px';d.style.transform='rotate('+(o.r||0)+'deg)';if(o.z)d.style.zIndex=o.z}
function kshow(){const k=K();if(D3)show3(k);const gr=$('.gr',k)||{classList:{add(){},remove(){}}};
 if(kp==='s0'){ph(0);side('<div class="crd"><div class="k">Задание</div><h3>Кран ждёт строп с жёлтой биркой</h3>'+(D3?th('zh'):im('zh_visit'))+'<p>Мы откроем контейнер. Найдите строп и напишите в чат номер, рядом с которым он лежит.</p></div><div class="ckl"><span>0:00</span><small>время поиска</small></div><button class="gob push">Открыть контейнер</button>')}
 if(kp==='s1'||kp==='z1'){k.classList.add('op');gr.classList.add('on');kt0=performance.now();ktm=setInterval(tick,200);
  side('<div class="crd"><div class="k">'+(kp==='s1'?'Идёт время':'Ищем ещё раз')+'</div><h3>Где строп с жёлтой биркой?</h3>'+(D3?th('zh'):im('zh_visit'))+'<p>'+(kp==='s1'?'Напишите номер в чат.'+(D3?' Подскажите ведущему, куда повернуть контейнер.':''):'Контейнер тот же, но теперь в нём порядок.')+'</p></div><div class="ckl"><span>0:00</span><small>время поиска</small></div>')}
 if(kp==='s2'){side('<div class="fb"><b>Нашли у номера '+(D3?8:C.hit1[0])+'</b>'+(D3?'Строп лежал в коробке за лестницей.':'Строп лежал под другими.')+'</div><div class="ckl"><span>'+mmss(T1)+'</span><small>время поиска</small></div><div class="crd"><p style="margin:0">А если искать не на картинке? Надо переставить коробки, разобрать тросы и проверить каждую бирку. И кран всё это время ждёт.</p></div><button class="gob push">Навести порядок</button>')}
 if(kp==='q'){ph(1);const q=QS[ki];if(!D3){k.classList.add('srt');$('.rz',k).classList.add('on');Object.values(els).forEach(e=>e.classList.remove('fc'));els[q[0]].classList.add('fc')}
  side('<div class="crd"><div class="k">Предмет '+(ki+1)+' из '+QS.length+'</div><h3>'+q[2]+'</h3>'+(D3?th(q[0]):im(C.it.find(o=>o.id===q[0]).p))+'</div>'+AN.map((a,i)=>'<button class="nb"><i>'+(i+1)+'</i>'+a+'</button>').join('')+'<div class="fbx"></div>');
  $$('.sd .nb',k).forEach((b,i)=>b.onclick=()=>sortAns(i))}
 if(kp==='o0'){k.classList.remove('srt');Object.values(els).forEach(e=>e.classList.remove('fc'));ph(2);side('<div class="crd"><div class="k">Порядок</div><h3>Осталось только нужное</h3><p>Теперь каждой вещи нужно своё место. Чем чаще её берут, тем ближе она должна быть.</p></div><button class="gob push">Выбрать места</button>');if(!D3){['rvany','bezb','motor'].forEach((x,i)=>klater(()=>els[x].classList.add('no'),900+i*200));klater(()=>$('.rz',k).classList.remove('on'),1700)}}
 if(kp==='o'){const q=PQ[ki];side('<div class="crd"><div class="k">Место '+(ki+1)+' из '+PQ.length+'</div><h3>'+q[0]+'</h3>'+(D3?th(q[4][0]):im(q[2]))+'</div>'+PL.map((a,i)=>'<button class="nb"><i>'+(i+1)+'</i>'+a+'</button>').join('')+'<div class="fbx"></div>');$$('.sd .nb',k).forEach((b,i)=>b.onclick=()=>ordAns(i))}
 if(kp==='c0'){ph(3);side('<div class="crd"><div class="k">Чистота</div><h3>Метём и сразу осматриваем</h3><p>На полу остались песок и масло. Что расскажет масляное пятно?</p></div><button class="gob push">Подмести</button>')}
 if(kp==='c1'){k.classList.add('cln');side('<div class="fb"><b>Масло натекло из двигателя</b>Пока вокруг лежал хлам, пятна никто не видел. Уборка в 5С нужна как раз для этого: мы осматриваем место и находим неисправность.</div><button class="gob push">Закрепить порядок</button>')}
 if(kp==='d'){ph(4);if(!D3)k.classList.add('std');side('<div class="crd"><div class="k">Стандарт</div><h3>Каждое место подписано</h3><p>Любой сменщик вернёт вещь туда, откуда её взяли. Ему не надо никого спрашивать.</p><p>Рядом вешают фото «как должно быть».</p></div><button class="gob push">Через неделю →</button>')}
 if(kp==='e0'){ph(5);side('<div class="crd"><div class="k">Совершенствование</div><h3>Проверяем за секунду</h3><p>Закройте глаза. За это время из контейнера кое-что возьмут.</p></div>');$('.bl',k).classList.add('on');busy=true;klater(()=>D3?D3.vis('sin2',false):els.sin2.classList.add('no'),600);klater(()=>{$('.bl',k).classList.remove('on');busy=false;kp='e1';kshow()},3200)}
 if(kp==='e1'){side('<div class="crd"><div class="k">Вопрос в чат</div><h3>Что пропало?</h3><p>Напишите, какой вещи нет на месте.</p></div><button class="gob push">Показать ответ</button>')}
 if(kp==='e2'){if(!D3)$('.em',k).classList.add('on');side('<div class="fb"><b>Нет стропа с синей биркой</b>Пустой крюк видно сразу. Значит, строп взяли и не вернули.</div><div class="crd"><p style="margin:0">Раз в неделю место сверяют с фото. Порядок держится на привычке, а не на уборке перед проверкой.</p></div><button class="gob push">Искать строп ещё раз</button>')}
 if(kp==='z0'){if(!D3){$('.em',k).classList.remove('on');k.classList.remove('std');k.classList.remove('op');els.sin2.classList.remove('no');klater(()=>k.classList.add('std'),700)}side('<div class="crd"><div class="k">То же задание</div><h3>Кран снова ждёт строп с жёлтой биркой</h3>'+(D3?th('zh'):im('zh_visit'))+'<p>Напишите в чат номер места.</p></div><div class="ckl"><span>0:00</span><small>время поиска</small></div><button class="gob push">Открыть контейнер</button>')}
 if(kp==='f'){ph(6);k.classList.add('fin');$('.res',k).innerHTML='<div class="pic">'+im('kont_posle')+'</div><div class="r"><div class="crd"><div class="k">Наш поиск на картинке</div><div class="vs"><div><b>'+mmss(T1)+'</b><span>в беспорядке</span></div><em>→</em><div><b>'+mmss(T2)+'</b><span>в порядке</span></div></div></div><div class="crd"><div class="k">Реальный проект компании</div><div class="vs"><div><b>10 мин</b><span>искали строп раньше</span></div><em>→</em><div><b>2 мин</b><span>ищут теперь</span></div></div><p>В контейнере для грузозахватных приспособлений навели порядок по 5С.</p></div><div class="qq"><i>?</i><span>Где у вас на работе дольше всего ищут нужную вещь или документ?</span></div></div>'}
}
function show3(k){const h=$('.how',k);h.classList.toggle('on',kp==='s1');
 if(kp==='s1'||kp==='z1'){D3.open();{const w=kp;klater(()=>{if(kp===w&&!busy)D3.marks(true,pick3,w==='z1')},1300)};if(kp==='z1')D3.labels(true)}
 if(kp==='q'){if(!ki&&!show3.z){show3.z=1;D3.unhint()}D3.focus(QS[ki][0])}
 if(kp==='o0'){show3.z=0;D3.redClear()}
 if(kp==='o')D3.ask(PQ[ki][4][0]);
 if(kp==='c0')D3.floor();if(kp==='c1')D3.sweep();if(kp==='d'){D3.view('norm');D3.labels(true)}
 if(kp==='e2')D3.em(true);if(kp==='z0'){D3.em(false);D3.vis('sin2',true);D3.labels(false);D3.shut()}}
function grid3(n){const a=kp==='s1',w=a?8:1,h=n==='zh'||n===w;if(!h){const m=D3.mk(n);if(m){m.classList.add('miss');setTimeout(()=>m.classList.remove('miss'),700)}tip('Здесь его нет');return}
 clearInterval(ktm);const t=Math.max(1,Math.round((performance.now()-kt0)/1000));if(a)T1=t;else T2=t;tick();D3.marks(false);busy=true;if(a){D3.hint('zh');klater(()=>{busy=false;kp='s2';kshow()},1700)}else{D3.focus('zh');klater(()=>{D3.focus(null);busy=false;kp='f';kshow()},2100)}}
function grid(n){if(D3)return (kp==='s1'||kp==='z1')&&!busy?grid3(n):undefined;if(kp!=='s1'&&kp!=='z1')return;const h=kp==='s1'?C.hit1:C.hit2,b=$('#kon .gr button[data-n="'+n+'"]');if(!h.includes(n)){b.classList.add('miss');setTimeout(()=>b.classList.remove('miss'),700);return}
 clearInterval(ktm);const t=Math.max(1,Math.round((performance.now()-kt0)/1000));b.classList.add('hit');busy=true;if(kp==='s1')T1=t;else T2=t;tick();
 klater(()=>{b.classList.remove('hit');$('#kon .gr').classList.remove('on');busy=false;kp=kp==='s1'?'s2':'f';kshow()},1500)}
function verdict(g,h,t){const d=$('#kon .fbx');d.innerHTML='<div class="fb'+(g?'':' no')+'"><b>'+h+'</b>'+t+'</div>';const b=document.createElement('button');b.className='gob push';b.textContent='Дальше →';b.onclick=()=>window.step_kon();$('#kon .sd').appendChild(b)}
let ansd=false;
function mark(i,r){ansd=true;$$('#kon .sd .nb').forEach((b,j)=>{b.disabled=true;if(j===r)b.classList.add('ok');else if(j===i)b.classList.add('no');else b.style.display='none'})}
function sortAns(i){if(ansd)return;const q=QS[ki],r=q[1];mark(i,r);if(D3){D3[r===1?'trash':r===2?'red':'keep'](q[0]);verdict(i===r,i===r?'Верно':'Правильный ответ: '+AN[r].toLowerCase(),q[3]);return}const d=els[q[0]];
 if(r===1){d.style.transform='scale(.3) rotate(40deg)';d.style.top='640px';d.classList.add('no')}
 if(r===2){const n=['rvany','bezb','motor'].indexOf(q[0]);d.classList.add('rd');go(q[0],C.red[n]);d.insertAdjacentHTML('beforeend','<img src="'+KI.yarlyk+'" alt="" style="position:absolute;width:46px;right:-6px;top:-14px">')}
 verdict(i===r,i===r?'Верно':'Правильный ответ: '+AN[r].toLowerCase(),q[3])}
function ordAns(i){if(ansd)return;const q=PQ[ki],r=q[1];mark(i,r);if(D3)D3.place(q[4]);else q[4].forEach((id,n)=>klater(()=>go(id,C.pl[id]),n*220));verdict(i===r,i===r?'Верно':'Лучше так: '+PL[r].toLowerCase(),q[3])}
window.step_kon=function(){if(busy)return true;
 const N={s0:'s1',s2:'q',o0:'o',c0:'c1',c1:'d',d:'e0',e1:'e2',e2:'z0',z0:'z1'};
 if(kp==='s1'){grid(D3?8:C.hit1[0]);return true}if(kp==='z1'){grid(D3?1:C.hit2[0]);return true}
 if(kp==='q'){if(!ansd)sortAns(QS[ki][1]);else{ansd=false;if(++ki>=QS.length){ki=0;kp='o0'}kshow()}return true}
 if(kp==='o'){if(!ansd)ordAns(PQ[ki][1]);else{ansd=false;if(++ki>=PQ.length){ki=0;kp='c0'}kshow()}return true}
 if(N[kp]){kp=N[kp];ki=0;ansd=false;kshow();return true}return false};
window.key_kon=function(k){if(D3&&(kp==='s1'||kp==='z1'))grid(k);if(kp==='q'&&k<=3)sortAns(k-1);if(kp==='o'&&k<=4)ordAns(k-1)};

window.resume_kon=function(){if(D3)D3.resume()};

/* ================= СОП: один ящик ================= */
/* рисунок «ручкой», слои по шагам; cur: какой шаг выделен */
function ris(upto,cur,num){const L=['<path d="M22 23C90 20 200 22 279 21C281 100 278 200 280 279C200 281 100 278 21 280C23 200 20 100 22 23Z"/>',
 '<path d="M42 44H78C79 66 73 77 60 78C47 77 41 66 42 44ZM60 78V104M46 105H75"/>',
 '<path d="M112 98V50M102 62L112 48L122 62M140 98V50M130 62L140 48L150 62M100 106H152"/>',
 '<path d="M82 134L219 133L220 209L81 210ZM98 153H202M98 172H203M98 191H176"/>',
 '<text x="150" y="258" text-anchor="middle" font-family="Manrope,Arial" font-weight="800" font-size="44" stroke="none">2/5</text>'];
 const P=[[262,40],[88,40],[166,46],[232,140],[212,190],[200,246]];
 return '<svg viewBox="0 0 300 300" class="'+(num?'big':'')+'">'+L.slice(0,upto).map((x,i)=>{const c=cur===i+1?'#F36F21':'#0A2A57';return '<g fill="'+(i===4?c:'none')+'" stroke="'+c+'" stroke-width="'+(cur===i+1?5.5:4)+'" stroke-linecap="round" stroke-linejoin="round">'+x+'</g>'}).join('')+
 (num?P.map((p,i)=>'<circle cx="'+p[0]+'" cy="'+p[1]+'" r="12" fill="#F36F21"/><text x="'+p[0]+'" y="'+(p[1]+5)+'" text-anchor="middle" font-family="Manrope,Arial" font-weight="800" font-size="14" fill="#fff">'+(i+1)+'</text>').join(''):'')+'</svg>'}
const ST=[['Рисуем ящик','Стороны квадрата равны. Он занимает почти всё место.'],['Ставим знак «хрупкое»','Бокал стоит в левом верхнем углу ящика.'],['Ставим знак «верх»','Две стрелки смотрят вверх, под ними одна черта. Знак стоит справа от бокала.'],['Клеим наклейку','Прямоугольник стоит в центре. Внутри него три строки.'],['Пишем номер места','Цифры 2/5 стоят под наклейкой, посередине.']];
const SIX=['Ящик квадратный','Бокал в левом верхнем углу','Две стрелки над чертой, справа от бокала','Наклейка в центре ящика','В наклейке три строки','Номер 2/5 под наклейкой'];
let yp,ytm,yv;const LIM=60;
window.init_ysh=function(){clearInterval(ytm);yp=0;yv=[[0,0],[0,0]];yshow()};
function clock(e){clearInterval(ytm);let s=LIM;const t0=performance.now();e.textContent=mmss(s);ytm=setInterval(()=>{s=Math.max(0,LIM-(performance.now()-t0)/1000);e.textContent=mmss(Math.ceil(s));if(s<=0){clearInterval(ytm);e.textContent='Стоп'}},200)}
const att=(pic,k,h,t,btn,ck)=>'<div class="st at on"><div class="pic">'+im(pic)+'</div><div class="r"><div class="crd"><div class="k">'+k+'</div><h3>'+h+'</h3>'+t.map(x=>'<p>'+x+'</p>').join('')+'</div>'+(ck?'<div class="ckl"><span>1:00</span></div>':'')+'<button class="gob">'+btn+'</button></div></div>';
const mini=()=>'<div class="mn">'+ris(5,0)+'</div>';
function check(n){return '<div class="st ch on"><div class="crd"><div class="k">Образец</div>'+ris(5,0,1)+'</div><div class="r"><div class="hq">'+(n?'А теперь у вас получилось вот так?':'У вас получилось вот так?')+'</div><div class="six">'+SIX.map((x,i)=>'<div><i>'+(i+1)+'</i>'+x+'</div>').join('')+'</div><div class="ask">Сверьте рисунок по шести пунктам и напишите в чат: «да», если совпало всё, или «нет», если хоть что-то не совпало.</div><div class="cnt">'+['Да','Нет'].map((x,i)=>'<div class="c'+i+'"><button class="mi" data-i="'+i+'" data-d="-1">−</button><button class="pl" data-i="'+i+'" data-d="1"><b>'+yv[n][i]+'</b><span>'+x+'</span></button></div>').join('')+'</div><button class="gob">'+(n?'Сравнить попытки →':'Дать инструкцию →')+'</button></div></div>'}
function vote(i,d){const n=yp===2?0:yp===4?1:-1;if(n<0)return;yv[n][i]=Math.max(0,yv[n][i]+d);$$('#ysh .cnt .pl b')[i].textContent=yv[n][i]}
function itog(){const t=yv.map(v=>v[0]+v[1]),has=t[0]&&t[1],sh=yv.map((v,i)=>t[i]?v[0]/t[i]:0),up=!has||sh[1]>sh[0];
 const res=n=>t[n]?'<div class="big">'+yv[n][0]+' из '+t[n]+'</div><small>ответили «да»</small>':'';
 return '<div class="st fin on"><div class="crd"><div class="k">Попытка 1. На слух</div><div class="pc">'+im('ris_otkr')+'</div><div class="bt"><p>Каждый додумал то, чего не услышал.</p><div>'+res(0)+'</div></div></div><div class="crd"><div class="k">Попытка 2. По инструкции</div><div class="pc two">'+mini()+mini()+'</div><div class="bt"><p>Порядок шагов и ключевые точки видны всем.</p><div class="g">'+res(1)+'</div></div></div><div class="vyv">'+(up?'<b>Люди те же, ящик тот же. Изменилась только инструкция.</b>Какую работу у вас каждый делает по-своему? Напишите в чат.':'<b>Инструкция не помогла? Значит, её надо доработать.</b>Какой пункт не совпал? Перепишем этот шаг вместе. С рабочими СОП поступают так же.')+'</div></div>'}
function yshow(){const b=$('#ysh .pb');clearInterval(ytm);
 if(yp===0)b.innerHTML=att('ris_list','Задание','Нарисуем один и тот же ящик два раза',['Возьмите лист и ручку. Разделите лист на две части и подпишите их: 1 и 2.','Рисовать красиво не нужно.'],'Первая попытка →');
 if(yp===1)b.innerHTML=att('ris_a2','Попытка 1','Слушайте и рисуйте',['Рисуйте в первой части листа то, что услышите. Описание прозвучит один раз.','Вопросы пока не задаём.'],'Показать образец →',1);
 if(yp===2)b.innerHTML=check(0);
 if(yp===3)b.innerHTML='<div class="st sop on"><div class="hd"><div><small>СОП</small>Маркировка ящика</div><div><small>Цель</small>У всех получается одинаковый ящик</div><div><small>Время</small>1 минута</div></div><div class="s5">'+ST.map((s,i)=>'<div><div class="n"><i>'+(i+1)+'</i>'+s[0]+'</div>'+ris(i+1,i+1)+'<div class="kt"><b>Ключевая точка</b>'+s[1]+'</div></div>').join('')+'</div><div class="ft"><div class="ckl"><span>1:00</span></div><p>Попытка 2. Рисуйте во второй части листа, идите по шагам слева направо.</p><button class="gob">Проверить →</button></div></div>';
 if(yp===4)b.innerHTML=check(1);
 if(yp===5)b.innerHTML=itog();
 $$('.cnt button',b).forEach(x=>x.onclick=()=>vote(+x.dataset.i,+x.dataset.d));
 const c=$('.ckl span',b);if(c)clock(c);const g=$('.gob',b);if(g)g.onclick=()=>window.step_ysh()}
window.key_ysh=function(k){if(k<3)vote(k-1,1)};
window.step_ysh=function(){if(yp<5){yp++;yshow();return true}return false};

/* ================= 5 ПОЧЕМУ: ВЕТКИ ================= */
const HI={flow:'<rect x="2.5" y="3.5" width="7" height="6" rx="1.5"/><rect x="14.5" y="14.5" width="7" height="6" rx="1.5"/><path d="M9.5 6.5h5a3 3 0 0 1 3 3v5M15 12l2.5 2.5L20 12"/>',man:'<circle cx="12" cy="8" r="3.6"/><path d="M5 20.500c0-4.300 3.200-6.800 7-6.800s7 2.500 7 6.800"/>',doc:'<path d="M6 2.500h8.500L19 7v14.500H6z"/><path d="M14 2.500V7.500h5M9 12h7M9 16h7"/>'};
const PB=[
 {ic:'man',n:['Инженер входного контроля один на весь склад','Поставок стало больше, а загрузку инженера никто не пересчитал'],r:'время инженера никто не планирует',
  no:'Инженер подписывает акт одним из трёх. Если добавить второго инженера, очередь из подписей всё равно останется.'},
 {ic:'flow',n:['Акт приёмки по очереди подписывают три человека','Экземпляр один, бумажный: его носят из кабинета в кабинет','Порядок согласования нигде не описан, делают «как всегда»','Поставок стало больше, но порядок приёмки не пересматривали'],r:'нет регламента приёмки с параллельным согласованием и сроками этапов'},
 {ic:'doc',n:['Сертификаты приходят не со всеми партиями','О нехватке узнают, когда машина уже приехала','Сканы документов заранее не запрашивают'],r:'с поставщиками нет договорённости о сканах до отгрузки',
  no:'Сертификатов не хватает только у части партий, а подписи ждёт каждая поставка.'}];
const PCH=['','Поставок стало больше, но порядок приёмки не пересматривали,','<i>поэтому</i> он нигде не описан,','<i>поэтому</i> единственный бумажный акт носят из кабинета в кабинет,','<i>поэтому</i> три человека подписывают его по очереди,','<i>поэтому</i> документы ждут 3,5 дня.'];
const PX=c=>c*501,PY=l=>112+(l-1)*100,PH=66;
let ps,pT=[];
const later=(f,t)=>pT.push(setTimeout(f,t));
window.init_pch=function(){pT.forEach(clearTimeout);pT=[];ps=0;
 let s='',h='<div class="pr0">Почему документы ждут 3,5 дня?</div>';
 PB.forEach((b,c)=>{const x=PX(c)+235;
  s+='<path class="b'+c+' l1" pathLength="1" d="'+(c===1?'M736 66V112':c?'M1066 33H1160Q1237 33 1237 112':'M406 33H312Q235 33 235 112')+'"/>';
  b.n.forEach((t,k)=>{const y=PY(k+1);h+='<div class="nd b'+c+' l'+(k+1)+'" data-c="'+c+'" style="left:'+PX(c)+'px;top:'+y+'px">'+(k?'':'<em><svg viewBox="0 0 24 24">'+HI[b.ic]+'</svg></em>')+'<span>'+t+'</span>'+(k?'':'<b class="no">'+(c+1)+'</b>')+'<u>✓</u></div>';
   s+='<path class="b'+c+' l'+(k+2)+'" pathLength="1" d="M'+x+' '+(y+PH)+'V'+(y+100)+'"/>';
   if(k<b.n.length-1)h+='<div class="wy b'+c+' l'+(k+2)+'" style="left:'+(x+12)+'px;top:'+(y+PH+4)+'px">почему?</div>'});
  h+='<div class="nd rt b'+c+' l'+(b.n.length+1)+'" data-c="'+c+'" style="left:'+PX(c)+'px;top:'+PY(b.n.length+1)+'px"><span><strong>Корень:</strong> '+b.r+'</span></div>'});
 $('#pch .pb').innerHTML='<div class="tr"><svg viewBox="0 0 1472 580">'+s+'</svg>'+h+'</div><div class="pbr"></div>';
 $$('#pch .nd').forEach(n=>n.onclick=()=>pick(+n.dataset.c));
 pbar('Почему так происходит? Назовите причины голосом или в чат.','Показать ветки')};
function pbar(t,g){const b=$('#pch .pbr');b.innerHTML='<p>'+t+'</p>'+(g?'<button class="gob">'+g+'</button>':'');const q=$('.gob',b);if(q)q.onclick=pnext}
const lv=(l,on)=>$$('#pch .l'+l).forEach(e=>e.classList.add(on||'on'));
function pnext(){
 if(ps===0){ps=1;lv(1);pbar('На один вопрос нашлось три верных ответа, и цепочка разветвилась. Теперь спрашиваем «почему?» по каждой ветке.','Копать глубже')}
 else if(ps===1){ps=2;[2,3,4,5].forEach((l,k)=>later(()=>lv(l),k*900));pbar('Спрашиваем «почему?», пока не дойдём до корня.');later(ask,3700)}
 else if(ps===4){ps=5;chk()}}
function ask(){ps=3;const b=$('#pch .pbr');b.innerHTML='<p>Где-то хватило двух вопросов, где-то понадобилось четыре. <strong>Какую ветку берём первой?</strong></p>'+[1,2,3].map(k=>'<button class="vb">'+k+'</button>').join('');$$('.vb',b).forEach((x,k)=>x.onclick=()=>pick(k));$('#pch .tr').classList.add('ask')}
function pick(c){if(ps!==3)return;const t=$('#pch .tr');
 if(c!==1){$$('#pch .b'+c).forEach(e=>e.classList.add('dim'));$$('#pch .vb')[c].disabled=true;$('#pch .pbr p').innerHTML=PB[c].no+' <strong>Какую ветку берём первой?</strong>';return}
 ps=4;t.classList.remove('ask');t.classList.add('go');[0,2].forEach(k=>$$('#pch .b'+k).forEach(e=>e.classList.add('dim')));
 pbar('<strong>Верно, вторую.</strong> Подписи ждёт каждая поставка, поэтому здесь теряется больше всего времени. К другим веткам вернёмся позже.','Проверить словом «поэтому»')}
function chk(){const t=$('#pch .tr');t.classList.add('up');$('#pch .pbr').innerHTML='<p class="ch"></p>';let s='';
 [4,3,2,1,0].forEach((l,k)=>later(()=>{$$('#pch .cur').forEach(e=>e.classList.remove('cur'));
  const n=l?$('#pch .nd.b1.l'+l):$('#pch .pr0');n.classList.add('cur','ok');
  if(k){const w=$('#pch .wy.b1.l'+(l+1)),q=$('path.b1.l'+(l+1),t);if(w){w.textContent='поэтому';w.classList.add('th')}q.classList.add('th')}
  s+=(s?' ':'')+PCH[k+1];$('#pch .ch').innerHTML=s},300+k*2300));
 later(()=>{ps=6;$$('#pch .cur').forEach(e=>e.classList.remove('cur'));$('#pch .nd.rt.b1').classList.add('cur');
  $('#pch .pbr').innerHTML='<p><strong>Цепочка верна.</strong> По НМД каждое звено проверяем ещё двумя вопросами:</p><div class="qv"><i>✓</i>Влияет на проблему напрямую?</div><div class="qv"><i>✓</i>Проявилась в нашем случае?</div>'},300+5*2300+1500)}
window.key_pch=k=>{if(k<=3)pick(k-1)};

/* ================= СВЕТОФОР ПРИЧИН ================= */
const SQ=[['Часто мешает?','влияние на проблему'],['Легко устранить?','сколько времени нужно'],['Много даст?','эффект от устранения']];
const SR=[
 {ic:'man',t:'Инженер входного контроля один на весь склад',a:[['g','Часто','почти каждой поставке'],['y','Не сразу','до двух месяцев'],['g','Много','большой эффект']],m:1},
 {ic:'flow',t:'Акт приёмки по очереди подписывают три человека',a:[['g','Часто','каждой поставке'],['g','Легко','до двух недель'],['g','Много','большой эффект']],m:0},
 {ic:'doc',t:'Сертификаты приходят не со всеми партиями',a:[['y','Иногда','части поставок'],['g','Легко','до двух недель'],['g','Много','большой эффект']],m:2}];
let sd;
window.init_svt=function(){sd=false;
 $('#svt .pb').innerHTML='<div class="sg"><div class="sh"><span class="lg"><i class="g"></i>да<i class="y"></i>средне<i class="r"></i>нет</span>'+SQ.map(q=>'<div><b>'+q[0]+'</b><small>'+q[1]+'</small></div>').join('')+'</div>'+
 SR.map((r,k)=>'<div class="sr" style="top:'+(96+k*164)+'px"><div class="cz"><em><svg viewBox="0 0 24 24">'+HI[r.ic]+'</svg></em><span>'+r.t+'</span></div>'+
  r.a.map((x,j)=>'<button class="sl" data-r="'+k+'" data-j="'+j+'"><span class="tl"><i class="r"></i><i class="y"></i><i class="g"></i></span><span class="tx"><b>?</b><small></small></span></button>').join('')+'</div>').join('')+
 '<div class="por"><h3>Как ставить оценку по данным</h3><table><tr><th></th><th><i class="g"></i>V, высокая</th><th><i class="y"></i>S, средняя</th><th><i class="r"></i>N, низкая</th></tr>'+
 [['Часто мешает?','от 30% случаев','10–30% случаев','меньше 10%'],['Легко устранить?','до 2 недель','от 2 недель до 2 месяцев','дольше 2 месяцев'],['Много даст?','больше 1 млн руб. в год','от 100 тыс. до 1 млн руб.','меньше 100 тыс. руб.']].map(r=>'<tr>'+r.map((c,k)=>k?'<td>'+c+'</td>':'<td><b>'+c+'</b></td>').join('')+'</tr>').join('')+
 '</table><p>Порядок: сначала VVV, затем VSV, SVV и VVS. Буквы идут в том же порядке, что и вопросы.</p><small>СУОД «Эталон», «Решение проблем»</small></div></div><div class="pbr"></div>';
 $$('#svt .sl').forEach(b=>b.onclick=()=>lamp(b));sbar()};
function lamp(b){const x=SR[b.dataset.r].a[b.dataset.j];if(b.classList.contains('on'))return;b.classList.add('on',x[0]);$('.tx b',b).textContent=x[1];$('.tx small',b).textContent=x[2];if(!$('#svt .sl:not(.on)'))sbar()}
function sbar(){const all=!$('#svt .sl:not(.on)'),b=$('#svt .pbr');
 b.innerHTML='<p>'+(sd?'<strong>Начинаем там, где три зелёных.</strong> Если есть жёлтый, причина ждёт своей очереди.':all?'Все оценки стоят. <strong>С какой причины начнём?</strong>':'Отвечайте в чат: <strong>да, средне или нет.</strong> Оценки в примере условные, в работе их ставят по данным.')+'</p><button class="ot">Откуда оценки</button>'+(sd?'':all?'<button class="gob">Расставить по очереди</button>':'');
 $('.ot',b).onclick=()=>{const o=$('#svt .por').classList.toggle('on');$('.ot',b).textContent=o?'Вернуться к причинам':'Откуда оценки'};
 const g=$('.gob',b);if(g)g.onclick=()=>{sd=true;$('#svt .por').classList.remove('on');$$('#svt .sr').forEach((r,k)=>{const m=SR[k].m;r.style.top=(96+m*164)+'px';r.classList.add('m'+m);const n=document.createElement('b');n.className='mn';n.textContent=m+1;$('.cz',r).prepend(n)});sbar()}}
window.key_svt=k=>{const b=$$('#svt .sl')[k-1];if(b)lamp(b)};
})();
