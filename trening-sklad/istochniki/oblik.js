/* Подписи этапов, логотип, лица отправителей. Общее для блоков и тренинга */
{const q=(s,r=document)=>[...r.querySelectorAll(s)],ST=['Проба','Разбор','Правило','Применение'],K={r2:1,n1:2,t1:2,p1:2};
q('.v.pg').forEach(v=>{const h=v.querySelector('h2'),k=v.classList.contains('tx')?2:K[v.id],m=document.createElement('div');if(!h)return;
const e=document.createElement('span');e.className='eb';e.textContent=v.dataset.eb||(k===undefined?'':(typeof BLOK=='string'?BLOK+' · ':'')+ST[k]);h.prepend(e);
m.className='mrk';m.innerHTML=(k===undefined?'':'<div class="etp" title="'+ST[k]+'">'+ST.map((_,i)=>`${i?'<s></s>':''}<i class="${i<k?'p':i==k?'a':''}"></i>`).join('')+'</div>')+'<img class="lg" src="LOGO_GPN" alt="">';v.append(m)});
if(typeof IMG=='object'){const F=[[/кладовщик|сменщик/i,'kladovshchik',9],[/мастер|качеств/i,'master',4],[/начальник|руководитель|закупк/i,'nachalnik',0],[/учёт|доставк|диспетчер|логист/i,'logist',0],[/./,'proveryayushchiy',-6]];
const c=document.getElementById('con');new MutationObserver(()=>q('.mail em',c).forEach(e=>{if(e.querySelector('.fc'))return;const f=F.find(x=>x[0].test(e.textContent));e.insertAdjacentHTML('afterbegin',`<span class="fc" style="--fx:${f[2]}px"><img src="${IMG[f[1]]}" alt=""></span>`)})).observe(c,{childList:true});
const w=document.getElementById('wi'),n=document.getElementById('n3');if(w)new MutationObserver(()=>{const v=document.getElementById('vd');q('.av2',v).forEach(x=>x.remove());v.insertAdjacentHTML('beforeend',`<img class="av2" src="${w.src}" alt="">`)}).observe(n,{childList:true})}
if(typeof P1=='object'){const h=document.getElementById('chk');new MutationObserver(()=>[...h.children].forEach((d,i)=>{if(!d.querySelector('.il')&&P1[i])d.insertAdjacentHTML('beforeend',`<div class="il gr"><img src="${P1[i][0]}" alt="" style="object-position:${P1[i][1]}"></div>`)})).observe(h,{childList:true})}}
/* Вопрос в чат: ответ открывается кнопкой или стрелкой вправо */
function otvet(v){const q=v&&v.querySelector('.vop:not(.op)');if(q)q.classList.add('op');return !!q}
document.querySelectorAll('.vop').forEach(q=>{const b=document.createElement('button');b.className='pok';b.textContent='Показать ответ';b.onclick=()=>{q.classList.add('op');b.blur()};q.append(b)});
