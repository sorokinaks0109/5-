// Презентация концепции. NODE_PATH=$(npm root -g) node make_pptx.cjs <apply_theme.js>
const P=require('pptxgenjs'),fs=require('fs'),path=require('path'),sharp=require('sharp');const {applyTheme}=require(process.argv[2]);
const T={name:'Идейные игры',headFontFace:'Calibri',bodyFontFace:'Calibri',colors:{dk1:'16324A',lt1:'FFFFFF',dk2:'0B4F8A',lt2:'EAF3FA',accent1:'E8691B',accent2:'1C8A8F',accent3:'2E9E5B',accent4:'C93A3A',accent5:'F6B26B',accent6:'7FA8C9',hlink:'0B4F8A',folHlink:'1C8A8F'}};
const I=n=>path.join(__dirname,'img',n+'.jpg');
const VERH={d1a:.25,d1b:.6,d2a:.45,d2b:.45,d3a:.55,d3b:.1,d4a:.25,d4b:.15,d5a:.85,d5b:.35}; // откуда резать кадр по высоте: 0 верх, 1 низ
const DNI=[
['День 1','Приёмка','d1','У ворот первая машина, а водитель торопит с подписью. Не спешим и разбираемся.',['«Машина у ворот»','Число мест сошлось, но груз не тот. Отличи 5 настоящих расхождений от ложных.'],['«Понятно с первого раза»','Три новичка ошиблись по одной инструкции. Найди слабые шаги и перепиши их.'],['Время приёмки машины','120 → 30 минут']],
['День 2','Порядок','d2','Беспорядок бывает не только на складе. Загляни в общую папку и убедись.',['«Красный ярлык: склад»','Пройди пять шагов 5С. Пыльный насос нужен, а новые фланцы под вопросом. Почему?'],['«Красный ярлык: офис»','Найди верную заявку, хотя названия файлов обманывают, и разбери стенд.'],['Лишнее на складе и в офисе','14 → 0 единиц']],
['День 3','Поиск и потери','d3','Все были заняты, а заявка опоздала на 14 дней. Куда они ушли?',['«Каждому грузу своё место»','Шесть грузов и шесть ячеек. Учти вес и то, как часто груз берут.'],['«Где застряла заявка?»','Отличи работу от потерь, назови их вид и выбери два решения из пяти.'],['Поиск груза и срок заявки','12 → 2 минуты, 34 → 20 дней']],
['День 4','Отгрузка','d4','Буровая ждёт задвижку, а её не отгрузили. Ищем причину, а не виноватого.',['«Лишний путь»','Выбери две перестановки, которые вместе сократят путь со 140 метров до 40.'],['«Буровая ждёт задвижку»','Собери версии на «рыбьей кости», проверь их уликами и дойди до причины.'],['Отгрузки вовремя','75 → 95 процентов']],
['День 5','Планёрка','d5','Громов возвращается к обеду. Покажем ему доску и твои решения.',['«Доска и планёрка»','Посчитай, какие показатели зелёные, и проведи планёрку за 15 минут.'],['«Почини инициативу»','Собери из «улучшить взаимодействие» идею, которую не вернут эксперты.'],['Доска базы','все 5 показателей вместе']]];
(async()=>{
const p=new P();p.layout='LAYOUT_WIDE';p.theme={headFontFace:T.headFontFace,bodyFontFace:T.bodyFontFace};p.title='Неделя на базе «Междуречье»: концепция Идейных игр';const C=p.SchemeColor;
const tit=(o={})=>({placeholder:{options:{name:'title',type:'title',x:.6,y:.4,w:12.1,h:.8,fontSize:36,bold:true,color:C.text2,align:'left',valign:'middle',margin:0,...o},text:''}});
p.defineSlideMaster({title:'TITUL',background:{color:T.colors.dk2},objects:[tit({x:.6,y:1.7,w:6.3,h:2.2,fontSize:46,color:C.background1,valign:'bottom'})]});
p.defineSlideMaster({title:'SLAJD',background:{color:T.colors.lt1},objects:[tit()],slideNumber:{x:12.3,y:7.02,w:.6,h:.3,fontSize:10,color:C.accent6,align:'right'}});
p.defineSlideMaster({title:'POLKADRA',background:{color:T.colors.lt1},objects:[tit({x:5.9,w:6.9,h:1.1})],slideNumber:{x:12.3,y:7.02,w:.6,h:.3,fontSize:10,color:C.accent6,align:'right'}});
p.defineSlideMaster({title:'DEN',background:{color:T.colors.lt1},objects:[tit({x:2.75,w:9.9})],slideNumber:{x:12.3,y:7.02,w:.6,h:.3,fontSize:10,color:C.accent6,align:'right'}});
const crop=async(n,w,h,pos='centre')=>'image/jpeg;base64,'+(await sharp(I(n)).resize(Math.round(w*180),Math.round(h*180),{fit:'cover',position:pos}).jpeg({quality:88}).toBuffer()).toString('base64');
const tx=(s,t,o)=>s.addText(t,{isTextBox:true,margin:0,color:C.text1,valign:'top',...o});
const card=(s,x,y,w,h,col=C.background2)=>s.addShape(p.ShapeType.roundRect,{x,y,w,h,rectRadius:.12,fill:{color:col},line:{color:col,width:0}});
const evr=(s,x,y,d)=>s.addImage({path:path.join(__dirname,'img/evrika.png'),x,y,w:d,h:d,altText:'Эврика, ведущая игры'});
const say=(s,t,x,y,w,h,fs=18)=>{card(s,x,y,w,h,C.background2);tx(s,t,{x:x+.3,y,w:w-.6,h,fontSize:fs,valign:'middle',italic:true})};
p.addSection({title:'Концепция'});let s;
// 1
s=p.addSlide({masterName:'TITUL',sectionTitle:'Концепция'});
s.addImage({data:await crop('oblozhka',13.33,7.5),x:0,y:0,w:13.33,h:7.5,altText:'База снабжения на рассвете и Эврика'});
s.addImage({data:'image/png;base64,'+(await sharp(Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900"><defs><linearGradient id="g"><stop offset="0" stop-color="#062F55" stop-opacity=".95"/><stop offset=".4" stop-color="#062F55" stop-opacity=".78"/><stop offset=".66" stop-color="#062F55" stop-opacity="0"/></linearGradient></defs><rect width="1600" height="900" fill="url(#g)"/></svg>')).png().toBuffer()).toString('base64'),x:0,y:0,w:13.33,h:7.5,altText:'Затемнение фона'});
s.addImage({path:path.join(__dirname,'img/emblema.png'),x:.6,y:.5,w:1.5,h:1.5,altText:'Эмблема «Идеи снабжения»'});
s.addText('Неделя на базе «Междуречье»',{placeholder:'title'});
tx(s,'Концепция отборочного тура Идейных игр',{x:.6,y:4.15,w:6,h:.5,fontSize:22,color:C.background1});
tx(s,'5 дней, 10 заданий и одна твоя инициатива',{x:.6,y:4.7,w:6,h:.5,fontSize:20,bold:true,color:C.accent5});
// 2
s=p.addSlide({masterName:'POLKADRA',sectionTitle:'Концепция'});s.addImage({data:await crop('vstuplenie',5.4,7.5),x:0,y:0,w:5.4,h:7.5,altText:'Эврика протягивает игроку каску'});
s.addText('Ты теперь за начальника базы',{placeholder:'title'});
tx(s,[{text:'База снабжения «Междуречье». Начальник Громов уехал на неделю, и вместо него остаёшься ты.',options:{breakLine:true}},{text:'На стене доска, на ней пять красных показателей. В пятницу планёрка, и к ней что-то должно измениться.'}],{x:5.9,y:1.7,w:6.8,h:2.2,fontSize:20,paraSpaceAfter:10});
say(s,'«Привет, я Эврика! Всю неделю я рядом. Даже если на складе ты впервые, не страшно: правила я покажу. Нужны внимание и здравый смысл».',5.9,4.2,6.8,1.7);
tx(s,'Главный герой: любой сотрудник, офис или склад',{x:5.9,y:6.2,w:6.8,h:.5,fontSize:18,bold:true,color:C.accent1});
// 3
s=p.addSlide({masterName:'SLAJD',sectionTitle:'Концепция'});s.addText('Каждый день чиним один участок базы',{placeholder:'title'});
const sh=[['Пн','Приёмка'],['Вт','Порядок'],['Ср','Поиск и потери'],['Чт','Отгрузка'],['Пт','Планёрка'],['Сб, Вс','Своя инициатива']];
sh.forEach(([a,b],i)=>{const x=.6+i*2.05,l=i===5;card(s,x,1.6,1.85,1.75,l?C.accent1:C.text2);tx(s,a,{x,y:1.75,w:1.85,h:.6,fontSize:24,bold:true,color:C.background1,align:'center',valign:'middle'});tx(s,b,{x:x+.1,y:2.35,w:1.65,h:.85,fontSize:16,color:C.background1,align:'center',valign:'middle'})});
[['2 задания в день','По 6–9 минут, с телефона или компьютера'],['Офис и склад наравне','Одна беда с двух сторон: груз без адреса и файл «финал_2»'],['Знать нормы не нужно','Перед заданием Эврика за минуту объясняет теорию']].forEach(([a,b],i)=>{const x=.6+i*4.1;card(s,x,3.75,3.9,1.75);tx(s,a,{x:x+.25,y:3.92,w:3.4,h:.45,fontSize:20,bold:true,color:C.text2});tx(s,b,{x:x+.25,y:4.42,w:3.4,h:.95,fontSize:16})});
evr(s,.6,5.75,1.35);say(s,'«Сначала тренируемся на чужой базе, а потом улучшаем свою работу».',2.2,5.9,10.5,1.0,20);
// дни
p.addSection({title:'Дни игры'});
const SH={d4:[['«Рыбья кость»: сначала собираем все версии','sh_ryba',1600,800,'Любая из шести причин похожа на правду. Какая настоящая, решают улики.'],['«Пять почему»: идём к причине по уликам','sh_pochemu',1600,850,'Каждый ответ подтверждаем фактом, иначе получится пять догадок подряд.']],d5:[['Доска базы и планёрка за 15 минут','sh_doska',1600,1140,'']]};
const shema=([t,n,w,h,q])=>{s=p.addSlide({masterName:'SLAJD',sectionTitle:'Дни игры'});s.addText(t,{placeholder:'title'});const H=q?5.0:5.75,k=Math.min(12.1/w,H/h);s.addImage({path:path.join(__dirname,'img',n+'.png'),x:.6+(12.1-w*k)/2,y:1.4,w:w*k,h:h*k,altText:t});if(q)tx(s,q,{x:.6,y:6.5,w:11.5,h:.45,fontSize:18,bold:true,color:C.text2,valign:'middle'})};
for(const [d,t,im,q,a,b,pk] of DNI){s=p.addSlide({masterName:'DEN',sectionTitle:'Дни игры'});
 s.addShape(p.ShapeType.roundRect,{x:.6,y:.42,w:1.9,h:.76,rectRadius:.38,fill:{color:C.accent1},line:{color:C.accent1,width:0}});tx(s,d,{x:.6,y:.42,w:1.9,h:.76,fontSize:22,bold:true,color:C.background1,align:'center',valign:'middle'});
 s.addText(t,{placeholder:'title'});
 for(const [i,z] of [a,b].entries()){const x=.6+i*6.17;card(s,x,1.5,5.95,4.05);
  const buf=await sharp(I(im+'ab'[i])).extract({left:0,top:Math.round((1072-807)*(VERH[im+'ab'[i]]??.5)),width:1920,height:807}).resize(1190,500).composite([{input:Buffer.from('<svg width="1190" height="500"><path d="M0 500V24A24 24 0 0 1 24 0H1166A24 24 0 0 1 1190 24V500Z"/></svg>'),blend:'dest-in'}]).png({palette:true,quality:92}).toBuffer();
  s.addImage({data:'image/png;base64,'+buf.toString('base64'),x,y:1.5,w:5.95,h:2.5,altText:z[0]});
  tx(s,z[0],{x:x+.25,y:4.12,w:5.45,h:.45,fontSize:20,bold:true,color:C.text2,valign:'middle'});tx(s,z[1],{x:x+.25,y:4.6,w:5.45,h:.85,fontSize:16});}
 evr(s,.6,5.72,1.3);tx(s,'«'+q.replace(/\.$/,'')+(q.endsWith('.')?'».':'»'),{x:2.1,y:5.75,w:5.9,h:1.2,fontSize:17,italic:true,valign:'middle'});
 card(s,8.3,5.8,4.42,1.1,C.text2);tx(s,pk[0],{x:8.5,y:5.88,w:4.02,h:.4,fontSize:14,color:C.background1,align:'center',valign:'middle'});tx(s,pk[1],{x:8.4,y:6.26,w:4.22,h:.52,fontSize:pk[1].length>20?17:22,bold:true,color:C.accent5,align:'center',valign:'middle'});(SH[im]||[]).forEach(shema);}
// выходные
p.addSection({title:'Итог'});
s=p.addSlide({masterName:'POLKADRA',sectionTitle:'Итог'});s.addImage({data:await crop('svoya',5.4,7.5),x:0,y:0,w:5.4,h:7.5,altText:'Эврика протягивает лампочку'});
s.addText('Выходные: твоя инициатива',{placeholder:'title'});tx(s,'Настоящая идея на Портале инициатив',{x:5.9,y:1.55,w:6.8,h:.4,fontSize:20});
['Посмотри короткий ролик Эврики','«Добавить», затем «Идею»','Ситуация, задача, решение, эффект','«Отправить на модерацию»'].forEach((q,i)=>{const y=2.2+i*.82;card(s,5.9,y,6.8,.68);s.addShape(p.ShapeType.ellipse,{x:6.02,y:y+.09,w:.5,h:.5,fill:{color:C.accent1},line:{color:C.accent1,width:0}});tx(s,String(i+1),{x:6.02,y:y+.09,w:.5,h:.5,fontSize:18,bold:true,color:C.background1,align:'center',valign:'middle'});tx(s,q,{x:6.75,y,w:5.8,h:.68,fontSize:20,bold:true,valign:'middle'})});
say(s,'«Возьми одну вещь, которая мешает тебе чаще всего».',5.9,5.65,6.8,.85,18);
// финал
s=p.addSlide({masterName:'SLAJD',sectionTitle:'Итог'});s.addText('В финале Громов смотрит на твою доску',{placeholder:'title'});
s.addImage({data:await crop('final',6.0,4.5,'right'),x:6.72,y:1.55,w:6.0,h:4.5,altText:'Порядок на базе'});
const cell=(t,o={})=>({text:t,options:{fontSize:17,color:C.text1,valign:'middle',fill:{color:C.background2},...o}});const hd=t=>cell(t,{bold:true,color:C.background1,fill:{color:C.text2},fontSize:16,align:t==='Показатель'?'left':'center'});
s.addTable([[hd('Показатель'),hd('Было'),hd('Цель')],...[['Приёмка машины, минут','120','30'],['Лишнее, единиц','14','0'],['Поиск груза, минут','12','2'],['Срок заявки, дней','34','20'],['Отгрузки вовремя, %','75','95']].map(([a,b,c])=>[cell(a),cell(b,{align:'center',bold:true,color:C.accent4}),cell(c,{align:'center',bold:true,color:C.accent3})])],{x:.6,y:1.55,w:5.8,colW:[3.5,1.15,1.15],rowH:.75,border:{type:'solid',color:'FFFFFF',pt:2}});
tx(s,'Показатели меняются от твоих баллов, поэтому доска и слова Громова у каждого свои.',{x:.6,y:6.25,w:12.1,h:.5,fontSize:18,bold:true,color:C.text2,valign:'middle'});
// баллы
s=p.addSlide({masterName:'SLAJD',sectionTitle:'Итог'});s.addText('Без своей инициативы в финал не попасть',{placeholder:'title'});
[['100','баллов за 10 заданий',C.text2],['50','баллов за инициативу',C.accent1]].forEach(([a,b,c],i)=>{const y=1.6+i*1.95;card(s,.6,y,4.6,1.7,c);tx(s,a,{x:.8,y:y+.12,w:4.2,h:.95,fontSize:60,bold:true,color:C.background1,valign:'middle',align:'center'});tx(s,b,{x:.8,y:y+1.08,w:4.2,h:.45,fontSize:18,color:C.background1,align:'center'})});
tx(s,'Награды',{x:5.8,y:1.6,w:6.9,h:.45,fontSize:22,bold:true,color:C.accent1});
['Лучшие игроки выходят в очный финал','Лучшая инициатива офиса','Лучшая инициатива склада','Самое активное подразделение','За инициативы, поданные в течение года'].forEach((q,i)=>{const y=2.15+i*.64;card(s,5.8,y,6.92,.54);tx(s,q,{x:6.05,y,w:6.5,h:.54,fontSize:18,valign:'middle'})});
evr(s,.6,5.7,1.3);say(s,'«Оценивать офис и склад будем отдельно, чтобы никому не было обидно».',2.2,5.85,10.52,1.0,20);
// решение
s=p.addSlide({masterName:'SLAJD',sectionTitle:'Итог'});s.addText('Что это даст и что нужно решить',{placeholder:'title'});
[['Что даст игра',['Инициативы от офиса и складов о настоящей работе','Понимание, чем хорошая инициатива отличается от пожелания','Практику: 5С, Исикава, «пять почему», доска, планёрка'],C.accent3],['Что нужно согласовать',['Как сверять участников игры с Порталом инициатив','Награды и число мест в финале','Проверку заданий специалистами склада и закупки'],C.accent1]].forEach(([h,l,c],i)=>{const x=.6+i*6.17;card(s,x,1.6,5.95,3.7);tx(s,h,{x:x+.35,y:1.85,w:5.25,h:.5,fontSize:24,bold:true,color:c});tx(s,l.map((t,k)=>({text:t,options:{bullet:true,breakLine:k<l.length-1}})),{x:x+.35,y:2.5,w:5.25,h:2.6,fontSize:18,paraSpaceAfter:10})});
evr(s,.6,5.6,1.45);say(s,'«Увидимся на базе!»',2.3,5.82,10.42,1.0,24);
const f=path.join(__dirname,'../Презентация_Неделя_на_базе_Междуречье.pptx');await p.writeFile({fileName:f});await applyTheme(f,T);
// русский язык проверки, иначе редактор подчёркивает весь текст
const J=require('jszip'),z=await J.loadAsync(fs.readFileSync(f));for(const n of Object.keys(z.files))if(/^ppt\/.*\.xml$/.test(n)){const x=await z.file(n).async('string');z.file(n,x.replace(/lang="en-US"/g,'lang="ru-RU"').replace(/(<a:(?:rPr|endParaRPr))(?![^>]*lang=)/g,'$1 lang="ru-RU"'))}for(const n of Object.keys(z.files))if(z.files[n].dir)delete z.files[n];fs.writeFileSync(f,await z.generateAsync({type:'nodebuffer',compression:'DEFLATE'}));
})();
