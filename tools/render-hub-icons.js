// Renders hub/icons/*.svg to 64x64 PNGs (hub/icons/png/) for Google Docs, which can't show SVG,
// and screenshots both hub pages to hub/preview-en.png and hub/preview-es-mx.png.
// Usage: node tools/render-hub-icons.js   (needs Playwright with Chromium)
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const hub = path.join(__dirname, '..', 'hub');
  const out = path.join(hub, 'icons', 'png');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 64, height: 64 }, deviceScaleFactor: 1 });
  for (const f of fs.readdirSync(path.join(hub, 'icons')).filter(f => f.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(hub, 'icons', f), 'utf8').replace('width="24" height="24"', 'width="48" height="48"');
    await page.setContent(`<body style="margin:0;width:64px;height:64px;display:grid;place-items:center;background:transparent">${svg}</body>`);
    await page.screenshot({ path: path.join(out, f.replace('.svg', '.png')), omitBackground: true });
  }
  const p2 = await browser.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  for (const [rel, name] of [['index.html', 'preview-en.png'], ['es-mx/index.html', 'preview-es-mx.png']]) {
    await p2.goto('file://' + path.join(hub, rel));
    await p2.evaluate(() => document.fonts.ready);
    await p2.screenshot({ path: path.join(hub, name), fullPage: true });
  }
  await browser.close();
})();
