// Правила приёмки: порядок и дальнейшие действия взяты из тренинга «Груз под контролем». Грузы и числа учебные.
const PR={
 plo:['Пломба','Её смотрят первой, пока контейнер закрыт. Номер совпадает с накладной до последней цифры. Если не совпал, контейнер не вскрывают.'],
 mesto:['Место и размер','Номер места, груз и размер на бирке совпадают с накладной. «Ду» и «DN» обозначают одно и то же.'],
 ves:['Вес','Весы показывают груз вместе с ящиком. Вычтите вес ящика, он указан на бирке. Должен получиться вес нетто из накладной.'],
 ind:['Индикатор удара','Целый индикатор прозрачный. Если он покраснел, груз ударили, даже когда ящик выглядит целым.']};
const PK={plo:'Смотрим первой, до вскрытия',mesto:'«Ду» и «DN» одно и то же',ves:'Весы минус ящик равно нетто',ind:'Целый прозрачный'};
const NAZ={plo:'Пломба',nomer:'Место и груз',razmer:'Размер',ves:'Вес',ind:'Индикатор удара'};
const FN={plo:'Номер на пломбе',nomer:'Номер места и груз',razmer:'Размер',ves:'Показания весов',ind:'Индикатор удара'};
const VN={plo:'Пломба',bir:'Бирка',ves:'Весы',ind:'Индикатор',gr:'Ящик целиком'},KV={plo:'plo',nomer:'bir',razmer:'bir',ves:'ves',ind:'ind'};
const DAL=[['hran','Поставить на место хранения и внести адрес в систему'],['kar','Поставить в карантин и написать ответственному за закупку'],['brak','Поставить в зону брака, сообщить специалисту по качеству и руководителю объекта'],['zak','Не вскрывать контейнер и сообщить руководителю объекта']];
const TIP={
 ok:{dal:'hran',ok:'Груз встал на полку, и на следующий день его выдали на объект. Никто не ждал.',no:'Поставщику отправили претензию без причины. Пока шла переписка, исправный груз стоял у ворот, а объект ждал.',pd:'Всё сошлось, поэтому груз получает место хранения и адрес в системе.'},
 razmer:{dal:'kar',ok:'Поставщик признал ошибку и прислал нужный размер. Объект успел к сроку.',no:'Груз доехал до объекта и не подошёл к трубе. Работы встали на неделю.',pd:'Приехало не то, что заказывали. Груз ждёт решения в карантине, а вопрос решает ответственный за закупку.'},
 ves:{dal:'kar',ok:'Недостачу записали сразу, и поставщик довёз остаток.',no:'Недостачу нашли через месяц. Доказать, что груз пришёл неполным, уже нельзя.',pd:'Груз пришёл не полностью. Он ждёт решения в карантине, а вопрос решает ответственный за закупку.'},
 ind:{dal:'brak',ok:'Удар записали прямо у ворот. Внутри нашли трещину, и груз заменил поставщик.',no:'Груз поставили на полку. Трещину нашли уже на объекте, и доказать, что его ударили в дороге, нельзя.',pd:'Груз мог получить повреждение. Его место в зоне брака, пока специалист по качеству не посмотрит.'},
 plo:{dal:'zak',ok:'Контейнер вскрыли при свидетелях и пересчитали груз. Спорить с перевозчиком было легко.',no:'Часть груза пропала в дороге. Перевозчик ответил, что при приёмке замечаний не было.',pd:'Пломбу могли сменить в дороге. Пока контейнер закрыт, ещё можно доказать, кто за это отвечает.'},
 dva:{dal:'kar',ok:'Поставщик признал обе ошибки и прислал полный груз нужного размера.',no:'На объекте не подошёл размер, а потом нашли и недостачу. Поставщик отказался разбираться.',pd:'Приехало не то и не полностью. Груз ждёт решения в карантине, а вопрос решает ответственный за закупку.'}};
const BADK={ok:[],razmer:['razmer'],ves:['ves'],ind:['ind'],plo:['plo'],dva:['razmer','ves']};
const FR=['Доброе утро! Тут всё как заказывали.','Мне ещё в два места ехать.','За мной уже очередь стоит!','Ду, DN, какая разница?','Там всё ровно, я сам видел, как грузили.','Другие склады быстрее принимают.','Подпишите, а потом разберётесь.','Очередь уже до шоссе.'];
const rnd=n=>Math.floor(Math.random()*n),mix=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a};
let G=[];
function nabor(){
 const c=rnd(2)?'ind':'ok',last=c=='ind'?mix(['ok','dva'])[0]:'ind';
 const tip=[...mix(['ok','razmer']),...mix(['ok','ves']),c,...mix(['plo',last])],im=mix(['Задвижка','Фланцы','Отводы','Клапан','Кран шаровой','Фильтр','Переходы']),SZ=[50,80,100,150,200,250];
 G=tip.map((t,i)=>{const bad=BADK[t],s=rnd(5),net=(12+rnd(40))*10,tara=18+rnd(23),br=net+tara-(bad.includes('ves')?9+rnd(14):0);
  const p=String(100000+rnd(900000)).split(''),q=[...p];if(bad.includes('plo')){const j=2+rnd(3);q[j]=String((+q[j]+1+rnd(8))%10)}
  const du=i<2?t=='ok':rnd(2)==1,w=i>1,d=i>3,gr=t=='ok'&&w;
  return{t:'Груз '+(i+1),tip:t,bad,keys:['plo','nomer','razmer',...(w?['ves']:[]),...(d?['ind']:[])],n:i+1,im:im[i],net,tara,br,plF:p.join(''),plN:q.join(''),szN:SZ[s],szF:bad.includes('razmer')?SZ[s+1]:SZ[s],du,gr,pam:i>4,
   prav:['plo','mesto',...(w?['ves']:[]),...(d?['ind']:[])],nov:i==0?['plo','mesto']:i==2?['ves']:i==4?['ind']:[],vid:['plo','bir',...(w?['ves']:[]),...(d?['ind']:[]),...(gr?['gr']:[])],vod:mix(FR).slice(0,3)}});
 const r=G.find(c=>c.bad.includes('ind'));if(r)r.vod[1]='Красненькое? Да он всегда такой был.'}
const st=document.getElementById('st');let g,a,b,zap,view,res,msg,tm,vq,busy;
const $=s=>st.querySelector(s),$$=s=>st.querySelectorAll(s),nb=s=>String(s).replace(/№ /g,'№\u00a0').replace(/ кг/g,'\u00a0кг');
const nakl=c=>[['plo','Пломба',c.plN],['nomer','Место и груз',`№ ${c.n}, ${c.im.toLowerCase()}`],['razmer','Размер','DN '+c.szN],...(c.keys.includes('ves')?[['ves','Вес нетто',c.net+' кг']]:[])];
const razm=c=>(c.du?'Ду ':'DN ')+c.szF;
function foto(c,v){const T=(x,y,s,t,e='')=>`<text x="${x}" y="${y}" font-size="${s}" ${e}>${nb(t)}</text>`,W=(vb,al,img,h)=>`<svg class="ft" role="img" aria-label="${al}" viewBox="${vb}" preserveAspectRatio="xMidYMid slice"><image href="${IMG[img]}" width="1000" height="667"/><g font-family="Golos" font-weight="700" text-anchor="middle" fill="#14303d">${h}</g></svg>`;
 if(v=='plo')return W('150 90 800 533','На пломбе контейнера номер '+c.plF,'plomba',T(0,0,46,c.plF,'transform="translate(655 482) rotate(37)" letter-spacing="1"'));
 if(v=='bir')return W('60 20 880 587',`Бирка: место № ${c.n}, ${c.im}, ${razm(c)}, вес ящика ${c.tara} кг`,'yash','<rect x="257" y="150" width="490" height="400" fill="#FAF8F0" stroke="#33251a" stroke-width="5"/>'+[[275,168],[729,168],[275,532],[729,532]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="6" fill="#8b8f90"/>`).join('')+T(502,242,76,'№ '+c.n)+T(502,320,54,c.im)+T(502,412,72,razm(c))+'<path d="M300 446H704" stroke="#14303d" stroke-width="3"/>'+T(502,506,42,`Вес ящика ${c.tara} кг`));
 if(v=='ves')return W('400 0 600 400',`Весы показывают ${c.br} кг`,'ves',T(0,0,29,c.br+' кг','transform="translate(783 78) rotate(4)" style="fill:#9dffa0"'));
 if(v=='ind')return W('100 60 800 533',c.bad.includes('ind')?'Индикатор удара внутри красный':'Индикатор удара внутри прозрачный',c.bad.includes('ind')?'ind_r':'ind_ok','');
 return W('100 40 800 533','Ящик снаружи в грязи, доски и ленты целые','gryaz','')}
const TR=c=>`<svg viewBox="0 0 112 62"><rect x="34" y="4" width="76" height="42" rx="3" fill="${c}"/><path d="M4 46V24l9-12h19v34z" fill="#0C2C3A"/><path d="M9 25l7-9h10v9z" fill="#BFE0E6"/><circle cx="20" cy="50" r="9" fill="#22333b"/><circle cx="74" cy="50" r="9" fill="#22333b"/><circle cx="95" cy="50" r="9" fill="#22333b"/></svg>`;
function fit(){const k=Math.min(innerWidth/1600,innerHeight/900);st.style.transform=`scale(${k}) translate(-50%,-50%)`}addEventListener('resize',fit);fit();
function start(){clearInterval(tm);res=[];busy=0;nabor();st.innerHTML=`<div class="start"><img src="${IMG.d1a}" alt=""><div class="c"><h1>Приёмка: принять или нет?</h1><p>К воротам склада подъезжают машины. Вы сверяете груз с накладной и ставите печать. Грузов семь, и при каждой игре они разные.</p><ol><li>Нажмите строку под снимком, затем строку в накладной или в правилах.</li><li>Решите, сходятся они или нет. До печати игра не подскажет.</li><li>Поставьте печать и выберите, что делать с грузом дальше.</li></ol><p>Проверяйте все строки, даже если расхождение уже нашлось: за неполную проверку балл ниже. Водитель будет торопить, но время на баллы не влияет.</p><button class="go" id="go">Открыть ворота</button><p class="sm">Проба. Грузы и числа учебные.</p></div></div>`;$('#go').onclick=()=>gruz(0)}
function gruz(i){g=i;a=b=null;zap=[];view='plo';msg='';vq=0;busy=0;clearInterval(tm);draw();const c=G[i];
 if(i==5)ov(`<div class="m np"><h2>Дальше проверяйте по памяти</h2><p>Осталось два груза. В правилах теперь только названия, как на настоящей приёмке.</p><button class="go">Проверять груз ${i+1}</button></div>`,close);
 else if(c.nov.length)ov(`<div class="m np"><h2>${c.nov.length>1?'Первые правила':'Новое правило'}</h2>${c.nov.map(k=>`<div class="pl"><b>${PR[k][0]}</b>${PR[k][1]}</div>`).join('')}<button class="go">Проверять груз ${i+1}</button></div>`,close);
 tm=setInterval(()=>{if($('.ov'))return;vq=(vq+1)%3;$('#vod').textContent=c.vod[vq]},18000)}
function ov(h,f){const o=document.createElement('div');o.className='ov';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.innerHTML=h;st.append(o);for(const x of st.children)if(x!==o)x.inert=true;const k=o.querySelector('.go');if(k)k.onclick=f;(k||o.querySelector('button')).focus({preventScroll:true});return o}
function close(){$('.ov').remove();for(const x of st.children)x.inert=false}
const zakr=()=>!zap.some(z=>z.k=='plo'&&z.y);
function draw(){const c=G[g],q=Math.min(4,1+Math.floor(g/2)+(g>4?1:0));
 st.innerHTML=`<div id="bar"><b>Приёмка груза</b><div class="pr">${G.map((x,i)=>`<i class="${i<res.length?'d'+(res[i].p==3?2:res[i].p?1:0):i==g?'c':''}" aria-label="${x.t}${i<res.length?', баллов '+res[i].p:''}">${i+1}</i>`).join('')}</div><span class="sp"></span><button class="bb" id="re">Начать заново</button></div>
 <div class="cl k1"><div class="que"><span>У ворот ждут</span>${Array.from({length:q},(_,i)=>TR(['#F26A1B','#0E7F8A','#fff','#E0A21A'][i])).join('')}</div><div class="dr"><img src="${IMG.p_master}" alt=""><div><b>Водитель</b><p id="vod">${c.vod[0]}</p></div></div><div class="akt"><h3>Акт приёмки</h3><div id="zl"></div></div></div>
 <div class="cl k2"><div class="tb" id="tb"></div><div class="vid" id="vid"></div><div class="fk" id="fk"></div></div>
 <div class="cl k3"><div class="nak"><h3>Накладная № ${318+g}</h3><div class="tab">${nakl(c).map(x=>`<button class="ln" data-b="n${x[0]}"><span>${x[1]}</span><b>${nb(x[2])}</b></button>`).join('')}</div><div id="ott"></div></div><div class="pra"><h3>Правила приёмки</h3>${[...c.prav].sort((x,y)=>g?c.nov.includes(y)-c.nov.includes(x):0).map(k=>{const n=c.nov.includes(k);return`<button class="ln ${n&&g?'nw':''}" data-b="p${k}"><b>${PR[k][0]}</b>${c.pam?'':n?PR[k][1]:PK[k]}</button>`}).join('')}</div></div><div id="cmp"></div>`;
 $$('.que svg').forEach((e,i)=>e.style.left=16+i*93+'px');
 $$('[data-b]').forEach(e=>e.onclick=()=>{if(busy)return;b=b===e.dataset.b?null:e.dataset.b;msg='';upd()});$('#re').onclick=start;upd()}
function upd(){const c=G[g],z=zakr();if(z){view='plo';if(a!='plo')a=null}
 $('#tb').innerHTML=c.vid.map(v=>`<button data-v="${v}" class="${v==view?'on':''}" ${z&&v!='plo'?'disabled':''}>${VN[v]}</button>`).join('');
 $('#vid').innerHTML=foto(c,view)+'<button id="lupa">Увеличить</button>'+(z?`<div class="zk">${zap.some(q=>q.k=='plo')?'Пломба не сошлась. Контейнер остаётся закрытым.':'Контейнер закрыт. Сначала сверьте пломбу.'}</div>`:'');
 $('#fk').innerHTML=c.keys.map(k=>`<button class="ln ${a==k?'on':''}" data-a="${k}" aria-pressed="${a==k}" ${z&&k!='plo'?'disabled':''}>${FN[k]}</button>`).join('');
 $$('[data-a]').forEach(e=>e.onclick=()=>{if(busy)return;const k=e.dataset.a;a=a==k?null:k;if(a)view=KV[k];msg='';upd()});$$('[data-v]').forEach(e=>e.onclick=()=>{view=e.dataset.v;upd()});
 $('#lupa').onclick=()=>{const o=ov(`<div class="big">${foto(c,view)}<button class="go">Закрыть</button></div>`,close);o.onclick=e=>{if(e.target==o)close()}};
 $$('[data-b]').forEach(e=>{e.classList.toggle('on',e.dataset.b===b);e.setAttribute('aria-pressed',e.dataset.b===b)});
 $('#zl').innerHTML=c.keys.map(k=>{const q=zap.find(q=>q.k==k);return`<div class="zp ${q?q.y?'y':'n':''}"><span>${NAZ[k]}</span>${q?`<b>${q.y?'сходится':'не сходится'}</b><button data-z="${k}" aria-label="Убрать запись: ${NAZ[k]}">×</button>`:''}</div>`}).join('');
 $$('[data-z]').forEach(e=>e.onclick=()=>{if(busy)return;zap=zap.filter(q=>q.k!=e.dataset.z);msg='';upd()});
 const fb=b&&(b[0]=='n'?nakl(c).find(x=>x[0]==b.slice(1)).slice(1):['Правило',PR[b.slice(1)][0]]),r=a&&b;
 $('#cmp').innerHTML=`<div class="sl ${a?'f':''}">${a?`<small>На снимке</small><b>${FN[a]}</b>`:'<small>1. Груз</small>Выберите строку под снимком'}</div><div class="sl ${fb?'f':''}">${fb?`<small>${fb[0]}</small><b>${nb(fb[1])}</b>`:'<small>2. Бумаги</small>Строка накладной или правило'}</div><button class="vb y" id="y" ${r?'':'disabled'}>Сходится</button><button class="vb n" id="n" ${r?'':'disabled'}>Не сходится</button><div class="msg ${msg?'v':''}" role="status">${msg}</div><span class="sp"></span><button class="pc a" id="pa"><i></i><b>Принять</b></button><button class="pc b" id="pb"><i></i><b>Расхождение</b></button>`;
 $('#y').onclick=()=>zapis(1);$('#n').onclick=()=>zapis(0);$('#pa').onclick=()=>pechat(1);$('#pb').onclick=()=>pechat(0)}
function zapis(y){if(busy)return;const q=b.slice(1);
 if(b[0]=='p'&&a!='ind'&&(q==a||q=='mesto'&&['nomer','razmer'].includes(a))){msg='Правило объясняет, как сравнивать. Теперь выберите строку накладной.';b=null;return upd()}
 if(a!=q){msg='Эти строки о разном. Выберите пару об одном и том же.';return upd()}
 zap=zap.filter(z=>z.k!=a);zap.push({k:a,y});if(a=='plo'&&y)view='bir';a=b=null;msg='';upd()}
const SOV={plo:c=>'Пломба: номер совпадает.',nomer:c=>'Место и груз совпадают.',razmer:c=>c.du?`Размер: «Ду ${c.szF}» и «DN ${c.szN}» одно и то же.`:'Размер совпадает.',ves:c=>`Вес: ${c.br} кг на весах минус ${c.tara} кг ящика, получается ${c.net} кг. Сходится.`,ind:c=>'Индикатор прозрачный, удара не было.'};
const NES={plo:c=>`Пломба: на контейнере ${c.plF}, в накладной ${c.plN}.`,razmer:c=>`Размер: на бирке ${razm(c)}, в накладной DN ${c.szN}.`,ves:c=>`Вес: ${c.br} кг минус ${c.tara} кг ящика, получается ${c.br-c.tara} кг. В накладной ${c.net} кг, не хватает ${c.net-c.br+c.tara} кг.`,ind:c=>'Индикатор красный: груз ударили.'};
function pechat(pr){if(busy)return;const c=G[g],n=zap.filter(z=>!z.y).map(z=>z.k);
 if(pr&&n.length){msg='В акте есть расхождение. Уберите запись или поставьте другую печать.';return upd()}
 if(!pr&&!n.length){msg='Сначала запишите в акт, что именно не сходится.';return upd()}
 msg='';upd();busy=1;const need=c.bad.length?0:1,nado=c.tip=='plo'?['plo']:c.keys,net=nado.filter(k=>!zap.some(z=>z.k==k)),miss=c.bad.filter(k=>!n.includes(k)),ext=n.filter(k=>!c.bad.includes(k));
 $('#ott').innerHTML=`<div class="shtamp ${pr?'a':'b'}">${pr?'ПРИНЯТО':'РАСХОЖДЕНИЕ'}</div>`;$('.nak').classList.add('ud');
 const p=pr!=need||c.bad.length&&miss.length==c.bad.length?0:miss.length||ext.length||net.length?1:2,R={pr,need,p,net,miss,ext,osh:[...new Set([...miss,...ext,...net])]},u=g;
 setTimeout(()=>{if(!busy||g!=u||!$('.nak'))return;if(pr==need&&p>0)dalshe(R);else itog(R,null)},1000)}
function dalshe(R){const o=ov(`<div class="m np"><h2>${R.pr?'Груз принят. Что дальше?':'Расхождение записано и снято на фото. Что дальше?'}</h2><div class="dl">${mix(DAL).map(d=>`<button data-d="${d[0]}">${d[1]}</button>`).join('')}</div></div>`);
 o.querySelectorAll('[data-d]').forEach(e=>e.onclick=()=>{const d=e.dataset.d;close();itog(R,d)})}
function itog(R,d){const c=G[g],T=TIP[c.tip],dv=d==T.dal,p=R.p+(dv?1:0);if(d&&!dv)R.osh.push('dal');res.push({p,R});
 const h=R.pr!=R.need?(R.need?'Груз был в порядке':'Груз принимать было нельзя'):R.p==2?(dv?'Всё верно':'Проверка верная, но дальше ошибка'):R.p==0?'Печать верная, а причина другая':R.miss.length?'Есть ещё одно расхождение':R.ext.length?'В акте есть лишняя запись':'Печать верная, но проверено не всё';
 const it=[],ne=k=>!c.bad.includes(k)&&c.tip!='plo'&&!R.net.includes(k)&&!R.ext.includes(k);c.bad.forEach(k=>it.push([R.miss.includes(k)?'n':'y',(R.miss.includes(k)?'Пропустили. ':'Нашли. ')+NES[k](c)]));R.ext.forEach(k=>it.push(['n','Лишняя запись. '+SOV[k](c)]));
 const nt=R.net.filter(k=>!c.bad.includes(k));if(nt.length)it.push(['p','Не сверили: '+nt.map(k=>NAZ[k].toLowerCase()).join(', ')+'.']);
 if(c.keys.includes('ves')&&ne('ves'))it.push(['',SOV.ves(c)]);if(c.du&&ne('razmer'))it.push(['',SOV.razmer(c)]);if(c.gr)it.push(['','Ящик грязный, но целый. Это не расхождение.']);
 if(d)it.push([dv?'y':'n',(dv?'Дальше верно. ':`Дальше нужно иначе: ${DAL.find(x=>x[0]==T.dal)[1].toLowerCase()}. `)+T.pd]);
 const f={plo:'plo',ind:'ind',ves:'ves'}[c.tip]||'bir';
 ov(`<div class="m rs"><div class="pic">${foto(c,f)}<div class="shtamp ${R.pr?'a':'b'}">${R.pr?'ПРИНЯТО':'РАСХОЖДЕНИЕ'}</div></div><div><h2>${h}</h2><p>${R.pr!=R.need?T.no:R.p==2?T.ok:R.p==0?'Груз остановили, но в претензии нет настоящей причины.':R.miss.length?'Груз остановили, но претензия получилась неполной.':R.ext.length?'Поставщик зацепится за лишнюю запись и начнёт спорить обо всём акте.':'На этот раз повезло. В непроверенной строке могло быть ещё одно расхождение.'}</p><ul class="rz">${it.map(x=>`<li class="${x[0]}">${x[1]}</li>`).join('')}</ul></div><p class="pt">Баллы: ${p} из 3</p><button class="go">${g<6?'Следующий груз':'Итоги'}</button></div>`,()=>g<6?gruz(g+1):final())}
function final(){clearInterval(tm);const s=res.reduce((x,r)=>x+r.p,0),pl=res.filter(r=>r.R.pr&&!r.R.need).length,cnt={};res.forEach(r=>r.R.osh.forEach(k=>cnt[k]=(cnt[k]||0)+1));
 const SO={plo:['Пломба','сверяйте номер по одной цифре, до вскрытия контейнера'],nomer:['Место и груз','читайте бирку целиком, даже если всё знакомо'],razmer:['Размер','сравнивайте числа, а «Ду» и «DN» считайте одним обозначением'],ves:['Вес','вычитайте вес ящика и только потом сравнивайте с накладной'],ind:['Индикатор удара','смотрите на него, даже если ящик целый'],dal:['Что делать дальше','если груз не тот или не весь, нужен карантин, а если повреждён, зона брака']},w=Object.entries(cnt).sort((x,y)=>y[1]-x[1]).slice(0,3);
 st.innerHTML=`<div class="fin"><img class="ev" src="${IMG.evrika}" alt="Эврика"><div><div class="n">${s} из 21</div><h2>${pl?(pl==1?'Один негодный груз попал на склад':`Негодных грузов попало на склад: ${pl}`):s==21?'Все машины приняты без ошибок':'Негодный груз не прошёл, но ошибки были'}</h2><div class="rw">${res.map((r,i)=>`<i class="d${r.p==3?2:r.p?1:0}"><small>Груз ${i+1}</small>${r.p}</i>`).join('')}</div>${w.length?`<p><b>На что смотреть внимательнее:</b></p><ul class="rz">${w.map(([k])=>`<li><b>${SO[k][0]}:</b> ${SO[k][1]}.</li>`).join('')}</ul>`:'<p>Вы проверили каждую строку и каждый раз верно решили, что делать с грузом дальше.</p>'}<button class="go" id="go">Сыграть с новыми грузами</button></div></div>`;$('#go').onclick=start}
start();
