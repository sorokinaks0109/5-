
/* 5 почему: выбор кейса → 5 шагов → проверка «поэтому» → выбор КРД */
const app=$('#app');
let C, step, first, okFirst, phase;
const L='АБВГД';
function home(){
  why.textContent='';score.textContent='';
  app.innerHTML=`<div class="wtiles">${D.cases.map((c,i)=>`<button class="wtile" style="--c:${c.color}" data-i="${i}"><em>Кейс ${i+1} · ${c.tag}</em><b>${c.title}</b><span>${c.problem}</span><em>5 шагов «почему» + проверка «поэтому» + выбор КРД</em></button>`).join('')}</div>`;
  app.querySelectorAll('.wtile').forEach(b=>b.onclick=()=>run(+b.dataset.i));
}
function run(i){C=D.cases[i];step=0;okFirst=0;phase='why';draw()}
function chainHtml(){
  let s=`<div class="pr">⚠️ ${C.problem}</div>`;
  C.steps.forEach((st,k)=>{const okOpt=st.opts.find(o=>o.ok);
    const cls=k<step||phase!=='why'?'ok':k===step?'cur':'';
    const done=k<step||phase!=='why';s+=`<div class="lk ${cls}"><i>${k+1}</i><div>${done?`<span>${okOpt.t}</span>`:`<span class="q">${k===step?st.q:'…'}</span>`}</div></div>`});
  if(phase!=='why')s+=`<div class="rt">🌱 Корень: ${C.root}</div>`;
  return `<div class="chain">${s}</div>`;
}
function draw(){
  why.textContent='';score.textContent=`Верно с первого раза: ${okFirst}`;first=true;
  let right='';
  if(phase==='why'){
    const st=C.steps[step];const opts=shuffle(st.opts);
    right=`<div class="wq">Почему ${step+1}. ${st.q}</div><div class="wopts">${opts.map((o,k)=>`<button class="wopt" data-k="${st.opts.indexOf(o)}"><b>${L[k]}</b>${o.t}</button>`).join('')}</div><div class="bar"><button id="wnext" style="visibility:hidden">${step<4?'Следующее «почему» →':'Проверить цепочку «поэтому» →'}</button></div>`;
  } else if(phase==='therefore'){
    right=`<div class="wq">Проверка «поэтому»</div><div style="font-size:18px;color:#555">Читаем цепочку от корня к проблеме. Читается гладко, значит, корень найден.</div><div class="therefore">${C.therefore.map(t=>`<div>${t}</div>`).join('')}</div><div class="bar"><button id="wnext">Выбрать КРД →</button></div>`;
  } else {
    const opts=shuffle(C.krd);
    right=`<div class="wq">Какое КРД устранит корень?</div><div class="wopts">${opts.map((o,k)=>`<button class="wopt" data-k="${C.krd.indexOf(o)}" style="font-size:18px"><b>${L[k]}</b>${o.t}</button>`).join('')}</div><div class="bar"><button id="wnext" style="visibility:hidden">Итоги</button></div>`;
  }
  app.innerHTML=`<div class="wgrid">${chainHtml()}<div style="display:flex;flex-direction:column;gap:12px">${right}</div></div>`;
  const nx=$('#wnext');
  if(phase==='therefore'){const ds=app.querySelectorAll('.therefore div');ds.forEach((d,k)=>setTimeout(()=>d.classList.add('on'),300+k*900));nx.onclick=()=>{phase='krd';draw()};return}
  app.querySelectorAll('.wopt').forEach(b=>b.onclick=()=>pick(b));
  nx.onclick=()=>{if(phase==='why'){step++;if(step>=C.steps.length)phase='therefore';draw()}else finish()};
}
function pick(b){
  const arr=phase==='why'?C.steps[step].opts:C.krd;const o=arr[+b.dataset.k];
  if(o.ok){
    if(first)okFirst++;b.classList.add('ok');why.textContent='Верно! '+o.why;
    app.querySelectorAll('.wopt').forEach(x=>x.disabled=true);
    const nx=$('#wnext');nx.style.visibility='visible';nx.focus();score.textContent=`Верно с первого раза: ${okFirst}`;
  } else {first=false;b.classList.add('bad');b.disabled=true;why.textContent='Не то. '+o.why+' Попробуйте другой ответ.'}
}
function finish(){
  const n=C.steps.length+1;confetti();
  app.innerHTML=`<div class="final">Корень найден, КРД выбрано! Верно с первого раза<b>${okFirst} из ${n}</b>${rankHtml(okFirst,n)}<div style="font-size:20px;max-width:1000px;margin:10px auto;text-align:left;background:#E6F4E5;padding:12px 18px;border-radius:10px"><b style="font-size:20px;display:inline;color:#2E7D32">КРД:</b> ${C.krd.find(k=>k.ok).t}</div><button id="bh">← К выбору кейса</button></div>`;
  $('#bh').onclick=home;why.textContent='';score.textContent='';
}
home();
