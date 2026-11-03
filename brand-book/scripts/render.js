// Renderiza o Brand Book em PDF (vetorial, fontes incorporadas, links internos)
// e, opcionalmente, PNGs de prévia por página.
// Uso: node scripts/render.js <html> <saida-base> [--png] [--grid]
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const html = path.resolve(process.argv[2] || 'CAH_CRUZ_BRAND_BOOK.html');
  const out = path.resolve(process.argv[3] || 'output/CAH_CRUZ_BRAND_BOOK_V1.0');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1123, height: 794 }, deviceScaleFactor: 2 });

  await page.goto('file://' + html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out + '.pdf', preferCSSPageSize: true, printBackground: true });

  if (process.argv.includes('--png')) {
    const pages = await page.$$('.page');
    for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: `${out}_p${i + 1}.png` });
  }
  if (process.argv.includes('--grid')) {
    await page.goto('file://' + html + '?grid', { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const g = await page.$$('.page');
    for (let i = 0; i < g.length; i++) await g[i].screenshot({ path: `${out}_p${i + 1}_grid.png` });
  }
  await browser.close();
})();
