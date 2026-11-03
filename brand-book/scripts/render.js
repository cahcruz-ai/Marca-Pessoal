// Renderiza o protótipo em PDF (vetorial, fontes incorporadas) e PNG de prévia.
// Uso: node scripts/render.js <html> <saida-base> [--grid]
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const html = path.resolve(process.argv[2] || 'prototipo-etapa2.html');
  const out = path.resolve(process.argv[3] || 'output/CAH_CRUZ_BRAND_BOOK_V0.1_PROTOTIPO');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1123, height: 794 }, deviceScaleFactor: 2 });

  await page.goto('file://' + html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out + '.pdf', preferCSSPageSize: true, printBackground: true });
  const pages = await page.$$('.page');
  for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: `${out}_p${i + 1}.png` });

  if (process.argv.includes('--grid')) {
    await page.goto('file://' + html + '?grid', { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const g = await page.$$('.page');
    for (let i = 0; i < g.length; i++) await g[i].screenshot({ path: `${out}_p${i + 1}_grid.png` });
  }
  await browser.close();
})();
