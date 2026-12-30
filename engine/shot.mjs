import fs from 'node:fs/promises';
import { pathToFileURL } from 'node:url';

async function main() {
  const [mode, ...args] = process.argv.slice(2);
  let chromium;
  try { ({ chromium } = await import('playwright')); }
  catch { ({ chromium } = await import('playwright-core')); }
  if (mode === 'download') {
    const [url, output] = args;
    let pw;
    try { pw = await import('playwright'); } catch { pw = await import('playwright-core'); }
    const request = await pw.request.newContext({ timeout: 45000, extraHTTPHeaders: { 'User-Agent': 'content-engine/1.0' } });
    const response = await request.get(url);
    if (!response.ok()) throw new Error(`download failed: HTTP ${response.status()}`);
    await fs.writeFile(output, await response.body());
    await request.dispose(); return;
  }
  if (mode !== 'screenshot') throw new Error('usage: shot.mjs screenshot <json> | download <url> <output>');
  const opts = JSON.parse(args[0]);
  const browser = await chromium.launch({ headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: opts.width || 1200, height: 900 }, deviceScaleFactor: 2 });
    await page.goto(opts.url, { waitUntil: 'networkidle', timeout: 45000 });
    for (const value of (opts.highlight || [])) {
      await page.evaluate((text) => {
        const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        const nodes = []; while (walker.nextNode()) if (walker.currentNode.nodeValue.includes(text)) nodes.push(walker.currentNode);
        for (const node of nodes) {
          const parts = node.nodeValue.split(text); const frag = document.createDocumentFragment();
          parts.forEach((part, i) => { if (part) frag.append(document.createTextNode(part)); if (i < parts.length - 1) { const mark = document.createElement('mark'); mark.textContent = text; mark.style.backgroundColor = '#F2D43B'; frag.append(mark); } });
          node.parentNode.replaceChild(frag, node);
        }
      }, value);
    }
    const locator = page.locator(opts.selector || 'article, main, body').first();
    await locator.screenshot({ path: opts.output, animations: 'disabled', timeout: 45000 });
  } finally { await browser.close(); }
}
main().catch((e) => { console.error(e.message); process.exitCode = 1; });
