// Проверка роликов-коллажей: наложения надписей и фото друг на друга, на штамп-рамку и заголовок чертежа.
// Запуск: node tools/nalozheniya.cjs rolik_ishikawa.html
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const f = path.resolve(__dirname, '..', process.argv[2]);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 900 } });
  await p.goto('file://' + f + '?rec&noauto'); await p.waitForTimeout(700);
  await p.addStyleTag({ content: '*{transition:none!important;animation:none!important}' });
  const dur = await p.evaluate(() => { const m = document.getElementById('tm').textContent.split('/')[1].trim().split(':'); return +m[0] * 60 + +m[1] });
  const found = new Map();
  for (let t = 0.2; t < dur + 0.9; t += 0.4) {
    await p.evaluate(t => window.__seek(t), t);
    const r = await p.evaluate(() => {
      const vis = e => { for (let x = e; x && x.id !== 'cv'; x = x.parentElement) if (x.classList.contains('el') && !x.classList.contains('on')) return false; return true };
      const items = [];
      document.querySelectorAll('.el').forEach(e => {
        if (!vis(e) || e.tagName === 'svg' || e.classList.contains('fade') || e.classList.contains('frame')) return;
        const c = e.firstElementChild; if (!c) return;
        const q = (e.classList.contains('ph') ? e : c).getBoundingClientRect();
        items.push({ n: (e.innerText || '').replace(/\s+/g, ' ').slice(0, 28) || 'фото', x1: q.left, y1: q.top, x2: q.right, y2: q.bottom })
      });
      const zones = [];
      const sb = document.querySelector('.stampbox').getBoundingClientRect(); zones.push({ n: '[рамка-штамп]', x1: sb.left - 10, y1: sb.top - 10, x2: sb.right, y2: sb.bottom });
      const tt = document.querySelector('.bp-t[y="60"]'); if (tt) { const q = tt.getBoundingClientRect(); zones.push({ n: '[заголовок чертежа]', x1: q.left - 6, y1: q.top - 6, x2: q.right + 6, y2: q.bottom + 6 }) }
      zones.push({ n: '[край кадра]', edge: 1 });
      const ov = (a, b) => Math.min(a.x2, b.x2) - Math.max(a.x1, b.x1) > 6 && Math.min(a.y2, b.y2) - Math.max(a.y1, b.y1) > 6;
      const out = [];
      for (let i = 0; i < items.length; i++) {
        for (let j = i + 1; j < items.length; j++) if (ov(items[i], items[j])) out.push(items[i].n + '  ×  ' + items[j].n);
        for (const z of zones) { if (z.edge) { const a = items[i]; if (a.x1 < 8 || a.y1 < 8 || a.x2 > 1592 || a.y2 > 892) out.push(a.n + '  ×  ' + z.n) } else if (ov(items[i], z)) out.push(items[i].n + '  ×  ' + z.n) }
      }
      return out
    });
    r.forEach(k => { if (!found.has(k)) found.set(k, t.toFixed(1)) });
  }
  console.log(found.size ? [...found].map(([k, t]) => t + ' с: ' + k).join('\n') : 'Наложений нет');
  await b.close();
})();
