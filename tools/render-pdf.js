#!/usr/bin/env node
// Print a page of the talk's companion set to a PDF with Playwright's Chromium.
//
//   node tools/render-pdf.js presentation/two-kinds-of-ai/takeaways.html docs/two-kinds-of-ai-takeaways.pdf \
//        https://github.com/nommsweyMX/weather-ai/blob/claude/two-kinds-of-ai/presentation/two-kinds-of-ai/
//
// The third argument is the base every relative link is resolved against before printing, so the PDF
// carries links to the published files rather than to paths on the machine that printed it.
const path = require('path');
const { chromium } = require('playwright');

const [src, out, base] = process.argv.slice(2);
if (!src || !out) { console.error('usage: render-pdf.js <page.html> <out.pdf> [link-base-url]'); process.exit(2); }

(async () => {
  const exe = process.env.PLAYWRIGHT_CHROMIUM || '/opt/pw-browsers/chromium';
  const b = await chromium.launch(require('fs').existsSync(exe) ? { executablePath: exe } : {});
  const pg = await b.newPage({ viewport: { width: 1100, height: 1400 } });
  await pg.goto('file://' + path.resolve(src));
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(300);
  if (base) {
    await pg.evaluate((base) => {
      document.querySelectorAll('a[href]').forEach((a) => {
        const h = a.getAttribute('href');
        if (!/^(https?:|#|mailto:)/.test(h)) a.href = new URL(h, base).href;
      });
    }, base);
  }
  await pg.emulateMedia({ media: 'print' });
  await pg.pdf({ path: out, format: 'Letter', printBackground: true, preferCSSPageSize: true });
  await b.close();
  console.log('wrote', out);
})();
