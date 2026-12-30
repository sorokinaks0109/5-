"""python3 build.py <папка с моделью и движениями>. Модель и движения: OpenGame Game Character Database (halvor-bakke).
Лицензия разрешает их внутри игры, но не раздачу файлов, поэтому сами .glb в репозиторий не кладём."""
import base64,json,sys,os
H=os.path.dirname(os.path.abspath(__file__));G=sys.argv[1];I=H+'/../istochniki/img/k/';A=H+'/../igra/art/';V=H+'/../../trening-8shagov-v2/istochniki/vendor/'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode();r=lambda p:open(p,encoding='utf-8').read()
glb={n:b(f'{G}/{n}.glb') for n in('h','idle','walk','wave','point','shrug','clap','nod','dismiss','look')}
import cv2,numpy as np
p=cv2.imread(I+'z3_pyatno.jpg')[:,770:];m=np.zeros(p.shape[:2],'uint8');m[400:]=(p[400:].max(2)<135)*255;m=cv2.dilate(m,np.ones((17,17)));p=cv2.inpaint(p,m,9,cv2.INPAINT_TELEA) # продолжение склада вправо, без капель масла
pol='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',p,[1,90])[1]).decode()
bg=''.join(f'<div class="bg" data-n="{n}" style="left:{x}px"><img alt="" src="data:image/jpeg;base64,{b(I+"z3_"+n+".jpg")}">'+('<div class="fon"></div>' if n=='vyter' else '<div class="pol zer2"></div><div class="pol pr2"></div>')+'</div>' for n,x in(('pyatno',-170),('mehanik',-190),('vyter',-215),('tablichka',-60)))
f=''.join(f"@font-face{{font-family:{m};font-weight:400 900;src:url(data:font/woff2;base64,{b(A+m.lower()+'-'+k+'.woff2')}) format('woff2');unicode-range:{u}}}" for m in('Golos','Unbounded') for k,u in(('cyrillic','U+0301,U+0400-045F,U+2116'),('latin','U+0000-00FF,U+2013,U+201E,U+2026')))
js=r(H+'/game.js');assert '—' not in js
h=f'<!DOCTYPE html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Проба: масло под погрузчиком</title><style>{f}{r(H+"/style.css")}.pol{{background-image:url({pol})}}</style><body><div id="st">{bg}<canvas id="cv"></canvas><div id="say" aria-live="polite"></div><div id="pan"></div><div id="ld">Мастер уже идёт, подожди немного</div></div><script>{r(V+"three.min.js")}</script><script>{r(V+"GLTFLoader.js")}</script><script>const GLB={json.dumps(glb)},KP={{p:[0,1.715,-.012],r:-.2,s:[1.02,1,1.08]}};\n{js}</script></body></html>'
o=H+'/Проба_Мастер_и_масло.html';open(o,'w',encoding='utf-8').write(h);print(round(os.path.getsize(o)/1e6,1),'МБ')
