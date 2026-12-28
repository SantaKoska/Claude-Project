// Render every frame at 30 fps with Playwright and encode H.264 (yuv420p).
// Usage: node tools/render.js [page.html] [fps] [workers]
const { chromium } = require('playwright');
// Raster on the CPU (--disable-gpu-rasterization): GPU raster under SwiftShader left unfinished or stale
// tiles in ~1 of 3 frames (black boxes, patches of earlier scenes). WebGL still works. Found 29 Nov 2026.
const path = require('path'), fs = require('fs');
const { spawnSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..');
const HTML = path.resolve(process.argv[2] || path.join(ROOT, 'index.html'));
const STEM = path.basename(HTML, '.html');
const BUILD = path.join(ROOT, 'build', STEM);
const FPS = +(process.argv[3] || 30), WORKERS = +(process.argv[4] || 4);
const FR = path.join(BUILD, 'frames');

(async () => {
  // RESUME=1 keeps frames already on disk (e.g. after a timeout) and renders only the missing ones
  if (!process.env.RESUME && !process.env.ONLY) fs.rmSync(FR, { recursive: true, force: true });
  fs.mkdirSync(FR, { recursive: true });
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--disable-gpu-rasterization', '--disable-zero-copy', '--run-all-compositor-stages-before-draw'] });
  const extra = []; const launchExtra = async o => { const x = await chromium.launch(o); extra.push(x); return x; };
  // SEPARATE=1: one browser (own GPU process) per worker, so SwiftShader work runs on all cores instead of queueing in one GPU process
  const open = async () => {
    const br = process.env.SEPARATE ? await launchExtra({ args: ['--allow-file-access-from-files', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--disable-gpu-rasterization', '--disable-zero-copy', '--run-all-compositor-stages-before-draw'] }) : browser;
    const p = await br.newPage({ viewport: { width: +(process.env.W || 1080), height: +(process.env.H || 1920) }, deviceScaleFactor: 1 });
    p.on('pageerror', e => { console.error('[pageerror]', e.message); process.exit(1); });
    await p.goto('file://' + HTML);
    await p.waitForFunction(() => window.READY === true, null, { timeout: +(process.env.READY_MS || 30000) });
    return p;
  };
  const first = await open();
  const dur = await first.evaluate(() => window.DURATION);
  fs.writeFileSync(path.join(BUILD, 'sfx.json'), JSON.stringify(
    { duration: dur, sfx: await first.evaluate(() => window.SFX), music: await first.evaluate(() => window.CONFIG.music), beat: await first.evaluate(() => window.BEAT || null) }, null, 1));
  const N = Math.round(dur * FPS);
  console.log(`duration ${dur}s -> ${N} frames, ${WORKERS} workers`);
  const pages = [first]; for (let i = 1; i < WORKERS; i++) pages.push(await open());
  let done = 0; const t0 = Date.now();
  await Promise.all(pages.map(async (p, w) => {
    for (let f = w; f < N; f += WORKERS) {
      const fp = path.join(FR, `f${String(f).padStart(5, '0')}.jpg`);
      if (process.env.ONLY && (f < +process.env.ONLY.split('-')[0] || f > +process.env.ONLY.split('-')[1])) continue;
      if (process.env.RESUME && fs.existsSync(fp) && fs.statSync(fp).size > 0) { done++; continue; }
      await p.evaluate(t => window.seek(t), f / FPS);
      await p.screenshot({ path: path.join(FR, `f${String(f).padStart(5, '0')}.jpg`), type: 'jpeg', quality: +(process.env.JPEGQ || 95), timeout: 180000 });
      if (++done % 100 === 0) console.log(`  ${done}/${N}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
  }));
  // stale-tile check: scan, then re-shoot every flagged frame on a fresh page; a frame that differs was a glitch and is replaced
  spawnSync('python3', [path.join(__dirname, 'glitchscan.py'), FR], { stdio: 'inherit' });
  const flagged = JSON.parse(fs.readFileSync(path.join(BUILD, 'glitch.json'), 'utf8'));
  if (flagged.length) {
    const fp = await open(); let fixed = 0;
    for (const f of flagged) {
      const file = path.join(FR, `f${String(f).padStart(5, '0')}.jpg`), tmp = path.join(BUILD, 'reshoot.jpg');
      await fp.evaluate(t => window.seek(0), 0); await fp.evaluate(t => window.seek(t), f / FPS);
      await fp.screenshot({ path: tmp, type: 'jpeg', quality: 95 });
      const d = spawnSync('python3', ['-c', 'import sys,numpy as n;from PIL import Image as I;a,b=[n.asarray(I.open(x).convert("L"),float) for x in sys.argv[1:]];print(((abs(a-b)>40).mean()))', file, tmp]);
      if (+d.stdout.toString() > 0.002) { fs.copyFileSync(tmp, file); fixed++; }
    }
    console.log(`glitch check: ${flagged.length} flagged, ${fixed} re-shot (real glitches), ${flagged.length - fixed} were motion`);
  }
  for (const x of extra) await x.close();
  await browser.close();
  if (process.env.SKIPENC) { console.log('frames done (SKIPENC: no encode)'); return; }
  const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(FR, 'f%05d.jpg'),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
    path.join(BUILD, 'video.mp4')], { stdio: 'inherit' });
  if (r.status) process.exit(r.status);
  console.log('video -> build/video.mp4');
})();
