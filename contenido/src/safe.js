// Comprueba, fotograma a fotograma, que ningún texto/elemento principal invade las franjas tapadas (250 px arriba, 350 px abajo).
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  for (const name of process.argv.slice(2)) {
    const p = await (await b.newContext({ viewport: { width: 1080, height: 1920 } })).newPage();
    await p.goto('file://' + path.resolve(__dirname, 'kit.html') + '?v=' + name); await p.waitForFunction('window.READY===true');
    const res = await p.evaluate(() => {
      const sel = '.logo .mark,.logo > span,.hk,.svc h2 span,.svc p,.l-title,.item,.pcard,.pcap,.pcount,.tag,.wa';
      let top = 1e9, bot = -1e9, ft, fb;
      for (let f = 0; f < TOTAL; f++) { render(f);
        document.querySelectorAll(sel).forEach(e => { let n = e, hid = false; while (n && n !== document.body) { if (getComputedStyle(n).display === 'none') { hid = true; break } n = n.parentElement }
          if (hid || +getComputedStyle(e).opacity < .05) return;
          let r = e.getBoundingClientRect(); if (!e.matches('.pcard,.wa,.logo .mark')) { const g = document.createRange(); g.selectNodeContents(e); r = g.getBoundingClientRect() }
          if (!r.width) return; if (r.top < top) { top = r.top; ft = f } if (r.bottom > bot) { bot = r.bottom; fb = f } }) }
      return { top: Math.round(top), ft, bot: Math.round(bot), fb } });
    console.log(name.padEnd(26), JSON.stringify(res), (res.top >= 250 && res.bot <= 1570) ? 'OK' : '<<< FUERA');
    await p.close();
  }
  await b.close();
})();
