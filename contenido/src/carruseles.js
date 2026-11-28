// Genera las diapositivas PNG 1080×1350 de cada carrusel en ../carruseles/<nombre>/NN.png
// Uso: node carruseles.js [nombre ...]
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const page = await (await b.newContext({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 })).newPage();
  page.on('pageerror', e => console.error('PAGEERROR', e.message));
  await page.goto('file://' + path.resolve(__dirname, 'carrusel.html')); await page.waitForFunction('window.READY===true');
  const CAR = await page.evaluate(() => window.CAR); const names = process.argv.length > 2 ? process.argv.slice(2) : Object.keys(CAR);
  for (const n of names) { const out = path.resolve(__dirname, '..', 'carruseles', n); fs.mkdirSync(out, { recursive: true });
    for (let i = 1; i <= CAR[n].length; i++) { await page.evaluate(([n, i]) => window.slide(n, i), [n, i]); await page.screenshot({ path: path.join(out, String(i).padStart(2, '0') + '.png') }) }
    console.log(n, CAR[n].length, 'diapositivas') }
  await b.close();
})();
