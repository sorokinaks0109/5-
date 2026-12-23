(function(){
const $=(s,r)=>(r||document).querySelector(s),$$=(s,r)=>[...(r||document).querySelectorAll(s)];
/* имена вымышленные */
const G={lider:['Андрей','начальник смены','лидер команды'],kladovshchik:['Тимур','кладовщик','участник'],inzhener:['Ольга','инженер входного контроля','участник'],mol:['Нина Петровна','материально ответственное лицо','участник'],moderator:['Вера','специалист по операционной эффективности','модератор']};
const FC={lider:[.52,.27],kladovshchik:[.5,.28],inzhener:[.52,.34],mol:[.52,.27],moderator:[.6,.33]};
const pic=n=>KG[n]||'';
/* ===== знакомство ===== */
window.init_znk=function(){
 $('#znk .pb').innerHTML='<div class="zs"><img src="'+pic('scena')+'" alt=""><div class="bb b1">Склад медленно принимает МТР. Нам нужны ещё люди!</div><div class="bb b2">А если время теряется в другом месте?</div><div class="bb b3">Давайте разберёмся по 8 шагам!</div></div>'+
 '<div class="zr"><div class="sit"><h3>Что случилось</h3><p>С сентября поставок стало больше.</p><p>Объекты жалуются, что МТР не выдают вовремя.</p><p>Начальник склада пришёл к руководству и просит людей.</p></div></div>'+
 '<div class="zb"><p><strong>Что не так с этой просьбой?</strong> Ответьте голосом или в чат.</p><button class="gob">Что ответит команда?</button></div>';
 setTimeout(()=>$('#znk .b1').classList.add('on'),700);
 $('#znk .gob').onclick=()=>{$('#znk .b2').classList.add('on');setTimeout(()=>$('#znk .b3').classList.add('on'),1500);
  $('#znk .zr').innerHTML=Object.keys(G).map((k,j)=>'<div class="pgr" style="animation-delay:'+(1.6+j*.35)+'s"><span class="av"><img src="'+pic(k)+'" alt="" style="left:'+(44-FC[k][0]*200)+'px;top:'+(44-FC[k][1]*200)+'px"></span><div><b>'+G[k][0]+'</b><span>'+G[k][1]+'</span><em>'+G[k][2]+'</em></div></div>').join('');
  $('#znk .zb').innerHTML='<p><strong>Это готовое решение, а не проблема.</strong> Люди не помогут, если время теряется в другом месте. Заказчик команды: объекты, которые ждут МТР.</p>'}};
/* ===== лист А3 ===== */
const BL=[['1','Формулировка проблемы'],['2','Информация и цель'],['3','Корневые причины'],['4','Варианты решений'],['5','Выбранные решения'],['6','Мероприятия'],['7','Результаты'],['8','Стандартизация']];
const row=(a,g)=>'<li class="'+(g?'da':'net0')+'">'+a+'</li>';
const ST={
1:{who:'lider',ask:'Мы ответили на все шесть вопросов. В какой блок листа внести формулировку?',end:'Записал. Теперь у нас не просьба «дайте людей», а проблема с цифрами. Дальше соберём данные!',
  html:'<p class="gl">Приёмка МТР на центральном складе занимает <b>5 рабочих дней при нормативе 2</b></p><ul><li><b>Где:</b> только здесь, на других складах всё в срок</li><li><b>Когда:</b> с сентября, хуже всего в конце месяца</li><li><b>Почему важно:</b> МТР не выдают на объекты</li></ul>'},
2:{who:'kladovshchik',ask:'Мы прошли с двадцатью поставками и записали время. Куда внести данные и цель?',end:'Груз мы приняли за полдня, а бумаги ждали ещё три с половиной. Значит, дело не в людях!',
  html:'<ul class="mb"><li><span>Документы</span><i style="width:210px;background:#D9432F"></i><b>3,5 дня</b></li><li><span>Всё остальное</span><i style="width:90px;background:#1673D1"></i><b>1,5 дня</b></li></ul><p class="gl"><b>Цель:</b> сократить приёмку с 5 до 2 рабочих дней к 31 марта</p>'},
3:{who:'inzhener',ask:'Рыбью кость собрали, до корня дошли. В какой блок записать причину?',end:'Акт ждёт и моей подписи тоже. Но дело не в людях, а в порядке, по которому мы подписываем.',
  html:'<ul class="ryb"><li><svg viewBox="0 0 150 76"><path d="M6 38H112M22 10L42 38M56 10L76 38M22 66L42 38M56 66L76 38"/><path class="g" d="M112 20h14q18 0 18 18t-18 18h-14z"/></svg><span>Акт подписывают по очереди, потому что порядок согласования не описан</span></li></ul><p class="gl"><b>Корень:</b> нет регламента приёмки со сроками этапов</p>'},
4:{who:'moderator',ask:'Команда предложила восемь вариантов. В какой блок их внести?',end:'Варианты записаны. А куда внести то, что мы выбрали по матрице?',
  html:'<ul class="var">'+row('регламент приёмки',1)+row('подпись в системе',1)+row('сканы сертификатов',1)+row('схема у ворот',1)+row('рассылка поставщикам',1)+'<li class="poz">второй инженер: позже</li>'+row('сканеры штрихкодов')+row('соседний ангар')+'</ul>'},
5:{who:'moderator',ask:'А куда внести то, что мы выбрали по матрице?',end:'Три решения делаем сразу: они недорогие и дают быстрый эффект. Теперь нужен план.',
  html:'<ul class="mat"><li class="m1"><b>Сразу</b>регламент, согласование, сканы</li><li class="m2"><b>Проект</b>второй инженер</li><li class="m3"><b>Попутно</b>схема, рассылка</li><li class="m4"><b>Отказ</b>сканеры, ангар</li></ul>'},
6:{who:'lider',ask:'Решения выбрали. Теперь у каждого дела должны быть ответственный и срок. Куда внести план?',end:'У каждого дела есть ответственный и срок. Начинаем!',
  html:'<ul class="pln"><li><b>Регламент</b><span>начальник склада</span><em>1 неделя</em></li><li><b>Согласование</b><span>специалист по учёту</span><em>2 недели</em></li><li><b>Сканы</b><span>отдел закупок</span><em>3 недели</em></li><li><b>Обучение</b><span>лидер команды</span><em>1 неделя</em></li></ul>'},
7:{who:'kladovshchik',ask:'Я снова засёк время. В какой блок записать, что было и что стало?',end:'Через месяц было три дня, и мы вернулись к данным. А теперь два. Цель достигнута!',
  html:'<ul class="res"><li><i style="background:#D9432F">5</i>→<i style="background:#E6A800">3</i>→<i style="background:#1E9E62">2</i><span>рабочих дня. <b>Цель достигнута</b></span></li></ul>'},
8:{who:'mol',ask:'Два дня держатся. Куда запишем новый порядок, чтобы всё не вернулось назад?',end:'Теперь и новичок примет груз по тому же порядку, а другие склады возьмут наш опыт.',
  html:'<ul><li><b>Закрепили:</b> СОП приёмки, инструкция кладовщика, разметка зон</li><li><b>Передали:</b> двум складам и филиалам</li></ul>'},
9:{who:'moderator',end:'Вот весь путь команды на одном листе: от просьбы «дайте людей» до нового порядка работы.'}};
const done={};
function list(){return '<div class="lst"><div class="lh"><b>8 шагов решения проблем</b><span>Центральный склад</span><div class="kr">'+BL.map(x=>'<i data-k="'+x[0]+'"'+(done[x[0]]?' class="z"':'')+'>'+x[0]+'</i>').join('')+'</div></div><div class="lb">'+BL.map(x=>'<div class="bk bk'+x[0]+(done[x[0]]?' z':'')+'" data-k="'+x[0]+'"><h4><i>'+x[0]+'</i>'+x[1]+'</h4><div class="tx">'+(done[x[0]]?ST[x[0]].html:'')+'</div></div>').join('')+'</div></div>'}
function say(w,t){const r=$('.rp',w);r.innerHTML=t;r.style.animation='none';void r.offsetWidth;r.style.animation=''}
/* data-b: шаг или «4,5»; пропущенные раньше шаги лист дописывает сам */
function open(w){const Q=w.dataset.b.split(',').map(Number),last=Q[Q.length-1];for(let k=1;k<Q[0]&&k<9;k++)done[k]=1;
 let q=Q.findIndex(x=>x<9&&!done[x]);let b=q<0?last:Q[q];const g=G[ST[b].who];
 w.innerHTML='<button class="zk">✕ Закрыть лист</button><div class="wt">Отчёт А3 · '+(last===9?'всё готово':(Q[1]?'шаги ':'шаг ')+Q.join(' и '))+'</div>'+list()+'<div class="ger"><div class="rp"></div><img src="'+pic(ST[b].who+'_cut')+'" alt=""><div class="im"><b>'+g[0]+'</b>'+g[1]+'</div></div>';
 w.classList.add('on');w.classList.toggle('ask',q>=0);say(w,q>=0?ST[b].ask:ST[last].end);
 $('.zk',w).onclick=()=>w.classList.remove('on');
 $$('.bk',w).forEach(k=>k.onclick=()=>{const n=+k.dataset.k;if(q<0||done[n]||w.dataset.z)return;
  if(n!==b){k.classList.remove('net');void k.offsetWidth;k.classList.add('net');say(w,'Блок «'+BL[n-1][1]+'» заполним на шаге '+n+'. А сейчас у нас шаг '+b+'.');return}
  done[b]=1;w.dataset.z=1;w.classList.remove('ask');$$('.nw',w).forEach(e=>e.classList.remove('nw'));k.classList.add('z','nw');$('.tx',k).innerHTML=ST[b].html;
  const L=$$('.gl,li',k),d=L.length>5?.3:.6;L.forEach((e,j)=>{e.style.animationDelay=(.3+j*d)+'s'});
  setTimeout(()=>{$('.kr i[data-k="'+b+'"]',w).classList.add('z');say(w,ST[b].end);delete w.dataset.z;q++;if(q<Q.length){b=Q[q];w.classList.add('ask')}else q=-1},600+L.length*d*1000)})}
/* ===== сцены в окне ===== */
const SC={
 shturm:{img:'shturm',t:'Как это было у команды: мозговой штурм',bb:[['Пусть поставщики присылают сканы заранее!',0],['Это не сработает…',1]],q:'<strong>Какое правило мозгового штурма нарушил Андрей?</strong> Ответьте голосом или в чат.',btn:'Что скажет Вера?',
  b2:[['Стоп! Сейчас собираем идеи. Критиковать будем потом.',2]],a:'<strong>Пока идеи звучат, критиковать их нельзя.</strong> Идея Тимура потом попала в приоритет. Её могли потерять из-за одной фразы.',end:'К правилам штурма'},
 tri:{img:'tri',t:'Прошёл месяц',bb:[['Три дня вместо пяти! Закрываем проект?',0]],q:'<strong>Что вы ответите начальнику склада?</strong> Закрываем или нет?',btn:'Что ответит команда?',
  b2:[['А один день бумаги всё ещё ждут…',1],['Цель была два дня. Возвращаемся к данным!',2]],a:'<strong>Стало лучше, но цель не достигнута.</strong> По НМД команда возвращается к первому или второму шагу.',end:'Смотреть результаты'}};
function scena(w){const s=SC[w.dataset.s];w.innerHTML='<button class="zk">✕ Закрыть</button><div class="wt">'+s.t+'</div><div class="big s_'+w.dataset.s+'"><img src="'+pic(s.img)+'" alt="">'+[...s.bb,...s.b2].map(x=>'<div class="bb p'+x[1]+'">'+x[0]+'</div>').join('')+'</div><div class="zb"><p>'+s.q+'</p><button class="gob">'+s.btn+'</button></div>';
 w.classList.add('on');const on=(L,t)=>L.forEach((x,k)=>setTimeout(()=>{const e=$('.p'+x[1],w);if(e)e.classList.add('on')},t+k*1500));on(s.bb,600);
 $('.zk',w).onclick=()=>w.classList.remove('on');
 $('.gob',w).onclick=()=>{s.bb.forEach(x=>$('.p'+x[1],w).classList.add('on'));on(s.b2,100);$('.zb p',w).innerHTML=s.a;const g=$('.gob',w);g.textContent=s.end;g.onclick=()=>w.classList.remove('on')}}
window.init_sh7=()=>scena($('#sh7 .scw'));
/* стрелка сначала закрывает открытое окно, потом листает слайды */
const okno=()=>$('.slide.active .a3w.on');
addEventListener('keydown',e=>{const w=okno();if(w&&['Escape','ArrowRight','ArrowLeft','PageDown','PageUp',' '].includes(e.key)){e.preventDefault();e.stopImmediatePropagation();w.classList.remove('on')}},true);
['nx','pv'].forEach(i=>document.getElementById(i).addEventListener('click',e=>{const w=okno();if(w){e.stopImmediatePropagation();w.classList.remove('on')}},true));
document.addEventListener('click',e=>{const b=e.target.closest('.a3b');if(!b)return;const w=b.nextElementSibling;w.dataset.s?scena(w):open(w)});
})();
