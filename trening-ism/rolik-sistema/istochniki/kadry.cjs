// node kadry.cjs t "1,2,3" папка   пробные кадры;   node kadry.cjs k   четыре карточки;   node kadry.cjs f от до папка fps
const {chromium}=require('playwright'),fs=require('fs'),K='../../../trening-krd-svet/istochniki/fonts/manrope-';
(async()=>{const [m,a,z,o,s]=process.argv.slice(2);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1600,height:900}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/rolik.html');
await p.addStyleTag({content:[['cyr','U+0400-045F,U+2116'],['lat','U+0000-00FF,U+2000-206F']].map(([n,u])=>`@font-face{font-family:Manrope;font-weight:200 800;src:url(data:font/woff2;base64,${fs.readFileSync(__dirname+'/'+K+n+'.woff2').toString('base64')}) format('woff2');unicode-range:${u}}`).join('')});
await p.evaluate(async()=>{await Promise.all(['800 40px Manrope','700 40px Manrope'].flatMap(f=>[document.fonts.load(f,'Аб'),document.fonts.load(f,'ab')]));await Promise.all([...document.images].map(i=>i.decode()))});
if(m=='k'){await p.addStyleTag({content:'.pn,.tx,#wp,.pl{display:none!important}'});for(const [n,t,c] of [[1,6,{x:700,y:0,width:900,height:697}],[2,11,{x:250,y:20,width:1100,height:852}],[3,20.6,{x:760,y:120,width:840,height:651}],[4,24.2,{x:640,y:120,width:960,height:744}]]){await p.evaluate(t=>F(t),t);await p.screenshot({path:`k${n}.jpg`,type:'jpeg',quality:92,clip:c})}}
else if(m=='t'){fs.mkdirSync(z,{recursive:true});for(const t of a.split(',')){await p.evaluate(t=>F(t),+t);await p.waitForTimeout(60);await p.screenshot({path:`${z}/${(+t).toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:88})}}
else for(let n=+a;n<+z;n++){await p.evaluate(t=>F(t),n/+s);await p.screenshot({path:`${o}/${String(n).padStart(5,'0')}.jpg`,type:'jpeg',quality:94})}
await b.close()})()
