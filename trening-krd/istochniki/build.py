# -*- coding: utf-8 -*-
"""Сборка упражнений тренинга «Управление КРД. Путь джедая».

Все тексты карточек, вопросов и пояснений лежат в data.py, в списке EXERCISES.
Поменяйте текст и запустите:  python3 build.py
Файлы упражнений появятся в папке ../uprazhneniya рядом с презентацией.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MECH = os.path.join(HERE, 'mech')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'uprazhneniya')

def rd(name):
    with open(os.path.join(MECH, name), encoding='utf-8') as f:
        return f.read()

HEAD = rd('head.html').replace('</style>', rd('extra.css') + '\n</style>')
COMMON = rd('common.js')

# ---------- разметка для каждой механики ----------
def header(ex):
    return (f'<header><h1>{ex["title"]}</h1><span class="mech">{ex["mech"]}</span>'
            f'<span class="slide">к слайду {ex["slide"]}</span><a href="index.html">Все упражнения</a></header>')

BODY = {
 'sort3': lambda ex: f'''<main><div class="task">{ex["task"]}</div><div id="play" style="display:flex;flex-direction:column;gap:14px"><div class="bar"><div class="progress" id="prog" style="flex:1"></div><span class="score" id="score"></span></div><div class="casebox" id="case"></div><div class="act" id="act"></div><div class="bins" id="bins"></div><div class="why" id="why"></div><div class="bar"><button id="next" style="visibility:hidden">Дальше →</button></div></div><div class="final" id="final" style="display:none"></div></main>''',
 'quiz': lambda ex: f'''<main><div class="task">{ex["task"]}</div><div class="teams" id="teams" style="display:none"><div class="team">Команда 1 <button data-team="0">+1</button><b id="t0">0</b></div><div class="team">Команда 2 <button data-team="1">+1</button><b id="t1">0</b></div></div><div id="play" style="display:flex;flex-direction:column;gap:16px"><div class="bar"><div class="progress" id="prog" style="flex:1"></div><div class="timer" id="tm"></div></div><div class="big" id="q"></div><div class="opts" id="opts"></div><div class="why" id="why"></div><div class="bar"><button id="next" disabled>Дальше →</button></div></div><div class="final" id="final" style="display:none"></div><span id="score"></span></main>''',
 'fish': lambda ex: f'''<main><div class="task">{ex["task"]}</div><div class="fishtop"><div class="fcard" id="fcard"></div><div class="trash" data-zone="none">🗑️ Не причина<small>сама проблема или «кто виноват»</small><div class="chips"></div></div></div><div class="fish" id="fish"></div><div class="why" id="why"></div><div class="bar"><span class="score" id="score"></span><button class="sec" id="again" style="display:none">Собрать заново</button></div><div class="help">Нажмите на кость, куда положить карточку. Если ошиблись, правильная кость подсветится жёлтым, и карточка ляжет туда сама.</div></main>''',
 'why': lambda ex: f'''<main><div class="task">{ex["task"]}</div><div id="app"></div><div class="why" id="why"></div><span class="score" id="score" style="display:none"></span></main>''',
 'cols': lambda ex: f'''<main><div class="task">{ex["task"]}</div><div class="pool" id="pool"></div><div class="cols" id="cols"></div><div class="why" id="why"></div><div class="bar"><button id="bCheck">Проверить</button><button class="sec" id="bFix">Исправить ошибки</button><button class="sec" id="bAns">Показать ответы</button><button class="sec" id="bRe">Заново</button><span class="score" id="score"></span></div><div class="help">Нажмите на карточку, потом на колонку, куда её положить. Или перетащите мышкой.</div></main>''',
 'pick': lambda ex: f'''<main><div class="task">{ex["task"]}</div><div id="play" style="display:flex;flex-direction:column;gap:14px"><div class="bar"><div class="progress" id="prog" style="flex:1"></div><span class="score" id="score"></span></div><div class="casebox" id="case"></div><div class="popts" id="popts"></div><div class="why" id="why"></div><div class="bar"><button id="next" style="visibility:hidden">Дальше →</button></div></div><div class="final" id="final" style="display:none"></div></main>''',
 'race': lambda ex: f'''<main><div class="task">{ex["task"]}</div><div class="track space" id="track"><span class="flag">🪐</span><span class="car" id="car">🛸</span></div><div id="play" style="display:flex;flex-direction:column;gap:16px"><div class="big" id="q"></div><div class="opts" id="opts"></div><div class="why" id="why"></div><div class="bar"><button id="next" disabled>Дальше →</button><button class="hint" id="hint">Подсказка 50/50</button></div></div><div class="final" id="final" style="display:none"></div><span id="score"></span></main>''',
}

RACE_RANK = '''
function rankHtml(ok,n){var R=[[.9,'🟢','Магистр-джедай'],[.7,'🔵','Рыцарь-джедай'],[.5,'🟣','Падаван'],[0,'⚪','Юнлинг']];var p=n?ok/n:0;for(var i=0;i<R.length;i++)if(p>=R[i][0])return '<span class="rank" style="display:block;margin:4px 0 10px">'+R[i][1]+' Звание группы: '+R[i][2]+'</span>'}
'''

def script(ex):
    m = ex['kind']
    if m in ('quiz', 'cols'):
        return rd(m + '.js')
    if m == 'race':
        s = rd('race.js')
        s = s.replace("'Верно! Болид едет дальше. '", "'Верно! Корабль летит дальше. '")
        s = s.replace("'Пит-стоп! Правильный ответ: '", "'Мимо цели! Правильный ответ: '")
        s = s.replace("🏁 Финиш! Верных ответов<b>${ok} из ${N}</b>", "🌟 Испытание пройдено! Верных ответов<b>${ok} из ${N}</b>${rankHtml(ok,N)}")
        s = s.replace("'Это уровень чемпионов!'", "'Да пребудет с вами сила!'")
        s = s.replace("'Хорошая гонка, но пара пит-стопов была лишней.'", "'Хороший полёт, но пару тем стоит повторить.'")
        s = s.replace("'Гонка тяжёлая, повторим материал.'", "'Путь джедая только начинается: повторим материал.'")
        s = s.replace("Ещё заезд", "Ещё раз").replace("'К финишу 🏁'", "'К цели 🪐'")
        s = s.replace("['🎉','⭐','🏁','✨']", "['✨','⭐','🌟','💫']")
        assert 'rankHtml' in s and 'Корабль' in s
        return s + RACE_RANK
    return COMMON + rd(m + '.js')

def page(ex):
    data = json.dumps(ex['data'], ensure_ascii=False)
    return (HEAD.replace('{{TITLE}}', ex['title']) + '\n<body>' + header(ex) + BODY[ex['kind']](ex)
            + '<script>const DATA=' + data + ';\n' + script(ex) + '</script></body></html>')

def hub(exs):
    links = ''.join(f'<a href="{e["file"]}"><small>Слайд {e["slide"]}</small><span>{e["title"]}</span><em>{e["mech"]}</em></a>' for e in exs)
    return (HEAD.replace('{{TITLE}}', 'Упражнения: Путь джедая') + '\n<body><header><h1>Упражнения к тренингу «Управление КРД. Путь джедая»</h1></header>'
            f'<main><div class="hub">{links}</div></main></body></html>')

from data import EXERCISES

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for ex in EXERCISES:
        with open(os.path.join(OUT, ex['file']), 'w', encoding='utf-8') as f:
            f.write(page(ex))
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(hub(EXERCISES))
    print('Готово:', len(EXERCISES), 'упражнений в', os.path.abspath(OUT))
