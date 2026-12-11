
const D = DATA;
const $ = s => document.querySelector(s);
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function el(tag,cls,html){const e=document.createElement(tag);if(cls)e.className=cls;if(html!==undefined)e.innerHTML=html;return e}
const why=$('#why'), score=$('#score');
const RANKS=[{min:.9,t:'Магистр-джедай',i:'🟢'},{min:.7,t:'Рыцарь-джедай',i:'🔵'},{min:.5,t:'Падаван',i:'🟣'},{min:0,t:'Юнлинг',i:'⚪'}];
function rank(p){return RANKS.find(r=>p>=r.min)}
function rankHtml(ok,n){const r=rank(n?ok/n:0);return `<span class="rank">${r.i} Звание группы: ${r.t}</span>`}
function confetti(){for(let i=0;i<24;i++){const c=el('div','confetti',['✨','⭐','🌟','💫'][i%4]);c.style.left=Math.random()*100+'vw';c.style.animationDelay=Math.random()*.4+'s';document.body.appendChild(c);setTimeout(()=>c.remove(),2200)}}
