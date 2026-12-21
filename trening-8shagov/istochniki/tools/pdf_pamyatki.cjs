// Памятка участника в PDF: node tools/pdf_pamyatki.cjs  (из папки istochniki) -> ../pamyatka-8shagov.pdf
const { chromium } = require('playwright');
const path = require('path');
const H = path.resolve(__dirname, '..', '..');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + H + '/pamyatka-8shagov.html'); await p.waitForTimeout(500);
  await p.pdf({ path: path.join(H, 'pamyatka-8shagov.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close(); console.log('Готово:', path.join(H, 'pamyatka-8shagov.pdf'));
})();
