// Determinism check: node tools/stride.js page.html
// Seeks every frame forward and then in reverse and compares the state of the camera, every scene group,
// the overlays and the caption pages. Any mismatch = a frame that depends on seek order (shake/jumps in the render).
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.READY === true, null, { timeout: 30000 });
  const D = await p.evaluate(() => window.DURATION); const N = Math.floor(D * 30);
  const snap = () => { const q = [...document.querySelectorAll('#cam, #sets > g, #sets > g > g, #front > g, #captions .page, svg text')];
    return q.map(e => (e.getAttribute('transform') || '') + '/' + (e.style.opacity || '') + '/' + (e.style.transform || '') + '/' + (e.tagName === 'text' ? e.textContent : '')).join('|'); };
  const grab = async order => { const out = {}; for (const i of order) out[i] = await p.evaluate(([t, f]) => { window.seek(t); return eval(f)(); }, [i / 30, '(' + snap.toString() + ')']); return out; };
  const idx = [...Array(N).keys()]; const A = await grab(idx), B = await grab([...idx].reverse());
  const bad = idx.filter(i => A[i] !== B[i]); console.log('frames', N, 'mismatches', bad.length, bad.slice(0, 12).map(i => (i / 30).toFixed(2)).join(' ')); await b.close();
})();
