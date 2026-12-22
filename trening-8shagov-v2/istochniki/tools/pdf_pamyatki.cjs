// pamyatka.html -> ../Памятка_8_шагов.pdf (A4) + проверка, что всё помещается. node tools/pdf_pamyatki.cjs [папка для снимков]
const {chromium}=require('playwright');const path=require('path');const H=path.resolve(__dirname,'..');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1200},deviceScaleFactor:1.25});await p.goto('file://'+H+'/pamyatka.html');await p.waitForTimeout(700);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.page')].map((g,k)=>{const f=g.querySelector('.foot').getBoundingClientRect(),i=g.querySelector('.in').lastElementChild.getBoundingClientRect(),r=g.getBoundingClientRect();
const cl=[...g.querySelectorAll('.card,.s,.l,.q,.st,.in')].filter(e=>e.scrollHeight>e.clientHeight+2).map(e=>e.className+' +'+(e.scrollHeight-e.clientHeight));return `${k+1}: запас до низа ${Math.round(f.top-i.bottom)}px, край ${Math.round(r.bottom-f.bottom)}px ${cl.join(', ')}`})));
if(process.argv[2])for(const [k,e] of (await p.$$('.page')).entries())await e.screenshot({path:process.argv[2]+'/pm'+(k+1)+'.png'});
await p.pdf({path:path.resolve(H,'..','Памятка_8_шагов.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});await b.close()})();
