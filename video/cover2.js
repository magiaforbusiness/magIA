// Genera la portada 1080×1920 (portada2.jpg) con el logotipo y «Esto es MagIA».
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await (await b.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 })).newPage();
  await p.goto('file://' + path.resolve(__dirname, 'reel2.html') + '?cover=1'); await p.waitForFunction('window.READY===true');
  await p.screenshot({ path: path.resolve(__dirname, 'portada2.jpg'), type: 'jpeg', quality: 95 });
  await b.close();
})();
