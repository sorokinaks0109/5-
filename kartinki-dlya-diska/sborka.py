# Собирает все нарисованные картинки в папку с русскими названиями и каталогом: python3 sborka.py куда_положить
import os,shutil,zipfile
from PIL import Image,ImageDraw,ImageFont
import sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';O=sys.argv[1].rstrip('/')+'/Картинки для тренингов/'
T='trening-ism/';A='trening-8shagov-v2/assets/';K='trening-krd-svet/istochniki/assets/';D='trening-krd-detektiv/istochniki/assets/';H='trening-sklad/istochniki/art/hd/';I='ideynye-igry-2027/istochniki/img/'
M={'1 ИСМ, плоский яркий стиль/Фоны':(T,'''titul-proba/art/fon_baza Склад снаружи
titul-proba/art/fon_ploshadka Площадка с трубами и контейнерами
titul-proba/art/tit Обложка склад кран самолёт
novyj/art/fon_sever Северная площадка зимой
novyj/art/kuznica Кузница и лошадь
novyj/art/audit Склад с нарушениями
novyj/art/carapina Царапина под лупой
novyj/art/proverka Ёмкость над фундаментом
novyj/art/finish Команда у ёмкости
rolik-eko/art/fon_pochva Почва в разрезе
rolik-eko/art/fon_tayga Тайга и река
rolik-poezd/art/fon_stanciya Старая станция
rolik-risk/art/fon_port Вавилонский порт
rolik-risk/art/fon_reka Горная река с порогом
rolik-risk/art/kofeynya Кофейня Ллойда
rolik-sistema/art/fon_ofis Офис
rolik-sistema/art/fon_razdevalka Раздевалка на рассвете
rolik-sistema/art/fon_sklad Склад внутри'''),
'1 ИСМ, плоский яркий стиль/Люди без фона':(T,'''titul-proba/art/geroinya Сотрудница склада с планшетом
titul-proba/art/stropalshik Стропальщик
novyj/art/evrika_ideya Эврика с лампочкой
novyj/art/evrika_portal Эврика показывает рукой
novyj/art/rukovodstvo Руководители у стола
novyj/art/storony Заинтересованные стороны
novyj/art/trener Тренер у ноутбука
novyj/art/zhdut Рабочие ждут груз
rolik-eko/art/ekolog Эколог с папкой
rolik-eko/art/sorbent Рабочий засыпает разлив
rolik-poezd/art/inzhener Инженер за чертежом
rolik-poezd/art/rabota Рабочие режут платформу
rolik-poezd/art/ruletka Измеряет рулеткой
rolik-risk/art/pisma Паскаль и Ферма
rolik-risk/art/zaym Купец берёт заём
rolik-sistema/art/bumaga Офис бумага в контейнер
rolik-sistema/art/priemka Приёмка ящика
rolik-sistema/art/provod Офис убирает провод
rolik-sistema/art/rabochiy Рабочий без каски
rolik-sistema/art/zayavka Офис проверяет заявку'''),
'1 ИСМ, плоский яркий стиль/Техника и предметы без фона':(T,'''titul-proba/art/gruz Ёмкость на стропах
titul-proba/art/gruzovik Грузовик
titul-proba/art/kran Автокран
rolik-eko/art/bak Бак с топливом
rolik-eko/art/svalka Куча отходов
rolik-poezd/art/poezd_bok Поезд сбоку
rolik-poezd/art/poezd_pered Поезд спереди
rolik-risk/art/korabl Парусный корабль
rolik-risk/art/lodka Лодка с товаром
rolik-risk/art/lodka_pustaya Лодка пустая
rolik-sistema/art/predmety Каска картон плёнка контейнеры
rolik-sistema/art/strop Порванный строп в руках'''),
'2 ИСМ, мягкий рисованный стиль':(T+'kartinki/','''auditor Аудитор на складе
bulavki Мастерская булавок
gvozd Гвоздь и подкова
kran Кран на причале
krysha Протекла крыша
llojd Сделка в кофейне
malki Выпуск мальков
mars Спутник над Марсом
oblast База у моря
storony Заинтересованные стороны
titul Сборка системы
uluchshenie Идея на складе
zhurnal Проверка журнала
zimnik Зимник'''),
'3 КРД, объёмные фигуры':(K,'''final Кубок и рост
gde Склад с зонами
hero Стеллаж барабан и лупа
roof Протекла крыша
s3 Щит с восклицательным знаком
s4 Лупа и цепь
s5 План с календарём
sec1 Барабан у батареи
sec1_evak Груз у эвакуационного выхода
sec2 Проверка и шестерёнка
sec3 Календарь и щит'''),
'3 КРД, люди (небольшой размер)':(K,'''p_kladovshchik Кладовщик
p_kladovshchik2 Кладовщик постарше
p_logist Логист
p_master Мастер
p_nachalnik Начальник
p_proveryayushchiy Проверяющий'''),
'4 КРД, детектив':(D,'''cctv-priemka Камера приёмка барабана
cctv-recidiv Камера погрузчик
cctv-sdvinut Камера сдвигает барабан
cover-desk Стол следователя
krysha Капает с крыши
podozrevaemyj Силуэт подозреваемого
tex-cork Фон пробковая доска
tex-desk Фон тёмное дерево
tex-paper Фон старая бумага
ulika-baraban Улика барабан'''),
'5 Склад, приёмка и хранение':(H,'''avariya Авария на трубопроводе
blizko_kreplenie Крепление ящика крупно
blizko_upakovka Пробитая упаковка крупно
blizko_znaki Ящик вверх дном крупно
brak Зона брака
gigro Кладовщик у гигрометра
hranenie Ряды хранения
inspekciya Обход склада
karantin Карантинная зона
komplekt Комплект ящиков
kuzov_1 Кузов с ящиками в разрезе
nachalnik_shir Начальник звонит из насосной
nelikvid Неликвиды
oblozhka_shir Склад и сотрудница
osmotr Осмотр насоса
pereryv_shir Перерыв
plan Планирование за компьютером
pogruzka Погрузка машины
polka Насосы на полке
proverka_shir Проверяющая у стеллажа
razgruzka_shir Упал ящик
sboy Сбой программы
soglas Согласование печать
srok Договор и срок
sverka Сверка вдвоём
uchet Учёт за компьютером
vagon Приёмка вагона
vorota Осмотр машины у ворот
vorota_shir Осмотр машины широкий кадр
vozvrat Возврат на погрузчике
vydacha Выдача груза
vydacha_shir Выдача груза широкий кадр
yarlyk Наклейка ярлыка
zakaz Чек-лист на планшете
zapis Фото и запись повреждения
zavis_shir Задвижки на поддоне
zimnik Колонна на зимнике
zvonok_k Кладовщик на телефоне
zvonok_shir Кладовщик на телефоне широкий кадр'''),
'6 Восемь шагов/Объёмные фигуры':(A,'''hd/razdel1 Восклицательный знак и коробки
hd/razdel2 Лупа и поддон
hd/razdel3 Планшет с графиком
hd/razdel4 Дерево с корнями
hd/razdel5 Стандарт с печатью
hd/razdel6 Мишень
hd/spasibo Лампочка
kont/ris_a1 Сотрудница пишет улыбается
kont/ris_a2 Сотрудница пишет
kont/ris_list Сотрудница с листом
kont/ris_otkr Двое сравнивают рисунки
kont/ris_zakr Сотрудница с рисунком
kont/truba Осмотр трубы
kont/voditel Водитель идёт'''),
'6 Восемь шагов/Плоские сцены':(A,'''hd/s5-do Захламлённый стол
hd/vozmozhnost Человек на краю обрыва
ploskie/kont_do Контейнер беспорядок
ploskie/kont_posle Контейнер порядок
ploskie/ris_a1 Ведущая пишет улыбается
ploskie/ris_a2 Ведущая пишет
ploskie/ris_list Ведущая с листом
ploskie/ris_otkr Двое сравнивают рисунки
ploskie/ris_zakr Ведущая с рисунком
ploskie/truba Осмотр трубы
ploskie/voditel Водитель идёт
geroi/shturm_komanda Команда у доски
geroi/tri_dnya Команда радуется
geroi/znakomstvo Знакомство с командой'''),
'6 Восемь шагов/Герои без фона':(A+'geroi/','''inzhener_cut Инженер с лупой
kladovshchik_cut Кладовщик с секундомером
lider_cut Лидер с маркером
moderator_cut Ведущая
mol_cut Материально ответственная
nachalnik_cut Начальник разводит руками'''),
'6 Восемь шагов/Предметы и операции (небольшой размер)':(A,'''s5_dokumenty Документы
s5_kalkulyator_slom Сломанный калькулятор
s5_korzina Корзина
s5_kruzhka Кружка
s5_noutbuk Ноутбук
s5_papka Папка
s5_ruchki Стакан с ручками
s5_skomkannaya Скомканная бумага
s5_stepler Степлер
s5_stol Фон столешница
s5_stopka Лоток с бумагой
s5_telefon_star Старый телефон
s5_yarlyk Красный ярлык
s5_zaryadka Зарядка
sop_doska Доска
sop_kontrol Контроль
sop_pereschet Пересчёт
sop_razgruzka Разгрузка
sop_razmeshchenie Размещение
sop_soglasovanie Согласование'''),
'6 Восемь шагов/Участок 5С':('trening-8shagov-v2/rolik-5s/','''Участок_было Участок было
Участок_стало Участок стало'''),
'7 Восемь шагов, первая версия':('trening-8shagov/kartinki/','''8-shagov Восемь ступеней
a3 Лист А3 на столе
brak Проверка детали
briz Идея в мастерской
dannye Данные и цель
gastev Мастерская Гастева
itogi Итоги на доске
kantorovich Карта перевозок
koren Корни дерева
matrica Матрица со стикерами
mtr Доставка на баржу
ohota Поиск потерь
ono-krug Круг Оно
ozhidanie Очередь машин
plan План на доске
poteri-1945 Завод 1945
prioritet Сито приоритетов
pyat-pochemu Пять почему
ryba Рыбья кость
shturm Мозговой штурм
shturmovshchina Штурмовщина
slonenok Слонёнок
stend Стенд
sudno Судно в порту
tirazh Тиражирование
tri-tipa Три типа проблем
tsennost Дорога ценности
vozmozhnost Взгляд на вершину
zapasy Запасы
zasedanie Заседание'''),
'8 Идейные игры/Сцены с Эврикой':(I,'''d1a Осмотр повреждённого груза
d1b За столом с уликами
d2a Красный ярлык
d2b Захламлённый рабочий стол компьютера
d3a Тёмный склад
d3b Макет цепочки
d4a Схема перемещений
d4b Ночной звонок
d5a Планёрка у доски
d5b Пазл и лампочка
final Прощание у машины
oblozhka Северная база
svoya Лампочка в руке
vstuplenie Знакомство'''),
'8 Идейные игры/Портреты':(I,'''p_gromov Громов
p_lena Лена
p_master Мастер
p_nina Нина''')}
F='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';ft=ImageFont.truetype(F,19);fh=ImageFont.truetype(F,34)
n=0
tops={}
for fol,(base,txt) in M.items():
    os.makedirs(O+fol,exist_ok=True)
    for l in txt.split('\n'):
        src,name=l.split(' ',1);p=next(R+base+src+e for e in('.png','.webp','.jpg') if os.path.exists(R+base+src+e))
        im=Image.open(p)
        if p.endswith('.webp'):
            al='A' in im.getbands() and im.getchannel('A').getextrema()[0]<250
            q=O+fol+'/'+name+('.png' if al else '.jpg')
            im.save(q) if al else im.convert('RGB').save(q,quality=95,subsampling=0)
        else:
            q=O+fol+'/'+name+p[p.rindex('.'):];shutil.copy(p,q)
        n+=1;tops.setdefault(fol.split('/')[0],[]).append((name,q,im.size))
os.makedirs(O+'0 Каталог',exist_ok=True)
for t,L in tops.items():
    c=6;h=-(-len(L)//c);S=Image.new('RGB',(c*400+20,h*300+80),'#DCE6EE');d=ImageDraw.Draw(S);d.text((20,18),t.split(' ',1)[1],font=fh,fill='#004596')
    for i,(nm,q,sz) in enumerate(L):
        im=Image.open(q).convert('RGBA');im.thumbnail((380,240));x,y=20+i%c*400,80+i//c*300;S.paste(im,(x+(380-im.width)//2,y+(240-im.height)//2),im);d.text((x,y+246),nm,font=ft,fill='#0C2A45')
    S.save(O+'0 Каталог/'+t+'.jpg',quality=88)
sz=sum(os.path.getsize(os.path.join(a,b)) for a,_,c in os.walk(O) for b in c);print(n,'картинок',round(sz/1e6),'МБ')
for t in tops:print(t,len(tops[t]),round(sum(os.path.getsize(x[1]) for x in tops[t])/1e6,1),'МБ')
