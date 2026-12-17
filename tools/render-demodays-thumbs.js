// Renders the Demo Days thumbnails from demodays/reuse/thumbnails.html
// to demodays/reuse/thumb-weather-ai.png and thumb-comfort-index.png (1280x720).
// Usage: node tools/render-demodays-thumbs.js   (needs Playwright with Chromium)
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const dir = path.join(__dirname, '..', 'demodays', 'reuse');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 1600 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(dir, 'thumbnails.html'));
  await page.evaluate(() => document.fonts.ready);
  for (const [id, name] of [['weather', 'thumb-weather-ai.png'], ['comfort', 'thumb-comfort-index.png']]) {
    await page.locator('#' + id).screenshot({ path: path.join(dir, name) });
  }
  await browser.close();
})();
