#!/usr/bin/env node
// render.mjs: fill a mold with a spec and render it to PNG, measuring the art for the code gates.
//
//   node engine/render.mjs --mold <id> --spec spec.json --out <dir>/<name>
//     writes <name>.html, <name>.png (1080x1350, 1x), <name>.phone.png (350 px wide, what a phone feed shows)
//     and <name>.gates.json; prints the gates JSON on stdout.
//   node engine/render.mjs --selftest        renders every mold with its sample.json into /tmp/molds-selftest
//   node engine/render.mjs --list            prints every mold.json as one JSON list (for the producer)
//
// Spec: {"headline": "...", "em": "...", ...slots}. Image slots hold a path relative to the spec file
// (or absolute). Text is HTML-escaped; slots named *_html or *_svg go in raw (the producer builds them).
// Exit codes: 0 rendered and every hard gate passed, 1 rendered with a failed hard gate,
// 2 bad input (missing mold, spec or required slot), 3 render failed.

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '..');
const MOLDS = path.join(HERE, 'molds');
const FONTS = pathToFileURL(path.join(ROOT, 'brand-public', 'fonts')).href;

// ---------- tiny mustache: {{x}} escaped, {{{x}}} raw, {{#x}}..{{/x}} list or truthy, {{^x}}..{{/x}} falsy,
// {{.}} current item, {{@i}} 1-based index, {{@i0}} 0-based, {{@n}} list length, dotted names (a.b).
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
function lookup(stack, name) {
  if (name === '.') return stack[stack.length - 1];
  for (let i = stack.length - 1; i >= 0; i--) {
    let v = stack[i];
    if (v == null || typeof v !== 'object') continue;
    const parts = name.split('.');
    if (!(parts[0] in v)) continue;
    for (const p of parts) v = v == null ? undefined : v[p];
    return v;
  }
  return undefined;
}
export function fill(tpl, data, stack = [data]) {
  let out = '', i = 0;
  const re = /\{\{(\{?)([#^\/]?)\s*([\w.@]+)\s*\}?\}\}/g;
  let m;
  while ((m = re.exec(tpl))) {
    out += tpl.slice(i, m.index);
    const [whole, raw, kind, name] = m;
    i = m.index + whole.length;
    if (kind === '#' || kind === '^') {
      // find the matching close tag (nesting aware)
      let depth = 1, j = i, close;
      const tre = new RegExp(`\\{\\{([#^/])\\s*${name.replace(/[.@]/g, '\\$&')}\\s*\\}\\}`, 'g');
      tre.lastIndex = i;
      let t;
      while ((t = tre.exec(tpl))) { if (t[1] === '/') { if (--depth === 0) { close = t; break; } } else depth++; }
      if (!close) throw new Error(`unclosed section ${name}`);
      const inner = tpl.slice(i, close.index);
      const v = lookup(stack, name);
      if (kind === '#') {
        if (Array.isArray(v)) v.forEach((item, k) => { out += fill(inner, data, [...stack, { '@i': k + 1, '@i0': k, '@n': v.length }, item]); });
        else if (v) out += fill(inner, data, typeof v === 'object' ? [...stack, v] : stack);
      } else if (!v || (Array.isArray(v) && !v.length)) out += fill(inner, data, stack);
      i = close.index + close[0].length;
      re.lastIndex = i;
      void j;
    } else if (kind === '/') {
      throw new Error(`stray close ${name}`);
    } else {
      const v = lookup(stack, name);
      out += raw || /(_html|_svg)$/.test(name) ? (v ?? '') : esc(v);
    }
  }
  return out + tpl.slice(i);
}

// ---------- molds
export function listMolds() {
  return fs.readdirSync(MOLDS).filter(d => fs.existsSync(path.join(MOLDS, d, 'mold.json')))
    .map(d => ({ ...JSON.parse(fs.readFileSync(path.join(MOLDS, d, 'mold.json'), 'utf8')), id: d }));
}

function resolveImages(spec, mold, specDir) {
  const toUrl = p => {
    if (!p || /^(data:|https?:|file:)/.test(p)) return p;
    const abs = path.isAbsolute(p) ? p : path.resolve(specDir, p);
    if (!fs.existsSync(abs)) throw Object.assign(new Error(`image not found: ${p}`), { code: 2 });
    return pathToFileURL(abs).href;
  };
  const walk = (val, def) => {
    if (!def) return val;
    if (def.type === 'image') return toUrl(val);
    if (def.type === 'list' && Array.isArray(val)) return val.map(it => {
      if (def.item && typeof it === 'object') { const o = { ...it }; for (const [k, d] of Object.entries(def.item)) o[k] = walk(it[k], d); return o; }
      return walk(it, def.item);
    });
    if (def.type === 'object' && val && def.fields) { const o = { ...val }; for (const [k, d] of Object.entries(def.fields)) o[k] = walk(val[k], d); return o; }
    return val;
  };
  const out = { ...spec };
  for (const [k, d] of Object.entries(mold.slots || {})) if (k in out) out[k] = walk(out[k], d);
  return out;
}

function checkSpec(spec, mold) {
  const errs = [];
  const words = s => String(s || '').trim().split(/\s+/).filter(Boolean).length;
  const chk = (key, val, def, where) => {
    if (val == null || val === '' || (Array.isArray(val) && !val.length)) { if (def.required) errs.push(`${where}${key} is required`); return; }
    if (def.type === 'text') {
      if (def.max_words && words(val) > def.max_words) errs.push(`${where}${key} has ${words(val)} words (max ${def.max_words})`);
      if (def.max_chars && String(val).length > def.max_chars) errs.push(`${where}${key} has ${String(val).length} chars (max ${def.max_chars})`);
    }
    if (def.type === 'list') {
      if (def.min && val.length < def.min) errs.push(`${where}${key} has ${val.length} items (min ${def.min})`);
      if (def.max && val.length > def.max) errs.push(`${where}${key} has ${val.length} items (max ${def.max})`);
      if (def.item && def.item.type === undefined) val.forEach((it, n) => { for (const [k, d] of Object.entries(def.item)) chk(k, it?.[k], d, `${where}${key}[${n}].`); });
    }
  };
  for (const [k, d] of Object.entries(mold.slots || {})) chk(k, spec[k], d, '');
  return errs;
}

// A lone short word on the last line looks broken: glue the last two words of every short text slot.
function noOrphans(spec) {
  const o = { ...spec };
  for (const k of ['headline', 'em']) if (typeof o[k] === 'string') {
    const w = o[k].trim().split(/\s+/);
    if (w.length >= 3) o[k] = w.slice(0, -2).join(' ') + ' ' + w.slice(-2).join('\u00A0');
  }
  return o;
}

export function buildHtml(moldId, spec, specDir) {
  const dir = path.join(MOLDS, moldId);
  if (!fs.existsSync(path.join(dir, 'mold.json'))) throw Object.assign(new Error(`no mold ${moldId}`), { code: 2 });
  const mold = JSON.parse(fs.readFileSync(path.join(dir, 'mold.json'), 'utf8'));
  const errs = checkSpec(spec, mold);
  if (errs.length) throw Object.assign(new Error('spec: ' + errs.join('; ')), { code: 2, errs });
  const data = resolveImages(noOrphans(spec), mold, specDir);
  const base = fs.readFileSync(path.join(MOLDS, '_base.css'), 'utf8').replaceAll('{{FONTS}}', FONTS);
  const body = fill(fs.readFileSync(path.join(dir, 'mold.html'), 'utf8'), { ...data, SIG: 'Vinicius Castelli' });
  return { mold, html: `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>${base}</style></head><body>${body}</body></html>` };
}

// ---------- measuring, in the page
async function fitAndMeasure(page) {
  return page.evaluate(async () => {
    await document.fonts.ready;
    const imgs = [...document.images];
    await Promise.all(imgs.map(im => im.complete ? 0 : new Promise(r => { im.onload = im.onerror = r; })));
    // auto-fit: [data-fit="H"] shrinks its font until its height is <= H px, never below data-fit-min
    for (const el of document.querySelectorAll('[data-fit]')) {
      const max = +el.dataset.fit, min = +(el.dataset.fitMin || 40);
      let fs = parseFloat(getComputedStyle(el).fontSize);
      while (el.getBoundingClientRect().height > max && fs > min) { fs -= 2; el.style.fontSize = fs + 'px'; }
    }
    const W = 1080, H = 1350;
    const issues = [], warns = [];
    const faces = [...document.fonts];
    for (const f of faces) { try { await f.load(); } catch { issues.push(`font ${f.family} ${f.weight} ${f.style} failed`); } }
    const loaded = new Set(faces.filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '')));
    for (const need of ['Source Serif 4', 'IBM Plex Sans']) if (!loaded.has(need)) issues.push(`${need} not loaded`);
    for (const im of imgs) if (!im.naturalWidth) issues.push(`broken image ${im.src.slice(-80)}`);
    const rgb = s => (s.match(/[\d.]+/g) || []).map(Number);
    const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= .03928 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; }; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
    const bgOf = el => {
      for (let e = el; e; e = e.parentElement) {
        const cs = getComputedStyle(e);
        if (cs.backgroundImage && cs.backgroundImage !== 'none' && !cs.backgroundImage.startsWith('linear')) return null;
        const c = rgb(cs.backgroundColor); if (c.length >= 3 && (c[3] ?? 1) > .6) return c;
      }
      return [255, 255, 255];
    };
    // is `top` (the element painted at a point of `el`'s text) an opaque thing laid over it?
    const opaqueOver = (top, el) => {
      if (!top || top === el || el.contains(top) || top.contains(el) || top.closest('[data-decor]')) return false;
      for (let e = top; e && !e.contains(el); e = e.parentElement) {
        if (e.tagName === 'IMG' || e.tagName === 'svg') return true;
        const cs = getComputedStyle(e);
        const c = rgb(cs.backgroundColor);
        if ((c.length >= 3 && (c[3] ?? 1) > .5) || (cs.backgroundImage && cs.backgroundImage !== 'none')) return true;
      }
      return false;
    };
    // text nodes: size, overflow, contrast
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const textBoxes = [];
    let n;
    while ((n = walker.nextNode())) {
      if (!n.textContent.trim()) continue;
      const el = n.parentElement;
      const cs = getComputedStyle(el);
      if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
      if (el.closest('svg') || el.closest('[data-decor]')) continue;
      const range = document.createRange(); range.selectNodeContents(n);
      const rects = [...range.getClientRects()];
      const fsz = parseFloat(cs.fontSize);
      const label = n.textContent.trim().slice(0, 40);
      if (fsz < 18) issues.push(`text under 18 px (${fsz}px): "${label}"`);
      else if (fsz < 22) warns.push(`small text ${fsz}px: "${label}"`);
      for (const r of rects) if (r.left < 0 || r.top < 0 || r.right > W + 1 || r.bottom > H + 1) { issues.push(`text off the page: "${label}"`); break; }
      // clipped by an overflow:hidden ancestor
      for (let e = el; e && e !== document.body; e = e.parentElement) {
        const ecs = getComputedStyle(e);
        if (ecs.overflow === 'hidden' || ecs.overflowX === 'hidden' || ecs.overflowY === 'hidden') {
          const b = e.getBoundingClientRect();
          if (rects.some(r => r.right > b.right + 2 || r.bottom > b.bottom + 2 || r.left < b.left - 2 || r.top < b.top - 2)) { issues.push(`text clipped: "${label}"`); }
          break;
        }
      }
      const bg = bgOf(el);
      if (bg) {
        const fg = rgb(cs.color); const a = fg[3] ?? 1;
        const mix = fg.slice(0, 3).map((c, k) => c * a + bg[k] * (1 - a));
        const L1 = lum(mix), L2 = lum(bg); const ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
        const big = fsz >= 32 || (fsz >= 24 && +cs.fontWeight >= 600);
        if (ratio < (big ? 3 : 4.5)) issues.push(`low contrast ${ratio.toFixed(2)}: "${label}"`);
      }
      // hidden under another element (a card on top of a card)
      let covered = 0;
      for (const r of rects) {
        const x = Math.min(Math.max(r.left + r.width / 2, 0), W - 1), y = Math.min(Math.max(r.top + r.height / 2, 0), H - 1);
        const top = document.elementFromPoint(x, y);
        if (opaqueOver(top, el)) covered++;
        const t2 = document.elementFromPoint(Math.min(r.right - 3, W - 1), y);
        if (opaqueOver(t2, el)) covered++;
      }
      if (covered) issues.push(`text hidden under another element: "${label}"`);
      textBoxes.push({ el, rects, label });
    }
    // headline and em
    const h1 = document.querySelector('.hl');
    const ems = h1 ? h1.querySelectorAll('em') : [];
    const words = h1 ? h1.textContent.trim().split(/\s+/).length : 0;
    if (!h1) issues.push('no headline (.hl)');
    if (words > 16) issues.push(`headline has ${words} words (max 16)`);
    else if (words > 12) warns.push(`headline has ${words} words (aim for 12)`);
    if (ems.length !== 1) issues.push(`headline needs exactly one italic key phrase (has ${ems.length})`);
    if (h1) {
      const lines = [...h1.getClientRects()]; void lines;
      const lh = parseFloat(getComputedStyle(h1).lineHeight) || parseFloat(getComputedStyle(h1).fontSize);
      const nl = Math.round(h1.getBoundingClientRect().height / lh);
      if (nl > 5) issues.push(`headline runs ${nl} lines (max 5)`);
      // overlap of the headline with other text
      const hb = h1.getBoundingClientRect();
      for (const t of textBoxes) {
        if (h1.contains(t.el)) continue;
        if (t.el.closest('[data-allow-overlap]')) continue;
        if (t.rects.some(r => r.left < hb.right - 4 && r.right > hb.left + 4 && r.top < hb.bottom - 4 && r.bottom > hb.top + 4)) { issues.push(`text collides with the headline: "${t.label}"`); break; }
      }
      const hfs = parseFloat(getComputedStyle(h1).fontSize);
      if (hfs < 60) issues.push(`headline font ${hfs}px is too small for the feed (min 60)`);
    }
    // signature
    const sig = document.querySelector('.sig');
    if (!sig || sig.textContent.trim() !== 'Vinicius Castelli') issues.push('signature missing or changed');
    // background: never tinta
    const pageEl = document.querySelector('.page') || document.body;
    const pbg = rgb(getComputedStyle(pageEl).backgroundColor);
    if (pbg[0] === 22 && pbg[1] === 24 && pbg[2] === 29) issues.push('tinta background (use coomassie)');
    // accent discipline: count marca-texto areas (warn only)
    let mt = 0;
    for (const e of document.querySelectorAll('body *')) {
      const cs = getComputedStyle(e);
      const c = rgb(cs.backgroundColor);
      if (c[0] === 242 && c[1] === 212 && c[2] === 59 && (c[3] ?? 1) > .5 && e.getBoundingClientRect().width > 30) mt++;
    }
    if (mt > 2) warns.push(`marca-texto used on ${mt} areas`);
    const hero = document.querySelectorAll('[data-hero]').length;
    if (!hero) warns.push('no element marked data-hero');
    return { issues: [...new Set(issues)], warns: [...new Set(warns)], headline_words: words, marca_texto_areas: mt };
  });
}

export async function render(moldId, spec, outBase, { browser, specDir } = {}) {
  const { chromium } = require('playwright');
  const { html } = buildHtml(moldId, spec, specDir || process.cwd());
  fs.mkdirSync(path.dirname(outBase), { recursive: true });
  fs.writeFileSync(outBase + '.html', html);
  const own = !browser;
  browser = browser || await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    await page.goto(pathToFileURL(path.resolve(outBase + '.html')).href, { waitUntil: 'load' });
    const g = await fitAndMeasure(page);
    await page.screenshot({ path: outBase + '.png', clip: { x: 0, y: 0, width: 1080, height: 1350 } });
    // phone feed: the same art at 350 px wide
    const ph = await browser.newPage({ viewport: { width: 350, height: 438 }, deviceScaleFactor: 1 });
    const b64 = fs.readFileSync(outBase + '.png').toString('base64');
    await ph.setContent(`<body style="margin:0"><img src="data:image/png;base64,${b64}" style="width:350px;height:437.5px;display:block"></body>`);
    await ph.screenshot({ path: outBase + '.phone.png', clip: { x: 0, y: 0, width: 350, height: 437 } });
    await ph.close(); await page.close();
    const result = { mold: moldId, png: outBase + '.png', phone: outBase + '.phone.png', pass: g.issues.length === 0, ...g };
    fs.writeFileSync(outBase + '.gates.json', JSON.stringify(result, null, 2));
    return result;
  } finally { if (own) await browser.close(); }
}

// ---------- CLI
async function main() {
  const a = process.argv.slice(2);
  const get = k => { const i = a.indexOf(k); return i >= 0 ? a[i + 1] : undefined; };
  if (a.includes('--help') || !a.length) { console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(1, 14).join('\n')); return 0; }
  if (a.includes('--list')) { console.log(JSON.stringify(listMolds())); return 0; }
  if (a.includes('--selftest')) {
    const { chromium } = require('playwright');
    const out = get('--out') || path.join(os.tmpdir(), 'molds-selftest');
    const only = get('--only');
    const browser = await chromium.launch();
    let bad = 0; const results = [];
    for (const m of listMolds()) {
      if (only && m.id !== only) continue;
      const sp = path.join(MOLDS, m.id, 'sample.json');
      if (!fs.existsSync(sp)) { console.error(`${m.id}: no sample.json`); bad++; continue; }
      try {
        const r = await render(m.id, JSON.parse(fs.readFileSync(sp, 'utf8')), path.join(out, m.id), { browser, specDir: path.dirname(sp) });
        results.push(r);
        console.error(`${r.pass ? 'ok  ' : 'FAIL'} ${m.id}${r.issues.length ? '  ' + r.issues.join(' | ') : ''}${r.warns.length ? '  (warn: ' + r.warns.join(' | ') + ')' : ''}`);
        if (!r.pass) bad++;
      } catch (e) { console.error(`FAIL ${m.id}: ${e.message}`); bad++; }
    }
    await browser.close();
    console.log(JSON.stringify({ out, molds: results.length, failed: bad }));
    return bad ? 1 : 0;
  }
  const mold = get('--mold'), specPath = get('--spec'), out = get('--out');
  if (!mold || !specPath || !out) { console.error('usage: render.mjs --mold id --spec spec.json --out dir/name'); return 2; }
  const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
  const r = await render(mold, spec, out, { specDir: path.dirname(path.resolve(specPath)) });
  console.log(JSON.stringify(r));
  return r.pass ? 0 : 1;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().then(c => process.exit(c), e => { console.error(e.message); process.exit(e.code === 2 ? 2 : 3); });
}
