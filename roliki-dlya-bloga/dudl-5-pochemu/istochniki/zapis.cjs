// Запись ролика по кадрам.
// Снимки: node zapis.cjs snim папка 0.5 3 7.2 ...     Видео: node zapis.cjs video выход.mp4 [с_секунды] [по_секунду] [кадров_в_секунду]
const { chromium } = require('playwright'), { spawn } = require('child_process'), fs = require('fs'), path = require('path'), http = require('http');
const [rezhim, out, ...r] = process.argv.slice(2);
(async () => {
  const srv = http.createServer((q, s) => { const f = path.join(__dirname, '..', path.normalize(decodeURIComponent(q.url.split('?')[0]))); fs.readFile(f, (e, d) => { s.writeHead(e ? 404 : 200, { 'content-type': f.endsWith('html') ? 'text/html' : f.endsWith('webp') ? 'image/webp' : f.endsWith('js') ? 'text/javascript' : 'image/png' }); s.end(d) }) }).listen(0);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: +(process.env.RAZMER || '1920x1080').split('x')[0], height: +(process.env.RAZMER || '1920x1080').split('x')[1] } });
  p.on('pageerror', e => console.log('ОШИБКА', e.message)); p.on('console', m => m.type() == 'error' && console.log(m.text()));
  await p.goto(`http://localhost:${srv.address().port}/istochniki/${process.env.ROLIK || 'skotch'}.html?rec`); await p.evaluate(() => __ready);
  const kadr = (t, q) => p.evaluate(([t, q]) => { __draw(t); return document.getElementById('c').toDataURL('image/jpeg', q).slice(23) }, [t, q]).then(x => Buffer.from(x, 'base64'));
  if (rezhim == 'snim') { fs.mkdirSync(out, { recursive: true }); for (const t of r) fs.writeFileSync(`${out}/${(+t).toFixed(2).padStart(5, '0')}.jpg`, await kadr(+t, .92)) }
  else {
    const D = await p.evaluate(() => __dur), a = +(r[0] || 0), z = Math.min(D, +(r[1] || D)), FPS = +(r[2] || 50);
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '' + FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let n = Math.round(a * FPS); n < Math.round(z * FPS); n++) if (!ff.stdin.write(await kadr(n / FPS, .97))) await new Promise(k => ff.stdin.once('drain', k));
    ff.stdin.end(); await new Promise(k => ff.on('close', k));
  }
  await b.close(); srv.close();
})();
