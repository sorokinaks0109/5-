// Запись ролика-коллажа rolik.html в mp4 без звука.
// Запуск: node tools/zapis_rolika.cjs [секунд]   (по умолчанию 60)
// Результат: ../Ролик_8_шагов_без_звука.mp4 (рядом с папкой istochniki)
const { chromium } = require('playwright');
const { execSync } = require('child_process');
const path = require('path'), fs = require('fs');
const H = path.resolve(__dirname, '..');
const SEC = Number(process.argv[2] || 60);
(async () => {
  const tmp = fs.mkdtempSync('/tmp/rolik-');
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1600, height: 900 }, recordVideo: { dir: tmp, size: { width: 1600, height: 900 } } });
  const p = await ctx.newPage();
  await p.goto('file://' + H + '/rolik.html?rec&noauto');
  await p.waitForTimeout(1500);                 // дать загрузиться картинкам
  const t0 = Date.now();
  await p.evaluate(() => window.__play());
  await p.waitForTimeout(SEC * 1000 + 500);
  const lead = (Date.now() - t0 - SEC * 1000 - 500) / 1000;
  await ctx.close(); await b.close();
  const webm = fs.readdirSync(tmp).find(f => f.endsWith('.webm'));
  const out = path.resolve(H, '..', 'Ролик_8_шагов_без_звука.mp4');
  // отрезаем первые 1,5 с загрузки
  execSync(`ffmpeg -y -loglevel error -ss 1.6 -i "${tmp}/${webm}" -t ${SEC} -c:v libx264 -pix_fmt yuv420p -crf 24 -r 30 "${out}"`);
  console.log('Готово:', out);
})();
