// Проверка тренажёра: проходит его (сначала ловушки, потом верные ответы), снимает экраны.
const {chromium}=require('playwright');
(async()=>{const out=process.argv[2]||'.';const b=await chromium.launch();
for(const vp of [{width:1440,height:900,n:'d'},{width:390,height:844,n:'m'}]){
const p=await b.newPage({viewport:{width:vp.width,height:vp.height}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto('file://'+__dirname+'/../Тренажёр_8_шагов.html');await p.waitForTimeout(500);
await p.screenshot({path:out+'/'+vp.n+'0.png'});await p.click('#go');
let k=0;for(let s=0;s<60;s++){if(!(await p.$('#opts')))break;
 const opts=await p.$$('#opts .opt');let i=0;for(;i<opts.length;i++){const c=await opts[i].getAttribute('class');if(!c.includes('tried'))break}
 // первая попытка — ловушка (если первая кнопка не верная), так видим последствия
 await opts[i].click();await p.waitForTimeout(600);k++;if(vp.n==='d'&&[1,2,5,9,14].includes(k))await p.screenshot({path:out+'/d'+k+'.png'});
 if(vp.n==='m'&&k===1)await p.screenshot({path:out+'/m1.png',fullPage:true});
 await p.click('#nx');await p.waitForTimeout(300);}
await p.waitForTimeout(600);await p.screenshot({path:out+'/'+vp.n+'fin.png',fullPage:vp.n==='m'});console.log(vp.n,'шагов',k,'ошибки',e)}
await b.close()})();
