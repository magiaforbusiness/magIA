// Comprueba que ningún texto ni caja principal de un reel invade las franjas tapadas (250 px arriba, 350 px abajo), con zoom y sacudida incluidos.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  for (const name of process.argv.slice(2)) {
    const p = await (await b.newContext({ viewport: { width: 1080, height: 1920 } })).newPage();
    await p.goto('file://' + path.resolve(__dirname, 'reels', name + '.html')); await p.waitForFunction('window.READY===true');
    const res = await p.evaluate(() => {
      let top = 1e9, bot = -1e9, ft, fb, wt, wb;
      const clip = (el, q) => { let r = { top: q.top, bottom: q.bottom, left: q.left, right: q.right }; let n = el.parentElement;
        while (n && n !== document.body) { const cs = getComputedStyle(n); if (cs.overflow === 'hidden') { const c = n.getBoundingClientRect(); r = { top: Math.max(r.top, c.top), bottom: Math.min(r.bottom, c.bottom), left: Math.max(r.left, c.left), right: Math.min(r.right, c.right) } } n = n.parentElement }
        return r.bottom > r.top && r.right > r.left ? r : null };
      const vis = el => { let o = 1, n = el; while (n && n !== document.body) { const cs = getComputedStyle(n); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= +cs.opacity; n = n.parentElement } return o };
      for (let f = 0; f < TOTAL; f++) { render(f);
        const w = document.createTreeWalker(document.querySelector('#cam'), NodeFilter.SHOW_TEXT);
        let n; while ((n = w.nextNode())) { if (!n.textContent.trim()) continue; const e = n.parentElement; if (vis(e) < .3) continue;
          const r = document.createRange(); r.selectNodeContents(n); let q = r.getBoundingClientRect(); if (!q.width) continue; q = clip(e, q); if (!q) continue;
          if (q.top < top) { top = q.top; ft = f; wt = n.textContent.slice(0, 18) } if (q.bottom > bot) { bot = q.bottom; fb = f; wb = n.textContent.slice(0, 18) } }
        document.querySelectorAll('#cam .bx').forEach(e => { if (vis(e) < .3) return; let q = e.getBoundingClientRect(); if (!q.width) return; q = clip(e, q); if (!q) return;
          if (q.top < top) { top = q.top; ft = f; wt = 'caja' } if (q.bottom > bot) { bot = q.bottom; fb = f; wb = 'caja' } }) }
      return { top: Math.round(top), ft, wt, bot: Math.round(bot), fb, wb } });
    console.log(name.padEnd(18), JSON.stringify(res), (res.top >= 250 && res.bot <= 1570) ? 'OK' : '<<< FUERA');
    await p.close();
  }
  await b.close();
})();
