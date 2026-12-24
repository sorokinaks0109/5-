# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image,ImageDraw
import io
from scenarij import DNI
H=os.path.dirname(os.path.abspath(__file__));BL='0B4F8A';OR='D9600F'
d=Document();s=d.sections[0];s.page_width=Cm(21);s.page_height=Cm(29.7);s.left_margin=s.right_margin=Cm(2);s.top_margin=s.bottom_margin=Cm(1.4)
st=d.styles
def sty(n,sz,c=None,b=None,sb=0,sa=6):
    x=st[n];x.font.name='Calibri';x.font.size=Pt(sz);rf=x.element.get_or_add_rPr().get_or_add_rFonts()
    for a in list(rf.attrib):
        if 'heme' in a: del rf.attrib[a]
    for a in('ascii','hAnsi','cs','eastAsia'): rf.set(qn('w:'+a),'Calibri')
    if c: x.font.color.rgb=RGBColor.from_string(c)
    if b is not None: x.font.bold=b
    x.paragraph_format.space_before=Pt(sb);x.paragraph_format.space_after=Pt(sa)
sty('Normal',11,sa=5);sty('Title',30,BL,True,0,4);sty('Heading 1',22,BL,True,0,8);sty('Heading 2',15,OR,True,12,4);sty('Heading 3',12,BL,True,8,3)
for n in('List Bullet','List Number'): sty(n,11,sa=2)
st['Heading 1'].paragraph_format.page_break_before=True
b=st['Title'].element.find(qn('w:pPr')).find(qn('w:pBdr'))
if b is not None: b.getparent().remove(b)
def shade(c,col):
    p=c._tc.get_or_add_tcPr();e=OxmlElement('w:shd');e.set(qn('w:val'),'clear');e.set(qn('w:color'),'auto');e.set(qn('w:fill'),col);p.append(e)
def P(t,style=None): return d.add_paragraph(t,style)
def nosplit(row):
    e=OxmlElement('w:cantSplit');row._tr.get_or_add_trPr().append(e)
def podpis(x,t):
    x._inline.docPr.set('descr',t)
    for a in('distT','distB','distL','distR'): x._inline.set(a,'0')
def bezpoley(c):
    m=OxmlElement('w:tcMar')
    for a in('left','right'):
        e=OxmlElement('w:'+a);e.set(qn('w:w'),'0');e.set(qn('w:type'),'dxa');m.append(e)
    pr=c._tc.get_or_add_tcPr();v=pr.find(qn('w:vAlign'))
    if v is not None: v.addprevious(m)
    else: pr.append(m)
LICA=(('Эврика','evrika.png'),('Громов','p_gromov.jpg'),('Нина','p_nina.jpg'),('Лена','p_lena.jpg'),('Мастер','p_master.jpg'))
def lico(name):
    """Портрет в кружке для реплики или None."""
    for k,f in LICA:
        if name.startswith(k) and os.path.exists(f'{H}/img/{f}'):
            im=Image.open(f'{H}/img/{f}').convert('RGBA')
            if f.endswith('jpg'): im=im.crop((70,35,730,695))
            im=im.resize((720,720),Image.LANCZOS)
            if f.endswith('jpg'):
                m=Image.new('L',(720,720),0);ImageDraw.Draw(m).ellipse((4,4,715,715),fill=255);im.putalpha(m)
                ImageDraw.Draw(im).ellipse((4,4,715,715),outline=(11,79,138,255),width=18)
            b=io.BytesIO();im.resize((240,240),Image.LANCZOS).save(b,'PNG');b.seek(0);return b
def avatar(p,name,cm):
    b=lico(name)
    if b: x=p.add_run().add_picture(b,Cm(cm));podpis(x,name.split(',')[0])
def plate(name,text,col,nc,kn=False,kav=True,face=True):
    t=d.add_table(1,2 if face else 1);t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False;nosplit(t.rows[0]);c=t.rows[0].cells[-1]
    for x,w in zip(t.rows[0].cells,(1.9,15.1) if face else (17,)): x.width=Cm(w);shade(x,col);x.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER;x.paragraphs[0].paragraph_format.keep_with_next=kn
    if face:
        t.columns[0].width=Cm(1.9);t.columns[1].width=Cm(15.1);bezpoley(t.cell(0,0));a=t.cell(0,0).paragraphs[0];a.alignment=WD_ALIGN_PARAGRAPH.CENTER;a.paragraph_format.space_before=a.paragraph_format.space_after=Pt(3);avatar(a,name,1.45)
    p=c.paragraphs[0];p.paragraph_format.space_before=p.paragraph_format.space_after=Pt(5)
    r=p.add_run(name+': ');r.bold=True;r.font.color.rgb=RGBColor.from_string(nc);p.add_run('«'+text+'»' if kav and '«' not in text else text)
    q=P('');q.paragraph_format.space_after=Pt(0);q.paragraph_format.line_spacing=Pt(5);q.paragraph_format.keep_with_next=kn
FI='6A3FA0';FF='EFE9F7'
def stroki(c,L,sz=11):
    for i,(a,b) in enumerate(L):
        p=c.paragraphs[0] if i==0 else c.add_paragraph();p.paragraph_format.space_before=Pt(3);p.paragraph_format.space_after=Pt(3)
        x=p.add_run(a+': ');x.bold=True;x.font.color.rgb=RGBColor.from_string(FI);y=p.add_run(b);x.font.size=y.font.size=Pt(sz)
def otstup():
    q=P('');q.paragraph_format.space_after=Pt(0);q.paragraph_format.line_spacing=Pt(5)
def svyaz(L):
    t=d.add_table(1,1);t.alignment=WD_TABLE_ALIGNMENT.CENTER;c=t.cell(0,0);shade(c,FF);nosplit(t.rows[0]);stroki(c,L);otstup()
def istorii(L):
    t=d.add_table(len(L),2);t.style='Table Grid';t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for rw,(n,S) in zip(t.rows,L):
        nosplit(rw);a,b=rw.cells;a.width=Cm(4);b.width=Cm(13);shade(a,FI);shade(b,FF);a.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        x=a.paragraphs[0].add_run(n);x.bold=True;x.font.color.rgb=RGBColor(255,255,255);stroki(b,S,10.5)
    t.columns[0].width=Cm(4);t.columns[1].width=Cm(13);otstup()
KS=set()
def kart(p,n,cm,cap=''):
    # картинка ситуации из папки img/k; размер зависит от места, чтобы файл не разбух
    f=f'{H}/img/k/{n}.jpg'
    if not n: return
    if not os.path.exists(f): KS.add(n);p.add_run('[рисуется]');return
    im=Image.open(f).convert('RGB');W=min(im.width,int(cm*62));im=im.resize((W,W*im.height//im.width),Image.LANCZOS);b=io.BytesIO();im.save(b,'JPEG',quality=84);b.seek(0)
    podpis(p.add_run().add_picture(b,Cm(cm)),cap)
def ryad(L):
    w={1:9.5,2:8.2,3:5.5}[len(L)]
    t=d.add_table(1,len(L));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False;nosplit(t.rows[0])
    for c,(n,cap) in zip(t.rows[0].cells,L):
        c.width=Cm(17/len(L));bezpoley(c);p=c.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_after=Pt(2);p.paragraph_format.keep_with_next=True;kart(p,n,w,cap)
        p=c.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_after=Pt(2);r=p.add_run(cap);r.italic=True;r.font.size=Pt(10)
    otstup()
def replika(n,cap,name,text):
    # итог истории: слева картинка, справа подпись и реплика
    t=d.add_table(1,2);t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False;nosplit(t.rows[0]);a,b=t.rows[0].cells
    for x,w in((a,6.4),(b,10.6)): x.width=Cm(w);shade(x,'E6F0F8');x.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    t.columns[0].width=Cm(6.4);t.columns[1].width=Cm(10.6);bezpoley(a);p=a.paragraphs[0];p.paragraph_format.space_after=Pt(0);p.alignment=WD_ALIGN_PARAGRAPH.CENTER;kart(p,n,6.2,cap)
    p=b.paragraphs[0];p.paragraph_format.space_after=Pt(4);r=p.add_run(cap);r.bold=True;r.font.size=Pt(12);r.font.color.rgb=RGBColor.from_string(FI)
    p=b.add_paragraph();p.paragraph_format.space_after=Pt(4);r=p.add_run(name+': ');r.bold=True;r.font.color.rgb=RGBColor.from_string(BL);p.add_run('«'+text+'»');otstup()
def table(rows,w,kr=None):
    if kr:
        assert len(kr)==len(rows)-1,(len(kr),rows[0]);m=2.7 if len(rows)>12 else 3.3
        rows=[['Картинка']+rows[0]]+[['#'+k]+x for k,x in zip(kr,rows[1:])];uz=sum(x for x in w if x<=3.3);sh=sum(x for x in w if x>3.3);w=[m]+[x if x<=3.3 else x*(17-m-uz)/sh for x in w]
    t=d.add_table(len(rows),len(w));t.style='Table Grid';t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for j,x in enumerate(w): t.columns[j].width=Cm(x)
    for i,rw in enumerate(rows):
        nosplit(t.rows[i])
        for j,x in enumerate(rw):
            c=t.cell(i,j);c.width=Cm(w[j]);p=c.paragraphs[0];p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(2)
            if x.startswith('@'): bezpoley(c);p.alignment=WD_ALIGN_PARAGRAPH.CENTER;avatar(p,x[1:],1.3);continue
            if x.startswith('#'): bezpoley(c);p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_before=p.paragraph_format.space_after=Pt(1);kart(p,x[1:],w[0]-.1,rw[1]);continue
            if kr and i: c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            r=p.add_run(x);r.font.size=Pt(10.5)
            if i==0: r.bold=True;r.font.color.rgb=RGBColor(255,255,255);shade(c,BL)
            elif i<len(rows)-1 and not(kr and len(rows)>5): p.paragraph_format.keep_with_next=True
    e=OxmlElement('w:tblHeader');t.rows[0]._tr.get_or_add_trPr().append(e);t.cell(0,0).paragraphs[0].paragraph_format.keep_with_next=True
    q=P('');q.paragraph_format.space_after=Pt(0);q.paragraph_format.line_spacing=Pt(8)
num=[0]
def numbered(it):
    # своя нумерация с единицы для каждого списка
    npart=d.part.numbering_part.element;base=st['List Number'].element.pPr.numPr.numId.val
    absid=[n for n in npart.findall(qn('w:num')) if n.numId==base][0].abstractNumId.val
    n=npart.add_num(absid);o=n.add_lvlOverride(0);o.add_startOverride(1)
    for x in it:
        p=P(x,'List Number');pr=p._p.get_or_add_pPr().get_or_add_numPr();pr.get_or_add_ilvl().val=0;pr.get_or_add_numId().val=n.numId
def blok(c):
    k=c[0]
    if k=='p':P(c[1])
    elif k=='e':plate('Эврика',c[1],'FDEBDD',OR,True)
    elif k=='r':plate(c[1],c[2],'E6F0F8' if not c[1].startswith('Эврика') else 'FDEBDD',BL if not c[1].startswith('Эврика') else OR)
    elif k=='h':P(c[1],'Heading 3')
    elif k=='b':
        for x in c[1]:P(x,'List Bullet')
    elif k=='n':numbered(c[1])
    elif k=='t':table(*c[1:])
    elif k=='k':ryad(c[1])
    elif k=='z':pic(c[1],8.5)
    elif k=='rk':replika(*c[1:])
    elif k=='th':plate(c[1],c[2],'E6F4EA','237A46',True,False,False)
    elif k=='w':P('Что происходит','Heading 3');P(c[1])
    elif k=='s':svyaz(c[1])
    elif k=='img':shema(c[1],c[2])
def pic(n,w=10,ratio=.53):
    f=f'{H}/img/{n}.jpg'
    if not os.path.exists(f):return
    im=Image.open(f).convert('RGB');W,hh=im.size;h=int(W*ratio);y=max(0,int((hh-h)*.3));im=im.crop((0,y,W,y+h)).resize((1500,int(1500*ratio)),Image.LANCZOS);b=io.BytesIO();im.save(b,'JPEG',quality=86);b.seek(0)
    d.add_picture(b,Cm(w));d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
def shema(n,cap):
    p=P('');p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.keep_with_next=True;p.paragraph_format.space_after=Pt(2)
    x=p.add_run().add_picture(f'{H}/img/{n}.png',Cm(17));podpis(x,cap)
    q=P('');q.alignment=WD_ALIGN_PARAGRAPH.CENTER;q.paragraph_format.space_after=Pt(8);r=q.add_run(cap);r.italic=True;r.font.size=Pt(10)
P('Неделя на базе «Междуречье»','Title');p=P('Сценарий отборочного тура Идейных игр. Ведущая: Эврика');p.runs[0].font.size=Pt(14);pic('oblozhka')
P('Коротко об игре','Heading 2')
P('Игрок на одну неделю остаётся за начальника базы снабжения «Междуречье». Каждый день он вместе с Эврикой чинит один участок: проходит два коротких задания и видит, как меняется показатель на доске. На выходных игрок подаёт инициативу о своей настоящей работе.')
P('Игра одинаково подходит офису и складу. Одну и ту же беду мы показываем с двух сторон: на складе ищут груз без адреса, а в офисе ищут верную версию файла. Знать складские нормы не нужно: перед заданием Эврика за минуту объясняет теорию, и всё нужное для ответа есть на экране.')
P('Верный ответ нельзя угадать по формулировке. Рядом с ним всегда стоит вариант, который тоже звучит разумно и часто встречается в жизни. Чтобы выбрать, нужно сверить факты. В сценарии у каждого ответа написано, почему он верный или чем сбивает.')
P('Роли','Heading 2')
table([['','Кто','Роль в игре'],['','Игрок','Главный герой. Это любой сотрудник, который остался на базе вместо Громова. У него нет имени и внешности: все обращаются к нему на «ты».'],['@Эврика','Эврика','Ведущая. Она сопровождает игрока всю неделю: вводит в каждое задание, даёт подсказки и подводит итог дня.'],['@Громов','Громов','Начальник базы. На неделю уехал на соседнюю базу, звонит оттуда и возвращается в пятницу.'],['@Нина','Нина Сергеевна','Опытный кладовщик. Всё знает и всё держит в голове.'],['@Лена','Лена','Диспетчер. На ней все звонки, заявки и машины.'],['@Мастер','Мастер с куста 14','Заказчик. Ждёт задвижку и звонит в четверг.']],[1.9,3.6,11.5])
P('База, герои второго плана и все цифры вымышленные.')
P('Что решает игрок и к чему это приводит','Heading 2')
P('В игре шесть развилок. Игрок принимает решение, а последствия видит через день или два. Игра не предупреждает, что решение важное. В начале каждого задания есть такая же фиолетовая плашка с пояснением. Её видят только те, кто согласует и делает игру.')
istorii([
('1. Шаг в инструкции',[('Понедельник, решение','какой недостающий шаг добавить.'),('Добавил шаг про перестановку','адрес ящика с задвижкой внесут сразу, и задвижка не потеряется.'),('Не добавил','в среду ячейка окажется пустой. Есть второй шанс: велеть искать сразу. Если отложить, задвижка не уедет.')]),
('2. Пятно масла',[('Вторник, решение','что делать с пятном под погрузчиком.'),('Вызвал механика','погрузчик исправен, отгрузка идёт быстро.'),('Не вызвал','в среду погрузчик сломается, и отгрузка задержится.')]),
('3. Пыльный насос',[('Вторник, решение','оставить или списать.'),('Не списал','в четверг насос выручает буровую.'),('Списал','буровая ищет насос по всем базам.')]),
('4. Новые фланцы',[('Вторник, решение','повесить красный ярлык или списать.'),('Не списал','в среду ими заменяют те, что приехали не того размера.'),('Списал','новых ждать три недели.')]),
('5. Файл с заявкой',[('Вторник, решение','какой файл отправить мастеру.'),('Верный','мастер готовится к нужному размеру.'),('Не тот','в четверг мастер переделывает работу и жалуется.')]),
('6. Два ящика № 4',[('Понедельник, решение','заметил ошибку или нет.'),('Заметил','Лена сама находит ящик № 5 на соседней базе.'),('Не заметил','соседи звонят первыми.')]),
])
P('Судьба задвижки','Heading 3')
P('Первые две развилки складываются вместе, поэтому у истории с задвижкой четыре концовки.')
shema('sh_vybor','От чего зависит, уедет ли задвижка')
P('Не зависит от игрока','Heading 3')
for x in ['Тяжёлый ящик с задвижкой во вторник спускают в соседний ряд, даже если игрок ошибся с решением.','Если игрок пропустил день и ещё не доиграл его, игра считает, что решения не было: шаг не добавлен, механика не вызвали, ошибку не заметили. Насос и фланцы при этом остаются на складе.','Расследование в четверг проходят все. Если задвижка уехала, игрок помогает соседней базе, где потеряли такую же.','В пятницу Громов привозит ящик № 5, а авторами трёх записок с идеями оказываются Лена, Нина Сергеевна и комплектовщик.','Последствия меняют реплики и концовки, но баллов не отнимают. Баллы дают только за ответы в самих заданиях.']:P(x,'List Bullet')
P('Правила','Heading 2')
for x in ['Каждый день открываются два задания, каждое занимает от 6 до 9 минут. Играть можно с телефона или компьютера с 10:00 до 23:59.','На каждое задание даётся одна попытка.','Пропущенный день можно доиграть до 23:59 пятницы, но баллы за него умножаются на 0,8.','За неделю можно взять две подсказки Эврики. Каждая стоит 1 балл.','У каждого игрока свои числа и расположение предметов, поэтому пересылать ответы бесполезно. В сценарии приведён один вариант.','Верные ответы и итог дня открываются на следующее утро.']:P(x,'List Bullet')
P('Баллы','Heading 2')
table([['За что','Сколько'],['Десять заданий, по 10 баллов','до 100'],['Своя инициатива, оценивает жюри','до 50'],['Всего','до 150']],[12,5])
P('В финал проходят только те, кто подал инициативу. При равенстве баллов выше тот, у кого лучше оценена инициатива, затем тот, кто взял меньше подсказок.')
P('Доска базы','Heading 2')
P('Доска видна на главном экране всю неделю. Каждый показатель меняется по баллам за свои задания: полный балл приводит его к цели, половина баллов проходит половину пути. Например, если за понедельник набрано 10 баллов из 20, время приёмки снизится со 120 до 75 минут.')
table([['Показатель','Было','Цель','Какие задания его меняют'],['Время приёмки машины, минут','120','30','1 и 2'],['Лишнее на складе и в офисе, единиц','14','0','3 и 4'],['Время поиска груза, минут','12','2','5'],['Срок заявки, дней','34','20','6'],['Отгрузки вовремя, процентов','75','95','7 и 8']],[7.5,2.3,2.3,4.9])
h=P('Вступление','Heading 1');h.paragraph_format.page_break_before=True
pic('vstuplenie',9,.75)
P('Игрок видит его в понедельник перед первым заданием. Длится 40 секунд. Место действия: диспетчерская базы, на стене доска, все пять показателей красные.')
plate('Громов, по телефону','Меня на неделю отправили на соседнюю базу, у них там путаница с грузами. Остаёшься за меня. Доску видишь? Всё красное, а в пятницу планёрка. Каждый день берись за один участок. Всё, связь плохая, до пятницы!','E6F0F8',BL)
plate('Эврика','Привет! Я Эврика, и всю неделю я рядом. Ты теперь за начальника базы. Не волнуйся, если склад для тебя в новинку: правила я покажу. Нужны только внимание и здравый смысл. Пойдём, у ворот уже ждёт машина.','FDEBDD',OR)
P('Игрок нажимает «Начать смену».')
for D in DNI:
    P(D['n']+'. '+D['t'],'Heading 1');pic(D['img']);p=P('');r=p.add_run('Показатель дня. ');r.bold=True;p.add_run(D['pok']+'.')
    for z in D['zad']:
        P(z['t'],'Heading 2');p=P('');r=p.add_run('Время: '+z['m']+'. Максимум 10 баллов.');r.italic=True;p.paragraph_format.keep_with_next=True
        for c in z['c']:blok(c)
    P('Итог дня','Heading 2');plate('Эврика',D['itog'],'FDEBDD',OR)
P('Финал недели','Heading 2')
ryad([('fin_gromov','Громов вернулся с ящиком № 5')])
plate('Громов, входит с ящиком','Принимайте пропажу, ваш ящик № 5! Всю неделю разбирался, как он попал к соседям. Ну, показывай доску.','E6F0F8',BL)
P('Громов смотрит на доску игрока. Его слова зависят от числа зелёных показателей.').paragraph_format.keep_with_next=True
table([['На доске','Что говорит Громов'],['5 зелёных','«За неделю сделано то, до чего у меня год не доходили руки. В понедельник покажем это всем участкам».'],['3 или 4 зелёных','«Хорошо. Остальное доделаем вместе. Теперь хотя бы понятно, с чего начинать».'],['От 0 до 2 зелёных','«Теперь ты знаешь, каково мне. Разберём всё на понедельничной планёрке, начало положено».']],[4,13])
P('Затем открывается «Блокнот улик». Туда за неделю сами попали подозрительные мелочи. Игрок соединяет линиями пять причин и пять следствий, например «красный индикатор удара» и «лишняя перегрузка на соседней базе». Баллов за это нет. Кто соединил все пять, получает значок «Зоркий глаз».')
P('Выходные. Своя инициатива','Heading 1');pic('d5b')
plate('Эврика','Целую неделю ты чинишь чужую базу. А что бы ты поправил у себя на работе? Возьми одну вещь, которая мешает тебе чаще всего.','FDEBDD',OR)
P('Что делает игрок','Heading 2')
P('Подаёт настоящую идею на Портал инициатив. Заполнять её второй раз в игре не нужно. Сначала Эврика показывает ролик о том, как подать идею, затем игрок проходит те же шаги сам.')
table([['Шаг на портале','Что сделать','Подсказка Эврики'],
['1. Вход','Открыть pi.gazprom-neft.ru. Если вы здесь впервые, нажать «Пройдите регистрацию»','Регистрация нужна один раз. Понадобятся рабочая почта, должность, предприятие и подразделение'],
['2. Новая идея','Нажать «Добавить» и выбрать «Идею»','Можно сохранить черновик и вернуться к нему позже'],
['3. Название','Написать суть одной фразой','Коллега из другого отдела должен понять, о чём речь'],
['4. Описание ситуации и задача','Рассказать, что происходит сейчас, чем это мешает и что нужно исправить','Вспомни задание 10: «нет программы» не проблема, а спрятанное решение'],
['5. Описание решения','Перечислить действия: что сделать, кому и в каком порядке','Если нельзя сказать, что произойдёт завтра, решение ещё общее'],
['6. Ожидаемый эффект','Выбрать тип эффекта и описать пользу','Запиши «было» и «станет», как на доске базы'],
['7. Авторы и место','Добавить соавторов и долю участия. Нажать «Заполнить по месту работы автора». Выбрать функцию и до двух категорий','Придумали вместе? Укажи всех'],
['8. Отправка','Приложить фото, схему или расчёт до 50 МБ и нажать «Отправить на модерацию»','Проверь, что на снимках нет лиц, документов и экранов']],[3.6,7.2,6.2])
P('После отправки идея появляется в разделе «Мои идеи», там же виден её статус. В игре человек отмечает, что подал идею, и указывает её название. Организаторы сверяют это с порталом.')
P('Как оценивает жюри','Heading 2')
table([['Что оцениваем','Баллы'],['Ситуация и задача понятны человеку из другого отдела','до 10'],['Решение конкретное','до 15'],['Эффект объяснён или посчитан','до 15'],['Можно внедрить силами своего подразделения','до 10'],['Всего','до 50']],[12,5])
P('Организаторы передают жюри идеи без фамилий. Офис и склад оцениваются отдельно, чтобы не сравнивать разные условия.')
P('Награды','Heading 2')
for x in ['Лучшие игроки по сумме баллов выходят в очный финал.','Лучшая инициатива офиса.','Лучшая инициатива склада.','Самое активное подразделение: у кого больше доля сотрудников, подавших инициативу.','Отдельная награда за инициативы, поданные в течение года. Баллов в игре она не даёт, чтобы новички начинали наравне со всеми.']:P(x,'List Bullet')
P('Что нужно согласовать','Heading 2')
for x in ['Шаги подачи: сверить с порталом. Они взяты из первого черновика сценария ролика, а в готовом ролике что-то могло измениться.','Кто и как сверяет участников игры с порталом и засчитываются ли идеи, поданные до старта.','Список наград и число мест в финале.','Проверку заданий 1, 3, 5 и 7 специалистом склада, а заданий 4 и 6 специалистом закупки.','Правила хранения персональных данных участников.','Развилки. Игра должна помнить шесть решений и ответ про пустую ячейку. Если разработчику это сложно, оставить две главные: инструкцию и погрузчик.']:P(x,'List Bullet')
P('Сроки, состав команды, требования к платформе и программа очного финала остались в исходном документе, сюда они намеренно не вошли.')
f=s.footer.paragraphs[0];f.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=f.add_run()
for ty,tx in(('begin',None),(None,'PAGE'),('end',None)):
    if ty:e=OxmlElement('w:fldChar');e.set(qn('w:fldCharType'),ty)
    else:e=OxmlElement('w:instrText');e.text=tx
    r._r.append(e)
# русский язык проверки: в стилях и в каждом фрагменте, иначе Р7 подчёркивает весь текст
def ru(rp):
    for x in rp.findall(qn('w:lang')): rp.remove(x)
    e=OxmlElement('w:lang')
    for a in('val','eastAsia'): e.set(qn('w:'+a),'ru-RU')
    rp.append(e)
ru(d.styles.element.find(qn('w:docDefaults')).find(qn('w:rPrDefault')).find(qn('w:rPr')))
ru(st['Normal'].element.get_or_add_rPr())
for part in(d.element.body,s.footer._element):
    for r in part.iter(qn('w:r')): ru(r.get_or_add_rPr())
for e in d.settings.element.iter(qn('w:themeFontLang')): e.set(qn('w:val'),'ru-RU')
for p in d.part.package.iter_parts():
    if 'stylesWithEffects' in str(p.partname): p._blob=p.blob.replace(b'w:val="en-US"',b'w:val="ru-RU"')
d.core_properties.title='Неделя на базе «Междуречье»: сценарий';d.core_properties.author='';d.core_properties.language='ru-RU'
if KS: print('НЕТ КАРТИНОК:',len(KS),sorted(KS))
d.save(H+'/../Сценарий_Неделя_на_базе_Междуречье.docx')
