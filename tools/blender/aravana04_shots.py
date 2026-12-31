# every moving thing in the aravana film as a function of time (run inside aravana04.py)
PLACE = {1: 'LINE', 2: 'LINE', 3: 'YARD', 4: 'LINE', 5: 'PAN', 6: 'PAN', 7: 'PAN', 8: 'PAN', 9: 'PAN', 10: 'TIN', 11: 'TIN', 12: 'TIN', 13: 'TIN', 14: 'ROOM', 15: 'NIGHT', 16: 'NIGHT', 17: 'NIGHT', 18: 'MICRO', 19: 'MICRO', 20: 'LINE', 21: 'PILE', 22: 'PILE', 23: 'YARD', 24: 'YARD', 25: 'PAN', 26: 'TIN', 27: 'LINE'}
for o in GF: o['z0'] = o.location.z; o['s0'] = o.scale.x
def drop(t, a, d=.3): u = min(1, max(0, (t - a) / d)); return (1 - u * u) if u < 1 else 0   # 1 = still up, 0 = landed (accelerating fall)
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; s0 = S[n - 1]; s1 = S[n] if n < len(S) else END; u = (t - s0) / (s1 - s0); e = sm(u); pl = PLACE[n]; O = SETS[pl]; info = {'n': n}; ANC.clear()
    for k, q in KID.items(): show(q, k == pl)
    BG.inputs[1].default_value = .60 if pl == 'LINE' else .45; BG.inputs[0].default_value = (.75, .82, .92, 1); A_ = lambda *p: O.location + V3(p); sc.view_settings.exposure = float(os.environ.get('EXPO', 0))
    if pl == 'LINE':
        L_ = NB * SP; v = 4.4; n1 = n == 1; LL = L_ + 6 * SP if n1 else L_; tb = 0 if n in (2, 20, 27) else t   # the belt stands still behind the table; in shot 1 the tins loop only once they are behind the camera
        show(LX, n1)
        for o in LT + LX: o.location.y = (o['i'] * SP + (o['x'] * .31) - v * tb) % LL - (8.2 if n1 else 3.6); o.rotation_euler.z = o['r']
        ten = n in (2, 20, 27); show(kids(TT) + [TT], ten)
        if n == 1: rig(LN, (0, 2, BZ), 7, 1.5, 1.5, 1.2, 1.5); look(LN, (lerp(-1.7, 1.5, e), lerp(-7.4, -5.6, u), BZ + lerp(2.7, 3.5, e)), (lerp(.2, -.1, e), 4.0, BZ - .3), 27, .5)
        elif n == 4:
            i0 = min((o for o in LT if o['x'] == 0), key=lambda o: abs((o['i'] * SP - v * s0) % L_ - 3.6 - 17)); y = i0.location.y; i0.rotation_euler.z = lerp(i0['r'], .86, e); ANC['tin'] = A_(0, y, BZ + .8)
            rig(LN, (0, y, BZ), 5); look(LN, (lerp(-1.5, 2.15, e), y - lerp(8.0, 1.75, e), BZ + lerp(4.6, 1.35, e)), (0, y, BZ + lerp(.1, .42, e)), lerp(28, 36, e), lerp(.6, .30, e), (.2, y - .2, BZ + .45))
        else:
            q = dict(((2, 0), (20, 1), (27, 2)))[n]; rig(LN, (0, -8, 9.6), 4.2, 1.3, 1.4, 1.2, 1.2)
            for i, o in enumerate(TEN): z0 = o.get('z0', o.location.z); o['z0'] = z0; dr = drop(t, 4.32 + i * .15, .26) if n == 2 else 0; o.location.z = z0 + 5 * dr; o.hide_render = n == 2 and t < 4.32 + i * .15
            az = math.radians((lerp(-30, -8, e), lerp(26, 6, e), lerp(-12, 14, u))[q]); D_ = (lerp(8.6, 7.4, e), lerp(8.4, 6.8, e), lerp(7.2, 8.8, e))[q]; look(LN, (D_ * math.sin(az), -8 - D_ * math.cos(az), 9.6 + lerp(2.2, 1.4, e)), (0, -8, 9.95), 33, .32, (0, -8.4, 9.7)); ANC['ten'] = A_(0, -8, 11.4)
    elif pl == 'YARD':
        show([o for o in CHB for o in kids(o)] + QT, n > 3)
        for i, (p, r) in enumerate(PANS):
            a = {0: -9, 1: -9, 2: 8.45, 3: 8.75, 4: 9.1, 5: 9.35}[i] if n == 3 else -9; p.location = PX[i] + V3((0, 0, 22 * drop(t, a, .38))); r.rotation_euler.z = t * 1.6 + i; show(kids(p), t >= a or n > 3)
        if n == 3: rig(YD, (0, 14, 6), 26, 1, 1, 1.2, .8); sh = .25 * math.exp(-6 * ((t - 8.83) % .33)) * (8.8 < t < 9.75); look(YD, (lerp(-9, -3, e), lerp(-36, -31, e), lerp(23, 21, e) + sh), (0, 15, 5.5), 26, 1.)
        else:
            for i, c_ in enumerate(CHB): a = (-9, 60.0, 60.35)[i]; c_.location = CX_[i] + V3((0, 0, 24 * drop(t, a, .38))); show(kids(c_), t >= a)
            k = 1 if t < 60.4 else lerp(1, 3, ramp(t, 60.4, .3)); d_ = (t - s0) * 1.6 if n == 23 else 3.44 + (t - 59.8) * 2 + max(0, t - 60.5) * 9
            for i, o in enumerate(QT): gap = 5.0 if n == 23 else lerp(5.0, 2.5, ramp(t, 60.4, .5)); x = (i * gap + d_) % (9 * gap) - 4.5 * gap; o.location = (x, -57, .5); o.hide_render = abs(x) > 22
            rig(YD, (0, -44, 8), 24, 1, 1, 1.2, .8); b = 6 if n == 23 else 0; bsdf('cool')['Emission Strength'].default_value = 5
            look(YD, (lerp(-7, 0, e) if n == 23 else lerp(0, 6, e), lerp(-88, -85, e), lerp(34, 31, e)), (0, -26, 5), 28, 1.); ANC['ch'] = A_(0, -46, 13.4); ANC['pans'] = A_(0, 10, 13)
    elif pl == 'PAN':
        rig(PN, (0, 0, 8), 13, 1, 1, 1.3, .9); boil = 1.; top = HB + 7.3; STIR.rotation_euler.z = (math.sin(t * 1.4) * .55 if n < 9 else t * 1.5); show(kids(STIR), n == 9); show(kids(WHO), n == 9); show(kids(BP), n != 9)
        for o in WG: a = o['a'] + (t - 20) * (.9 + .25 * math.sin(o['r'] * 3)); o.location.x, o.location.y = o['r'] * math.cos(a), o['r'] * math.sin(a)
        for i, o in enumerate(BUB):
            ph = (t * (.8 + o['h']) + o['h'] * 7) % 1; s_ = o['s'] * math.sin(ph * math.pi) ** .6 * boil * (.9 if n < 9 else .7); a = o['a'] + int(t * (.8 + o['h']) + o['h'] * 7) * 2.4; a = a % math.pi if n != 9 else a * 2; o.location = (o['r'] * math.cos(a), max(.15, o['r'] * math.sin(a)) if n != 9 else o['r'] * math.sin(a), top - .05); o.scale = (s_, s_, s_ * .55)
        for i, o in enumerate(FALL):   # rice from the scoop, thrown in two seconds
            tf = t - (14.75 + o['h'] * 1.35); z = 18.3 - 14 * max(0, tf) ** 2; o.hide_render = not (n == 5 and tf > 0 and z > top - .1); o.location = (-1.6 + o['x'] + .9 * max(0, tf), 1.8 + o['y'], z); o.rotation_euler.x += 0; o.rotation_euler.z = o['q'] * t
        for i, o in enumerate(GF): q_ = min(1, max(0, (t - 15.0 - (HB + 7.2 - o['z0']) * .13) / .25)) if n == 5 else 1; o.scale = (o['s0'] * q_,) * 3; o.hide_render = o.hide_render or q_ < .02
        show(kids(SCOOP), n == 5); SCOOP.rotation_euler = (0, lerp(0, .85, ramp(t, 14.3, .5)), 0); show(kids(JUG), n == 6); JUG.rotation_euler = (0, -lerp(.5, 1.25, ramp(t, 16.0, .4)), 0)
        gl = ramp(t, 16.12, .35); GHO.hide_render = not (n == 6 and gl > .02)
        for i, p in enumerate(gs.points): q = i / 12; z = lerp(17.6, lerp(17.5, top - .05, gl), q); p.co = (lerp(1.7, .6, min(1, q * 2.2) ** .5) + .10 * q * math.sin(t * 9 + q * 7), 1.8 + .08 * q * math.sin(t * 7 + q * 5), z, 1); p.radius = lerp(1.35, .75, q ** .5)
        for i, o in enumerate(POOL): gr = ramp(t, 16.4 + .5 * o['r'], .5) if n == 6 else (1 if n == 9 else 0); R_ = 2.4 * o['r'] * (1 if n == 6 else 1.8); a = o['a'] * (2 if n == 9 else 1) + (t * .9 if n == 9 else 0); o.location = (.6 * (n == 6) + R_ * math.cos(a), max(.4, 1.6 + R_ * math.sin(a) * .8) if n == 6 else R_ * math.sin(a), top); s_ = o['s'] * gr * (1 if n == 6 else .5); o.scale = (s_, s_, .05); o.hide_render = gr < .02
        hot = ramp(t, 19.35, .45) if n == 8 else 1 if n in (9, 25) else 0; JGO.hide_render = hot < .02; bsdf('hot')['Emission Strength'].default_value = (1.5 * hot if n != 25 else lerp(.8, 2.6, ramp(t, 62.1, .5))) * (1 + .1 * math.sin(t * 9))
        for i, o in enumerate(SJ):
            ph = (o['h'] + t * .16) % 1; a = lerp(-1.42, 1.42, ph); R_ = 6.62 + o['d']; o.location = (R_ * math.sin(a) * 1.02, -o['y'], HB + .10 + 6.62 - R_ * math.cos(a)); on = n in (8, 25) and (ph < ramp(t, 18.5, 1.0) * 1.02 or n == 25); o.hide_render = not on; o.color = (.95, 0, 0, 1); s_ = .36 * (1 + .25 * math.sin(i * 5 + t * 6)); o.scale = (s_, s_, s_); o.rotation_euler = (P2, 0, 0)
        VW = {5: ((-5.5, -25, 18), (-3, -23, 16.5), (-.6, .5, 12.8), 36), 6: ((5.5, -19, 18), (3, -17, 16), (.6, 1, 14.0), 38), 7: ((-6, -24, 3.6), (1, -21, 2.6), (0, .5, 6.4), 36), 8: ((-9, -21, 8), (-4, -18, 7), (0, 0, 7.4), 38), 9: ((-4, -17, 25), (3, -15, 28), (0, 0, 11.0), 34), 25: ((-2, -20, 6), (0, -16, 5.4), (0, 0, 5.6), 36)}[n]
        look(PN, mix(VW[0], VW[1], e), VW[2], VW[3], 1.0); steam('pan', t, (0, 2, top), 4.6, 9, 3.0, .30 if n in (5, 6, 9) else .22 if n in (8, 25) else .15)
        ANC.update(rice=A_(-1.6, 1.8, 13), ghee=A_(.7, 1.6, 13), under=A_(0, 0, .6), jac=A_(4.62, -.1, HB + 2.0), syr=A_(-2, -.1, HB + 5))
    elif pl == 'TIN':
        half = n in (10, 11, 12); show([HALF, FL4] + TG, half); show([FULLT, FL4F], not half); show(SIDE, n in (10, 26)); lv = {10: 4.2 * ramp(t, 23.55, 1.45)}.get(n, 4.2 if half else 5.6) + .001; rig(TN, (0, 0, 4), 8, 1, 1, 1.2, .8)
        FL4.location.z = .2; FL4.scale.z = max(.01, lv - .2); FL4F.scale.z = lv; FL4.hide_render = FL4.hide_render or lv < .2
        for o in TG: o['z0'] = o.get('z0', o.location.z); o.location.z = .2 + o['z0'] * max(.01, lv - .25); o.hide_render = o.hide_render or lv < .5
        for o in TS: o.location.z = lv + .02; o.hide_render = lv < .5 or (half and o.location.y < .05)
        on = n == 10 and t < 25.02; show(kids(NOZ), n == 10); NOZ.location.z = 9.6 + 5 * ramp(t, 25.05, .35); PR.hide_render = not on or t < 23.45; PR.location.z = lv - .2; PR.scale = (1 + .06 * math.sin(t * 20), 1 + .06 * math.sin(t * 17), max(.1, 9.8 - lv))
        lid = {11: 7 * drop(t, 26.35, .4), 12: 0, 26: 7 * drop(t, 64.35, .45)}.get(n, 99); LIDH.location.z = LIDF.location.z = 6.5 + lid; LIDH.hide_render = not (n in (11, 12) and lid < 7); LIDF.hide_render = not (n == 26 and lid < 7)
        grow = ramp(t, 27.35, 1.4) if n == 11 else 1
        for o in DR: s_ = o['s'] * min(1, max(0, grow * 2 - o['h'])) * (1 + .25 * ramp(t, 28.5, 1)); o.location = (o['x'], o['y'], 6.46 - s_ * .45); o.scale = (s_, s_, s_ * .8); o.hide_render = n not in (11, 12) or s_ < .02
        fz = 6.3 - (6.3 - lv) * min(1, max(0, (t - 29.35) / .5)) ** 2; gd = .24 * ramp(t, 28.9, .4); FD.location = (.7, 1.1, fz); FD.scale = (gd, gd, gd * 1.25); FD.hide_render = not (n == 12 and t < 29.86)
        for i, o in enumerate(RING): q = (t - 29.86 - i * .12) / .7; o.hide_render = not (n == 12 and 0 < q < 1); r = .2 + 1.6 * max(0, q); o.location = (.7, 1.1, lv + .01); o.scale = (r, r, 1.6 * (1 - min(1, max(0, q))) + .01)
        for o in MD: s_ = o['s'] * ramp(t, 30.0 + o['c'] * .12 + o['d'] * .35, .5); o.location.z = lv + .03; o.scale = (s_, s_, s_ * .55); o.hide_render = n != 12 or s_ < .01
        heat = {10: .5 * ramp(t, 23.6, 1), 11: 1, 12: .3, 13: 1 - ramp(t, 32.4, .9), 26: 1 - ramp(t, 62.95, 1.5)}[n]; show([GLOW], False)
        if n in (13, 26): rig(TN, (0, 0, 4), 8, lerp(.75, 1, heat), 1, 1.4, .7, mix((.45, .68, 1), (1, .55, .28), heat), mix((.45, .7, 1), (1, .78, .6), heat), mix((.4, .65, 1), (1, .6, .3), heat))
        steam('tin', t, (0, .9 if half else 0, lv), 2.4, {11: 1.6, 12: 1.2}.get(n, 5.5), {11: .9, 12: .7}.get(n, 2.0), {11: .75 * ramp(t, 26.4, .5) + .3, 12: .25, 10: .5}.get(n, .65) * (heat if n in (13, 26) else 1) * (lv > .5), .5); steam('tinc', t, (0, 0, lv), 3.2, 2.5, 2.0, .28 * (1 - heat) if n in (13, 26) else 0, .25)
        VW = {10: ((-4, -21, 11), (-1.5, -19, 9.5), (0, 0, 5.2), 36), 11: ((4, -18, 6.8), (1, -14.5, 5.7), (0, .5, 4.7), 36), 12: ((-.8, -13.5, 6.3), (.6, -11, 6.0), (.5, 1.0, 5.0), 36), 13: ((7, -15, 13), (1, -15.5, 12), (0, 0, 4.2), 36), 26: ((-6, -17, 12), (1, -19, 11), (0, 0, 4.6), 36)}[n]
        look(TN, mix(VW[0], VW[1], e), VW[2], VW[3], .45, (.7, 1.1, 5.0) if n == 12 else None); ANC.update(lid=A_(-1.4, .3, 6.4), surf=A_(.7, 1.1, lv), body=A_(0, -3.7, 3))
    elif pl == 'ROOM':
        BG.inputs[1].default_value = .30; c2 = ramp(t, 33.6, 1.3); rig(RM, (0, 20, 10), 13, .25, .2, .3, .5, mix((1, .6, .35), (.5, .72, 1), c2), (.6, .8, 1), (.5, .75, 1)); bsdf('cool')['Emission Strength'].default_value = lerp(2, 9, c2); [setattr(f_.rotation_euler, 'y', t * 9 + i) for i, f_ in enumerate(FAN)]
        put_l(TOP, RM.location + V3((0, 22, 20)), RM.location + V3((0, 22, 0)), 26000, mix((1, .75, .55), (.62, .82, 1), c2)); TOP.data.size, TOP.data.size_y = 5, 60; put_l(KEY, RM.location + V3((0, -14, 15)), RM.location + V3((0, 20, 8)), 15000, mix((1, .7, .45), (.7, .85, 1), c2))
        look(RM, (lerp(-1.2, 1.0, e), lerp(-13, 3, u), lerp(12.5, 9.5, e)), (0, 40, 9), 24, .9); steam('room', t, (0, 16, 5), 16, 7, 4.5, .30 * (1 - c2), .3); steam('roomc', t, (0, 16, 3), 16, 6, 5, .22 * c2, .18); ANC['tray'] = A_(6, 10, 9.6)
    elif pl == 'NIGHT':
        nt = win_(t, 38.0, 39.0) if n == 15 else 0; day = 0.
        if n == 16: day = (.5 - .5 * math.cos((t - 40.75) * TAU / .75)) if 40.75 < t < 42.25 else 0; nt = .8 * day
        sky = mix((.55, .74, 1), (.02, .04, .12), nt); i_ = bsdf('win'); i_['Emission Color'].default_value = (*sky, 1); i_['Emission Strength'].default_value = lerp(2.4, .8, nt); BG.inputs[1].default_value = lerp(.35, .10, nt)
        rig(NT, (0, 0, 3), 8, lerp(1, .10, nt), lerp(1, .28, nt), lerp(1.2, .7, nt), lerp(.8, .18, nt), (1, .92, .80), mix((.9, .95, 1), (.45, .6, 1), nt), mix((.9, .95, 1), (.4, .58, 1), nt))
        sp = ramp(t, 38.55, .75) if n == 15 else 1
        bsdf('milk')['Base Color'].default_value = (*mix((.86, .80, .70), (.66, .56, .30), sp), 1)
        for o in CU: s_ = o['s'] * sp; o.scale = (s_, s_, s_ * .28); o.hide_render = sp < .02
        if n == 15: k = ramp(t, 36.7, .7); look(NT, mix((lerp(-3, 0, e), -24, 13), (-4.2, -14.5, 10.5), k), mix((0, 0, 3.6), (-3.2, 0, 2.6), k), 36, .5)
        elif n == 16: look(NT, mix((-2, -19, 10), (2.6, -15.5, 8.6), e), mix((-1, 0, 3.2), (3.0, 0, 3.0), sm(u * 1.5)), 36, .5)
        else: look(NT, mix((3.2, -13, 11), (3.9, -4.6, 8.6), e), mix((3.8, 0, 3.6), (3.8, .5, 4.6), e), 38, .5, (3.8, -.6, 4.7))
        ANC.update(bowl=A_(-3.6, 0, 3.4), tin=A_(3.8, 0, 5.4))
    elif pl == 'MICRO':
        BG.inputs[1].default_value = .4; BG.inputs[0].default_value = (1, .7, .4, 1); rig(MC, (0, 2, 0), 9, .8, .5, 1.6, .5, (1, .9, .75), (1, .75, .5), (1, .7, .35))
        for i, j in enumerate(JC): j.rotation_euler = (.25 * math.sin(t * .5 + j['a']), .3 * math.sin(t * .4 + j['a'] * 2), .3 * math.sin(t * .37 + j['a'])); j.location = V3(j['p']) + V3((.2 * math.sin(t * .6 + i), 0, .2 * math.cos(t * .5 + i)))
        for w_ in WTR: a = 45.55 + w_['h'] * .75; k = ramp(t, a, .45); d = V3(w_['d']); f_ = V3((math.sin(w_['h'] * 40) * 1.6, math.cos(w_['h'] * 31) * .8, math.sin(w_['h'] * 23) * 1.6)) + V3((.2 * math.sin(t * 2 + w_['h'] * 9), 0, .2 * math.cos(t * 1.7 + w_['h'] * 7))); w_.location = d.lerp(d * 1.35 + f_, 1 - k); w_.rotation_euler = (0, w_['h'] * 6 + (1 - k) * t * 1.5, 0)
        show(kids(GERM), n == 19)
        if n == 18: look(MC, (lerp(2.5, -1.2, e), lerp(-15, -11, e), lerp(2.5, .8, e)), (0, 0, 0), 34, .35, (0, -1, 0))
        else:
            dry = ramp(t, 48.35, .6); x = lerp(8, 2.75, ramp(t, 47.1, .7)) + .35 * math.sin((t - 47.8) * 13) * win_(t, 47.75, 48.35, .1) + 1.0 * dry; GERM.location = (x, -2.0, lerp(1.5, -.2, ramp(t, 47.1, .7)) - 1.3 * dry); GERM.rotation_euler = (0, .15 * math.sin(t * 5) * (1 - dry) + .5 * dry, 0); k = 1 - .28 * dry; GERM.scale = (k, k * .9, k * lerp(1, .72, dry)); bsdf('germ')['Roughness'].default_value = lerp(.35, .9, dry)
            for j, s_ in enumerate(FLG):
                for i, p in enumerate(s_.points): q = i / 10; p.co = (1.35 + 2.6 * q, .3 * math.sin(j * 2.1), (j - 1.5) * .25 * (1 + q) + .32 * q * math.sin(t * 16 * (1 - .8 * dry) - q * 8 + j), 1)
            look(MC, (lerp(1.2, 1.9, e), lerp(-14.5, -12.5, e), .9), (1.2, 0, -.2), 34, .35, (1.2, -1.8, 0)); ANC['germ'] = V3(GERM.location) + MC.location + V3((0, 0, .8))
        ANC['jag'] = A_(0, -.5, 1)
    elif pl == 'PILE':
        rig(PL, (0, 0, 7), 15, 1, 1, 1.2, .9); g2 = n == 22; PB[0].location.x = -7.4; PB[1].location.x = 3.0; PB[1].hide_render = not g2
        for o in PIL:
            g, c_, z = o['g'], o['c'], o['z']; a = 52.15 + (c_ * 10 + z) * .040 if g == 0 else 54.55 + (c_ * 10 + z) * (.027 if c_ < 4 else .040) + (.12 if c_ >= 4 else 0); x = (-7.4 - 2.55 + 1.7 * c_) if g == 0 else (3.0 - 4.25 + 1.7 * c_); o.location = (x, 0, .5 + 1.31 * z + 7 * drop(t, a, .22)); o.hide_render = t < a or (g == 1 and not g2)
        if n == 21: look(PL, (lerp(-12, -9, e), lerp(-24, -25, e), lerp(12, 9, e)), (-7.4, 0, 9.0), 34, .8)
        else: k = ramp(t, 54.35, .9); look(PL, mix((-9, -25, 9), (-1.6, -38, 10), k), mix((-7.4, 0, 9.0), (-1.3, 0, 6.4), k), 34, .8)
        ANC.update(p0=A_(-7.4, 0, 14), p1=A_(3.0, 0, 14))
    return info
def win_(t, a, b, f=.35): return min(ramp(t, a, f), 1 - ramp(t, b - f, f))
