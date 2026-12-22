"""Пилот нового оформления тренинга «8 шагов»: титул, программа, обложка раздела, 5С (интерактив), 8 шагов, СОП (интерактив).
Собирает pilot.html (с путями к файлам) и ../Пилот_8_шагов.html (всё внутри, одним файлом)."""
import os, re, base64, json
H = os.path.dirname(os.path.abspath(__file__))
A = '../assets/'          # картинки fal для 5С и СОП
TOTAL = 52                # всего слайдов в полном тренинге (для номеров в шапке)

CSS = r'''
@font-face{font-family:'Manrope';font-weight:400 800;src:url(fonts/manrope-cyr.woff2) format('woff2');unicode-range:U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:'Manrope';font-weight:400 800;src:url(fonts/manrope-lat.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+2190-21FF}
:root{--blue:#0B5CAD;--blue2:#1673D1;--navy:#0A2A57;--orange:#F36F21;--sky:#EAF2FB;--sky2:#D6E7F8;--line:#E2EBF5;--muted:#5D6E82;--ink:#14263B;--ok:#1E9E62;--bad:#D9432F;
 --f:'Manrope','Segoe UI',Arial,sans-serif;--sh:0 14px 34px rgba(11,53,112,.10)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden;background:#DCE6F2;font-family:var(--f);color:var(--ink)}
#stage{position:absolute;left:50%;top:50%;width:1600px;height:900px;transform-origin:center;background:#fff;overflow:hidden;box-shadow:0 20px 60px rgba(10,42,87,.25)}
.slide{position:absolute;inset:0;opacity:0;visibility:hidden;transition:opacity .45s;background:#fff}
.slide.active{opacity:1;visibility:visible}
.f{opacity:0;transform:translateY(22px);transition:opacity .6s cubic-bezier(.2,.7,.2,1),transform .6s cubic-bezier(.2,.7,.2,1)}
.f.on{opacity:1;transform:none}
.f.fl{transform:translateX(-40px)}.f.fr{transform:translateX(40px)}.f.zm{transform:scale(.92)}.f.fl.on,.f.fr.on,.f.zm.on{transform:none}
/* шапка */
.hdr{position:absolute;left:64px;right:64px;top:34px;height:40px;display:flex;align-items:center;gap:22px;z-index:5}
.hdr img{height:34px}.hdr .br{font-size:13px;font-weight:800;letter-spacing:.16em;color:var(--navy);text-transform:uppercase;line-height:1.2}
.hdr .crumbs{margin-left:auto;margin-right:auto;font-size:13px;font-weight:700;letter-spacing:.14em;color:#8AA0BA;text-transform:uppercase}
.hdr .crumbs b{color:var(--orange);font-weight:800}
.hdr .num{font-size:15px;font-weight:700;color:#8AA0BA;letter-spacing:.06em}.hdr .num b{color:var(--navy)}
.ttl{position:absolute;left:64px;top:104px;right:420px;z-index:4}
.ttl .k{font-size:15px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--orange)}
.ttl h2{font-size:50px;line-height:1.08;font-weight:800;color:var(--navy);letter-spacing:-.015em;margin-top:8px}
.ttl p{font-size:22px;color:var(--muted);margin-top:12px;line-height:1.4}
/* стеклянный декор справа */
.glass{position:absolute;right:0;top:0;width:560px;height:330px;z-index:1;pointer-events:none}
.foot{position:absolute;left:64px;right:64px;bottom:26px;font-size:13px;color:#9AACC2;display:flex;justify-content:space-between;z-index:5}
.card{background:#fff;border:1px solid var(--line);border-radius:22px;box-shadow:var(--sh)}
.pill{display:inline-flex;align-items:center;gap:8px;background:var(--sky);color:var(--blue);font-weight:800;font-size:15px;letter-spacing:.04em;padding:7px 14px;border-radius:30px}
.btn{font-family:var(--f);font-weight:800;font-size:19px;border:0;border-radius:40px;padding:15px 30px;cursor:pointer;color:#fff;background:var(--orange);box-shadow:0 10px 22px rgba(243,111,33,.32);transition:transform .15s}
.btn:hover{transform:translateY(-2px)}.btn.ghost{background:#fff;color:var(--blue);border:2px solid var(--sky2);box-shadow:none}
/* навигация */
#nav{position:fixed;right:22px;bottom:16px;display:flex;gap:6px;align-items:center;z-index:50;background:#fff;border-radius:40px;padding:6px;box-shadow:0 8px 24px rgba(11,53,112,.18);opacity:.55;transition:.25s}
#nav:hover{opacity:1}body.idle #nav{opacity:0;pointer-events:none}
#nav button{width:42px;height:42px;border-radius:50%;border:0;background:var(--orange);color:#fff;font:700 22px/1 var(--f);cursor:pointer}
#nav span{font:700 15px var(--f);color:var(--navy);padding:0 8px;min-width:62px;text-align:center}

/* ===== титул ===== */
#cover .panel{position:absolute;right:0;top:0;bottom:0;width:860px;background:linear-gradient(150deg,#1673D1 0%,#0B5CAD 45%,#0A3570 100%);clip-path:polygon(22% 0,100% 0,100% 100%,0 100%)}
#cover .gl{position:absolute;inset:0;pointer-events:none}
#cover .l{position:absolute;left:72px;top:150px;width:720px;z-index:3}
#cover .l .brand{display:flex;align-items:center;gap:16px;font-size:14px;font-weight:800;letter-spacing:.16em;color:var(--navy);text-transform:uppercase}
#cover .l .brand img{height:44px}
#cover h1{font-size:76px;line-height:1.02;font-weight:800;color:var(--navy);letter-spacing:-.025em;margin-top:52px}
#cover h1 span{color:var(--orange);display:block;font-size:46px;letter-spacing:-.01em;margin-top:14px;line-height:1.1}
#cover .sub{font-size:22px;color:var(--muted);margin-top:24px;line-height:1.45}
#cover .stats{display:flex;gap:0;margin-top:46px}
#cover .stats div{padding:0 34px;border-left:2px solid var(--line)}#cover .stats div:first-child{padding-left:0;border:0}
#cover .stats b{display:block;font-size:46px;font-weight:800;color:var(--blue);letter-spacing:-.02em}
#cover .stats span{font-size:16px;color:var(--muted)}
#cover .go{position:absolute;left:72px;bottom:70px;z-index:3}
#stairs{position:absolute;right:70px;bottom:110px;width:640px;height:560px;z-index:3}
#stairs .st{position:absolute;bottom:0;width:66px;border-radius:14px 14px 4px 4px;background:linear-gradient(180deg,#ffffff 0%,#D6E7F8 100%);box-shadow:0 18px 30px rgba(0,0,0,.18);transform-origin:bottom;transform:scaleY(0);transition:transform .7s cubic-bezier(.2,1.25,.4,1)}
#stairs .st.on{transform:scaleY(1)}
#stairs .st i{position:absolute;left:0;right:0;top:12px;text-align:center;font:800 26px var(--f);color:var(--blue);font-style:normal}
#stairs .st.last{background:linear-gradient(180deg,#FFB37E 0%,#F36F21 100%)}#stairs .st.last i{color:#fff}
#stairs .flag{position:absolute;opacity:0;transform:translateY(20px) scale(.6);transition:.6s cubic-bezier(.2,1.4,.4,1)}#stairs .flag.on{opacity:1;transform:none}
#stairs .cap{position:absolute;color:#fff;font-size:15px;font-weight:700;opacity:0;transition:opacity .5s;white-space:nowrap}#stairs .cap.on{opacity:.9}

/* ===== программа ===== */
.prog6{position:absolute;left:64px;right:64px;top:330px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.prog6 .card{padding:24px 26px 22px;position:relative;min-height:240px}
.prog6 .n{font-size:44px;font-weight:800;color:var(--sky2);letter-spacing:-.02em;line-height:1}
.prog6 .t{position:absolute;right:22px;top:24px;font-size:15px;font-weight:800;color:var(--orange);background:#FFF1E7;border-radius:20px;padding:5px 12px}
.prog6 h3{font-size:23px;color:var(--navy);margin-top:12px;line-height:1.25}
.prog6 p{font-size:18px;color:var(--muted);margin-top:10px;line-height:1.4}
.goal{position:absolute;left:64px;right:64px;top:218px;display:flex;align-items:center;gap:18px;background:linear-gradient(90deg,#0B5CAD,#1673D1);color:#fff;border-radius:18px;padding:18px 26px;font-size:21px;font-weight:600;box-shadow:var(--sh)}
.goal b{font-size:14px;letter-spacing:.14em;text-transform:uppercase;opacity:.8;white-space:nowrap}

/* ===== обложка раздела ===== */
.sec .bg{position:absolute;inset:0;background:linear-gradient(150deg,#1673D1 0%,#0B5CAD 50%,#0A3570 100%)}
.sec .num{position:absolute;left:60px;bottom:-80px;font-size:460px;font-weight:800;color:transparent;-webkit-text-stroke:2px #ffffff22;line-height:1;letter-spacing:-.04em}
.sec .tx{position:absolute;left:80px;top:200px;width:700px;color:#fff;z-index:3}
.sec .tx .pill{background:#ffffff22;color:#fff}
.sec .tx h2{font-size:84px;line-height:1.02;font-weight:800;letter-spacing:-.025em;margin-top:26px}
.sec .tx ul{list-style:none;margin-top:34px}.sec .tx li{font-size:28px;line-height:1.5;padding-left:34px;position:relative;opacity:.95}
.sec .tx li:before{content:'';position:absolute;left:4px;top:17px;width:12px;height:12px;border-radius:50%;background:#FFB37E}
.sec .pic{position:absolute;right:90px;top:140px;width:620px;height:620px;border-radius:40px;background:#fff;box-shadow:0 40px 80px rgba(0,0,0,.25);overflow:hidden;z-index:3}
.sec .pic img{width:100%;height:100%;object-fit:cover}

/* ===== 8 шагов ===== */
.ph3{position:absolute;left:64px;right:64px;top:270px;display:grid;grid-template-columns:3fr 2fr 3fr;gap:18px}
.ph3 .ph{border-radius:14px;padding:10px 16px;color:#fff;font-weight:800;font-size:15px;letter-spacing:.06em;text-transform:uppercase}
.st8{position:absolute;left:64px;right:64px;top:340px;display:grid;grid-template-columns:repeat(8,1fr);gap:18px}
.st8 .s{position:relative;text-align:center}
.st8 .c{width:86px;height:86px;border-radius:50%;margin:0 auto;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800;color:#fff;box-shadow:0 12px 24px rgba(11,92,173,.25);position:relative;z-index:2}
.st8 h4{font-size:19px;color:var(--navy);margin-top:18px;line-height:1.25}
.st8 p{font-size:15.5px;color:var(--muted);margin-top:8px;line-height:1.35}
.st8 .ln{position:absolute;left:calc(50% + 43px);top:43px;width:calc(100% - 68px);height:3px;background:linear-gradient(90deg,var(--sky2),var(--sky2));z-index:1}
.st8 .s:last-child .ln{display:none}
.back7{position:absolute;left:64px;right:64px;top:640px;display:flex;gap:22px}
.back7 .card{flex:1;padding:20px 24px;font-size:18px;line-height:1.45;color:var(--ink)}
.back7 b{color:var(--navy)}

/* ===== 5С ===== */
#s5 .desk{position:absolute;left:64px;top:250px;width:1000px;height:562px;border-radius:26px;overflow:hidden;box-shadow:var(--sh);background:#E9EEF3}
#s5 .desk>img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
#s5 .it{position:absolute;cursor:pointer;transition:left .8s cubic-bezier(.3,1.2,.4,1),top .8s cubic-bezier(.3,1.2,.4,1),transform .8s cubic-bezier(.3,1.2,.4,1),opacity .4s;filter:drop-shadow(0 8px 10px rgba(0,0,0,.25))}
#s5 .it img{display:block;width:100%;height:auto;pointer-events:none}
#s5 .it.gone{opacity:0;pointer-events:none}
#s5 .it.shk{animation:shk .4s}@keyframes shk{0%,100%{translate:0}25%{translate:-8px 0}75%{translate:8px 0}}
#s5 .slot{position:absolute;border:3px dashed #0B5CAD88;border-radius:16px;opacity:0;transition:opacity .5s;pointer-events:none}
#s5 .slot span{position:absolute;left:8px;top:-26px;font-size:13px;font-weight:800;color:var(--blue);background:#fff;padding:2px 8px;border-radius:8px;white-space:nowrap}
#s5.p2 .slot,#s5.p4 .slot,#s5.p5 .slot{opacity:1}#s5.p4 .slot,#s5.p5 .slot{border-style:solid;border-color:#F36F21aa}
#s5 .dirt{position:absolute;border-radius:50%;background:radial-gradient(circle,#8b6b4a88,#8b6b4a00 70%);transition:opacity .4s;pointer-events:none}
#s5 .wipe{position:absolute;top:0;bottom:0;width:180px;left:-200px;background:linear-gradient(90deg,transparent,#ffffffcc,transparent);pointer-events:none}
#s5 .wipe.go{animation:wipe 1.8s ease-in-out forwards}@keyframes wipe{to{left:1040px}}
#s5 .bin{position:absolute;right:20px;bottom:16px;width:120px;z-index:3}
#s5 .redz{position:absolute;left:18px;bottom:16px;width:230px;height:150px;border:3px dashed var(--bad);border-radius:18px;background:#FDECE9aa;z-index:1}
#s5items{position:absolute;inset:0;z-index:3}#s5 .wipe{z-index:4}
#s5 .redz b{position:absolute;left:12px;top:8px;font-size:13px;letter-spacing:.1em;color:var(--bad)}
#s5 .side{position:absolute;left:1092px;right:64px;top:250px;display:flex;flex-direction:column;gap:10px}
#s5 .sb{display:flex;align-items:center;gap:14px;text-align:left;font-family:var(--f);background:#fff;border:2px solid var(--line);border-radius:18px;padding:12px 16px;cursor:pointer;transition:.2s}
#s5 .sb i{flex:none;width:44px;height:44px;border-radius:50%;background:var(--sky);color:var(--blue);font:800 20px/44px var(--f);text-align:center;font-style:normal}
#s5 .sb b{display:block;font-size:19px;color:var(--navy)}#s5 .sb span{display:block;font-size:14px;color:var(--muted);margin-top:2px}
#s5 .sb.cur{border-color:var(--orange);box-shadow:0 0 0 4px #FFE2CF}#s5 .sb.cur i{background:var(--orange);color:#fff}
#s5 .sb.done i{background:var(--ok);color:#fff}#s5 .sb:disabled{opacity:.45;cursor:default}
#s5 .tip{background:var(--navy);color:#fff;border-radius:18px;padding:16px 18px;font-size:17px;line-height:1.45;min-height:96px}
#s5 .tip b{color:#FFB37E}
#s5 .toast{position:absolute;left:50%;top:22px;transform:translateX(-50%);background:var(--navy);color:#fff;font-weight:700;font-size:17px;padding:10px 18px;border-radius:30px;opacity:0;transition:.3s;z-index:9;white-space:nowrap;pointer-events:none}
#s5 .toast.on{opacity:1}
#s5 .std{position:absolute;left:290px;bottom:18px;width:330px;background:#fff;border-radius:16px;padding:12px 14px;box-shadow:var(--sh);font-size:14px;line-height:1.4;opacity:0;transform:translateY(-10px);transition:.5s;z-index:4;pointer-events:none}
#s5.p4 .std,#s5.p5 .std{opacity:1;transform:none}
#s5 .std b{display:block;font-size:13px;letter-spacing:.1em;color:var(--orange);text-transform:uppercase;margin-bottom:4px}
#s5 .score{position:absolute;right:20px;top:20px;width:230px;background:#fff;border-radius:16px;padding:12px 14px;box-shadow:var(--sh);opacity:0;transition:.5s;z-index:5;pointer-events:none}
#s5.p5 .score{opacity:1}
#s5 .score b{display:block;font-size:13px;letter-spacing:.1em;color:var(--ok);text-transform:uppercase}#s5 .score div{font-size:40px;font-weight:800;color:var(--ok)}

/* ===== СОП ===== */
#sop .form{position:absolute;left:64px;top:250px;width:1060px;bottom:44px;border-radius:24px;overflow:hidden;box-shadow:var(--sh);border:1px solid var(--line);background:#fff}
#sop .fh{display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr;background:var(--navy);color:#fff}
#sop .fh div{padding:12px 16px;border-right:1px solid #ffffff22;font-size:15px;line-height:1.3}#sop .fh b{display:block;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#FFB37E}
#sop .rows{display:flex;flex-direction:column}
#sop .row{display:grid;grid-template-columns:44px 108px 1.5fr 1fr 80px 1.6fr;align-items:center;border-bottom:1px solid var(--line);min-height:92px;transition:background .3s}
#sop .row.hov{background:#FFF3EA}
#sop .row>div{padding:8px 12px;font-size:16px;line-height:1.3}
#sop .row .no{font-size:24px;font-weight:800;color:var(--sky2);text-align:center}
#sop .row .pic{height:84px;padding:6px}#sop .row .pic img{height:100%;width:100%;object-fit:contain}
#sop .row .what{font-weight:800;color:var(--navy);font-size:17px}
#sop .row .em{color:#B9C8D8;font-style:italic;font-weight:400}
#sop .row.ok .no{color:var(--ok)}
#sop .row .t{font-weight:800;color:var(--blue);font-size:18px}
#sop .row .key{font-size:14.5px;color:var(--muted)}
#sop .row .fill{opacity:0;transform:translateX(-14px);transition:.5s}#sop .row.ok .fill{opacity:1;transform:none}
#sop .colh{display:grid;grid-template-columns:44px 108px 1.5fr 1fr 80px 1.6fr;background:var(--sky);font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
#sop .colh div{padding:8px 12px}
#sop .pile{position:absolute;left:1150px;right:64px;top:250px;display:flex;flex-direction:column;gap:10px}
#sop .op{display:flex;align-items:center;gap:12px;background:#fff;border:2px solid var(--line);border-radius:16px;padding:8px 12px 8px 8px;cursor:grab;user-select:none;touch-action:none;box-shadow:0 6px 14px rgba(11,92,173,.08);font-size:16px;font-weight:700;color:var(--navy)}
#sop .op img{width:64px;height:64px;object-fit:contain;flex:none;pointer-events:none}
#sop .op.drag{position:fixed;z-index:99;cursor:grabbing;box-shadow:0 20px 40px rgba(10,42,87,.3);pointer-events:none}
#sop .op.shk{animation:shk .4s}
#sop .total{margin-top:6px;background:var(--navy);color:#fff;border-radius:16px;padding:12px 16px}
#sop .total b{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:#FFB37E}
#sop .bar{height:14px;background:#ffffff22;border-radius:8px;margin-top:8px;position:relative;overflow:hidden}
#sop .bar i{position:absolute;left:0;top:0;bottom:0;width:0;background:#7BE3A8;border-radius:8px;transition:width .6s}
#sop .bar em{position:absolute;top:-2px;bottom:-2px;width:3px;background:#FFB37E}
#sop .tt{font-size:22px;font-weight:800;margin-top:6px}
#sop .stamp{position:absolute;left:1160px;top:420px;width:376px;transform:rotate(-8deg) scale(.4);opacity:0;color:var(--ok);border:7px solid var(--ok);border-radius:16px;padding:10px 24px;font-size:30px;font-weight:800;text-transform:uppercase;background:#fffffff2;transition:.5s cubic-bezier(.2,1.5,.4,1);z-index:9;text-align:center;line-height:1.15}
#sop .stamp.on{opacity:1;transform:rotate(-8deg) scale(1)}
#sop .toast{position:absolute;left:600px;top:200px;transform:translateX(-50%);background:var(--navy);color:#fff;font-weight:700;font-size:17px;padding:10px 18px;border-radius:30px;opacity:0;transition:.3s;z-index:9;white-space:nowrap;pointer-events:none}
#sop .toast.on{opacity:1}
'''

GLASS = '''<svg class="glass" viewBox="0 0 560 330"><defs><linearGradient id="gg%(i)s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1673D1" stop-opacity=".22"/><stop offset="1" stop-color="#0B5CAD" stop-opacity=".02"/></linearGradient></defs>
<polygon points="300,0 560,0 560,250" fill="url(#gg%(i)s)"/><polygon points="420,0 560,0 560,140" fill="#0B5CAD" fill-opacity=".10"/>
<polygon points="180,0 330,0 560,300 560,330" fill="url(#gg%(i)s)" opacity=".7"/>
<path d="M240 0 L560 290" stroke="#1673D1" stroke-opacity=".25" stroke-width="1.5"/><path d="M380 0 L560 160" stroke="#F36F21" stroke-opacity=".45" stroke-width="2"/></svg>'''


def hdr(num, crumbs):
    return ('<div class="hdr"><img src="img/logo.svg" alt=""><div class="br">8 шагов<br>решения проблем</div>'
            '<div class="crumbs">%s</div><div class="num"><b>%02d</b> / %d</div></div>' % (crumbs, num, TOTAL))


def ttl(k, h, p=''):
    return '<div class="ttl"><div class="k">%s</div><h2>%s</h2>%s</div>' % (k, h, '<p>%s</p>' % p if p else '')


S = []
# ---------- 1. титул ----------
stairs = ''
names = ['Проблема', 'Данные', 'Причины', 'Идеи', 'Выбор', 'План', 'Внедрение', 'Стандарт']
for k in range(8):
    h = 70 + k * 52
    stairs += '<div class="st f%s" data-d="%d" style="left:%dpx;height:%dpx"><i>%d</i></div>' % (' last' if k == 7 else '', 260 if k else 900, k * 76, h, k + 1)
stairs += ('<svg class="flag f" data-d="300" style="left:%dpx;bottom:%dpx;width:70px;height:90px" viewBox="0 0 70 90"><path d="M10 88 V6" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
           '<path d="M12 8 L62 20 L12 34 Z" fill="#FFB37E"/></svg>') % (7 * 76 + 10, 70 + 7 * 52 + 2)
S.append('''<section class="slide" id="cover" data-title="Титул">
 <div class="panel"></div>
 <svg class="gl" viewBox="0 0 1600 900"><path d="M930 0 L1600 620" stroke="#fff" stroke-opacity=".14" stroke-width="2"/><path d="M1100 0 L1600 420" stroke="#fff" stroke-opacity=".10" stroke-width="2"/>
  <path d="M1250 900 L1600 520" stroke="#FFB37E" stroke-opacity=".5" stroke-width="2"/><polygon points="1300,0 1600,0 1600,300" fill="#fff" fill-opacity=".06"/></svg>
 <div class="l">
  <div class="brand f"><img src="img/logo.svg" alt="">ООО «Газпромнефть-Снабжение» · операционная эффективность</div>
  <h1 class="f">8 шагов решения проблем<span>инструменты бережливого производства</span></h1>
  <div class="sub f">Потери · 5С · 5W1H · диаграмма Исикавы · матрица 2×2 · СОП</div>
  <div class="stats f"><div><b>8</b><span>шагов метода</span></div><div><b>6</b><span>инструментов</span></div><div><b>90</b><span>минут</span></div></div>
 </div>
 <button class="btn go f" id="go">Начать →</button>
 <div id="stairs">''' + stairs + '''</div>
</section>''')

# ---------- 2. программа ----------
PR = [('9 мин', 'Откуда взялась методология', 'История и НМД компании. Проблема = возможность, стенд визуального управления'),
      ('16 мин', 'Где прячутся проблемы', '8 видов потерь, советский и мировой опыт, 5С'),
      ('20 мин', 'Шаги 1–2: проблема и данные', 'Кейс тренинга. 5W1H, хронометраж, цель по SMART'),
      ('16 мин', 'Шаг 3: корневые причины', 'Диаграмма Исикавы, «5 почему»'),
      ('20 мин', 'Шаги 4–8: от решения к стандарту', 'Мозговой штурм, матрица 2×2, план, мониторинг, СОП, отчёт А3'),
      ('10 мин', 'Проверим себя', 'Сборка 8 шагов, итоговый тест')]
cards = ''.join('<div class="card f" data-d="380"><div class="n">%02d</div><div class="t">%s</div><h3>%s</h3><p>%s</p></div>' % (k + 1, t, h, p) for k, (t, h, p) in enumerate(PR))
S.append('''<section class="slide" data-title="Цель и программа">''' + (GLASS % {'i': 2}) + hdr(2, 'Введение') + ttl('Введение', 'Цель и программа') + '''
 <div class="goal f"><b>Цель</b>Научиться решать сложные рабочие проблемы по 8-шаговому методу и применять инструменты бережливого производства на каждом шаге</div>
 <div class="prog6">''' + cards + '''</div>
 <div class="foot"><span>90 минут · онлайн</span><span></span></div>
</section>''')

# ---------- 3. обложка раздела ----------
S.append('''<section class="slide sec" data-title="Раздел 2: Где прячутся проблемы">
 <div class="bg"></div><div class="num">02</div>
 <div class="tx"><span class="pill f">Раздел 2</span><h2 class="f">Где прячутся проблемы</h2>
  <ul><li class="f">ценность и 8 видов потерь</li><li class="f">5С: сделать потери видимыми</li><li class="f">практика: найди потерю на складе</li></ul></div>
 <div class="pic f zm"><img src="img/razdel2.webp" alt=""></div>
</section>''')

# ---------- 4. 5С интерактив ----------
S.append('''<section class="slide" id="s5" data-title="5С: наводим порядок">''' + (GLASS % {'i': 4}) + hdr(18, '02 · Где прячутся <b>проблемы</b>') + ttl('02 · Практика', '5С на одном столе', 'Нажимайте шаги по очереди и наведите порядок') + '''
 <div class="desk"><img class="bg" src="''' + A + '''s5_stol.png" alt="">
  <div class="redz"><b>ЗОНА КРАСНЫХ ЯРЛЫКОВ</b></div>
  <img class="bin" src="''' + A + '''s5_korzina.png" alt="">
  <div id="s5slots"></div><div id="s5dirt"></div><div id="s5items"></div><div class="wipe" id="s5wipe"></div>
  <div class="std"><b>Стандарт места</b>Фото «как должно быть» на столе, у каждой вещи подписанное место. Пусто — вещь взяли и не вернули.</div>
  <div class="score"><b>Аудит 5С</b><div id="s5score">3 / 5</div>Проверка раз в неделю, итог на стенде</div>
  <div class="toast" id="s5toast"></div>
 </div>
 <div class="side">
  <button class="sb cur" data-p="1"><i>1</i><div><b>Сортировка</b><span>убрать лишнее: нажимайте на ненужное</span></div></button>
  <button class="sb" data-p="2" disabled><i>2</i><div><b>Порядок</b><span>у каждой вещи своё место</span></div></button>
  <button class="sb" data-p="3" disabled><i>3</i><div><b>Чистота</b><span>уборка = осмотр</span></div></button>
  <button class="sb" data-p="4" disabled><i>4</i><div><b>Стандарт</b><span>правила для шагов 1–3</span></div></button>
  <button class="sb" data-p="5" disabled><i>5</i><div><b>Совершенствование</b><span>поддерживать и улучшать</span></div></button>
  <div class="tip" id="s5tip"><b>Сортировка.</b> Найдите на столе то, что не нужно для работы, и нажмите. Сломанное и мусор уйдут в корзину, сомнительное получит красный ярлык.</div>
 </div>
</section>''')

# ---------- 5. 8 шагов ----------
STEPS = [('Формулировка проблемы', 'Что, где, когда, сколько?'), ('Сбор информации', 'Какие данные? Цель по SMART'),
         ('Корневые причины', 'Какие настоящие причины?'), ('Варианты решений', 'Какие есть идеи?'), ('Выбор решения', 'Что даст эффект с учётом рисков?'),
         ('План мероприятий', 'Что, кто, к какому сроку?'), ('Реализация и мониторинг', 'Идём ли к цели?'), ('Стандартизация', 'Сработало? Где ещё применить?')]
COL = ['#0B5CAD'] * 3 + ['#1673D1'] * 2 + ['#F36F21'] * 3
st8 = ''.join('<div class="s f" data-d="%d"><div class="ln"></div><div class="c" style="background:%s">%d</div><h4>%s</h4><p>%s</p></div>' % (500 if k else 700, COL[k], k + 1, a, b) for k, (a, b) in enumerate(STEPS))
S.append('''<section class="slide" data-title="8 шагов: обзор">''' + (GLASS % {'i': 5}) + hdr(21, '03 · Проблема <b>и данные</b>') + ttl('03 · Метод', '8-шаговый метод решения проблем', 'Результат каждого шага сразу заносим в отчёт А3 по шаблону Ш-00.05-21') + '''
 <div class="ph3"><div class="ph f" style="background:#0B5CAD">Шаги 1–3 · проблема и причины</div><div class="ph f" style="background:#1673D1">Шаги 4–5 · решения</div><div class="ph f" style="background:#F36F21">Шаги 6–8 · внедрение</div></div>
 <div class="st8">''' + st8 + '''</div>
 <div class="back7"><div class="card f"><b>Цель не достигнута?</b> С шага 7 возвращаемся к шагам 1–2: значит, проблему сформулировали или измерили неточно.</div>
  <div class="card f"><b>Кто решает:</b> один сотрудник, команда с лидером или команда с модератором. Метод тот же.</div></div>
 <div class="foot"><span>М-00.05-10 «8-шаговый метод решения проблем для непроизводственных ДО и КЦ», разделы 4–5</span><span></span></div>
</section>''')

# ---------- 6. СОП интерактив ----------
S.append('''<section class="slide" id="sop" data-title="СОП: собираем стандарт">''' + (GLASS % {'i': 6}) + hdr(43, '05 · От решения <b>к стандарту</b>') + ttl('05 · Шаг 8 · практика', 'Собираем СОП «Приёмка МТР»', 'Перетащите операции по порядку: строка заполнится сама') + '''
 <div class="form">
  <div class="fh"><div><b>СОП</b>Приёмка МТР на центральном складе</div><div><b>Цель</b>принять за 2 рабочих дня</div><div><b>Область</b>все поставки МТР</div><div><b>Версия</b>1.0 · с исполнителями</div></div>
  <div class="colh"><div>№</div><div>Как выглядит</div><div>Что делаем</div><div>Кто</div><div>Время</div><div>Ключевая точка</div></div>
  <div class="rows" id="soprows"></div>
 </div>
 <div class="pile" id="soppile"></div>
 <div class="stamp" id="sopstamp">СОП готова<br><span style="font-size:19px;text-transform:none">13 часов ≈ 1,6 дня<br>при нормативе 2 дня</span></div>
 <div class="toast" id="soptoast"></div>
</section>''')

JS = r'''
(function(){
const st=document.getElementById('stage');
function fit(){const k=Math.min(innerWidth/1600,innerHeight/900);st.style.transform=`translate(-50%,-50%) scale(${k})`}
addEventListener('resize',fit);fit();
const slides=[...st.querySelectorAll('.slide')];let i=0,autoT;
const pend=s=>[...s.querySelectorAll('.f:not(.on)')];
function auto(){clearTimeout(autoT);const p=pend(slides[i]);if(!p.length)return;const e=p[0];autoT=setTimeout(()=>{e.classList.add('on');auto()},+(e.dataset.d||420))}
function show(n,all){clearTimeout(autoT);slides[i].classList.remove('active');i=Math.max(0,Math.min(slides.length-1,n));const s=slides[i];s.classList.add('active');
 s.querySelectorAll('.f').forEach(f=>f.classList.toggle('on',!!all));document.getElementById('cnt').textContent=(i+1)+' / '+slides.length;history.replaceState(null,'','#'+(i+1));
 const fn=window['init_'+s.id];if(fn)fn(!!all);if(!all)auto()}
function next(){const f=pend(slides[i]);if(f.length){clearTimeout(autoT);f.forEach(x=>x.classList.add('on'));return}show(i+1)}
function prev(){show(i-1,true)}
window.__showAll=n=>show(n,true);
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();next()}if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();prev()}});
document.getElementById('pv').onclick=prev;document.getElementById('nx').onclick=next;document.getElementById('go').onclick=()=>show(1);
let idleT;const wake=()=>{document.body.classList.remove('idle');clearTimeout(idleT);idleT=setTimeout(()=>document.body.classList.add('idle'),2500)};
['pointermove','pointerdown','keydown'].forEach(ev=>addEventListener(ev,wake,{passive:true}));wake();
const h=+location.hash.slice(1);show(h>0?h-1:0);

/* ======== 5С ======== */
const A=window.A5||'';
// x,y,w,rot на беспорядке; tx,ty,tw,trot на своём месте; kind: need | trash | red
const AR={"noutbuk": 0.998, "dokumenty": 0.475, "stopka": 0.731, "papka": 0.681, "kruzhka": 1.062, "stepler": 0.89, "ruchki": 1.898, "skomkannaya": 0.931, "kalkulyator_slom": 0.873, "zaryadka": 0.629, "telefon_star": 0.777};
const IT=[
 {id:'noutbuk',x:420,y:150,w:290,r:-10,tx:330,ty:110,tw:290,tr:0,kind:'need',slot:'ноутбук'},
 {id:'dokumenty',x:590,y:40,w:300,r:15,tx:680,ty:190,tw:150,tr:0,kind:'need',swap:'stopka',slot:'входящие'},
 {id:'papka',x:90,y:250,w:160,r:-25,tx:40,ty:40,tw:140,tr:0,kind:'need',slot:'папки'},
 {id:'kruzhka',x:700,y:330,w:100,r:0,tx:860,ty:200,tw:90,tr:0,kind:'need',slot:'кружка'},
 {id:'stepler',x:240,y:410,w:120,r:35,tx:690,ty:370,tw:110,tr:0,kind:'need',slot:'степлер'},
 {id:'ruchki',x:880,y:40,w:90,r:-12,tx:210,ty:30,tw:80,tr:0,kind:'need',slot:'ручки'},
 {id:'skomkannaya',x:540,y:420,w:90,r:0,kind:'trash'},{id:'kalkulyator_slom',x:40,y:70,w:140,r:22,kind:'trash'},
 {id:'zaryadka',x:760,y:430,w:160,r:-14,kind:'trash'},{id:'telefon_star',x:450,y:20,w:90,r:30,kind:'red'}];
let p5=1,need5=0,els5={};
function toast5(t){const m=document.getElementById('s5toast');m.textContent=t;m.classList.add('on');clearTimeout(m._t);m._t=setTimeout(()=>m.classList.remove('on'),2200)}
const TIP={1:'<b>Сортировка.</b> Найдите на столе то, что не нужно для работы, и нажмите. Сломанное и мусор уйдут в корзину, сомнительное получит красный ярлык.',
 2:'<b>Порядок.</b> Нажмите «Порядок» ещё раз: у каждой нужной вещи появится своё место. Разрозненные листы соберутся в лоток «входящие».',
 3:'<b>Чистота.</b> Уборка заодно осмотр: протираем стол и сразу видим, что сломалось, протекло или пропало.',
 4:'<b>Стандарт.</b> Места подписаны, рядом фото «как должно быть». Новый сотрудник наведёт тот же порядок без подсказок.',
 5:'<b>Совершенствование.</b> Раз в неделю короткий аудит 5С. Не уборка к проверке, а привычка: пусто на месте степлера — его взяли и не вернули.'};
function s5build(){const box=document.getElementById('s5items'),sl=document.getElementById('s5slots'),dt=document.getElementById('s5dirt');box.innerHTML='';sl.innerHTML='';dt.innerHTML='';els5={};p5=1;need5=0;
 const sec=document.getElementById('s5');sec.className='slide active';
 IT.forEach(o=>{const d=document.createElement('div');d.className='it';d.style.cssText=`left:${o.x}px;top:${o.y}px;width:${o.w}px;transform:rotate(${o.r}deg)`;
  d.innerHTML='<img src="'+A+'s5_'+o.id+'.png" alt="">';d.onclick=()=>s5click(o,d);box.appendChild(d);els5[o.id]=d;
  if(o.kind==='need'){const s=document.createElement('div');s.className='slot';s.style.cssText=`left:${o.tx-8}px;top:${o.ty-8}px;width:${o.tw+16}px;height:${Math.round(o.tw*AR[o.swap||o.id])+16}px`;s.innerHTML='<span>'+o.slot+'</span>';sl.appendChild(s)}});
 for(let k=0;k<14;k++){const d=document.createElement('div');d.className='dirt';const z=20+Math.random()*40;d.style.cssText=`left:${80+Math.random()*840}px;top:${40+Math.random()*460}px;width:${z}px;height:${z}px`;dt.appendChild(d)}
 document.querySelectorAll('#s5 .sb').forEach(b=>{const p=+b.dataset.p;b.disabled=p!==1;b.classList.toggle('cur',p===1);b.classList.remove('done')});
 document.getElementById('s5tip').innerHTML=TIP[1];document.getElementById('s5score').textContent='3 / 5'}
const trashLeft=()=>IT.filter(o=>o.kind!=='need'&&!els5[o.id].classList.contains('gone')&&!els5[o.id].dataset.red).length;
function s5click(o,d){if(p5!==1)return;
 if(o.kind==='need'){d.classList.remove('shk');void d.offsetWidth;d.classList.add('shk');toast5('Это нужно для работы, оставляем');return}
 if(o.kind==='trash'){d.style.left='880px';d.style.top='470px';d.style.transform='rotate(200deg) scale(.2)';setTimeout(()=>d.classList.add('gone'),700);toast5('В корзину: это мусор или сломано')}
 else{d.dataset.red=1;d.style.left='60px';d.style.top='440px';d.style.transform='rotate(0deg)';d.insertAdjacentHTML('beforeend','<img src="'+A+'s5_yarlyk.png" style="position:absolute;left:55%;top:-20%;width:70%">');toast5('Красный ярлык: решим позже, нужен ли телефон')}
 if(!trashLeft()){setTimeout(()=>s5unlock(2),800);toast5('Лишнее убрано. Дальше: порядок')}}
function s5unlock(p){document.querySelectorAll('#s5 .sb').forEach(b=>{const q=+b.dataset.p;b.classList.toggle('cur',q===p);if(q<p)b.classList.add('done');b.disabled=q!==p});p5=p;document.getElementById('s5tip').innerHTML=TIP[p]}
document.querySelectorAll('#s5 .sb').forEach(b=>b.onclick=()=>{const p=+b.dataset.p;if(p!==p5)return;const sec=document.getElementById('s5');
 if(p===1){toast5('Нажимайте на лишнее прямо на столе');return}
 if(p===2){sec.classList.add('p2');setTimeout(()=>{IT.filter(o=>o.kind==='need').forEach((o,k)=>setTimeout(()=>{const d=els5[o.id];d.style.left=o.tx+'px';d.style.top=o.ty+'px';d.style.width=o.tw+'px';d.style.transform='rotate(0deg)';
   if(o.swap)setTimeout(()=>{d.querySelector('img').src=A+'s5_'+o.swap+'.png'},400)},k*260))},400);setTimeout(()=>s5unlock(3),2600)}
 if(p===3){document.getElementById('s5wipe').classList.remove('go');void sec.offsetWidth;document.getElementById('s5wipe').classList.add('go');
   document.querySelectorAll('#s5 .dirt').forEach(d=>{const x=parseFloat(d.style.left);setTimeout(()=>d.style.opacity=0,(x+200)/1240*1800)});setTimeout(()=>s5unlock(4),2000)}
 if(p===4){sec.classList.add('p4');setTimeout(()=>s5unlock(5),1400)}
 if(p===5){sec.classList.add('p5');let v=3;const t=setInterval(()=>{v++;document.getElementById('s5score').textContent=v+' / 5';if(v>=5){clearInterval(t);b.classList.add('done');b.classList.remove('cur');toast5('Готово: стол в порядке, и это видно сразу')}},600)}});
let s5B=false;window.init_s5=function(){if(!s5B){s5B=true;s5build()}};

/* ======== СОП ======== */
const OPS=[
 {id:'razgruzka',t:'Разгрузка поставки',who:'кладовщик, водитель погрузчика',h:1,key:'поддоны только в зону приёмки, не в проход'},
 {id:'pereschet',t:'Пересчёт и сканирование',who:'кладовщик',h:2,key:'сверка с накладной; расхождение — сразу акт'},
 {id:'kontrol',t:'Входной контроль по слоту',who:'инженер ВК',h:4,key:'запись на доске слотов; простые позиции — по чек-листу'},
 {id:'soglasovanie',t:'Согласование акта',who:'МОЛ, начальник смены',h:4,key:'в системе, параллельно, без очереди за подписью'},
 {id:'razmeshchenie',t:'Размещение на хранение',who:'кладовщик',h:2,key:'адрес ячейки сразу в учётной системе'}];
let sopN=0,sopH=0;
function toastS(t){const m=document.getElementById('soptoast');m.textContent=t;m.classList.add('on');clearTimeout(m._t);m._t=setTimeout(()=>m.classList.remove('on'),2200)}
function sopBuild(){sopN=0;sopH=0;const R=document.getElementById('soprows');R.innerHTML='';
 OPS.forEach((o,k)=>{R.insertAdjacentHTML('beforeend','<div class="row" data-k="'+k+'"><div class="no">'+(k+1)+'</div><div class="pic"></div><div class="what"><span class="em">перетащите операцию</span></div><div class="fill who"></div><div class="fill t"></div><div class="fill key"></div></div>')});
 const P=document.getElementById('soppile');P.innerHTML='';
 OPS.map((o,k)=>({o,k,r:Math.random()})).sort((a,b)=>a.r-b.r).forEach(({o,k})=>{const d=document.createElement('div');d.className='op';d.dataset.k=k;d.innerHTML='<img src="'+A+'sop_'+o.id+'.png" alt="">'+o.t;sopDrag(d);P.appendChild(d)});
 P.insertAdjacentHTML('beforeend','<div class="total"><b>Время приёмки по СОП</b><div class="bar"><i id="sopbar"></i><em style="left:'+(16/18*100)+'%"></em></div><div class="tt" id="soptt">0 ч из 16 ч (2 рабочих дня)</div></div>');
 document.getElementById('sopstamp').classList.remove('on')}
function sopDrag(d){d.addEventListener('pointerdown',ev=>{ev.preventDefault();const k=+d.dataset.k;const r=d.getBoundingClientRect();const ox=ev.clientX-r.left,oy=ev.clientY-r.top;
 const ghost=d.cloneNode(true);ghost.classList.add('drag');ghost.style.width=r.width+'px';document.body.appendChild(ghost);d.style.opacity=.35;
 const sc=r.width/d.offsetWidth;ghost.style.transform='scale('+sc+')';ghost.style.transformOrigin='0 0';
 const rows=()=>[...document.querySelectorAll('#soprows .row:not(.ok)')];
 function mv(m){ghost.style.left=(m.clientX-ox)+'px';ghost.style.top=(m.clientY-oy)+'px';rows().forEach(x=>{const b=x.getBoundingClientRect();x.classList.toggle('hov',m.clientY>b.top&&m.clientY<b.bottom&&m.clientX>b.left&&m.clientX<b.right)})}
 mv(ev);function up(){removeEventListener('pointermove',mv);removeEventListener('pointerup',up);ghost.remove();d.style.opacity='';
  const row=document.querySelector('#soprows .row.hov');document.querySelectorAll('#soprows .row').forEach(x=>x.classList.remove('hov'));
  if(!row)return;const target=+row.dataset.k;
  if(target!==sopN){d.classList.remove('shk');void d.offsetWidth;d.classList.add('shk');toastS('Сначала строка '+(sopN+1)+': что делают раньше?');return}
  if(k!==target){d.classList.remove('shk');void d.offsetWidth;d.classList.add('shk');toastS('Не эта операция. Что идёт на шаге '+(target+1)+'?');return}
  const o=OPS[k];row.querySelector('.pic').innerHTML='<img src="'+A+'sop_'+o.id+'.png" alt="">';row.querySelector('.what').textContent=o.t;
  row.querySelector('.who').textContent=o.who;row.querySelector('.t').textContent=o.h+' ч';row.querySelector('.key').textContent=o.key;row.classList.add('ok');d.remove();
  sopN++;sopH+=o.h;document.getElementById('sopbar').style.width=(sopH/18*100)+'%';document.getElementById('soptt').textContent=sopH+' ч из 16 ч (2 рабочих дня)';
  if(sopN===OPS.length)setTimeout(()=>document.getElementById('sopstamp').classList.add('on'),500)}
 addEventListener('pointermove',mv);addEventListener('pointerup',up)})}
let sopB=false;window.init_sop=function(){if(!sopB){sopB=true;sopBuild()}};
})();
'''

if __name__ == '__main__':
    html = ('<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>8 шагов решения проблем · пилот нового оформления</title><style>' + CSS + '</style></head><body><div id="stage">\n'
            + '\n'.join(S) + '\n</div><div id="nav"><button id="pv">‹</button><span id="cnt"></span><button id="nx">›</button></div>'
            '<script>window.A5="' + A + '";' + JS + '</script></body></html>')
    open(os.path.join(H, 'pilot.html'), 'w', encoding='utf-8').write(html)

    # --- один файл
    MIME = {'.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg'}
    miss = []


    def emb(m):
        rel = m.group(1); p = os.path.normpath(os.path.join(H, rel))
        if not os.path.exists(p):
            miss.append(rel); return 'data:image/gif;base64,R0lGODlhAQABAAAAACw='
        return 'data:%s;base64,%s' % (MIME[os.path.splitext(p)[1].lower()], base64.b64encode(open(p, 'rb').read()).decode())


    one = re.sub(r'((?:fonts|img)/[\w.\-]+)', emb, html)
    # картинки 5С/СОП подставляются из JS по имени: вшиваем словарь
    assets = {}
    ad = os.path.normpath(os.path.join(H, A))
    if os.path.isdir(ad):
        for fn in sorted(os.listdir(ad)):
            if fn.endswith('.png') or fn.endswith('.webp'):
                from PIL import Image; import io
                im = Image.open(os.path.join(ad, fn)).convert('RGBA'); bio = io.BytesIO(); im.save(bio, 'WEBP', quality=86, method=6)
                assets[fn] = 'data:image/webp;base64,' + base64.b64encode(bio.getvalue()).decode()
    one = re.sub(re.escape(A) + r'([\w.\-]+)', lambda m: assets.get(m.group(1), 'data:image/gif;base64,R0lGODlhAQABAAAAACw='), one)
    one = one.replace('window.A5="' + 'data:image/gif;base64,R0lGODlhAQABAAAAACw=' + '";', 'window.A5="";')
    one = one.replace("const A=window.A5||'';", "const A='';const AS=" + json.dumps(assets) + ";")
    one = one.replace("'+A+'s5_'+o.id+'.png", "'+AS['s5_'+o.id+'.png']+'").replace("A+'s5_'+o.swap+'.png'", "AS['s5_'+o.swap+'.png']") \
             .replace("'+A+'s5_yarlyk.png", "'+AS['s5_yarlyk.png']+'").replace("'+A+'sop_'+o.id+'.png", "'+AS['sop_'+o.id+'.png']+'")
    out = os.path.join(H, '..', 'Пилот_8_шагов.html')
    open(out, 'w', encoding='utf-8').write(one)
    print('pilot.html и', os.path.abspath(out), len(one) // 1024, 'КБ', ('нет файлов: ' + ', '.join(miss)) if miss else '', 'картинок fal:', len(assets))
