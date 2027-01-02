#!/usr/bin/env python3
"""Generate soft music + sound effects in code, duck music under the voice,
and master the mix to ~-10 LUFS (true peak -1 dBTP).

Inputs : build/voice_cut.wav, build/sfx.json (written by render.js)
Output : build/mix.wav
"""
import json, os, re, subprocess
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys
STEM = sys.argv[1] if len(sys.argv) > 1 else "index"
B = lambda *p: os.path.join(ROOT, "build", STEM, *p)
SR = 48000
rng = np.random.default_rng(7)


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def write(path, st):
    st.astype(np.float32).T.copy().tofile(B("tmp.f32"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", B("tmp.f32"),
                    "-c:a", "pcm_f32le", path], check=True)
    os.remove(B("tmp.f32"))


def tt(d): return np.arange(int(d * SR)) / SR


def midi(n): return 440.0 * 2 ** ((n - 69) / 12)


NOTE = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6,
        "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def chord(name):
    m = re.match(r"([A-G][#b]?)(m?)", name)
    root = NOTE[m.group(1)]
    third = 3 if m.group(2) else 4
    return root, [root, root + third, root + 7]


def add(buf, sig, t0, pan=0.0, gain=1.0):
    i = int(t0 * SR)
    if i >= buf.shape[1] or i + len(sig) <= 0: return
    s = sig[max(0, -i): buf.shape[1] - i] * gain
    i = max(i, 0)
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[0, i:i + len(s)] += s * l * 1.414
    buf[1, i:i + len(s)] += s * r * 1.414


def boxavg(x, n):
    """same result as np.convolve(x, ones(n) / n, "same"), with a running sum instead of n multiplications per sample"""
    c = np.concatenate([[0.0], np.cumsum(x)]); k = np.arange(len(x)) + (n - 1) // 2
    return np.maximum((c[np.clip(k + 1, 0, len(x))] - c[np.clip(k + 1 - n, 0, len(x))]) / n, 0.0)


def onepole_lp(x, cut):
    """time-varying one-pole lowpass; cut may be an array (Hz)."""
    cut = np.broadcast_to(cut, x.shape)
    a = np.exp(-2 * np.pi * cut / SR)
    y = np.empty_like(x); z = 0.0
    for i in range(len(x)):
        z = (1 - a[i]) * x[i] + a[i] * z
        y[i] = z
    return y


# --------------------------------------------------------------- music
def dark_music(dur, cfg):
    """Mystery bed: a low drone that breathes, wind, and sparse minor piano notes in a big room (no drums)."""
    N = int(dur * SR); t = np.arange(N) / SR; out = np.zeros((2, N))
    root = 33 + NOTE.get(cfg.get("key", "D"), 2)          # low drone (MIDI)
    for k, (n, amp) in enumerate(((root, .5), (root + 7, .28), (root + 12, .18), (root + 15, .08))):
        f = midi(n); lfo = 0.6 + 0.4 * np.sin(2 * np.pi * (0.05 + 0.017 * k) * t + k)
        for det, pan in ((-5, -0.5), (5, 0.5)):
            ff = f * 2 ** (det / 1200)
            add(out, (np.sin(2 * np.pi * ff * t) + .25 * np.sin(4 * np.pi * ff * t)) * lfo * amp * .09, 0, pan, 1)
    wind = onepole_lp(rng.standard_normal(N), 500) - onepole_lp(rng.standard_normal(N), 120)
    gust = 0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t) * np.sin(2 * np.pi * 0.031 * t + 1)
    wg = cfg.get("wind", 1.0)                              # wind=0 drops the noise layer (it can sound like murmuring voices)
    add(out, wind * gust * .25 * wg, 0, -0.2, 1); add(out, np.roll(wind, SR // 3) * gust * .2 * wg, 0, 0.3, 1)
    # sparse piano: minor notes, one every ~3.5 s, random register
    scale = [0, 3, 7, 10, 12, 15, 14, 8]; tk = 2.0; dry = np.zeros((2, N))
    while tk < dur - 2:
        n = 57 + NOTE.get(cfg.get("key", "D"), 2) + scale[int(rng.integers(len(scale)))]; f = midi(n); tn = tt(4.0)
        sig = sum(a * np.sin(2 * np.pi * f * r * tn) * np.exp(-tn * d) for r, a, d in ((1, 1, 1.1), (2, .35, 2.2), (3, .12, 3.5))) * np.minimum(tn / .004, 1)
        add(dry, sig, tk, float(rng.uniform(-.5, .5)), .05); tk += float(rng.uniform(2.8, 4.6))
    ir_t = tt(3.5)
    for c in range(2):
        ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 1.1); ir[:int(0.02 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        L = 1 << int(np.ceil(np.log2(N + len(ir))))
        out[c] += dry[c] * .6 + .9 * np.fft.irfft(np.fft.rfft(dry[c], L) * np.fft.rfft(ir, L), L)[:N]
    fade = np.ones(N); fi = int(1.5 * SR); fo = int(2.0 * SR)
    fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
    return out * fade


def rise_music(dur, cfg):
    """Cinematic build (silent series): soft piano + warm pad that grow with an intensity curve, a heartbeat pulse
    that joins in, a big hit at cfg['climax'] and a calm resolve. cfg['curve'] = [[t, 0..1], ...]."""
    N = int(dur * SR); t = np.arange(N) / SR; dry = np.zeros((2, N)); low = np.zeros((2, N))
    cv = np.array(cfg.get("curve", [[0, .3], [dur, .3]]), float); inten = np.interp(t, cv[:, 0], cv[:, 1])
    I = lambda x: float(np.interp(x, cv[:, 0], cv[:, 1]))
    bpm = cfg.get("bpm", 96); beat = 60 / bpm; bar = beat * 4; chords = cfg.get("chords", ["C", "G", "Am", "F"])
    climax = cfg.get("climax", dur * .7)
    for b in range(int(np.ceil(dur / bar)) + 1):
        t0 = b * bar; root, tri = chord(chords[b % len(chords)]); lv = I(t0)
        # pad: three stacked voices, detuned, slow swell (louder with intensity)
        for n in tri + [tri[0] + 12]:
            note = 48 + n if 48 + n <= 57 else 36 + n
            f = midi(note + 12); tn = tt(bar + 1.5); env = np.minimum(tn / .8, 1) * np.where(tn > bar, np.exp(-(tn - bar) / .7), 1)
            for det, pan in ((-6, -.7), (6, .7)):
                ff = f * 2 ** (det / 1200); sig = np.sin(2 * np.pi * ff * tn) + .3 * np.sin(4 * np.pi * ff * tn) + .12 * np.sin(6 * np.pi * ff * tn)
                add(dry, sig * env, t0, pan, .022 * (.4 + 1.1 * lv))
        # piano: an arpeggio whose density follows the intensity (quarters -> eighths -> sixteenths)
        step = beat if lv < .35 else beat / 2 if lv < .75 else beat / 4
        pat = [0, 1, 2, 1, 2, 3, 2, 1]; k = 0; tk = t0
        while tk < t0 + bar - 1e-6:
            n = 60 + ([*tri, tri[0] + 12])[pat[k % 8]]
            f = midi(n + (12 if lv > .6 and k % 4 == 3 else 0)); tn = tt(1.6)
            sig = sum(a * np.sin(2 * np.pi * f * r * tn) * np.exp(-tn * d) for r, a, d in ((1, 1, 2.2), (2, .4, 4), (3, .15, 6), (4.01, .06, 9))) * np.minimum(tn / .003, 1)
            add(dry, sig, tk, -.3 if k % 2 else .3, .045 * (.6 + .5 * I(tk))); k += 1; tk += step
        # bass + heartbeat pulse once the build starts
        bf = midi(36 + root if 36 + root <= 43 else 24 + root); tn = tt(bar)
        add(low, (np.sin(2 * np.pi * bf * tn) + .3 * np.sin(4 * np.pi * bf * tn)) * np.minimum(tn / .02, 1) * np.exp(-tn * .9), t0, 0, .12 * lv)
        for q in range(4):
            tq = t0 + q * beat
            if not cfg.get("pulse", True) or I(tq) < .45 or abs(tq - climax) < bar * .5 or tq > climax + 1.5 * bar: continue
            tn = tt(.35); f = 42 + 60 * np.exp(-tn * 26); kick = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tn * 8)
            add(low, kick, tq, 0, .32 * I(tq)); add(low, kick * .6, tq + beat * .28, 0, .18 * I(tq))
    # string-like riser into the climax, then the hit (sub boom + cymbal wash)
    rd = 3.0; tn = tt(rd); n = onepole_lp(rng.standard_normal(len(tn)), 2500) * (tn / rd) ** 2
    add(dry, n * .35, climax - rd, 0, 1)
    tn = tt(4.0); boom = np.sin(2 * np.pi * np.cumsum(38 + 50 * np.exp(-tn * 6)) / SR) * np.exp(-tn * 1.3)
    wash = onepole_lp(rng.standard_normal(len(tn)), 7000) * np.exp(-tn * 1.1) * .25
    add(low, boom * .9, climax, 0, 1); add(dry, wash, climax, 0, 1)
    ir_t = tt(3.0)
    for c in range(2):
        ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / .9); ir[:int(.02 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        L = 1 << int(np.ceil(np.log2(N + len(ir))))
        dry[c] = dry[c] * .75 + .55 * np.fft.irfft(np.fft.rfft(dry[c], L) * np.fft.rfft(ir, L), L)[:N]
    m = dry + low
    fade = np.ones(N); fi = int(.4 * SR); fo = int(cfg.get("fadeOut", 1.2) * SR)
    fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo) ** 1.4
    return m * fade


def comic_music(dur, cfg):
    """Cartoon score (silent comedy): sections [[t0, t1, mode], ...]; modes:
    bouncy (marimba + pizzicato + claps), drag (slow tuba + lazy clock, the endless meeting),
    chase (fast marimba gallop), dream (music box), none."""
    N = int(dur * SR); dry = np.zeros((2, N))
    def marimba(f, d=.6):
        t = tt(d); return (np.sin(2*np.pi*f*t)*np.exp(-t*7) + .35*np.sin(2*np.pi*4*f*t)*np.exp(-t*28) + .15*np.sin(2*np.pi*10*f*t)*np.exp(-t*60)) * np.minimum(t/.002, 1)
    def pizz(f):
        t = tt(.5); return (np.sin(2*np.pi*f*t) + .5*np.sin(4*np.pi*f*t)*np.exp(-t*10)) * np.exp(-t*8) * np.minimum(t/.004, 1)
    def tuba(f, d):
        t = tt(d + .2); v = 1 + .006*np.sin(2*np.pi*5*t); ph = np.cumsum(f*v)/SR
        env = np.minimum(t/.06, 1) * np.where(t > d, np.exp(-(t-d)/.08), 1)
        return (np.sin(2*np.pi*ph) + .55*np.sin(4*np.pi*ph) + .3*np.sin(6*np.pi*ph) + .12*np.sin(8*np.pi*ph)) * env
    def box(f):
        t = tt(1.4); return (np.sin(2*np.pi*f*t) + .3*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*6)) * np.exp(-t*2.5) * np.minimum(t/.003, 1)
    def clap():
        t = tt(.18); n = rng.standard_normal(len(t)); n = n - onepole_lp(n, 900); return onepole_lp(n, 5000) * np.exp(-t*30)
    def kick():
        t = tt(.25); return np.sin(2*np.pi*np.cumsum(50+120*np.exp(-t*30))/SR) * np.exp(-t*14)
    def put(sig, t0, t1, pan, g):
        if t0 >= t1 - .01: return
        n = min(len(sig), int((t1 + .12 - t0) * SR))
        s = sig[:n].copy(); r = int(.03*SR)
        if n > r and t0 + len(sig)/SR > t1 + .12: s[-r:] *= np.linspace(1, 0, r)
        add(dry, s, t0, pan, g)
    PROG = {"bouncy": ["C", "Am", "F", "G"], "chase": ["Am", "F", "G", "E"], "dream": ["F", "C", "Dm", "C"]}
    for t0, t1, mode in cfg.get("sections", []):
        if mode == "bouncy" or mode == "chase":
            bpm = 118 if mode == "bouncy" else 168; beat = 60/bpm; prog = PROG[mode]
            pat = [0, None, 1, 2, None, 2, 1, 3] if mode == "bouncy" else [0, 2, 1, 2, 0, 2, 1, 3]
            k = 0; tk = t0
            while tk < t1 - 1e-6:
                bar = int((tk - t0) / (4*beat)); root, tri = chord(prog[bar % 4]); tones = [*tri, tri[0]+12]
                step = beat/2 if mode == "bouncy" else beat/4
                d = pat[k % 8]
                if d is not None: put(marimba(midi(72 + tones[d])), tk, t1, .25 if k % 2 else -.25, .05)
                if k % (2 if mode == "bouncy" else 4) == 0:
                    q = int(round((tk - t0)/beat)); bn = 36 + root if 36 + root <= 43 else 24 + root
                    put(pizz(midi(bn + (7 if q % 2 else 0))), tk, t1, 0, .16)
                    if q % 2 == 1: put(clap(), tk, t1, .1, .07)
                    if q % 2 == 0: put(kick(), tk, t1, 0, .10)
                k += 1; tk = t0 + k*step
        elif mode == "drag":
            beat = 60/62; notes = [43, 42, 41, 40, 39, 38]; k = 0; tk = t0
            while tk < t1 - 1e-6:
                put(tuba(midi(notes[k % len(notes)]), beat*.9), tk, t1, -.1, .042)
                put(marimba(midi(84), .25), tk, t1, .5, .012); put(marimba(midi(79), .25), tk + beat/2, t1, -.5, .010)
                k += 1; tk = t0 + k*beat
        elif mode == "dream":
            beat = 60/80; k = 0; tk = t0
            while tk < t1 - 1e-6:
                root, tri = chord(PROG["dream"][int((tk-t0)/(4*beat)) % 4]); tones = [*tri, tri[0]+12]
                put(box(midi(84 + tones[[0, 1, 2, 3, 2, 1][k % 6]])), tk, t1, .3 if k % 2 else -.3, .035)
                k += 1; tk = t0 + k*beat/2
    for c in range(2):
        ir_t = tt(.9); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t/.3); ir[:int(.01*SR)] = 0; ir /= np.sqrt((ir**2).sum())
        L = 1 << int(np.ceil(np.log2(N + len(ir))))
        dry[c] = dry[c] + .25 * np.fft.irfft(np.fft.rfft(dry[c], L) * np.fft.rfft(ir, L), L)[:N]
    fade = np.ones(N); fo = int(cfg.get("fadeOut", .3) * SR); fade[-fo:] = np.linspace(1, 0, fo)
    return dry * fade


def music(dur, cfg):
    if cfg.get("sections"):                 # long videos: [[start seconds, {bpm, chords, style, level}], ...], each part fades into the next
        N = int(dur * SR); out = np.zeros((2, N)); sec = cfg["sections"]
        for i, (t0, c) in enumerate(sec):
            t1 = min(dur, (sec[i + 1][0] if i + 1 < len(sec) else dur) + 1.4); part = music(t1 - t0, c); k = int(t0 * SR); part = part[:, :N - k]; rms = np.sqrt(np.mean(part ** 2)) + 1e-9
            out[:, k:k + part.shape[1]] += part / rms * .1 * c.get("level", 1.0)
        return out
    if cfg.get("style") == "dark": return dark_music(dur, cfg)
    if cfg.get("style") == "rise": return rise_music(dur, cfg)
    if cfg.get("style") == "comic": return comic_music(dur, cfg)
    bpm = cfg.get("bpm", 96); beat = 60 / bpm; bar = beat * 4
    chords = cfg.get("chords", ["D", "A", "Bm", "G"])
    N = int(dur * SR); dry = np.zeros((2, N)); drums = np.zeros((2, N))
    phase = cfg.get("t0", 0.0) % bar        # downbeat phase from the beat grid
    nbars = int(np.ceil(dur / bar)) + 2
    for b in range(nbars):
        t0 = phase + (b - 1) * bar
        root, tri = chord(chords[b % len(chords)])
        # warm pad
        for k, n in enumerate(tri):
            note = 60 + n if 60 + n <= 69 else 48 + n
            f = midi(note); t = tt(bar + 1.2)
            env = np.minimum(t / 0.5, 1) * np.where(t > bar, np.exp(-(t - bar) / 0.45), 1)
            for det, pan in ((-4, -0.6), (4, 0.6)):
                ff = f * 2 ** (det / 1200)
                sig = (np.sin(2 * np.pi * ff * t) + 0.18 * np.sin(4 * np.pi * ff * t) + 0.06 * np.sin(6 * np.pi * ff * t))
                add(dry, sig * env, t0, pan, 0.035)
        # bass on beats 1 and 3
        bf = midi(38 + root if 38 + root <= 45 else 26 + root)
        for bt in (0, 2):
            t = tt(beat * 2)
            env = np.minimum(t / 0.01, 1) * np.exp(-t / 0.55)
            add(dry, (np.sin(2 * np.pi * bf * t) + 0.25 * np.sin(4 * np.pi * bf * t)) * env, t0 + bt * beat, 0, 0.16)
        # plucked arpeggio (8ths)
        pat = [0, 1, 2, 1, 0, 2, 1, 2]
        for k in range(8):
            n = 72 + tri[pat[k]] - (12 if 72 + tri[pat[k]] > 81 else 0) + (12 if k == 5 else 0)
            f = midi(n); t = tt(0.9)
            sig = (np.sin(2 * np.pi * f * t) * np.exp(-t * 5) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9)
                   + 0.1 * np.sin(6 * np.pi * f * t) * np.exp(-t * 14))
            sig *= np.minimum(t / 0.004, 1)
            add(dry, sig, t0 + k * beat / 2, -0.35 if k % 2 else 0.35, 0.05 if k % 4 else 0.065)
        # soft kick + shaker
        for k in range(4):
            tk = t0 + k * beat
            if tk < 0.5: continue
            t = tt(0.35)
            f = 45 + 70 * np.exp(-t * 30)
            kick = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
            add(drums, kick, tk, 0, 0.30)
            t = tt(0.06)
            hat = np.diff(rng.standard_normal(len(t) + 1)) * np.exp(-t * 70)
            add(drums, hat, tk + beat / 2, 0.25 if k % 2 else -0.25, 0.022)
    # reverb on pad/arp
    ir_t = tt(2.2)
    wet = np.zeros_like(dry)
    for c in range(2):
        ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.55); ir[:int(0.012 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        L = 1 << int(np.ceil(np.log2(N + len(ir))))
        wet[c] = np.fft.irfft(np.fft.rfft(dry[c], L) * np.fft.rfft(ir, L), L)[:N]
    m = dry + 0.45 * wet + drums
    fade = np.ones(N); fi = int(0.25 * SR); fo = int(1.6 * SR)
    fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
    return m * fade


# --------------------------------------------------------------- sfx
def sfx_sig(kind, size=0.0):
    if kind == "domino":                   # wooden clack; bigger dominoes knock lower and longer (size 0..1)
        d = .12 + .9 * size; t = tt(d); f0 = 2400 * (1 - .85 * size) + 120
        tone = np.sin(2 * np.pi * f0 * t) * np.exp(-t * (90 - 80 * size)) + .5 * np.sin(2 * np.pi * f0 * 1.7 * t) * np.exp(-t * (140 - 120 * size))
        knock = onepole_lp(rng.standard_normal(len(t)), 4000 - 3500 * size) * np.exp(-t * (200 - 185 * size))
        body = np.sin(2 * np.pi * np.cumsum(60 + 140 * np.exp(-t * 20)) / SR) * np.exp(-t * (30 - 26 * size)) * size * 1.6
        return (tone * .6 + knock + body), 0.1
    if kind == "boom":                     # a huge fall: sub drop + rumble
        t = tt(3.0); sub = np.sin(2 * np.pi * np.cumsum(30 + 60 * np.exp(-t * 4)) / SR) * np.exp(-t * 1.2)
        rum = onepole_lp(rng.standard_normal(len(t)), 300) * np.exp(-t * 1.5) * 2
        return (sub + rum) * np.minimum(t / .01, 1), 0
    if kind == "cookerwhistle":            # pressure-cooker whistle: steam roar + a shrill wavering tone, ~2.2 s
        d = 2.3; t = tt(d); n = rng.standard_normal(len(t)); roar = onepole_lp(n - onepole_lp(n, 900), 7000)
        f = 2150 + 140 * np.sin(2 * np.pi * 6.5 * t) + 220 * np.minimum(t / .5, 1)
        tone = np.sin(2 * np.pi * np.cumsum(f) / SR) + .35 * np.sin(2 * np.pi * np.cumsum(2 * f) / SR)
        env = np.minimum(t / .18, 1) * np.minimum((d - t) / .35, 1); rattle = 1 + .25 * np.sign(np.sin(2 * np.pi * 23 * t))
        return (roar * .9 * rattle + tone * .55 * np.minimum(t / .4, 1)) * env * .9, 0.05
    if kind == "flame":                    # gas burner bed: soft low roar, 4 s (loop it with several events)
        t = tt(4.2); n = rng.standard_normal(len(t)); r = onepole_lp(n, 600) - onepole_lp(n, 90)
        return r * np.minimum(t / .4, 1) * np.minimum((4.2 - t) / .4, 1) * 2.2, 0
    if kind == "hiss":                     # cold-gas jet: a sharp burst of bright noise that tails off
        t = tt(1.1); n = rng.standard_normal(len(t)); n = n - onepole_lp(n, 1800)
        return onepole_lp(n, 9000) * np.minimum(t / .015, 1) * np.exp(-t * 2.6) * 1.6, 0.1
    if kind == "click":                    # solenoid valve snapping open
        t = tt(0.06)
        return (np.sin(2 * np.pi * 3400 * t) * np.exp(-t * 260) + 0.6 * rng.standard_normal(len(t)) * np.exp(-t * 700)) * .9, 0
    if kind == "hum":                      # ducted fans spinning up
        t = tt(1.6); f = 90 + 260 * np.minimum(t / 1.0, 1)
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(2 * np.pi * np.cumsum(f * 9) / SR)
        air = onepole_lp(rng.standard_normal(len(t)), 1500) * .5
        return (sig * .5 + air) * np.minimum(t / .3, 1) * np.minimum((1.6 - t) / .4, 1) * .8, 0
    if kind == "whoosh":
        d = 0.6; t = tt(d); u = t / d
        cut = 300 + 3800 * np.sin(np.pi * u) ** 2
        n = onepole_lp(onepole_lp(rng.standard_normal(len(t)), cut), cut)
        return n * np.sin(np.pi * u) ** 2 * 3.0, "sweep"
    if kind == "pop":
        t = tt(0.16); f = 260 + 900 * np.exp(-t * 28)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 26) * np.minimum(t / .002, 1), 0
    if kind == "tick":
        t = tt(0.04)
        return (np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 220) + 0.3 * rng.standard_normal(len(t)) * np.exp(-t * 500)), 0.15
    if kind == "thud":
        t = tt(0.4); f = 48 + 110 * np.exp(-t * 18)
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8)
        click = onepole_lp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 60) * 2
        return body + click, 0
    if kind == "chime":
        t = tt(1.8); out = np.zeros(len(t))
        for k, (f, dl) in enumerate(((880.0, 0), (1174.66, 0.07), (1760.0, 0.14))):
            tt_ = np.clip(t - dl, 0, None); on = (t >= dl)
            for ratio, amp, dec in ((1, 1, 1.6), (2.0, .35, 3), (3.01, .18, 5), (4.2, .08, 8)):
                out += on * amp * np.sin(2 * np.pi * f * ratio * tt_) * np.exp(-tt_ * dec) * (0.8 ** k)
        return out * np.minimum(t / .003, 1) * 0.6, 0
    if kind == "shimmer":
        t = tt(1.0); out = np.zeros(len(t))
        for f in rng.uniform(2200, 5200, 7):
            out += np.sin(2 * np.pi * f * t) * (0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(6, 12) * t + rng.uniform(0, 6)))
        return out * np.minimum(t / .12, 1) * np.exp(-t * 3) / 7 * 1.6, 0
    if kind == "fire":
        t = tt(1.3); n = onepole_lp(rng.standard_normal(len(t)), 900) * 1.4
        cr = (rng.random(len(t)) > 0.9993) * rng.standard_normal(len(t)) * 3
        cr = onepole_lp(cr, 3000)
        return (n + cr) * np.minimum(t / .2, 1) * np.exp(-t * 1.2), 0
    if kind == "siren":                    # distant two-tone siren wail
        t = tt(2.4); f = 760 + 180 * np.sign(np.sin(2 * np.pi * 1.4 * t))
        f = onepole_lp(f, 30)
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return onepole_lp(sig, 2500) * np.minimum(t / .3, 1) * np.minimum((2.4 - t) / .6, 1) * .5, -0.3
    if kind == "type":                     # typewriter key
        t = tt(0.05); n = rng.standard_normal(len(t))
        return (n * np.exp(-t * 260) + .5 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 300)) * .7, 0.1
    if kind == "hit":                      # downbeat impact for scene changes
        t = tt(1.2); f = 42 + 90 * np.exp(-t * 22)
        boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.5)
        crash = onepole_lp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 3.2) * 0.35
        return boom + crash, 0
    if kind == "coin":                     # bright metallic coin clink
        t = tt(0.55); out = np.zeros(len(t))
        for f, amp, dec in ((2350, 1, 9), (3150, .8, 11), (4700, .5, 14), (6100, .3, 18)):
            out += amp * np.sin(2 * np.pi * f * t) * np.exp(-t * dec)
        return out * np.minimum(t / .001, 1) * 0.5, 0.25
    if kind == "wave":                     # soft sea swell
        t = tt(1.4); u = t / 1.4
        n = onepole_lp(rng.standard_normal(len(t)), 700 + 600 * np.sin(np.pi * u))
        return n * np.sin(np.pi * u) ** 2 * 1.6, 0
    if kind == "ping":                     # table-tennis ball contact
        t = tt(0.09)
        body = (np.sin(2 * np.pi * 2350 * t) + 0.6 * np.sin(2 * np.pi * 3900 * t)) * np.exp(-t * 90)
        knock = np.sin(2 * np.pi * 700 * t) * np.exp(-t * 140)
        return (body * 0.6 + knock + rng.standard_normal(len(t)) * np.exp(-t * 600) * 0.3), 0.2
    if kind == "door":                     # pneumatic bus door hiss
        t = tt(0.7); n = onepole_lp(rng.standard_normal(len(t)), 5000) - onepole_lp(rng.standard_normal(len(t)), 600) * 0.3
        return n * np.minimum(t / 0.03, 1) * np.exp(-t * 4) * 1.2, 0
    if kind == "shutter":                  # camera click
        t = tt(0.12); c = rng.standard_normal(len(t))
        return (c * np.exp(-t * 120) + np.roll(c, int(0.05 * SR)) * (t > 0.05) * np.exp(-np.clip(t - 0.05, 0, None) * 140)) * 0.8, 0
    if kind == "creak":                    # old wood creaking: a slow pitch glide through a resonant buzz
        d = 1.3; t = tt(d); f = 140 + 90 * np.sin(np.pi * t / d) + 20 * np.sin(2 * np.pi * 7 * t)
        saw = ((np.cumsum(f) / SR) % 1.0) * 2 - 1
        g = (rng.random(len(t)) > 0.6) * 1.0; g = onepole_lp(g, 60)
        sig = onepole_lp(saw * g, 1800) - onepole_lp(saw * g, 300)
        return sig * np.sin(np.pi * t / d) ** 1.5 * 2.2, -0.2
    if kind == "heartbeat":                # two low thumps
        t = tt(1.0); out = np.zeros(len(t))
        for dl, a in ((0, 1), (0.26, .7)):
            tt_ = np.clip(t - dl, 0, None); on = t >= dl
            out += on * a * np.sin(2 * np.pi * (50 + 30 * np.exp(-tt_ * 30)) * tt_) * np.exp(-tt_ * 12)
        return out * 1.4, 0
    if kind == "riser":                    # dread swell before a cut (noise + rising tone, ends abruptly)
        d = 2.4; t = tt(d); u = t / d
        n = onepole_lp(rng.standard_normal(len(t)), 300 + 5000 * u ** 2)
        tone = np.sin(2 * np.pi * np.cumsum(110 + 330 * u ** 2) / SR) * .4
        return (n + tone) * u ** 2.2 * 1.6, 0
    if kind == "sting":                    # dissonant low cluster hit
        t = tt(2.5); out = np.zeros(len(t))
        for f in (73.4, 77.8, 110, 116.5, 155.6):
            out += np.sin(2 * np.pi * f * t) * np.exp(-t * 1.4)
        boom = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t * 18)) / SR) * np.exp(-t * 3)
        return (out / 4 + boom) * np.minimum(t / .005, 1), 0
    if kind == "drip":                     # a single drop in a dark room
        t = tt(0.35); f = 900 + 1400 * np.exp(-t * 40)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18) * .8, 0.3
    if kind == "scratch":                  # record scratch: noise through a fast resonant up-down sweep
        d = .38; t = tt(d); u = t / d
        cut = 600 + 5200 * np.abs(np.sin(np.pi * u * 2.2)) ** 1.5
        n = onepole_lp(onepole_lp(rng.standard_normal(len(t)), cut), cut) * 2.4
        tone = np.sin(2 * np.pi * np.cumsum(300 + 900 * np.abs(np.sin(np.pi * u * 2.2))) / SR) * .35
        return (n + tone) * np.sin(np.pi * u) ** .5 * np.exp(-u * 1.5), 0
    if kind == "boing":                    # cartoon spring
        t = tt(.55); f = 190 * (1 + .45 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 5)) * (1 + .6 * np.exp(-t * 14))
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) + .25 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 5.5) * np.minimum(t / .004, 1), 0
    if kind == "alarm":                    # bedside alarm: four bright double beeps
        t = tt(1.2); g = ((t % .3) < .07) | (((t % .3) > .1) & ((t % .3) < .17))
        sq = np.sign(np.sin(2 * np.pi * 2100 * t)) * .35 + np.sin(2 * np.pi * 2100 * t) * .4
        return onepole_lp(sq * g, 6000) * 1.2, .35
    if kind == "zip":                      # fast cartoon zip-away
        d = .3; t = tt(d); u = t / d; cut = 1500 + 7000 * u
        n = onepole_lp(rng.standard_normal(len(t)), cut)
        tone = np.sin(2 * np.pi * np.cumsum(500 + 2500 * u ** 2) / SR) * .4
        return (n * 1.8 + tone) * np.sin(np.pi * u) ** 1.5, "sweep"
    if kind == "ghost":                    # soul leaving the body: a wobbly falling "wooo"
        t = tt(1.1); f = 700 * np.exp(-t * .9) * (1 + .04 * np.sin(2 * np.pi * 6 * t))
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return sig * np.minimum(t / .15, 1) * np.exp(-np.maximum(t - .6, 0) * 6) * .7, -.2
    if kind == "gulp":                     # nervous swallow
        t = tt(.22); f = 420 - 260 * t / .22
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .22) ** 2 * .9, 0
    if kind == "note":                     # satisfying bounce: a bell/marimba note at MIDI pitch `size`
        f = midi(size or 72); t = tt(1.6)
        sig = (np.sin(2*np.pi*f*t)*np.exp(-t*3.2) + .45*np.sin(2*np.pi*2*f*t)*np.exp(-t*5) + .18*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*8)
               + .12*np.sin(2*np.pi*4.2*f*t)*np.exp(-t*14)) * np.minimum(t/.002, 1)
        return sig * .8, 0
    if kind == "shatter":                  # a ring breaking: glassy inharmonic ping + a sparkle of noise, pitch `size`
        f = midi(size or 84); t = tt(1.2)
        sig = sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*d) for r, a, d in ((1, 1, 4), (2.76, .5, 7), (5.4, .3, 11), (8.9, .15, 18)))
        n = rng.standard_normal(len(t)); n = (n - onepole_lp(n, 3000)) * np.exp(-t*22) * .6
        return (sig*.7 + n) * np.minimum(t/.001, 1), 0
    if kind == "wind":                     # a 6 s gust of mountain wind: band-passed noise with a slow swell and whistle
        t = tt(6.0); n = rng.standard_normal(len(t)); lo = onepole_lp(n, 900); hi = onepole_lp(n, 2600) - onepole_lp(n, 1200)
        sw = np.sin(np.pi * t / 6.0) ** 1.5 * (1 + .35 * np.sin(2 * np.pi * .7 * t + 1.3))
        wh = np.sin(2 * np.pi * np.cumsum(700 + 180 * np.sin(2 * np.pi * .4 * t)) / SR) * .05
        return (lo * .9 + hi * .5 + wh) * sw, 0
    if kind == "metal":                    # a great blade ringing: low inharmonic steel partials, long decay
        t = tt(3.0); f = 196.0
        sig = sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*d) for r, a, d in ((1, 1, 1.1), (2.32, .6, 1.6), (4.25, .4, 2.4), (6.8, .25, 3.5), (9.9, .12, 5)))
        n = rng.standard_normal(len(t)); n = (n - onepole_lp(n, 2500)) * np.exp(-t*30) * .8
        return (sig*.6 + n) * np.minimum(t/.002, 1), 0
    if kind == "bell":                     # a great bronze temple bell: strike + inharmonic hum/prime/tierce partials, 7 s decay, slow beating
        t = tt(7.0); f = 98.0
        P = ((.5, .9, .35), (1, 1, .55), (1.19, .55, .7), (1.5, .45, .9), (2.0, .5, 1.1), (2.51, .3, 1.5), (2.98, .22, 1.9), (4.07, .12, 2.6))
        sig = sum(a * np.sin(2 * np.pi * f * r * t + r) * np.exp(-t * d) * (1 + .25 * np.sin(2 * np.pi * (.6 + r * .3) * t)) for r, a, d in P)
        n = rng.standard_normal(len(t)); n = onepole_lp(n, 1800) * np.exp(-t * 18) * 1.2
        return (sig * .55 + n) * np.minimum(t / .004, 1), 0
    if kind == "crunch":                   # one footstep in deep snow (size = variation seed 0..1)
        r2 = np.random.default_rng(int(size * 997) + 3); t = tt(.32); n = r2.standard_normal(len(t))
        g = (r2.random(len(t)) < .05) * r2.standard_normal(len(t)) * 3   # crackle grains
        x = onepole_lp(n + g, 2200) - onepole_lp(n, 300) * .6
        env = np.minimum(t / .02, 1) * np.exp(-t * 11) * (1 + .4 * np.sin(2 * np.pi * 9 * t))
        return x * env * .8, 0
    if kind == "blizzard":                 # 9 s of roaring storm: low rumble + howl
        t = tt(9.0); n = rng.standard_normal(len(t)); lo = onepole_lp(n, 380); mid = onepole_lp(n, 1600) - onepole_lp(n, 700)
        sw = np.minimum(t / 1.5, 1) * np.minimum((9 - t) / 2, 1) * (1 + .4 * np.sin(2 * np.pi * .23 * t) + .25 * np.sin(2 * np.pi * .61 * t + 2))
        howl = np.sin(2 * np.pi * np.cumsum(420 + 160 * np.sin(2 * np.pi * .17 * t) + 60 * np.sin(2 * np.pi * .9 * t)) / SR) * .06
        return (lo * 1.4 + mid * .6 + howl) * sw, 0
    if kind == "groan":                    # the blade pressing down: deep metal groan + sub swell
        t = tt(2.6); f = 46 + 6 * np.sin(2 * np.pi * .8 * t)
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(2 * np.pi * np.cumsum(f * 2.13) / SR) + .2 * np.sin(2 * np.pi * np.cumsum(f * 3.7) / SR)
        n = rng.standard_normal(len(t)); scr = (onepole_lp(n, 900) - onepole_lp(n, 400)) * .5
        return (sig + scr) * np.sin(np.pi * np.minimum(t / 2.6, 1)) ** .7, 0
    raise ValueError(kind)


SFX_GAIN = {"wind": .10, "metal": .14, "domino": .12, "boom": .30, "whoosh": .10, "pop": .13, "tick": .05, "thud": .16, "chime": .10, "shimmer": .07, "fire": .09,
            "ping": .10, "door": .10, "shutter": .13, "hit": .22, "coin": .12, "wave": .08, "siren": .07, "type": .06,
            "hiss": .10, "click": .09, "hum": .06, "creak": .10, "heartbeat": .20, "riser": .10, "sting": .20, "drip": .08,
            "scratch": .14, "boing": .11, "alarm": .06, "zip": .11, "ghost": .09, "gulp": .12, "note": .09, "shatter": .10,
            "bell": .30, "crunch": .07, "blizzard": .13, "groan": .16, "cookerwhistle": .16, "flame": .05}


def loudness(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)[-1])
    return I, tp


def main():
    meta = json.load(open(B("sfx.json")))
    dur = meta["duration"]; N = int(dur * SR)
    silent = not os.path.exists(B("voice_cut.wav"))      # no-voice series: music + sfx only
    print("NO VOICE: build/<page>/voice_cut.wav missing, mixing music + sfx only" if silent else "voice: " + B("voice_cut.wav"), flush=True)
    if silent: v = np.zeros(N)
    else:
        v = decode(B("voice_cut.wav"))[:N]
        v = np.pad(v, (0, N - len(v)))
        v = v / (np.abs(v).max() + 1e-9) * 0.7
    voice = np.vstack([v, v])

    mcfg = dict(meta.get("music", {}))
    if meta.get("beat"): mcfg.update(bpm=meta["beat"]["bpm"], t0=meta["beat"]["t0"])
    m = music(dur, mcfg)
    # level: music ~13 dB under the voice (RMS of speech parts)
    vr = 0.12 if silent else np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2)); mr = np.sqrt(np.mean(m ** 2))
    m *= (vr / mr) * 10 ** ((-5 if silent else -13) / 20) * meta.get("music", {}).get("level", 1.0)
    # ducking: smooth envelope of the voice -> gain
    win = int(0.03 * SR)
    env = np.sqrt(boxavg(v ** 2, win))
    mask = np.clip(env / (vr * 0.5), 0, 1)
    att, rel = np.exp(-1 / (0.03 * SR)), np.exp(-1 / (0.35 * SR))
    sm = np.empty_like(mask); z = 0.0
    for i in range(len(mask)):
        a = att if mask[i] > z else rel
        z = a * z + (1 - a) * mask[i]; sm[i] = z
    duck = 1 - 0.6 * sm                     # about -8 dB while speaking
    m *= duck
    # music "drop-outs" for dramatic silences (sfx type "dip")
    dipg = np.ones(N)
    for e in meta["sfx"]:
        if e["type"] != "dip": continue
        a, b = int(e["t"] * SR), int((e["t"] + e.get("dur", 2)) * SR)
        r = int(0.35 * SR)
        env = np.zeros(N); env[a:b] = 1
        env = boxavg(env, r)
        dipg = np.minimum(dipg, 1 - 0.85 * env)
    m *= dipg

    fx = np.zeros((2, N)); cache = {}
    for e in meta["sfx"]:
        k = e["type"]
        if k == "dip": continue
        if k in ("domino", "note", "shatter", "crunch"): sig, pan = sfx_sig(k, e.get("size", 0.0))
        else:
            if k not in cache: cache[k] = sfx_sig(k)
            sig, pan = cache[k]
        g = SFX_GAIN[k] * e.get("gain", 1) * vr / 0.12
        if pan == "sweep":
            i = int(e["t"] * SR); n = len(sig)
            seg = slice(max(i, 0), min(i + n, N)); s = sig[seg.start - i: seg.stop - i] * g
            p = np.linspace(-0.7, 0.7, n)[seg.start - i: seg.stop - i]
            fx[0, seg] += s * np.cos((p + 1) * np.pi / 4) * 1.414; fx[1, seg] += s * np.sin((p + 1) * np.pi / 4) * 1.414
        else:
            add(fx, sig, e["t"], e.get("pan", pan), g)

    fx *= 1 - 0.5 * sm                      # effects also dip under the voice (~-6 dB)
    mix = voice + m + fx
    mix /= np.abs(mix).max() + 1e-9
    write(B("premaster.wav"), mix * 0.5)

    # master: gentle bus compression, then gain + true-peak limiter to hit -10 LUFS
    gain = 0.0
    for it in range(5):
        chain = (f"acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160:makeup=1,"
                 f"volume={gain:.2f}dB,alimiter=limit=0.70:attack=2:release=80:level=false,"
                 f"aresample=48000")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", B("premaster.wav"), "-af", chain,
                        "-c:a", "pcm_s24le", B("mix.wav")], check=True)
        I, tp = loudness(B("mix.wav"))
        print(f"  master pass {it}: gain {gain:+.1f} dB -> {I:.1f} LUFS, peak {tp:.1f} dBFS")
        if abs(I + 10) < 0.3: break
        gain += (-10 - I) * 1.1
    print("mix -> build/mix.wav")


if __name__ == "__main__":
    main()
