// Pré-renderiza os estudos de composição (SVG com filtros) em JPEG,
// para que o PDF digital fique leve. O SVG original permanece no HTML-fonte
// dentro de <template data-frame>; o JPEG é o que aparece na página.
// Uso: node scripts/bake-frames.js CAH_CRUZ_BRAND_BOOK.html
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const html = path.resolve(process.argv[2] || 'CAH_CRUZ_BRAND_BOOK.html');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1123, height: 794 }, deviceScaleFactor: 3 });
  await page.goto('file://' + html + '?bake', { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  fs.mkdirSync(path.join(path.dirname(html), 'assets/frames'), { recursive: true });
  for (const id of ['frA', 'frC', 'frD']) {
    const el = await page.$(`.photo .${id}`);
    await el.screenshot({ path: path.join(path.dirname(html), `assets/frames/${id}.jpg`), type: 'jpeg', quality: 84 });
  }
  await browser.close();
})();
