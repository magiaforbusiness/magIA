// Graba los fotogramas del reel con Playwright (tiempo fijado por fotograma, no por reloj).
// Uso: node render.js <carpetaSalida> [desde] [hasta] [workers]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const out = process.argv[2], from = +(process.argv[3] ?? 0), to = +(process.argv[4] ?? 899), workers = +(process.argv[5] ?? 4);
fs.mkdirSync(out, { recursive: true });
const url = 'file://' + path.resolve(__dirname, 'reel2.html');
(async () => {
  const browser = await chromium.launch({ args: ['--no-sandbox'] });
  const job = async w => {
    const page = await (await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 })).newPage();
    await page.goto(url); await page.waitForFunction('window.READY===true');
    for (let f = from + w; f <= to; f += workers) {
      await page.evaluate(f => window.render(f), f);
      await page.screenshot({ path: path.join(out, String(f).padStart(4, '0') + '.png') });
    }
  };
  await Promise.all(Array.from({ length: workers }, (_, w) => job(w)));
  await browser.close();
})();
