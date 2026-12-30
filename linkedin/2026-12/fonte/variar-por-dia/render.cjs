const { chromium } = require('playwright');
(async()=>{const files = process.argv.slice(2);
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
for (const f of files) {
  await p.goto('file://' + process.cwd() + '/' + f);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({ path: f.replace('.html', '.png') });
  console.log('ok', f);
}
await b.close();})();
