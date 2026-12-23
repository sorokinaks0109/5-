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
const ST={1:{who:'lider',ask:'Мы ответили на все шесть вопросов. В какой блок листа внести формулировку?',
  end:'Записал. Теперь у нас не просьба «дайте людей», а проблема с цифрами. Дальше соберём данные!',
  html:'<p class="gl">Приёмка МТР на центральном складе занимает <b>5 рабочих дней при нормативе 2</b></p><ul><li><b>Где:</b> только здесь, два других склада укладываются в срок</li><li><b>Когда:</b> с сентября, хуже всего в конце месяца</li><li><b>Почему важно:</b> МТР не выдают на объекты, растут запасы</li></ul>'}};
const done={};
function list(b){return '<div class="lst"><div class="lh"><b>8 шагов решения проблем</b><span>Центральный склад</span><div class="kr">'+BL.map(x=>'<i data-k="'+x[0]+'"'+(done[x[0]]?' class="z"':'')+'>'+x[0]+'</i>').join('')+'</div></div><div class="lb">'+BL.map(x=>'<div class="bk bk'+x[0]+(done[x[0]]?' z':'')+'" data-k="'+x[0]+'"><h4><i>'+x[0]+'</i>'+x[1]+'</h4><div class="tx">'+(done[x[0]]?ST[x[0]].html:'')+'</div></div>').join('')+'</div></div>'}
function say(w,t){$('.rp',w).innerHTML=t;const r=$('.rp',w);r.style.animation='none';void r.offsetWidth;r.style.animation=''}
function open(w){const b=+w.dataset.b,s=ST[b],g=G[s.who];
 w.innerHTML='<button class="zk">✕ Закрыть лист</button><div class="wt">Отчёт А3 · шаг '+b+'</div>'+list(b)+'<div class="ger"><div class="rp"></div><img src="'+pic(s.who+'_cut')+'" alt=""><div class="im"><b>'+g[0]+'</b>'+g[1]+'</div></div>';
 w.classList.add('on');say(w,done[b]?s.end:s.ask);if(!done[b])w.classList.add('ask');
 $('.zk',w).onclick=()=>w.classList.remove('on');
 $$('.bk',w).forEach(k=>k.onclick=()=>{const n=+k.dataset.k;if(done[b])return;
  if(n!==b){k.classList.remove('net');void k.offsetWidth;k.classList.add('net');say(w,'Блок «'+BL[n-1][1]+'» заполним на шаге '+n+'. А сейчас у нас шаг '+b+'.');return}
  done[b]=1;w.classList.remove('ask');k.classList.add('z','nw');$('.tx',k).innerHTML=s.html;$$('.gl,li',k).forEach((e,j)=>{e.style.animationDelay=(.3+j*.75)+'s'});
  setTimeout(()=>{$('.kr i[data-k="'+b+'"]',w).classList.add('z');say(w,s.end)},3300)})}
document.addEventListener('click',e=>{const b=e.target.closest('.a3b');if(b)open(b.parentNode.querySelector('.a3w'))});
addEventListener('keydown',e=>{if(e.key==='Escape')$$('.a3w.on').forEach(w=>w.classList.remove('on'))});
})();
