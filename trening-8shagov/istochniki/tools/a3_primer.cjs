// Пример заполненного А3 по кейсу тренинга: PDF формата А3 и картинка для слайда «Формат А3».
// Запуск из папки istochniki: node tools/a3_primer.cjs
const { chromium } = require('playwright');
const { execSync } = require('child_process');
const path = require('path');
const H = path.resolve(__dirname, '..');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1587, height: 1122 }, deviceScaleFactor: 2 });
  await p.goto('file://' + H + '/a3_primer.html'); await p.waitForTimeout(500);
  const pdf = path.resolve(H, '..', 'Пример_А3_приёмка_МТР.pdf');
  await p.pdf({ path: pdf, width: '420mm', height: '297mm', printBackground: true, pageRanges: '1' });
  const png = path.join(require('os').tmpdir(), 'a3-sklad.png');
  await p.screenshot({ path: png });
  await b.close();
  const jpg = path.resolve(H, '..', 'kartinki', 'a3-sklad.jpg');
  execSync(`ffmpeg -v error -y -i "${png}" -vf scale=1800:-1 -q:v 3 "${jpg}"`);
  console.log('Готово:', pdf, jpg);
})();
