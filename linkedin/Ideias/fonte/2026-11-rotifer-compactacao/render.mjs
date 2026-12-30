import puppeteer from 'puppeteer-core';
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [mode, out, ...rest] = process.argv.slice(2); // mode: stills|video
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--allow-file-access-from-files', '--font-render-hinting=none'] });
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1350 });
page.on('console', m => console.log('page:', m.text()));
page.on('pageerror', e => console.log('ERR', e.message));
await page.goto('file://' + process.cwd() + '/reel.html');
await page.evaluate(() => window.ready);
const grab = async t => Buffer.from((await page.evaluate(t => { draw(t); return document.getElementById('c').toDataURL('image/png').split(',')[1]; }, t)), 'base64');
if (mode === 'stills') {
  for (const t of rest) fs.writeFileSync(`${out}_${t}.png`, await grab(+t));
} else {
  const fps = 30, dur = +rest[0] || 12, tmp = out.replace(/\.mp4$/, '.tmp.mp4');
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < fps * dur; i++) { const b = await grab(i / fps); if (!ff.stdin.write(b)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end();
  const code = await new Promise(r => ff.on('close', r));
  if (code === 0) fs.renameSync(tmp, out); else console.log('ffmpeg failed', code);
}
await browser.close();
