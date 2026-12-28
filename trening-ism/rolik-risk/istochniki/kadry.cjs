// node kadry.cjs t "1,2,3" папка   пробные кадры;   node kadry.cjs f от до папка fps   кадры для ролика
const {chromium}=require('playwright'),fs=require('fs'),K='../../../trening-krd-svet/istochniki/fonts/manrope-';
(async()=>{const [m,a,z,o,s]=process.argv.slice(2);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1600,height:900}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/rolik.html');
await p.addStyleTag({content:[['cyr','U+0400-045F,U+2116'],['lat','U+0000-00FF,U+2000-206F']].map(([n,u])=>`@font-face{font-family:Manrope;font-weight:200 800;src:url(data:font/woff2;base64,${fs.readFileSync(__dirname+'/'+K+n+'.woff2').toString('base64')}) format('woff2');unicode-range:${u}}`).join('')});
await p.evaluate(async()=>{await Promise.all([document.fonts.load('800 40px Manrope','Аб'),document.fonts.load('800 40px Manrope','ab1')]);window.ke=[];for(const n of ['lodka','lodka_pustaya','tyuk','kuvshin_zh','kuvshin_or','korabl','zaym','pisma','kofeynya']){const i=new Image;i.src='../art/'+n+'.webp';await i.decode();ke.push(i)}const k=new Image;k.src='../../titul-proba/art/kran.webp';await k.decode();ke.push(k);await Promise.all([...document.images].map(i=>i.decode()))});
const sh=async(t,f,q)=>{await p.evaluate(async t=>{F(t);await Promise.all([...document.querySelectorAll('.v img,.w img')].map(i=>i.decode()))},t);await p.screenshot({path:f,type:'jpeg',quality:q})};
if(m=='t'){fs.mkdirSync(z,{recursive:true});for(const t of a.split(','))await sh(+t,`${z}/${(+t).toFixed(2).padStart(5,'0')}.jpg`,88)}
else for(let n=+a;n<+z;n++)await sh(n/+s,`${o}/${String(n).padStart(5,'0')}.jpg`,94);
await b.close()})()
