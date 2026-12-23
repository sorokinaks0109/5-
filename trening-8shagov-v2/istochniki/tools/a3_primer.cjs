// Заполненный А3 по кейсу: PDF для участников и картинка для слайда 46. Запуск: node tools/a3_primer.cjs
const {chromium}=require('playwright'),path=require('path'),{execFileSync}=require('child_process');const H=path.resolve(__dirname,'..');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1587,height:1122},deviceScaleFactor:2});
await p.goto('file://'+H+'/a3_primer.html');await p.waitForTimeout(500);
await p.pdf({path:path.resolve(H,'..','Пример_А3_приёмка_МТР.pdf'),width:'420mm',height:'297mm',printBackground:true,pageRanges:'1'});
const t=path.join(require('os').tmpdir(),'a3.png');await p.screenshot({path:t});await b.close();
execFileSync('python3',['-c',"import sys;from PIL import Image;w=Image.open(sys.argv[2]).size;Image.open(sys.argv[1]).convert('RGB').resize(w,Image.LANCZOS).save(sys.argv[2],quality=92)",t,path.join(H,'img','a3.webp')])})();
