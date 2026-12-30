// Проба: задание «Масло под погрузчиком» с объёмным мастером. Содержание взято из igra/game.js (OIL)
const $=q=>document.querySelector(q),st=$('#st');
const fit=()=>{const k=Math.min(innerWidth/1600,innerHeight/900);st.style.transform=`translate(${(innerWidth-1600*k)/2}px,${(innerHeight-900*k)/2}px) scale(${k})`};addEventListener('resize',fit);fit();
const O=[
 {t:'Вытереть и сегодня же вызвать механика',b:2,im:'mehanik',an:['clap','clap2','nod'],h:'Верно',s:'Вот это по-хозяйски! Погрузчик простоит три часа, зато к вечеру будет исправен.'},
 {t:'Вытереть и посмотреть завтра, не появится ли снова',b:1,im:'vyter',an:['shrug'],h:'Верно только наполовину',s:'Пол теперь чистый, но погрузчик по-прежнему течёт. Почему мы не ищем причину сегодня?'},
 {t:'Поставить табличку «Осторожно, скользко»',b:0,im:'tablichka',an:['dismiss'],h:'Этого мало',s:'Табличка предупредит людей, но масло она не уберёт. И течь от неё не прекратится.'}];
/* ---------- сцена ---------- */
const R=new THREE.WebGLRenderer({canvas:$('#cv'),alpha:true,antialias:true});R.setPixelRatio(Math.min(2,Math.max(1,devicePixelRatio)));R.setSize(1600,900,false);R.outputEncoding=THREE.sRGBEncoding;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
const W=new THREE.Scene(),C=new THREE.PerspectiveCamera(20,16/9,.1,50);C.position.set(0,1.75,7.6);C.lookAt(0,1.13,0);
W.add(new THREE.HemisphereLight('#eaf6ff','#8fa3ad',.75));const L=new THREE.DirectionalLight('#fff4e2',1.05);L.position.set(-2.5,5,4);L.castShadow=true;L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-4,right:4,top:3,bottom:-2});L.shadow.radius=6;L.shadow.bias=-.0006;W.add(L);
const rim=new THREE.DirectionalLight('#bfe6ff',.55);rim.position.set(3,3,-4);W.add(rim);
const fl=new THREE.Mesh(new THREE.PlaneGeometry(14,8),new THREE.ShadowMaterial({opacity:.26,color:'#0b2a3a'}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;W.add(fl);
const buf=b=>Uint8Array.from(atob(b),c=>c.charCodeAt(0)).buffer,GL=new THREE.GLTFLoader(),load=b=>new Promise((ok,no)=>GL.parse(buf(b),'',ok,no));
let M,mix,A={},cur,mode='',X0=3.6,X1=.62,V=1.14;
function kaska(){const g=new THREE.Group(),m=new THREE.MeshStandardMaterial({color:new THREE.Color('#ee6414').convertSRGBToLinear(),roughness:.42,side:2});
 const p=[];for(let i=0;i<=16;i++){const a=i/16*Math.PI/2;p.push(new THREE.Vector2(Math.max(.0001,Math.sin(a))*.17,Math.cos(a)*.142))}p.push(new THREE.Vector2(.172,-.02),new THREE.Vector2(.196,-.03),new THREE.Vector2(.196,-.037),new THREE.Vector2(.168,-.032));
 g.add(new THREE.Mesh(new THREE.LatheGeometry(p,56),m));
 for(const x of[-.05,0,.05]){const q=[];for(let i=0;i<=20;i++){const a=(i/20*1.5-.75)*Math.PI/2*1.18;q.push(new THREE.Vector3(x,Math.cos(a)*.142*Math.sqrt(1-(x/.17)**2)+.002,Math.sin(a)*.17*Math.sqrt(1-(x/.17)**2)))}const r=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q),30,x?.009:.013,10),m);g.add(r)}
 const s=new THREE.Shape();s.absellipse(0,0,.17,.1,0,Math.PI);const k=new THREE.Mesh(new THREE.ExtrudeGeometry(s,{depth:.008,bevelEnabled:true,bevelSize:.004,bevelThickness:.003,bevelSegments:3,curveSegments:32}),m);k.rotation.x=Math.PI/2+.12;k.position.set(0,-.022,.11);g.add(k);g.traverse(o=>{if(o.isMesh)o.castShadow=true});return g}
async function boot(){const g=await load(GLB.h);M=g.scene;W.add(M);M.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;o.frustumCulled=false;o.material.metalness=0;o.material.roughness=Math.max(.75,o.material.roughness)}});
 M.updateMatrixWorld(true);const hd=M.getObjectByName('mixamorigHead');const k=kaska();k.position.set(...KP.p);k.rotation.x=KP.r;k.scale.set(...KP.s);W.add(k);k.updateMatrixWorld(true);hd.attach(k);
 mix=new THREE.AnimationMixer(M);for(const n in GLB){if(n=='h')continue;const a=await load(GLB[n]),c=a.animations[0];A[n]=mix.clipAction(c);if(n=='clap'){const d=c.clone();d.name='clap2';A.clap2=mix.clipAction(d);A.clap2.setLoop(THREE.LoopOnce);A.clap2.clampWhenFinished=true}if(!['idle','walk'].includes(n)){A[n].setLoop(THREE.LoopOnce);A[n].clampWhenFinished=true}}
 mix.addEventListener('finished',()=>{const n=q.shift();n?play(n):play('idle',.45)});ok=true;$('#ld').remove();begin()}
let q=[],ok=false;
function play(n,f=.3){const a=A[n];if(cur===a)return;a.reset().setEffectiveWeight(1).play();if(cur)cur.crossFadeTo(a,f,false);cur=a}
const act=l=>{q=l.slice(1);play(l[0])};
/* ---------- ход задания ---------- */
let T=[],tm=0,ty=0,wx=0;const at=(s,f)=>T.push([tm+s,f]);
function bg(n,sh){document.querySelectorAll('.bg').forEach(e=>e.classList.toggle('on',e.dataset.n==n))}
const say=t=>{const b=$('#say');b.className='';b.innerHTML=t?`<b>Мастер</b><p>${t}</p>`:'';if(t)requestAnimationFrame(()=>b.className='on')};
const pan=h=>{const p=$('#pan');p.innerHTML=h||'';p.className=h?'on':''};
function begin(){T=[];q=[];bg('pyatno');say('');pan('');mode='walk';wx=X0;M.position.set(X0,0,.2);M.rotation.y=-Math.PI/2;ty=-Math.PI/2;if(cur)mix.stopAllAction();cur=null;play('walk',0)}
function arrive(){mode='';ty=0;play('idle',.35);at(.55,()=>{act(['wave']);say('Здравствуй! Хорошо, что ты здесь. У нас неприятность.')});at(3.1,()=>{ty=-1.15;act(['point']);say('Под погрузчиком масло. Погрузчик нужен прямо сейчас, а ремонт займёт три часа.')});at(7.7,()=>{ty=0;say('Что будем делать?');ask()})}
function ask(){pan(`<h2>Что ответишь мастеру?</h2>${O.map((o,i)=>`<button class="op" data-i="${i}"><i>${'АБВ'[i]}</i><span>${o.t}</span></button>`).join('')}`);document.querySelectorAll('.op').forEach(b=>b.onclick=()=>ans(+b.dataset.i))}
function ans(i){const o=O[i];T=[];ty=0;bg(o.im);act(o.an);say(o.s);const c=['r','y','g'][o.b];
 pan(`<div class="tag ${c}">${['0 баллов','1 балл','2 балла'][o.b]}</div><h2>${o.h}</h2><p class="my"><b>Твой ответ.</b> ${o.t}</p><button class="go" id="re">${o.b==2?'Посмотреть другие ответы':'Ответить ещё раз'}</button><button class="lnk" id="st0">Начать сначала</button>`);
 $('#re').onclick=()=>{bg('pyatno');say('Что будем делать?');act(['look']);ask()};$('#st0').onclick=begin}
function tick(d){if(!ok)return;tm+=d;for(const e of T.splice(0))e[0]<=tm?e[1]():T.push(e);
 if(mode=='walk'){wx-=V*d;if(wx<=X1){wx=X1;arrive()}M.position.x=wx}
 M.rotation.y+=(ty-M.rotation.y)*(1-Math.exp(-d*5.5));mix.update(d);R.render(W,C)}
let last=0;function raf(n){if(!window.TEST)tick(Math.min(.05,(n-last)/1000||0));last=n;requestAnimationFrame(raf)}
boot().then(()=>{window.READY=1;requestAnimationFrame(raf)}).catch(e=>{$('#ld').textContent='Объёмная сцена не открылась. Попробуй Chrome или Яндекс Браузер.';console.error(e)});
