// Проверка презентации: скриншот каждого слайда в папку proverka/, поиск вылезающих за край блоков и ошибок.
// Запуск: node tools/proverka.cjs "../Тренинг_КРД.html"
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const F = path.resolve(process.argv[2] || path.join(__dirname, '..', '..', 'Тренинг_КРД.html'));
const OUT = path.join(path.dirname(F), 'proverka'); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + F); await p.waitForTimeout(800);
  const n = await p.evaluate(() => document.querySelectorAll('.slide').length); const over = [];
  for (let k = 0; k < n; k++) {
    await p.evaluate(k => window.__showAll(k), k); await p.waitForTimeout(900);
    const o = await p.evaluate(() => { const s = document.querySelector('.slide.active'); const r = document.getElementById('stage').getBoundingClientRect(); const bad = [];
      s.querySelectorAll('.card,.lead,.top,.body > *,.def,.quiz,.side').forEach(e => { const q = e.getBoundingClientRect(); if (q.height && (q.bottom > r.bottom - 2 || q.right > r.right - 2)) bad.push(e.className || e.tagName) }); return bad });
    if (o.length) over.push((k + 1) + ': ' + o.join(', '));
    await p.screenshot({ path: path.join(OUT, String(k + 1).padStart(2, '0') + '.png') });
  }
  console.log('Слайдов:', n); console.log('Вылезает за край:', over.length ? over : 'нет'); console.log('Ошибки:', errs.length ? errs : 'нет');
  await b.close();
})();
