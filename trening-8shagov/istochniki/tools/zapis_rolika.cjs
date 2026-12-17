// Запись ролика-коллажа rolik.html в mp4 без звука.
// Запуск: node tools/zapis_rolika.cjs [секунд] [страница.html] [результат.mp4] [crf]
//   по умолчанию 123 rolik.html Ролик_8_шагов_без_звука.mp4 24; секунды должны совпадать с DUR на странице
// Результат: ../Ролик_8_шагов_без_звука.mp4 (рядом с папкой istochniki)
// Точный старт: в режиме записи страница залита пурпурным до команды «пуск»;
// по первому кадру без пурпура отрезаем загрузку, поэтому картинка не уезжает относительно озвучки.
const { chromium } = require('playwright');
const { execSync } = require('child_process');
const path = require('path'), fs = require('fs');
const H = path.resolve(__dirname, '..');
const SEC = Number(process.argv[2] || 123);
const PAGE = process.argv[3] || 'rolik.html';                 // какой ролик писать
const OUT = process.argv[4] || 'Ролик_8_шагов_без_звука.mp4';  // имя результата (рядом с istochniki)
const CRF = process.argv[5] || '24';
(async () => {
  const tmp = fs.mkdtempSync('/tmp/rolik-');
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1600, height: 900 }, recordVideo: { dir: tmp, size: { width: 1600, height: 900 } } });
  const p = await ctx.newPage();
  await p.goto('file://' + H + '/' + PAGE + '?rec&noauto');
  await p.waitForTimeout(2000);                 // дать загрузиться картинкам
  await p.evaluate(() => window.__play());
  await p.waitForTimeout(SEC * 1000 + 800);
  await ctx.close(); await b.close();
  const webm = path.join(tmp, fs.readdirSync(tmp).find(f => f.endsWith('.webm')));
  // ищем первый кадр без пурпурной заливки (в YUV у пурпура V около 230)
  const log = execSync(`ffmpeg -hide_banner -t 15 -i "${webm}" -vf "scale=8:8,showinfo" -f null - 2>&1`).toString();
  // сначала белые кадры загрузки, потом пурпур, потом сам ролик: берём первый кадр после пурпура
  let start = null, seen = false;
  for (const line of log.split('\n')) {
    const m = line.match(/pts_time:([\d.]+).*?mean:\[(\d+) (\d+) (\d+)\]/);
    if (!m) continue;
    const magenta = Number(m[4]) > 200 && Number(m[3]) > 180;
    if (magenta) seen = true;
    else if (seen) { start = Number(m[1]); break; }
  }
  if (start === null) throw new Error('не нашли начало ролика в записи');
  const out = path.resolve(H, '..', OUT);
  execSync(`ffmpeg -y -loglevel error -ss ${start} -i "${webm}" -t ${SEC} -c:v libx264 -pix_fmt yuv420p -crf ${CRF} -r 30 "${out}"`);
  console.log('Начало ролика в записи:', start.toFixed(3), 'с');
  console.log('Готово:', out);
})();
