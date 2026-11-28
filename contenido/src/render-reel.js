// Graba los fotogramas de un reel (src/reels/<nombre>.html) con Playwright.
// Uso: node render-reel.js <nombre> <carpetaSalida> [desde] [hasta] [workers]   |   node render-reel.js <nombre> --cover <archivo.jpg>
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const name = process.argv[2], url = 'file://' + path.resolve(__dirname, 'reels', name + '.html');
(async () => {
  const browser = await chromium.launch({ args: ['--no-sandbox'] });
  const mk = async () => { const page = await (await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 })).newPage();
    page.on('pageerror', e => console.error('PAGEERROR', e.message)); page.on('console', m => m.type() === 'error' && console.error('CONSOLE', m.text())); await page.goto(url); await page.waitForFunction('window.READY===true', null, { timeout: 20000 }); return page };
  if (process.argv[3] === '--cover') { const p = await mk(); await p.evaluate(() => window.renderCover()); await p.screenshot({ path: process.argv[4], type: 'jpeg', quality: 95 }); await browser.close(); return }
  const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const probe = await mk(); const total = await probe.evaluate(() => window.TOTAL);
  const from = +(process.argv[4] ?? 0), to = +(process.argv[5] ?? total - 1), workers = +(process.argv[6] ?? 4);
  await Promise.all(Array.from({ length: workers }, async (_, w) => { const page = w ? await mk() : probe;
    for (let f = from + w; f <= to; f += workers) { await page.evaluate(f => window.render(f), f); await page.screenshot({ path: path.join(out, String(f).padStart(4, '0') + '.png') } ) } }));
  await browser.close();
})();
