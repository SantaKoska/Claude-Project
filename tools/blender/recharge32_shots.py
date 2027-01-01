# every moving thing in the recharge film as a function of time (run inside recharge32.py); T[i] = start of spoken phrase i
S = [0, T[4], T[6], T[11], T[16], T[25], T[28], T[30], T[35], T[39], T[45], T[48], T[53], T[56], T[59]]
PLACE = ['RING', 'RING', 'CAL', 'YEAR', 'SPLIT', 'TOWER', 'SPLIT', 'RACK', 'SPLIT', 'CARD', 'CARD', 'RING', 'SCALE', 'DAYS', 'RING']
def drop(t, a, d=.3): u = min(1, max(0, (t - a) / d)); return (1 - u * u) if u < 1 else 0   # 1 = still up, 0 = landed (accelerating fall)
def thud(t, a, k=.25): return k * math.exp(-7 * (t - a)) * math.sin(45 * (t - a)) if t > a else 0
GONE = [T[19], T[23], T[29], T[35], 1e9]; CNT = [30, 27, 16, 6]
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; s0 = S[n - 1]; s1 = S[n] if n < len(S) else END; u = (t - s0) / (s1 - s0); e = sm(u); pl = PLACE[n - 1]; O = SETS[pl]; info = {'n': n}; ANC.clear()
    for k, q in KID.items(): show(q, k == pl)
    BG.inputs[1].default_value = .45; BG.inputs[0].default_value = (.75, .84, .92, 1); A_ = lambda *p: O.location + V3(p); sc.view_settings.exposure = float(os.environ.get('EXPO', 0)); wp = lambda o: (bpy.context.view_layer.update(), o.matrix_world.translation.copy())[1]
    if pl == 'RING':
        show([PHQ], n == 15); show([PH0], n != 15); rig(RG, (0, 0, 2.5), 11, 1.1, 1.1, 1.3, 1.)
        for i, b in enumerate(BLK):
            h = 0 if n != 1 else .55 * math.exp(-((t - (T[0] + .1 + i * .075)) / .07) ** 2); b.location.z = h; b.rotation_euler = (-.10, 0, b['a'] * .55)
            if n == 12: k = win_(t, T[51] + i * .07, T[51] + .28 + i * .07, .10); b.location.z = .6 * k
        a13 = T[3] + .02; up = 17 * drop(t, a13 - .18, .32) if n == 1 else 17 * ramp(t, T[52], .55) if n == 12 else 0; B13.location = (0, -4.7, up); B13.rotation_euler = (-.12, 0, 0); B13.hide_render = (n == 1 and t < a13 - .18) or n == 15 or up > 16.9; ANC['b13'] = A_(0, -4.7, up + 2.6); ANC['ph'] = A_(0, 1.4, 8)
        sh = thud(t, a13 + .14, .22) if n == 1 else 0
        if n == 1: look(RG, (lerp(-3.0, .8, e), lerp(-19.5, -18, e), lerp(10.5, 9.0, e) + sh), (0, 0, 5.3), 33, .12, (0, -1, 3))
        elif n == 2: look(RG, mix((.8, -21, 9.5), (2.8, -14.5, 4.6), back(u)), mix((0, -2, 4.6), (0, -4, 2.9), back(u)), 34, .09, (0, -5, 1.4))
        elif n == 12: look(RG, (lerp(5, -1.5, e), lerp(-18.5, -19.5, e), lerp(9, 12, e)), (0, 0, 5.2), 33, .12, (0, -1, 2))
        else: look(RG, (lerp(-2.6, 2.2, e), lerp(-18, -14.5, e), lerp(7.6, 6.0, e)), (0, .8, 5.7), 34, .08, (0, 1.4, 4))
    elif pl == 'CAL':
        rig(CL, (0, 2, 4), 9, 1, 1.1, 1.2, .8)
        for i, o in enumerate(DW): o.hide_render = (i < 28 and t >= T[6] + .12 + i * .034) or (i >= 28 and t >= T[9 if i < 30 else 10] + .1)
        for i, q in enumerate(DL):
            a = T[6] + .12 + i * .034 if i < 28 else T[9 if i < 30 else 10] + .1; k = back((t - a) / .28); p = q['p']; lift = .0 if i < 28 else -.9 * ramp(t, a + .1, .5) - .12 * math.sin((t - a) * 6); q.hide_render = t < a; q.location = (p[0], -.05 - 1.2 * (1 - k) * (i < 28) + lift, p[2]); q.scale = (max(.01, k),) * 3 if i >= 28 else (1, 1, 1)
        ANC['l3'] = wp(DL[29]) + V3((0, 0, -.3)); ANC['g'] = wp(DL[10])
        look(CL, mix((-4.5, -15.5, 8.5), (2.2, -14, 7.2), e), (0, 2, 5.4), 33, .08, (0, 1.5, 3.5))
    elif pl == 'YEAR':
        rig(YR, (0, 5, 6), 14, 1, 1.1, 1.1, .8); a0 = T[13] + .1; W_ = 1.05
        for i, q in enumerate(LD):
            k = ramp(t, a0 + i * .030, .55); p = V3(q['p']); tg = V3(((i % 7 - 3) * .86, -6.4, 3.9 - (i // 7) * .86)); tg = tg if i < 28 else V3((-3 * .86, -6.4, 3.9 - 4 * .86)); pu = .30 * math.sin(min(1, max(0, (t - T[12] - .05 - i * .012) / .3)) * math.pi); q.location = p.lerp(tg, k) + V3((0, -2.2 * math.sin(k * math.pi) - pu, 1.0 * math.sin(k * math.pi))); s_ = lerp(1, 1.28, k); q.scale = (s_, s_, s_)
        ANC['new'] = BW.matrix_world @ V3((0, -6.4, 4.6)); k = ramp(t, a0, 1.3)
        look(YR, mix((lerp(-4, 0, e), -21.5, 13), (1.0, -21.5, 9.5), k), mix((0, 5, 8.6), (0, 2, 7.6), k), 32, .16, mix((0, 6, 7), (0, 1, 3.5), k))
    elif pl == 'SPLIT':
        rig(SP_, (0, 0, 5), 11, 1, 1, 1.2, .8); op = ramp(t, T[17] + .1, .7); show([PHF], op <= .001); show(SL, op > .001); g = .36 * op
        for i, o in enumerate(SL):
            a = GONE[i]; k = ramp(t, a, .45); k2 = ramp(t, a + 1.35, .5); o.location = (-1.75 * k - 12 * k2, 1.2 - 1.6 * k, .10 + g * (4 - i)); o.rotation_euler = (0, 0, -.22 * k); o.hide_render |= k2 > .99; ANC['s%d' % i] = A_(-1.9 * k - 12 * k2, .9 - 1.6 * k, o['zc'] + g * (4 - i))
            if i == 4 and n == 9: z_ = ramp(t, T[36], .5); o.location.y = 1.2 - 1.5 * z_; o.scale = (1 + .12 * z_,) * 3
        left = 35
        for i, a in enumerate(GONE[:4]): left = CNT[i] if t > a + 1.0 else left
        for j, o in enumerate(CS):
            q = next((i for i in range(4) if j >= CNT[i]), None); a = GONE[q] + .1 + (35 - j) * .022 if q is not None else 1e9; k = ramp(t, a, .5); o.hide_render |= k > .99; o.location.x = 3.6 + 9 * k; o.location.z = .01 + j * .133 + 2.2 * math.sin(k * math.pi * .7); o.rotation_euler.y = 2.5 * k
        ANC['coin'] = A_(3.6, -1.6, left * .133 + .2)
        if n == 5: look(SP_, mix((-4.5, -18.5, 7.6), (2.6, -19.5, 7.6), e), (.75, 0, 6.2), 34, .10, (.5, .4, 4))
        elif n == 7: look(SP_, mix((4.0, -16.5, 6.6), (1.2, -15.5, 6.2), e), (.5, 0, 5.0), 34, .09, (.5, .4, 3))
        else: k = ramp(t, T[36], .9); look(SP_, mix((-3, -15.5, 6.2), (1.4, -12.0, 4.2), k), mix((.4, 0, 4.6), (1.0, 0, 2.9), k), 34, .08, (.5, .2, 1.5))
    elif pl == 'TOWER':
        nt = ramp(t, T[26] - .1, .5); BG.inputs[1].default_value = lerp(1.0, .22, nt); BG.inputs[0].default_value = (*mix((.95, .62, .42), (.10, .16, .36), nt), 1)
        rig(TW, (0, 0, 24), 38, lerp(1, .30, nt), .6, 1.2, .4, mix((1, .72, .45), (.55, .7, 1), nt), (.6, .75, 1), mix((1, .6, .3), (.5, .7, 1), nt)); bsdf('bulb')['Emission Strength'].default_value = lerp(.3, 7, nt); bsdf('sky')['Emission Strength'].default_value = lerp(1.0, .30, nt)
        for i, o in enumerate(SIGR): ph = ((t - s0) * .7 + i / 4) % 1; r = 3 + 30 * ph; o.location = (0, 0, 40); o.scale = (r, r, 5 + 9 * ph); o.hide_render = ph > .97 or t < T[25] + .1
        bl = (t * 1.25) % 1 < .55; bsdf('beac')['Emission Strength'].default_value = 16 if bl else .6
        look(TW, mix((-15, -34, 9), (11, -40, 20), e), mix((0, 0, 29), (0, 0, 31), e), 23, 8., (0, 0, 30)); ANC['tw'] = A_(0, 0, 40); ANC['cab'] = A_(-4.4, -5, 2.5)
    elif pl == 'RACK':
        BG.inputs[1].default_value = .25; rig(RK, (0, 0, 8), 13, .8, .8, 1.2, .5, (.9, .95, 1), (.6, .8, 1), (.35, .65, 1))
        for o in UN: k = back((t - T[32 + o['old']] - .05) / .45); o.location.y = -2.7 * k; ANC['u%d' % o['old']] = A_(0, -2.9 * k, o.location.z + .9)
        for o in RLED: o.hide_render |= math.sin(t * (7 + 9 * o['h']) + o['h'] * 40) < -.35
        look(RK, mix((-9.5, -17, 12), (3.6, -19, 10.5), e), (0, 1, 9.6), 31, .12, (0, -1.5, 8))
    elif pl == 'CARD':
        rig(CD, (0, 1, 3), 9, 1, 1.1, 1.2, .9); ANC['v'] = A_(0, 1.2, 1.2)
        if n == 10: k = ramp(t, T[42] + .02, .5); curl(k, 2.2 * k + 5 * max(0, k - .7)); STK.hide_render |= k > .985; z_ = ramp(t, T[43], .8); look(CD, mix((lerp(-4.2, -1, e), -13.5, 7.8), (.8, -10.4, 5.0), z_), mix((0, 2, 4.7), (0, 1.9, 3.0), z_), 33, .07, (0, 1.6, 2))
        else: a = T[46] + .05; k = 1 - ramp(t, a, .38); curl(.55 * k, 3.5 * k); STK.hide_render |= t < a; sh = thud(t, a + .38, .10); look(CD, (lerp(3.5, -.5, e), lerp(-11.5, -12.8, e), lerp(5.6, 7.0, e) + sh), (0, 1.9, 4.1), 33, .07, (0, 1.6, 2))
    elif pl == 'SCALE':
        nc = 0
        for i, o in enumerate(XC): a = T[54] + .15 + i * .17; d_ = drop(t, a - .32, .32); o.hide_render |= t < a - .32; nc += ramp(t, a, .35); o.location = (.55 * math.cos(i * 2.4), -1.15 + .3 * math.sin(i * 2.4), -.30 + i * .16 + 15 * d_)
        ang = .03 * math.sin((t - s0) * 3) + .045 * nc + thud(t, T[55], .02); BEAM.rotation_euler = (0, ang, 0)
        for s, e_ in zip((-1, 1), PAN): e_.location = (s * 4 * math.cos(ang), 3, 9.5 - s * 4 * math.sin(ang) - 5.0)
        rig(SC, (0, 2, 5), 12, 1, 1.1, 1.2, .9); ANC['p0'] = PAN[0].location + O.location + V3((0, -.3, 3.0)); ANC['p1'] = PAN[1].location + O.location + V3((0, -.3, 3.0))
        look(SC, mix((-5, -20.5, 8), (3.5, -21, 8), e), (0, 2, 8.2), 32, .12, (0, 2.5, 5))
    elif pl == 'DAYS':
        rig(DY, (0, 2, 3.5), 9, 1, 1.1, 1.2, .9); hit = T[58]; z_ = ramp(t, T[57] + .75, max(.5, hit - T[57] - .45))
        for i, o in enumerate(D28):
            p = V3(o['p']); a = T[57] + .25 + (i % 7) * .05 + (i // 7) * .09; k = ramp(t, a, .7)
            if i == 10: o.location = p + V3((0, -2.6 * z_, .2 * z_)); o.scale = (1 + 1.9 * z_,) * 3
            else: o.location = p + V3((0, -.34 * (4 - i // 7) * ramp(t, a - .12, .22), -14 * ramp(t, a + .06, .7) ** 2)); o.hide_render |= t > a + .75
        ANC['hit'] = wp(D28[10]); look(DY, mix((lerp(-4, 0, e), -14.5, 7.8), (0, -13.0, 6.2), z_), mix((0, 2, 4.9), (0, 1, 5.4), z_), 33, .08, (0, 0, 3.6))
    return info
win_ = lambda t, a, b, d=.25: ramp(t, a, d) * (1 - ramp(t, b - d, d))
