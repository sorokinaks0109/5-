// Памятка pamyatka.html -> ../Памятка_КРД.pdf (А4, один лист) и картинка для проверки.
const { chromium } = require('playwright');
const path = require('path');
const H = path.resolve(__dirname, '..');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + H + '/pamyatka.html'); await p.waitForTimeout(600);
  await p.pdf({ path: path.resolve(H, '..', 'Памятка_КРД.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 794, height: 1123 }); await p.screenshot({ path: path.resolve(H, '..', 'Памятка_проверка.png') });
  const pages = await p.evaluate(() => Math.ceil(document.body.scrollHeight / 1123));
  console.log('Готово. Страниц по высоте:', pages, pages > 1 ? '(текст не влез, сократите)' : '');
  await b.close();
})();
