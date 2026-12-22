/* Общие экраны круга: последствия пробы (r2), ролик (v1), проверка первых решений (p1). Используют zavis.html и zvonok.html */
const fromTo=(con)=>con.map(c=>`<div><small>${c.q} Вы решили:</small><b>${c.b}</b><div class="mail"><em>Пишет ${c.m[0]}</em><p>${nb(c.m[1])}</p></div></div>`).join('');
const checks=(a)=>a.map(c=>`<div><div class="an1 ${c.ok?'ok':'bad'}"><b>${c.ok?'Вы решили верно':'Вы решили'}</b>${c.b}</div><h3>${c.ok?'Почему это верно':nb('Правильно: '+c.r)}</h3><p>${nb(c.y)}</p></div>`).join('');
function film(){const v=$('vid');v.pause();v.load();v.controls=false;$('plb').style.display='';show('v1')}
function scheme(){$('vid').pause();show('t1')}
$('plb').onclick=()=>{$('plb').style.display='none';$('vid').controls=true;$('vid').play().catch(()=>{})};$('bv').onclick=scheme;
const filmKey=()=>$('plb').style.display?scheme():$('plb').click();
