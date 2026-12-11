
/* Коррекция / КРД / мимо: карточки идут по кейсам, внутри кейса перемешаны */
const caseBox=$('#case'), act=$('#act'), bins=$('#bins'), next=$('#next'), prog=$('#prog');
let list, n, ok, res, mist, done;
D.bins.forEach((b,k)=>{const x=el('button','bin',`${b.ic} ${b.t}<small>${b.d}</small><span class="k">клавиша ${k+1}</span>`);x.style.setProperty('--c',b.color);x.dataset.k=b.k;x.onclick=()=>answer(b.k);bins.appendChild(x)});
function start(){
  list=[];D.cases.forEach(c=>shuffle(D.items.filter(it=>it.c===c.id)).forEach(it=>list.push(it)));
  n=0;ok=0;res=[];mist=[];$('#play').style.display='flex';$('#final').style.display='none';show();
}
function drawProg(){prog.innerHTML=list.map((_,i)=>`<i class="${res[i]||(i===n?'cur':'')}"></i>`).join('');score.textContent=`Верно: ${ok}`}
function show(){
  done=false;const it=list[n],c=D.cases.find(x=>x.id===it.c);
  const inCase=list.filter(x=>x.c===it.c),k=inCase.indexOf(it);
  caseBox.style.setProperty('--c',c.color);
  caseBox.innerHTML=`<div class="ctag">${c.tag} · мероприятие ${k+1} из ${inCase.length}</div><div class="lbl">Несоответствие</div><div>${c.nc}</div><div class="lbl">Причина</div><div>${c.cause}</div>`;
  act.className='act';act.innerHTML=`<div><small>Мероприятие из плана</small>${it.t}</div>`;
  [...bins.children].forEach(b=>{b.disabled=false;b.classList.remove('ok','bad')});
  why.textContent='';next.disabled=true;next.style.visibility='hidden';drawProg();
}
function answer(k){
  if(done)return;done=true;const it=list[n],good=k===it.a,right=D.bins.find(b=>b.k===it.a);
  [...bins.children].forEach(b=>{b.disabled=true;if(b.dataset.k===it.a)b.classList.add('ok');else if(b.dataset.k===k)b.classList.add('bad')});
  act.classList.add(good?'right':'wrong');
  if(good){ok++;res[n]='ok';why.textContent='Верно! '+it.e}
  else{res[n]='bad';mist.push(it);why.textContent=`Не совсем. Это ${right.t.toLowerCase()}. `+it.e}
  next.disabled=false;next.style.visibility='visible';next.textContent=n===list.length-1?'Итоги':'Дальше →';next.focus();drawProg();
}
function finish(){
  $('#play').style.display='none';const f=$('#final');f.style.display='block';confetti();
  f.innerHTML=`Все мероприятия разобраны! Верно<b>${ok} из ${list.length}</b>${rankHtml(ok,list.length)}`+
   `<h3>${D.lesson}</h3>`+
   (mist.length?`<details><summary>Где ошиблись: ${mist.length}</summary><ul class="mist">${mist.map(m=>`<li><b style="font-size:17px;display:inline;color:#CD242C">${D.bins.find(b=>b.k===m.a).t}:</b> ${m.t}</li>`).join('')}</ul></details>`:'')+
   `<br><button onclick="start()">Пройти ещё раз</button>`;
}
next.onclick=()=>{if(!done)return;n++;if(n<list.length)show();else finish()};
document.addEventListener('keydown',e=>{if($('#final').style.display==='block')return;const i=['1','2','3'].indexOf(e.key);if(i>=0&&D.bins[i])answer(D.bins[i].k)});
start();
