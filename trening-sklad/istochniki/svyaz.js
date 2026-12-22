/* Слайды теории внутри блока (.tx между схемой и проверкой), шаг назад стрелкой, работа внутри общего тренинга */
const TX=[...document.querySelectorAll('.tx')].map(e=>e.id),TT=(()=>{try{return parent!==window&&parent.TRENING||null}catch(e){return null}})();
const toCheck=()=>$('con').innerHTML?check():apply(),toX=i=>i<TX.length?show(TX[i]):toCheck();
$('bt1').onclick=()=>toX(0);TX.forEach((id,i)=>$(id).querySelector('.go').onclick=()=>toX(i+1));
{const old=$('b4').onclick;$('b4').onclick=()=>{old();$('con').innerHTML=''}}
if(TT){const R4=$("b4"),b=document.createElement('button');b.className='go';b.textContent='Дальше';b.onclick=()=>TT.next();const w=document.createElement('div');w.style.cssText='display:flex;gap:20px';R4.replaceWith(w);w.append(R4,b)}
window.goTo=n=>({start:()=>show('s0'),film,scheme,apply,teoriya:()=>show(TX[0])})[n]();
window.stopVideo=()=>$('vid').pause();
addEventListener('keydown',e=>{const on=document.querySelector('.v.on').id,stop=f=>{e.stopImmediatePropagation();e.preventDefault();f()};
if(e.key=='PageDown'||e.key=='PageUp')return stop(()=>document.body.dispatchEvent(new KeyboardEvent('keydown',{key:e.key=='PageDown'?'ArrowRight':'ArrowLeft',bubbles:true})));
const fwd=(e.key=='Enter'&&e.target.tagName!='BUTTON')||e.key=='ArrowRight',S=['r2',...($('n1')?['n1']:[]),'v1','t1',...TX,'p1'];if(fwd&&otvet($(on)))return stop(()=>{});
if(fwd&&on=='t1')return stop(()=>toX(0));if(fwd&&TX.includes(on))return stop(()=>toX(TX.indexOf(on)+1));if(fwd&&on=='s4'&&TT)return stop(()=>TT.next());
if(e.key=='ArrowLeft'){if(on=='s0'&&TT)return stop(()=>TT.prev());const i=S.indexOf(on);if(i>0)stop(()=>{$('vid').pause();if(S[i-1]!='r2'||$('con').innerHTML)show(S[i-1])})}
if(e.key=='Escape'&&TT&&!document.querySelector('#lz.on'))stop(()=>TT.menu())},true);
