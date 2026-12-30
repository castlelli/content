import puppeteer from 'puppeteer-core';
import ffmpegPath from 'ffmpeg-static';
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const [, , page_html, out_mp4, out_png] = process.argv;
const FPS = 30;
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
  args: ['--no-sandbox', '--disable-gpu', '--force-device-scale-factor=1'] });
const page = await browser.newPage();
await page.setViewport({ width: 1200, height: 1500 });
await page.goto('file://' + page_html, { waitUntil: 'networkidle0' });
await page.waitForFunction('window.REEL_DURATION && document.fonts.status === "loaded"');
await new Promise(r => setTimeout(r, 1500));
const T = await page.evaluate('window.REEL_DURATION');
const n = Math.round(T * FPS);
const ff = spawn(ffmpegPath, ['-y', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
  '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out_mp4],
  { stdio: ['pipe', 'inherit', 'inherit'] });
const grab = t => page.evaluate(t => { window.renderAt(t); return document.getElementById('stage').toDataURL('image/png').split(',')[1]; }, t);
for (let i = 0; i < n; i++) {
  const buf = Buffer.from(await grab(i / FPS), 'base64');
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (i % 60 === 0) console.log(`frame ${i}/${n}`);
}
ff.stdin.end();
writeFileSync(out_png, Buffer.from(await grab(15.5), 'base64'));
await browser.close();
const code = await new Promise(r => ff.on('close', r));
console.log(code === 0 ? `DONE ${n} frames -> ${out_mp4}` : `ffmpeg exited ${code}`);
process.exit(code);
