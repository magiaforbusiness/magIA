// Hace capturas de portada de los proyectos para la sección "Proyectos" de la web.
import { chromium } from 'playwright';
const sitios = [
  ['nayade', 'https://nayadesinmobiliaria.netlify.app/'],
  ['maffia', 'https://maffiarevolutionbarber.netlify.app/'],
  ['calculadora', 'https://calculadorarentabilidadinmobiliaria.netlify.app/'],
  ['enfoque', 'https://elenfoquestudio.netlify.app/'],
  ['mariasanchez', 'https://mariasanchezinmobiliaria.netlify.app/'],
  ['escuela', 'https://escuelainmobiliaria.netlify.app/'],
  ['cvenfoque', 'https://cvenfoque.netlify.app/'],
  ['kasafy', 'https://kasafy.base44.app'],
  ['okrenta', 'https://okrenta.base44.app'],
  ['filo', 'https://filoexperience.netlify.app/'],
  ['calculadorapro', 'https://maria-sanchez-calculadora-39416e22.base44.app'],
];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
for (const [nombre, url] of sitios) {
  try {
    await page.goto(url, { waitUntil: 'networkidle', timeout: 45000 });
    await page.waitForTimeout(2500);
    // Cierra banners de cookies para que la portada se vea limpia
    for (const t of ['Rechazar', 'Aceptar', 'Accept', 'Reject', 'Entendido']) {
      const b = page.getByRole('button', { name: new RegExp('^\\s*' + t, 'i') }).first();
      if (await b.isVisible().catch(() => false)) { await b.click().catch(() => {}); break; }
    }
    await page.waitForTimeout(1500);
    await page.screenshot({ path: `web/img/${nombre}.jpg`, type: 'jpeg', quality: 78 });
    console.log('ok', nombre);
  } catch (e) {
    console.log('fallo', nombre, e.message);
  }
}
await browser.close();
