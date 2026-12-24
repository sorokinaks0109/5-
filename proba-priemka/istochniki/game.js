const PR={
 mesto:['Место и размер','Номер места, размер и количество совпадают с накладной. «Ду» и «DN» обозначают одно и то же.','«Ду» и «DN» одно и то же'],
 ves:['Вес','В накладной указан вес груза без ящика, то есть нетто. Весы показывают вес вместе с ящиком.','Нетто: вес без ящика'],
 ind:['Индикатор удара','Целый индикатор прозрачный. Если он покраснел, груз ударили, даже когда ящик выглядит целым.','Целый индикатор прозрачный'],
 plo:['Пломба','Номер на пломбе контейнера совпадает с накладной до последней цифры.']};
const NAZ={nomer:'Номер места и груз',razmer:'Размер',kol:'Количество',ves:'Вес',ind:'Индикатор удара',plo:'Пломба'};
const F='на фото';
const G=[
{t:'Ящик № 2',vid:[['Ящик','z1_du']],prav:['mesto'],nov:[],
 fakt:[['nomer','Груз','№ 2, задвижка',0],['razmer','Размер на ящике',F,0],['kol','Количество','1 место',0]],
 nak:[['nomer','Место и груз','№ 2, задвижка'],['razmer','Размер','DN 80'],['kol','Количество','1 место']],
 bad:{},sov:{razmer:'На ящике «Ду 80», в накладной «DN 80». Это один и тот же размер.',nomer:'Номер и груз совпадают.',kol:'Одно место по накладной, одно приехало.'},
 vod:['Доброе утро! Тут всё как заказывали.','Мне ещё в два места ехать.','Ду, DN, какая разница?'],
 ok:'Задвижка ушла на полку и в тот же день понадобилась буровой. Никто не ждал.',
 no:'Поставщику отправили претензию из-за «Ду 80». Он ответил, что размер верный, а задвижка три дня простояла у ворот.',img:'z1_du'},
{t:'Ящик № 1',vid:[['Весы','z1_ves'],['Бирка',['№ 1','Электродвигатель','Нетто 480 кг','Ящик 32 кг']],['Индикатор','z1_udar']],prav:['mesto','ves','ind'],nov:['ves','ind'],
 fakt:[['nomer','Груз','№ 1, электродвигатель',1],['ves','Вес на бирке','нетто 480 кг',1],['ves','Вес на весах','512 кг',0],['ind','Индикатор удара',F,2]],
 nak:[['nomer','Место и груз','№ 1, электродвигатель'],['ves','Вес нетто','480 кг']],
 bad:{ind:'Индикатор красный: ящик роняли или сильно ударили.'},sov:{ves:'480 кг груза и 32 кг ящика дают 512 кг на весах. Вес сходится.',nomer:'Номер и груз совпадают.'},
 vod:['Ящик целый, сами видите.','За мной уже очередь стоит!','Красненькое? Да он всегда такой был.'],
 ok:'Удар записали прямо у ворот. Внутри нашли треснувшую опору, и двигатель заменил поставщик.',
 no:'Двигатель поставили на полку. Через месяц его включили, и он заклинил. Доказать, что его уронили в дороге, уже нельзя.',img:'z1_udar'},
{t:'Ящик № 6',vid:[['Ящик','z1_flanec'],['Бирка',['№ 6','Фланцы','Нетто 90 кг','Ящик 10 кг']],['Индикатор','ind_ok'],['Пломба контейнера','z1_plomba']],prav:['mesto','ves','ind','plo'],nov:['plo'],
 fakt:[['nomer','Груз','№ 6, фланцы',1],['razmer','Размер на ящике',F,0],['ves','Вес на бирке','нетто 90 кг',1],['ind','Индикатор удара',F,2],['plo','Номер на пломбе',F,3]],
 nak:[['nomer','Место и груз','№ 6, фланцы'],['razmer','Размер','DN 100'],['ves','Вес нетто','90 кг'],['plo','Пломба контейнера','718254']],
 bad:{razmer:'На ящике DN 80, а по накладной ждали DN 100.',plo:'На пломбе 718264, в накладной 718254. Контейнер могли открывать в дороге.'},sov:{ves:'Вес нетто 90 кг совпадает.',nomer:'Номер и груз совпадают.',ind:'Индикатор прозрачный, удара не было.'},
 vod:['Последний, и я поехал!','Фланцы они и есть фланцы.','Очередь уже до шоссе.'],
 ok:'Поставщик признал обе ошибки и прислал фланцы DN 100. Буровая успела к сроку.',
 no:'Фланцы DN 80 доехали до буровой и не подошли к трубе. А из-за чужой пломбы поставщик отказался разбираться.',img:'z1_flanec'}];
const st=document.getElementById('st');let g,a,b,zap,view,res,msg,tm,vq,qn;
const esc=s=>s.replace(/№ /g,'№\u00a0');
const TR=c=>`<svg viewBox="0 0 112 62"><rect x="34" y="4" width="76" height="42" rx="4" fill="${c}"/><path d="M4 46V24l9-12h19v34z" fill="#0C2C3A"/><path d="M9 25l7-9h10v9z" fill="#BFE0E6"/><circle cx="20" cy="50" r="9" fill="#22333b"/><circle cx="74" cy="50" r="9" fill="#22333b"/><circle cx="95" cy="50" r="9" fill="#22333b"/></svg>`;
function fit(){const k=Math.min(innerWidth/1600,innerHeight/900);st.style.transform=`scale(${k}) translate(-50%,-50%)`}addEventListener('resize',fit);fit();
function start(){clearInterval(tm);res=[];st.innerHTML=`<div class="start"><img src="${IMG.d1a}" alt=""><div class="c"><h1>Приёмка: принять или нет?</h1><p>К воротам склада пришла машина, в ней три груза. Вы проверяете каждый и ставите печать.</p><ol><li>Нажмите строку груза, затем строку накладной или правила.</li><li>Решите, сходятся они или нет. Подсказки до печати не будет.</li><li>Поставьте печать. Расхождение нужно доказать записью в акте.</li></ol><p>С каждым грузом правил становится больше. Водитель будет торопить, но баллы от времени не зависят.</p><button class="go" id="go">Открыть ворота</button><p class="sm">Проба. Правила, грузы и числа учебные.</p></div></div>`;document.getElementById('go').onclick=()=>gruz(0)}
function gruz(i){g=i;a=b=null;zap=[];view=0;msg='';vq=0;qn=1+i;clearInterval(tm);draw();
 if(G[i].nov.length)pravilo();
 tm=setInterval(()=>{if(document.querySelector('.ov'))return;vq=(vq+1)%3;if(qn<3+i&&qn<4)qn++;ochered()},18000)}
function pravilo(){const n=G[g].nov;ov(`<div class="m np"><h2>${n.length>1?'Новые правила':'Новое правило'}</h2>${n.map(k=>`<div class="ln"><b>${PR[k][0]}</b>${PR[k][1]}</div>`).join('')}<button class="go">Проверять ${esc(G[g].t.toLowerCase())}</button></div>`,close)}
function ov(h,f){const o=document.createElement('div');o.className='ov';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.innerHTML=h;st.append(o);for(const x of st.children)if(x!==o)x.inert=true;const k=o.querySelector('.go');k.onclick=f;k.focus({preventScroll:true})}
function close(){document.querySelector('.ov').remove();for(const x of st.children)x.inert=false}
function bar(){return `<div id="bar"><b>Приёмка груза</b><div class="pr">${G.map((x,i)=>`<i class="${i<res.length?'d'+res[i].p:i==g?'c':''}">${esc(x.t)}</i>`).join('')}</div><span class="sp"></span><button class="bb" id="re">Начать заново</button></div>`}
function ochered(){const q=document.querySelector('.que'),n=q.querySelectorAll('svg').length;for(let i=n;i<qn;i++){q.insertAdjacentHTML('beforeend',TR(['#F26A1B','#0E7F8A','#fff','#E0A21A'][i]));q.lastElementChild.style.left=14+i*93+'px'}document.getElementById('vod').textContent=G[g].vod[vq]}
function draw(){const c=G[g],v=c.vid[view];
 st.innerHTML=bar()+`<div class="cl k1"><div class="bx que"><span class="lab">У ворот ждут</span></div><div class="bx dr"><img src="${IMG.p_master}" alt=""><div><b>Водитель</b><p id="vod"></p></div></div><div class="bx akt"><h3>Акт приёмки</h3><div id="zl"></div></div></div>
 <div class="cl k2"><div class="bx gr"><div class="vid" id="vid"></div><div class="fk"><span class="lab">Что видно на грузе</span>${c.fakt.map((x,i)=>`<button class="ln" data-a="${i}"><span>${x[1]}</span>${x[2]==F?`<em>${F}</em>`:`<b>${esc(x[2])}</b>`}</button>`).join('')}</div></div></div>
 <div class="cl k3"><div class="bx nak"><h3>Накладная № 318</h3>${c.nak.map((x,i)=>`<button class="ln" data-b="n${i}"><span>${x[1]}</span><b>${esc(x[2])}</b></button>`).join('')}</div><div class="bx pra"><h3>Правила приёмки</h3>${[...c.prav].sort((x,y)=>c.nov.includes(y)-c.nov.includes(x)).map(k=>{const n=c.nov.includes(k)||!g;return `<button class="ln ${n&&g?'nw':''}" data-b="p${k}" title="${PR[k][1]}"><b>${PR[k][0]}</b>${PR[k][n?1:2]}</button>`}).join('')}</div></div><div id="cmp"></div>`;
 st.querySelectorAll('[data-a]').forEach(e=>e.onclick=()=>{const i=+e.dataset.a;a=a===i?null:i;if(a!==null)view=c.fakt[i][3];msg='';upd()});
 st.querySelectorAll('[data-b]').forEach(e=>e.onclick=()=>{b=b===e.dataset.b?null:e.dataset.b;msg='';upd()});
 document.getElementById('re').onclick=start;ochered();upd()}
const bk=()=>b[0]=='n'?G[g].nak[+b.slice(1)][0]:b.slice(1);
function upd(){const c=G[g],v=c.vid[view];
 st.querySelectorAll('[data-a]').forEach(e=>{e.classList.toggle('on',+e.dataset.a===a);e.setAttribute('aria-pressed',+e.dataset.a===a)});st.querySelectorAll('[data-b]').forEach(e=>{e.classList.toggle('on',e.dataset.b===b);e.setAttribute('aria-pressed',e.dataset.b===b)});
 document.getElementById('vid').innerHTML=(Array.isArray(v[1])?`<div class="bir"><div><b>${esc(v[1][0])}</b>${v[1].slice(1).join('<br>')}</div></div>`:`<img src="${IMG[v[1]]}" alt="${v[0]}">`)+(c.vid.length>1?`<div class="tb">${c.vid.map((x,i)=>`<button data-v="${i}" class="${i==view?'on':''}">${x[0]}</button>`).join('')}</div>`:'');
 st.querySelectorAll('[data-v]').forEach(e=>e.onclick=()=>{view=+e.dataset.v;upd()});
 const zl=document.getElementById('zl');zl.innerHTML=zap.length?zap.map((z,i)=>`<div class="zp ${z.y?'y':'n'}"><span>${NAZ[z.k]}<b>${z.y?'сходится':'не сходится'}</b></span><button data-z="${i}" aria-label="Убрать запись">×</button></div>`).join(''):'<p>Пока пусто. Сравните первую пару строк.</p>';
 zl.querySelectorAll('[data-z]').forEach(e=>e.onclick=()=>{zap.splice(+e.dataset.z,1);upd()});
 const fa=a===null?null:c.fakt[a],fb=b===null?null:b[0]=='n'?[c.nak[+b.slice(1)][1],c.nak[+b.slice(1)][2]]:['Правило',PR[b.slice(1)][0]],r=fa&&fb;
 document.getElementById('cmp').innerHTML=`<div class="sl ${fa?'f':''}">${fa?`<small>${fa[1]}</small><b>${fa[2]==F?'на фото':esc(fa[2])}</b>`:'<small>1. Груз</small>Выберите строку груза'}</div><div class="sl ${fb?'f':''}">${fb?`<small>${fb[0]}</small><b>${esc(fb[1])}</b>`:'<small>2. Бумаги</small>Строка накладной или правило'}</div><button class="vb y" id="y" ${r?'':'disabled'}>Сходится</button><button class="vb n" id="n" ${r?'':'disabled'}>Не сходится</button><span class="sp"></span><div class="msg ${msg?'v':''}" role="status">${msg}</div><button class="pc a" id="pa">ПРИНЯТЬ</button><button class="pc b" id="pb">РАСХОЖДЕНИЕ</button>`;
 document.getElementById('y').onclick=()=>zapis(1);document.getElementById('n').onclick=()=>zapis(0);document.getElementById('pa').onclick=()=>pechat(1);document.getElementById('pb').onclick=()=>pechat(0)}
function zapis(y){const k=G[g].fakt[a][0],q=bk(),pk=b[0]=='p';
 if(pk&&k!='ind'&&(q==k||(q=='mesto'&&['nomer','razmer','kol'].includes(k)))){msg='Правило объясняет, как сравнивать. Теперь выберите строку накладной.';b=null;return upd()}
 if(k!=q){msg='Эти строки о разном. Выберите пару об одном и том же.';return upd()}
 zap=zap.filter(z=>z.k!=k);zap.push({k,y});a=b=null;msg='';upd()}
function pechat(pr){const n=zap.filter(z=>!z.y).map(z=>z.k),c=G[g],bad=Object.keys(c.bad);
 if(pr&&n.length){msg='В записях есть расхождение. Уберите его или поставьте другую печать.';return upd()}
 if(!pr&&!n.length){msg='Сначала запишите, что именно не сходится.';return upd()}
 const keys=[...new Set(c.fakt.map(f=>f[0]))],need=bad.length?0:1,miss=bad.filter(k=>!n.includes(k)),ext=n.filter(k=>!bad.includes(k)),all=keys.every(k=>zap.some(z=>z.k==k));
 let p,h;
 if(pr==need){if(need){p=all?2:1;h=all?'Верно, груз можно принять':'Верно, но проверено не всё'}else if(!miss.length&&!ext.length){p=2;h=bad.length>1?'Верно, найдены оба расхождения':'Верно, расхождение найдено'}else{p=miss.length==bad.length?0:1;h=p?(miss.length?'Печать верная, но есть ещё одно расхождение':'Печать верная, но в акте есть лишнее'):'Печать верная, а причина другая'}}
 else{p=0;h=need?'Груз был в порядке':'Груз принимать было нельзя'}
 res.push({p,h});
 const it=[];bad.forEach(k=>it.push([n.includes(k)?'y':'n',(n.includes(k)?'Нашли. ':'Пропустили. ')+c.bad[k]]));ext.forEach(k=>it.push(['n','Лишняя запись. '+c.sov[k]]));if(g==1&&!ext.includes('ves'))it.push(['',c.sov.ves]);if(need&&!ext.length){keys.forEach(k=>{const z=zap.some(z=>z.k==k);it.push([z?'y':'',(z?'':'Не проверили. ')+c.sov[k]])})}
 ov(`<div class="m"><div class="pic"><img src="${IMG[c.img]}" alt=""><div class="shtamp ${pr?'a':'b'}">${pr?'ПРИНЯТО':'РАСХОЖДЕНИЕ'}</div></div><div><h2>${h}</h2><p>${pr!=need?c.no:p==2?c.ok:need?'На этот раз повезло. Но печать означает, что вы проверили каждую строку.':miss.length?'Груз остановили, но претензия получилась неполной.':'Поставщик зацепится за лишнюю запись и начнёт спорить обо всём акте.'}</p><ul class="rz">${it.map(x=>`<li class="${x[0]}">${x[1]}</li>`).join('')}</ul><p class="pt">Баллы: ${p} из 2</p></div><button class="go">${g<2?'Следующий груз':'Итоги'}</button></div>`,()=>g<2?gruz(g+1):final())}
function final(){clearInterval(tm);const s=res.reduce((x,r)=>x+r.p,0);st.innerHTML=`<div class="fin"><img class="ev" src="${IMG.evrika}" alt="Эврика"><div><div class="n">${s} из 6</div><h2>${s==6?'Машина принята без ошибок':s>=3?'Главное поймали, но не всё':'Водитель вас заторопил'}</h2><ul class="rz">${res.map((r,i)=>`<li class="${r.p==2?'y':r.p?'':'n'}"><b>${esc(G[i].t)}.</b> ${r.h}</li>`).join('')}</ul><p style="margin-top:20px">Печать у ворот означает, что вы сверили груз с накладной и правилами. После неё спорить с поставщиком намного труднее.</p><button class="go" id="go">Сыграть ещё раз</button></div></div>`;document.getElementById('go').onclick=start}
start();
