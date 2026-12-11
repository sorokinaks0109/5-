
const D = DATA;
const $ = s => document.querySelector(s);
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function el(tag,cls,html){const e=document.createElement(tag);if(cls)e.className=cls;if(html!==undefined)e.innerHTML=html;return e}
const why=$('#why'), score=$('#score');

let n=0, ok=0, res=[], done=false;
const box=$('#q'), opts=$('#opts'), next=$('#next'), tr=$('#track'), car=$('#car');
const N=D.questions.length;
D.questions.forEach((_,i)=>{const c=el('i','cp');c.style.left=(6+(i+1)*84/N)+'%';tr.appendChild(c)});
function pos(){car.style.left=(3+ok*84/N)+'%'}
function show(){
  done=false;why.textContent='';next.disabled=true;$('#hint').disabled=false;
  const q=D.questions[n];
  box.innerHTML=`<div style="font-size:18px;color:#777">Вопрос ${n+1} из ${N}</div>${q.q}${q.img?`<img src="${q.img}" alt="">`:''}`;
  opts.innerHTML='';
  q.opts.forEach((o,i)=>{const b=el('button','opt',q.optsHtml?q.optsHtml[i]:o);b.title=o;b.onclick=()=>answer(i);opts.appendChild(b)});
  if(q.opts.length<3)$('#hint').disabled=true;
}
$('#hint').onclick=()=>{const q=D.questions[n];const wrong=[...opts.children].map((b,i)=>i).filter(i=>i!==q.a);
  shuffle(wrong).slice(0,Math.max(1,wrong.length-1)).forEach(i=>opts.children[i].classList.add('gone'));$('#hint').disabled=true};
function confetti(){for(let i=0;i<24;i++){const c=el('div','confetti',['🎉','⭐','🏁','✨'][i%4]);c.style.left=Math.random()*100+'vw';c.style.animationDelay=Math.random()*.4+'s';document.body.appendChild(c);setTimeout(()=>c.remove(),2200)}}
function answer(i){
  if(done)return;done=true;const q=D.questions[n];
  [...opts.children].forEach((b,k)=>{b.disabled=true;b.style.opacity=1;if(k===q.a)b.classList.add('ok');else if(k===i)b.classList.add('bad')});
  const cp=tr.querySelectorAll('.cp')[n];
  if(i===q.a){ok++;res[n]='ok';cp.classList.add('ok');why.textContent='Верно! Болид едет дальше. '+q.why;confetti()}
  else{res[n]='bad';cp.classList.add('bad');why.textContent='Пит-стоп! Правильный ответ: '+q.opts[q.a]+'. '+q.why}
  pos();next.disabled=false;$('#hint').disabled=true;next.textContent=n===N-1?'К финишу 🏁':'Следующий вопрос →';
}
next.onclick=()=>{n++;if(n<N)show();else finish()};
function finish(){
  $('#play').style.display='none';const f=$('#final');f.style.display='block';
  const p=ok/N;confetti();
  f.innerHTML=`🏁 Финиш! Верных ответов<b>${ok} из ${N}</b>${p>=.8?'Это уровень чемпионов!':p>=.5?'Хорошая гонка, но пара пит-стопов была лишней.':'Гонка тяжёлая, повторим материал.'}<br><br><button onclick="location.reload()">Ещё заезд</button>`;
}
pos();show();
