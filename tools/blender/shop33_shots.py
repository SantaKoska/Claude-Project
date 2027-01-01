# every moving thing in the "80% OFF" film as a function of time (run inside shop33.py); T[i] = start of spoken phrase i
S = [0, T[3], T[7], T[10], T[13], T[15], T[19], T[21], T[23], T[26], T[28], T[31], T[35], T[39], T[43], T[46], T[49]]
PLACE = ['SHOP', 'BLOCKS', 'SHOP', 'TAG', 'LAW', 'PHONE', 'BOX', 'STAMP', 'BELT', 'SEW', 'RET', 'SELL', 'SHOP', 'CEIL', 'TAG', 'PHONE', 'SHOP']
def drop(t, a, d=.32): u = min(1, max(0, (t - a) / d)); return (1 - u * u) if u < 1 else 0   # 1 = still up, 0 = landed
def thud(t, a, k=.25): return k * math.exp(-7 * (t - a)) * math.sin(45 * (t - a)) if t > a else 0
def swing(t, a, k=.35, w=7.): return k * math.exp(-1.9 * (t - a)) * math.sin(w * (t - a)) if t > a else 0
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; s0 = S[n - 1]; s1 = S[n] if n < len(S) else END; u = (t - s0) / (s1 - s0); e = sm(u); pl = PLACE[n - 1]; O = SETS[pl]; info = {'n': n}; ANC.clear()
    for k, q in KID.items(): show(q, k == pl)
    BG.inputs[1].default_value = .45; BG.inputs[0].default_value = (.92, .86, .78, 1); A_ = lambda *p: O.location + V3(p); sc.view_settings.exposure = float(os.environ.get('EXPO', 0)); idle = .025 * math.sin(t * 1.7)
    if pl == 'SHOP':
        rig(SH, (0, 0, 7.5), 11, 1.1, 1.1, 1.3, .9); HERO.rotation_euler = (0, .006 * math.sin(t * 1.3), .05 * math.sin(t * .8)); grp = lambda e_: [e_] + kids(e_); [show(grp(q), False) for q in (T24, T49, T59)]; STR.hide_render = True; BDG.hide_render = False; BDG.location = (2.5, -1.75, 9.2); BDG.rotation_euler = (-.05, .12 * math.sin(t * 2.1), -.15)
        if n == 1:
            a, b = T[1] + .1, T[2] + .02; d1, d2 = drop(t, a - .3), drop(t, b - .3); show(grp(T24), t >= a - .3); show(grp(T49), t >= b - .3); T24.location = (-2.35, -2.0, 7.6 + 14 * d1); T24.rotation_euler = (0, .05 + swing(t, a, .16) + idle, .06); T49.location = (2.1, -2.3, 7.7 + 14 * d2); T49.rotation_euler = (0, -.04 + swing(t, b, .18) - idle, -.06); k = ramp(t, b - .45, .22)
            STR.hide_render = k <= 0; STR.scale = (max(.01, k), 1, 1); STR.parent = T24; STR.location = (-1.75 * (1 - k), -.09, -2.95); STR.rotation_euler = (0, -.14, 0); pu = back((t - .02) / .35) if t < .4 else 1; BDG.scale = (.85 + .15 * pu,) * 3
            look(SH, mix((-2.2, -18.2, 9.2), (1.4, -18.2, 7.8), e), (0, 0, mix((8.9,), (8.0,), e)[0]), 32, .12, (0, -1.5, 7)); ANC['a'] = A_(-2.35, -2, 4)
        elif n == 3:
            k = ramp(t, T[8] - .1, .55); th = math.pi * k; fl = k > .5; show(grp(T24), not fl); show(grp(T59), fl); STR.hide_render = fl; STR.scale = (1, 1, 1); STR.parent = T24; STR.location = (0, -.09, -2.95); STR.rotation_euler = (0, -.14, 0); show(grp(T49), True); T49.location = (2.35, -2.1, 7.5); T49.rotation_euler = (0, -idle, -.06)
            for o in (T24, T59): o.location = (-2.1, -2.3, 7.9); o.rotation_euler = (0, .03 + idle + swing(t, T[8] + .45, .12), (th if not fl else th - math.pi) + .05)
            BDG.location = (2.5, -1.75, 9.3); look(SH, mix((3.0, -19.5, 8.8), (-1.2, -17.2, 7.0), e), mix((0, 0, 8.2), (0, 0, 7.5), e), 32, .10, (-1.5, -2.2, 5)); ANC['b'] = A_(-2.1, -2.3, 3.4)
        elif n == 13:
            a = T[37] + .05; k = max(0, t - a); show(grp(T49), True); T49.location = (0, -2.2, 9.5); T49.rotation_euler = (0, idle + swing(t, a + .1, .1), 0); T49.scale = (1.25,) * 3; BDG.location = (1.9 + 2.2 * k, -2.5 - 3.0 * k, 8.3 + 2.5 * k - 15 * k * k); BDG.rotation_euler = (-.05 - 3 * k, .1, -.15 + 4 * k); BDG.hide_render = k > 1.3
            look(SH, mix((-3.2, -18.5, 8.6), (.8, -16, 7.4), e), (0, 0, 8.2), 32, .11, (0, -2, 6))
        else: T49.scale = (1, 1, 1); show(grp(T49), True); T49.location = (-1.9, -2.2, 8.2); T49.rotation_euler = (0, idle, .05); BDG.location = (2.1, -1.95, 8.9); look(SH, mix((2.6, -17, 7.6), (-2.2, -20.5, 9.2), e), (0, 0, 8.9), 32, .12, (0, -1.5, 7))
        if n not in (13,): T49.scale = (1, 1, 1)
    elif pl == 'BLOCKS':
        rig(BK, (0, 0, 5), 11, 1, 1.1, 1.2, .9); a = T[4] + .02; z_ = ramp(t, T[5] - .1, .7)
        for i, o in enumerate(HB):
            p = V3(o['p']); r = random.Random(i); k = max(0, t - a - r.random() * .22)
            if i == H10: o.location = p + V3((-p.x * z_, -2.5 * z_, (4.2 - p.z) * z_ + .12 * math.sin((t - T[6]) * 2) * z_)); o.scale = (1 + 1.3 * z_,) * 3; o.rotation_euler = (0, 0, .25 * math.sin(t * 1.5) * z_)
            else: o.location = p + V3((r.uniform(-4, 4) * k, -r.uniform(3, 9) * k, r.uniform(1, 5) * k - 16 * k * k)); o.rotation_euler = (r.uniform(-5, 5) * k, r.uniform(-5, 5) * k, r.uniform(-4, 4) * k); o.hide_render |= k > 1.25
        look(BK, mix((-4.4, -19.5, 9.0), (2.0, -18.0, 7.0), e), mix((0, 0, 6.9), (0, 0, 6.0), z_), 32, .10, (0, -.5, 5)); ANC['h'] = A_(0, -2.5, 4.2)
    elif pl == 'TAG':
        BG.inputs[1].default_value = .10; BG.inputs[0].default_value = (.3, .4, .8, 1); show([BSK] + kids(BSK), n == 15)
        if n == 4: rig(TG, (0, 0, 6), 9, .9, .12, 1.7, 1.1, (1, .90, .76), (.5, .6, 1), (.45, .6, 1)); TGB.location = (0, 0, 17.6); TGB.rotation_euler = (0, .07 * math.sin((t - s0) * 2.2 + .6), .22 * math.sin((t - s0) * 1.4 - .5)); look(TG, mix((-3.4, -17.5, 5.0), (2.0, -14.6, 6.0), e), (0, 0, 7.4), 32, .09, (0, 0, 6)); ANC['q'] = A_(0, 0, 3)
        else: k = ramp(t, T[44] - .1, .8); rig(TG, (0, 0, 4.5), 10, .9, .2, 1.7, 1.1, (1, .90, .76), (.5, .6, 1), (.45, .6, 1)); TGB.location = (0, 1.2, 20.8); TGB.rotation_euler = (0, .05 * math.sin((t - s0) * 2.2), .15 * math.sin((t - s0) * 1.3)); HND.rotation_euler = (.0, 0, 0); look(TG, mix((3.6, -19.5, 7.5), (-1.6, -17.5, 9.0), k), mix((0, 0, 7.8), (0, 0, 7.6), k), 32, .12, (0, 0, mix((6,), (3,), k)[0]))
    elif pl == 'LAW':
        rig(LW, (0, 0, 3.5), 10, 1, 1, 1.2, .9); a = T[14] + .06; pre = ramp(t, a - .62, .34); u_ = min(1, max(0, (t - a + .16) / .16)); ang = .30 + .55 * pre if t < a - .16 else (.85 * (1 - u_ * u_) if t < a else .16 * math.exp(-9 * (t - a)) * abs(math.sin(17 * (t - a)))); GV.rotation_euler = (0, ang, 0); JAN.location.z = 22 * drop(t, s0 - .04, .34)
        look(LW, mix((-3.8, -17, 7.2), (2.4, -14.5, 6.2), e), (.2, 0, 5.1 + thud(t, a, .10)), 32, .10, (0, .5, 3)); ANC['j'] = A_(-.9, 1.5, 2.6)
    elif pl == 'PHONE':
        rig(PN, (0, 0, 5), 11, 1, 1.1, 1.2, .9); on = n == 16 or t >= T[18] - .05; show([PHA], not on); show([PHB], on)
        for i, (o, q, h_) in enumerate(BARS):
            a = T[16] - .1 + i * .030; k = back((t - a) / .35) if n == 6 else 1; lit = q is not None and (n == 16 or t >= T[17] + (i - 9) * .03); o.hide_render |= k <= 0 or lit; o.scale = (1, 1, max(.01, k))
            if q: g = 1 + .10 * math.exp(-5 * max(0, t - T[17])) * math.sin(20 * max(0, t - T[17])) if n == 6 else 1; q.hide_render |= not lit; q.scale = (1, 1, g)
        ANC['lo'] = A_(0, -2.4, BARS[14][2] + .1); B2.hide_render = True; C59.hide_render = True
        if n == 6: z_ = ramp(t, T[18] - .1, .7); look(PN, mix(mix((-4.5, -19.5, 9), (.8, -19.5, 7.6), e), (1.6, -17.2, 7.2), z_), mix((0, 0, 6.3), (0, 0, 6.1), z_), 32, .12, mix((0, -1, 5), (0, 1, 5), z_))
        else:
            k = max(0, t - T[47] - .55); B2.hide_render = k > 1.3; B2.location = (1.7 + 2.5 * k, -.1 - 4 * k, 8.3 + 2.5 * k - 15 * k * k); B2.rotation_euler = (-3 * k, .1, -.18 + 4 * k); a = T[48] + .03; p_ = back((t - a) / .4); C59.hide_render = t < a; C59.scale = (max(.01, p_),) * 3; C59.location = (0, -3.0, 1.9); C59.rotation_euler = (-.06, 0, .05 * math.sin(t * 1.6)); z_ = ramp(t, T[48], .7)
            look(PN, mix((3.6, -18.5, 8.0), (-.6, -18, 6.8), e), (0, 0, 6.6 - .3 * z_), 32, .12, mix((0, 1, 7), (0, -3, 4), z_))
    elif pl == 'BOX':
        rig(BX, (0, 0, 5), 11, 1, 1.1, 1.3, .9); a = T[20] + .15; k = ramp(t, a, .45); up = ramp(t, a + .28, .75); sq = back((t - s0) / .3); PCL.rotation_euler = (0, 0, .22 * (1 - e))
        for f_ in FLP: f_.rotation_euler = (-f_['s'] * 2.25 * k, 0, 0)
        for o in CS_: o.hide_render |= t < a + .05; g = .20 * o['k'] * ramp(t, a + .85, .4); o.location = (0, 0, lerp(-HT - .8, 3.75, up) + o['z'] + g); o.rotation_euler = (0, 0, .22 * (1 - e)); o.hide_render |= False
        ANC['c'] = A_(0, 0, 6); look(BX, mix((-4.6, -19.5, 12.0), (2.6, -22.0, 9.0), e), mix((0, 0, 4.4), (0, 0, 7.7), ramp(t, a + .2, .9)), 32, .12, (0, -1, 4))
    elif pl == 'STAMP':
        rig(ST, (0, 0, 2), 9, 1, 1.1, 1.2, .9); a = T[22] + .03; hit = t >= a; show([BL[0]], not hit); show([BL[1]], hit); d_ = drop(t, a - .18, .18); lift = ramp(t, a + .16, .5); SMP.location = (0 + 4.6 * lift, -3.12 + 2.7 * lift, -.06 + 5.5 * d_ * (1 if t > a - .18 else 1) + 5.8 * lift + (.25 * math.sin((t - s0) * 3) if t < a - .2 else 0)); SMP.rotation_euler = (.0, .35 * lift, .12); look(ST, mix((-3, -14.5, 12), (1.0, -12.8, 13.2), e), (0, -1.4, 3.1 + thud(t, a, .08)), 32, .10, (0, -2.4, .5))
    elif pl == 'BELT':
        BG.inputs[1].default_value = .25; rig(BE, (0, 0, 5), 12, 1, .9, 1.4, .9); sp = 4.2
        for i, o in enumerate(PB): x = ((i * 6.0 + (t - s0) * sp) % 54) - 27; o.location = (x, 0, 3.27); o.rotation_euler = (0, 0, .06 * math.sin(i * 2.3))
        for i, o in enumerate(PB2): x = 27 - ((i * 6.0 + 2 + (t - s0) * 2.6) % 54); o.location = (x, 9, 5.27)
        for o in RO: o.rotation_euler = (P2, t * 8, 0)
        look(BE, mix((-8.0, -17.5, 11.5), (-3.0, -19.0, 10.0), e), (.4, 0, 6.3), 32, .12, (0, -1.5, 4.5))
    elif pl == 'SEW':
        rig(SW, (0, 0, 3), 9, 1, 1, 1.3, .8); ph = t * 5.2; NDL.location.z = -.55 + 1.0 * math.cos(ph * TAU); fd = (t - s0) * 2.1
        for i, o in enumerate(STI): y = -(((i * .52 + fd) % 13.52)) - .05; o.location = (0, y, 1.055 - .9 * sm((-y - 5) / 3)); o.hide_render |= y < -8.9
        look(SW, mix((-5.6, -11.0, 7.0), (-2.4, -12.4, 5.6), e), mix((0, 0, 4.3), (.3, 0, 4.8), e), 32, .08, (0, -.4, 1.6))
    elif pl == 'RET':
        rig(RT, (0, 0, 3), 10, 1, 1.1, 1.2, .9); a = s0 + .55
        for i, o in enumerate(R4):
            k = ramp(t, s0 - .25 + i * .06, .5); x = (i - 1.5) * 2.95; o.location = (x, lerp(-9, 3.5, k), .01); o.rotation_euler = (0, 0, .05 * (i - 1.5))
            if i == 2: r = ramp(t, a, .75); o.location = (lerp(x, 0, r), lerp(o.location.y, -2.4, r), .01 + .9 * math.sin(r * math.pi)); o.rotation_euler = (0, 0, -TAU * r + .0); o.scale = (1 + .25 * r,) * 3
        ANC['r'] = A_(0, -4.2, 3.0); look(RT, mix((-4.0, -18.5, 9.5), (1.6, -18.0, 8.4), e), (0, 0, 5.0), 32, .11, (0, -2, 1.6))
    elif pl == 'SELL':
        rig(SE, (0, 0, 3), 10, 1, 1.1, 1.3, .9); S13_.location.z = .01; b_ = back((t - T[33] + .1) / .4); S13_.scale = (max(.01, b_),) * 3; S13_.hide_render |= t < T[33] - .1
        for j, o in enumerate(SC13): a = s0 + .12 + j * .135; o.location.z = .02 + j * .253 + 15 * drop(t, a - .32, .32); o.hide_render |= t < a - .32
        k = ramp(t, T[33] - .2, .7); look(SE, mix((lerp(-1, 3, e), -16.5, 8.2), (lerp(-2, 1.2, e), -15.5, 6.6), k), mix((1.2, 0, 4.9), (0, 0, 4.6), k), 32, .10, (.5, -.8, 1.8))
    elif pl == 'CEIL':
        rig(CE, (0, 1, 7), 12, 1, 1.1, 1.2, .9); a = T[41] + .55; BARM.location = (0, .6, 9.85 + 16 * drop(t, s0 + .36, .34)); top = 6.0; lo_ = 1.5
        up = lo_ + (top - lo_) * sm((t - T[40] - .1) / max(.3, a - T[40] - .1)); z_ = up if t < a else top - .55 * abs(math.sin((t - a) * 9)) * math.exp(-3.2 * (t - a)); LFT.location.z = z_; QM.hide_render = True; show([QM] + kids(QM), False); look(CE, mix((-4.2, -20.5, 8.4), (2.4, -19.5, 7.6), e), (0, 0, 8.6 + thud(t, a, .10)), 32, .12, (0, 0, 7)); ANC['m'] = A_(0, 0, 9)
    return info
