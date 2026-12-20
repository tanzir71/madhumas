// Where each background was taken, for the small charts. node positions.mjs <project folder> <shots folder>
import fs from 'fs'; import { serve, browser } from './lib.mjs';
const [, , root, out] = process.argv; if (!out) { console.error('node positions.mjs <project folder> <shots folder>'); process.exit(2); }
const s = await serve(root), b = await browser({ gl: true }), p = await b.newPage(); await p.goto(s.base + 'reference/lookdev/index.html?w=200&h=120'); await p.waitForFunction('window.READY', null, { timeout: 90000 }); const o = {};
for (const n of await p.evaluate('window.SHOTS')) { await p.evaluate((q) => window.shoot(q), n); o[n] = await p.evaluate('window.AT'); }
fs.writeFileSync(`${out}/at.json`, JSON.stringify(o)); await b.close(); s.close();
