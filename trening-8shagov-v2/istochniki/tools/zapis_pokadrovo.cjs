// Покадровая запись ролика-анимации без потерь: своё время вместо реального, каждый кадр снимается отдельно.
// node zapis_pokadrovo.cjs страница.html выход.mkv секунд [с_секунды] [по_секунду] [масштаб]
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const path = require('path');
const [page, out, DUR, A = 0, B = DUR, K = 1.2] = process.argv.slice(2); const FPS = 30;
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: +K }); const p = await ctx.newPage();
  await p.addInitScript(() => {
    let sd = 7; Math.random = () => (sd = (sd * 16807) % 2147483647) / 2147483647;   // одинаковый «случай» при каждом запуске
    let now = 0, q = []; const real = setTimeout; performance.now = () => now; window.requestAnimationFrame = f => { q.push(f); return q.length }; window.cancelAnimationFrame = () => { };
    const seen = new WeakMap();
    const sync = () => { document.getAnimations().forEach(a => { if (!seen.has(a)) { seen.set(a, now); a.pause() }
      const el = now - seen.get(a), end = a.effect.getComputedTiming().endTime; if (a instanceof CSSTransition && el >= end) a.finish(); else a.currentTime = Math.min(el, end === Infinity ? el : end) }) };
    window.__step = ms => { now += ms; const f = q; q = []; f.forEach(x => x(now)); sync() };
  });
  await p.goto('file://' + path.resolve(page) + '?rec&noauto'); await p.waitForTimeout(1500); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => { window.__play(); window.__step(0) });
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '' + FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '4', '-pix_fmt', 'yuv420p', out]); ff.stderr.on('data', d => process.stderr.write(d));
  const cdp = await ctx.newCDPSession(p); const n0 = Math.round(A * FPS), n1 = Math.round(B * FPS); const t0 = Date.now();
  for (let n = 0; n < n1; n++) {
    if (n >= n0) { const r = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 98, optimizeForSpeed: true }); if (!ff.stdin.write(Buffer.from(r.data, 'base64'))) await new Promise(r => ff.stdin.once('drain', r)) }
    await p.evaluate(ms => window.__step(ms), 1000 / FPS);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log(out, n1 - n0, 'кадров,', ((Date.now() - t0) / 1000).toFixed(0), 'с');
})();
