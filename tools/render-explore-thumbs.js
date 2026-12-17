// Screenshot thumbnails for explore/ items that have no picture of their own.
//   python3 tools/build-explore.py --shots > /tmp/shots.json
//   python3 -m http.server 8765 &   (from the repo root)
//   node tools/render-explore-thumbs.js /tmp/shots.json
//   python3 tools/build-explore.py
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const list = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const base = process.env.BASE || 'http://localhost:8765/explore/';
const out = path.join(__dirname, '..', 'explore', 'thumbs');
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 800 }, deviceScaleFactor: 0.35 });
  await p.route(/^https?:\/\/(?!localhost)/, r => r.abort());
  await p.emulateMedia({ reducedMotion: 'reduce', colorScheme: 'light' });
  for (const { href, file } of list) {
    try {
      await p.goto(new URL(href, base).href, { waitUntil: 'load', timeout: 20000 });
      await p.waitForTimeout(900);
      await p.screenshot({ path: path.join(out, file), type: 'jpeg', quality: 72 });
      console.log('ok  ', file);
    } catch (err) { console.log('FAIL', file, err.message.split('\n')[0]); }
  }
  await b.close();
})();
