
/* Выбери лучшее КРД: в каждом случае одно настоящее КРД, у остальных подпись с ошибкой */
const caseBox=$('#case'), box=$('#popts'), next=$('#next'), prog=$('#prog');
const L='АБВГ';
let n, ok, res, done, order;
function start(){order=D.cases.map((_,i)=>i);n=0;ok=0;res=[];$('#play').style.display='flex';$('#final').style.display='none';show()}
function drawProg(){prog.innerHTML=order.map((_,i)=>`<i class="${res[i]||(i===n?'cur':'')}"></i>`).join('');score.textContent=`Верно: ${ok}`}
function show(){
  done=false;const c=D.cases[order[n]];
  caseBox.style.setProperty('--c',c.color);
  caseBox.innerHTML=`<div class="ctag">Случай ${n+1} из ${order.length} · ${c.tag}</div><div class="lbl">Несоответствие</div><div>${c.nc}</div><div class="lbl">Причина</div><div>${c.cause}</div>`;
  const opts=shuffle(c.opts);box.innerHTML='';
  opts.forEach((o,k)=>{const b=el('button','popt',`<div class="ph"><b>${L[k]}</b><span>${o.t}</span></div><span class="lab">${o.lab}</span><span class="pw">${o.why}</span>`);b.dataset.ok=o.ok?'1':'';b.onclick=()=>answer(b,o);box.appendChild(b)});
  why.textContent='';next.style.visibility='hidden';drawProg();
}
function answer(btn,o){
  if(done)return;done=true;
  [...box.children].forEach(b=>{b.disabled=true;b.classList.add('rev')});
  const goodBtn=[...box.children].find(b=>b.dataset.ok);
  goodBtn.classList.add('good');
  if(o.ok){ok++;res[n]='ok';why.textContent='Верно! Это настоящее КРД. Посмотрите подписи: что не так с остальными.'}
  else{res[n]='bad';btn.classList.add('wrong');why.textContent=`Не совсем: «${o.lab}». Правильный ответ подсвечен зелёным.`}
  next.style.visibility='visible';next.textContent=n===order.length-1?'Итоги':'Следующий случай →';next.focus();drawProg();
}
next.onclick=()=>{if(!done)return;n++;if(n<order.length)show();else finish()};
function finish(){$('#play').style.display='none';const f=$('#final');f.style.display='block';confetti();
  f.innerHTML=`Все случаи разобраны! Верно<b>${ok} из ${order.length}</b>${rankHtml(ok,order.length)}<h3>${D.lesson}</h3><br><button onclick="start()">Пройти ещё раз</button>`}
start();
