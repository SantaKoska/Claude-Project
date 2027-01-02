# Cameras, light and movement of long video 03. Executed inside long03.py (all its names are available).
# One shot = (cue, group, function). A function gets v (seconds into the shot), u (0..1) and e (eased 0..1).
def kids(e, _m={}):   # the family tree never changes after this point: read it once
    if e not in _m: _m[e] = [q for c_ in e.children for q in [c_] + kids(c_)]
    return _m[e]
ALLO = [GEO, SEC, CUT, HALL, ROOM, PEL, RIV] + list(SET.values()); SUNC = (1, .90, .76); WET = ((-.45, -.55, -.80), 2.1, (.92, .96, 1), .16); ZL = gz(30.5, 7.2) + 1.3; Lw = lambda x, y, z: gw(30.5 + x, 7.2 + y, ZL + z)
def only(grp, *on): [vis(q, q in on) for q in grp]
def geo(t, op=None, wet=False, cl=False, aw=0., ah=0., kd=False, sun=None):
    op = op or [0.] * 5; light(*(WET if wet else sun or ((-.75, .25, -.75), 4.2, SUNC, .10))); CLINE.hide_render = not cl; vis(TAPE, False); vis(BUSF, False); vis(KD, kd); act = max(op)
    for i, g in enumerate(GATES): g.rotation_euler.x = -.62 * op[i]; JETS[i].hide_render = op[i] < .05
    for q, k in [(q, aw) for q in AW] + [(q, ah) for q in AH + AB]: vis(q, k > 0); q.scale = (max(.01, k),) * 3
    FMP.inputs['Location'].default_value = (0, -t * 4.2, t * .15)
    for o in MIST:
        o.hide_render = act < .4; p = o['p']; f_ = (t * o['v'] * .35 + p[0]) % 1; o.location = (p[0] + f_ * 1.2, p[1] + f_ * 2, p[2] + f_ * 2.6); s_ = o['s'] * (.7 + .6 * f_) * act; o.scale = (s_, s_, s_); o['face'] = 1
def face():   # the mist cards look at the camera; call after look()
    R0 = CH.matrix_world.to_3x3().inverted()
    for o in MIST:
        if not o.hide_render: o.rotation_euler = (R0 @ (cam.location - CH.matrix_world @ o.location)).to_track_quat('Z', 'Y').to_euler()
def gor(t, f=0., ghost=False, lake=-20., glake=False, site=False, men=True, staff=0., sun=None):
    light(*(sun or ((-.55, .45, -.60), 4.2, (1, .88, .70), .11))); full = f >= 1
    for o, th in BLK: o.hide_render = full or th > f
    WG.hide_render = not full; [setattr(q, 'hide_render', not full) for q in HAND]; WGH.hide_render = not ghost; lakelvl(lake, glake); vis(SITE, site); vis(EXP_[0][0], men); vis(EXP_[1][0], men); vis(EXP_[2][0], men); STF.hide_render = True
    if site:
        for k, j in enumerate(CRNS): j.rotation_euler.z = (1 if k else -1) * (1.7 + .9 * math.sin(t * .22 + k * 2))
        BKS.location.y = 14 * math.sin(t * .35); BKS.location.z = 10.7 + BKS.location.y ** 2 * .006
        for k, (w_, (x_, y_)) in enumerate(zip(WKS, RKS)): a_ = t * (.25 + .15 * (k % 3)) + k; w_.location = (x_ + .35 * math.sin(a_), y_ + .30 * math.cos(a_ * .8), -15.55 + .012 * abs(math.sin(t * 5 + k))); w_.rotation_euler.z = a_
def forw(t, n=3, walk=True):
    light((-.42, .50, -.72), 7.0, (1, .90, .74), float(os.environ.get("FSKY", 1.25)))
    for k, (e_, legs) in enumerate(FTR):
        vis(e_, k != 0 or n == 3); w_ = math.sin(t * 5.2 + k * 1.7) if walk else 0.
        for q, s_ in zip(legs, (1, -1)): q.rotation_euler.y = .42 * w_ * s_
        x0 = (1.9, .2, -1.3)[k] + (t * .55 % 1000 if walk else 0); y0 = (0, .75, -.55)[k]; e_.rotation_euler.z = 0 if k == 0 else e_.rotation_euler.z; e_.location = (x0, y0, fz_(x0, y0) + (.03 * abs(math.cos(t * 5.2 + k * 1.7)) if walk else 0))
def fx(t0): return lambda t, k=0: (1.9, .2, -1.3)[k] + t * .55
def vai(t, ruin, z):
    light((-.5, .55, -.55), 4.0, (1, .86, .66), .11); vis(VIL, not ruin); vis(RUI, ruin); VW.location.z = z; VW.hide_render = z < -3; M['vwat'].node_tree.nodes[M['vwat']['mp']].inputs['Location'].default_value = (t * .05, t * .03, t * .15)
def stu(k, e=1.): only(SG.values(), SG[k]); light((0, 0, -1), 0, (1, 1, 1), .03)
def dsk(mode): light((0, 0, -1), 0, (1, 1, 1), .05); pg = mode == 'page'; [vis(q, not pg) for q in BKS2 + [FNG] + PSH]; PAP.hide_render = pg; PG0[0].hide_render = PG1.hide_render = PG2.hide_render = True
def flow(d0):
    light((-.25, .80, -.55), 3.6, (1, .93, .82), .10)
    for i, o in enumerate(FL): d = d0 - i * 8.6; o.hide_render = not 0 <= d < LT; p, dr = along(max(0, min(LT - 1, d))); o.location = p + Vector((0, -1.3, 0)); o.rotation_euler = dr.to_track_quat('Z', 'Y').to_euler()
def pel(t, a, mode):
    light((0, 0, -1), 0, (1, 1, 1), .012); t0 = K['whl']; WH.rotation_euler.z = ROR.rotation_euler.z = 3.0 * max(0, t - t0 + .5) + (.9 * max(0, t - t0 + 2.4) ** 2 if t < t0 - .5 else .9 * 1.9 ** 2); vis(GN, mode == 2); vis(ROR, mode == 2); SHF.hide_render = mode == 0; on = ramp(t, a + .1, .25) if mode == 0 else 1; JET.scale = (max(.02, on), 1 + .05 * math.sin(t * 31), 1 + .05 * math.cos(t * 27))
    for o, (p0, s_, g1, g2, sz) in zip(DRO, DRP_): f_ = (t * 2.3 + p0) % 1; o.location = (.02 + .55 * g1 * f_, -RP - .08 - .85 * f_ * abs(g2), s_ * (.22 + 1.5 * f_ * (.6 + .4 * abs(g1))) - 1.0 * f_ * f_); k_ = .021 * sz * (1 - .5 * f_); o.scale = (k_, k_, k_ * 2.2); o.rotation_euler = (.5 * abs(g2) * -s_, .5 * g1 * s_, 0); o.hide_render = on < .9 or (mode == 0 and t < a + .45)
    for k, q in enumerate(SPK): f_ = (t * .9 + k / 9) % 1 * 3.99; i_ = int(f_); q.location = CBL[i_].lerp(CBL[i_ + 1], f_ - i_); q.hide_render = mode != 2 or t < a + 1.6
L3 = lambda a, b, u: tuple(lerp(x, y, u) for x, y in zip(a, b))
def cam_(f, p0, p1, t0, t1, l0, l1, u, ap=0, foc=None): look(f(*L3(p0, p1, u)), f(*L3(t0, t1, u)), lerp(l0, l1, u), ap, f(*foc) if foc else None)
gg = lambda s, a, z: dn * s + al * a + Vector((0, 0, z))   # GEO: downstream, along the wall, height
fl_ = lambda t, x: x * sm(t)
# ---------------------------------------------------------------- one function per shot
def s_tank(t, v, u, e):
    light((.45, .62, -.58), 3.6, (1, .88, .70), .14); [vis(q, False) for q in T3]; vis(HMAN[0], True)
    for k, q in enumerate(TKS): w_ = v + .35 - k * .032; vis(q, w_ > 0); q.scale = (1, 1, max(.03, bounce(w_ * 1.8)))
    cam_(hw, (1.6, -6.4, 1.5), (.4, -10.2, 2.5), (.1, .6, 1.25), (.0, 2, 1.9), 26, 27, ramp(t, .2, 2.6))
def s_lake(t, v, u, e): geo(t); look(gg(lerp(-26, -17, e), lerp(-17, -12, e), lerp(11, 9, e)), gg(lerp(-2, 3, e), lerp(5, 3, e), lerp(-1.5, -3, e)), 22)
def s_wall(t, v, u, e): geo(t); q = lerp(-.42, .02, e); look(dn * (47 * math.cos(q)) + al * (47 * math.sin(q)) + Vector((0, 0, lerp(1, -4, e))), dn * .5 + Vector((0, 0, -6.2)), 31)
def s_w20(t, v, u, e): light((-.35, .80, -.55), 4.6, (1, .92, .80), .12); look(s2w(lerp(4, 1.5, e), lerp(-40, -33, e), lerp(-5, -8.5, e)), s2w(-1.6, 1, lerp(-8.5, -9.4, e)), lerp(30, 34, e))
def s_who(t, v, u, e): gor(t); cam_(Lw, (-1.15, -.42, .16), (-.92, -.30, .145), (.05, .03, .085), (.0, .03, .095), 40, 42, e, 9, (-.1, .0, .1))
def s_never(t, v, u, e): gor(t, 1., lake=-1.5, men=False); cam_(Lw, (1.3, .46, .42), (.95, .38, .33), (-20, -4.6, -1.6), (-22, -5.2, -1.2), 23, 23, e)
def s_rew(t, v, u, e): gor(t, 1.02 - 1.04 * sm(v / max(.1, K['y22'] - K['rew'] - .5)), lake=lerp(-1.5, -16, sm(v / 2.4)), men=False); cam_(gw, (52, 1.5, 4), (46, 1.5, 1), (0, 0, -3.5), (0, 0, -4.5), 27, 27, e)
def s_y22(t, v, u, e): gor(t, men=False, sun=((-.60, .35, -.42), 3.6, (1, .80, .56), .12)); cam_(gw, (84, -14, 34), (58, -4, 20), (0, 2, -4), (-6, 1, -5), 24, 25, e)
def s_john(t, v, u, e): forw(v, 2); x = .2 + v * .55; look(fw_(x + lerp(5.6, 4.4, e), lerp(-2.0, -1.4, e), fz_(x + 5, -1.6) + 1.25), fw_(x - .5, .1, fz_(x, 0) + 1.25), 34, 4, fw_(x, .5, 1.3))
def s_kol(t, v, u, e): forw(0, 3, False); FTR[0][0].rotation_euler.z = math.pi; look(fw_(lerp(6.4, 5.2, e), lerp(-1.7, -1.1, e), fz_(5.5, -1.2) + lerp(2.0, 1.85, e)), fw_(.6, .1, fz_(1.9, 0) + 1.15), lerp(32, 36, e), 4, fw_(1.9, 0, fz_(1.9, 0) + 1.3))
def s_guide(t, v, u, e): forw(v, 3); x = 1.9 + v * .55; look(fw_(x - 6.2, -2.1, fz_(x - 6.2, -2.1) + 2.0), fw_(x, .1, fz_(x, 0) + 1.05), 30, 5, fw_(x, 0, 1.2))
def s_two(t, v, u, e): gor(t); cam_(Lw, (.80, .20, .26), (.70, .05, .205), (-12, -3.0, -.4), (-12, -2.6, -.5), 23, 23, e, 16, (-.1, 0, .1))
def s_hills(t, v, u, e): gor(t, men=False); cam_(gw, (53, 1, 5), (45, 1, 4), (0, 1.2, -1.5), (0, 1.2, -2.0), 25, 25, e)
def s_river(t, v, u, e): gor(t, men=False); cam_(gw, (19, 1.4, -14.6), (9, .6, -14.9), (-9, 0, -12.5), (-20, 1, -12.8), 24, 24, e)
def s_idea(t, v, u, e): w_ = t - K['close']; gor(t, ghost=w_ > 0 and (w_ > .5 or int(w_ * 12) % 2 == 0), lake=lerp(-15.6, -1.6, sm((t - K['sea'] + .2) / 1.9)) if t > K['sea'] - .2 else -20, glake=True); cam_(Lw, (.95, .36, .44), (1.15, .46, .62), (-16, -3.9, -1.6), (-16, -3.9, -2.0), 23, 23, e, 0)
def s_rep(t, v, u, e): dsk('page'); PG0[0].hide_render = False; cam_(dw, (2.2, -4.2, 4.6), (1.2, -3.2, 4.4), (.45, .2, 0), (.35, .15, 0), 35, 36, u, 5, (0, 0, 0))
def s_grav(t, v, u, e):
    stu('grav'); k = .62 + .38 * ramp(t, K['more'], 1.6); SG['grav'].scale = (k,) * 3
    for i, q in enumerate(GAR): q.scale = (max(.01, ramp(t, K['grav'] + .5 + .12 * i, .4)) * (1 + .05 * math.sin(t * 7)),) * 3
    vis(GWT, t > K['grav'] + 2.1); GWT.scale = (max(.01, ramp(t, K['grav'] + 2.1, .4)),) * 3; cam_(tw, (-5.0, -12.6, 5.0), (-3.0, -12.8, 4.4), (-.9, 0, 1.8), (-.9, 0, 2.1), 30, 29, e)
def s_gift(t, v, u, e): gor(t, men=False); cam_(gw, (30, -3, 32), (21, -1, 33), (1, .5, -5), (0, .5, -4), 24, 24, e)
def s_curve(t, v, u, e): gor(t, ghost=True, men=False); cam_(gw, (21, -1, 33), (18, 0, 30), (0, .5, -4), (0, .2, -3), 24, 24, e)
def s_paper(t, v, u, e):
    dsk('paper'); b = K['bend']; h = K['holds']; pu = lambda a: sm((t - a) / .5) * (1 - sm((t - a - 1.3) / .4)); p1 = pu(K['paper'] + 2.0); p2 = pu(h - 1.1); k = ramp(t, b + .3, 1.0); ln = ramp(t, K['paper'] + 2.35, .75) * (1 - ramp(t, b - .1, .6)); paper(k + .05 * p2, ln); q_ = ramp(t, b + .9, .8)
    for s, o in zip((-1, 1), BKS2): o.location.x = s * lerp(5.6, 1.92, q_)
    z_ = .95; FNG.location = (0, -3.4 + 1.25 * p1 + (.78 * p2), z_); vis(FNG, p1 > .02 or p2 > .02 or h - 1.1 < t < h + 3.6); (t > h + .3) and setattr(FNG, 'location', (0, -2.62 + .05 * math.sin(t * 9), z_)); w_ = ramp(t, h + 1.5, .4); [(vis(o, w_ > 0), setattr(o, 'scale', (max(.01, w_) * (1 + .06 * math.sin(t * 7)),) * 3)) for o in PSH]
    cam_(dw, (-3.4, -7.6, 4.0), (2.6, -7.0, 4.6), (0, 0, .85), (0, -.1, .9), 33, 33, e, 7, (0, -.3, .9))
def s_books(t, v, u, e): k = ramp(t, K['books'] + 2.4, .5); geo(t, cl=True, aw=k, ah=ramp(t, K['books'] + 4.4, .5)); look(dn * lerp(-14, -6, e) + Vector((0, 0, lerp(66, 60, e))), dn * -5 + al * .01, 27)
def s_carry(t, v, u, e): geo(t, ah=1 + .06 * math.sin(t * 7)); look(gg(lerp(50, 43, e), lerp(-5, 2, e), lerp(-3, -4, e)), gg(0, 0, -4.6), 24)
def s_proof(t, v, u, e): geo(t); look(c2w(lerp(-22, -13, e), lerp(40, 34, e), lerp(7, 4.5, e)), c2w(lerp(3, 1, e), 2, lerp(-4, -4.5, e)), 27)
def s_cube(t, v, u, e):
    stu('cube')
    for k, q in enumerate(CB1): w_ = t - K['cube'] - .1 * k; q.hide_render = w_ <= 0; q.scale = (max(.02, bounce(w_ * 1.6)),) * 3
    for k, q in enumerate(CB2): w_ = t - K['cube'] - 1.3 - .09 * k; q.hide_render = w_ <= 0; q.scale = (max(.02, bounce(w_ * 1.6)),) * 3
    cam_(tw, (-2.2, -11.5, 4.6), (1.2, -12.2, 4.4), (-.5, 0, 1.55), (-.35, 0, 1.7), 30, 30, e)
def s_can(t, v, u, e): gor(t, men=False); cam_(gw, (44, -3, -3), (33, -1.5, -8), (0, .5, -6), (0, .3, -8), 27, 27, e)
def s_site(t, v, u, e): gor(t, lerp(.02, .20, u), site=True, men=False); cam_(gw, (30.5, -3.2, -12.2), (22.5, -2.2, -13.6), (2, .6, -11), (2, .8, -12.0), 24, 25, e)
def s_hot(t, v, u, e): stu('hot'); g_ = ramp(t, K['hot'] + .4, 2.2) * (1 - .9 * ramp(t, K['crack'] - .5, .9)); _hb.inputs['Emission Strength'].default_value = .001 + .62 * g_ * (1 + .08 * math.sin(t * 3)); c_ = t - K['crack'] - .25; [setattr(q, 'hide_render', c_ < .22 * k) for k, q in enumerate(CRK)]; cam_(tw, (-5.6, -9.6, 4.6), (3.2, -9.4, 3.8), (-.2, 0, 1.15), (.1, 0, 1.2), 32, 36, e, 9, (0, -1.6, 1.3))
def s_blk(t, v, u, e): gor(t, lerp(.16, .62, u), site=True, men=False); cam_(gw, (34, 9, 2.5), (29, 6, 5.5), (0, 0, -9), (0, 0, -7), 27, 27, e)
def s_ice(t, v, u, e):
    stu('icy')
    for k, (o, r, a, d, s_, ro) in enumerate(ICS): w_ = (t - K['ice'] + .35 - d * .9) / .55; zf = 3.28 + .16 * (k % 3); o.hide_render = w_ <= 0; f_ = min(1, max(0, w_)); o.location = (r * math.cos(a), r * math.sin(a), lerp(8.2, zf, f_ * f_) + (.22 * math.exp(-4 * (w_ - 1)) * abs(math.sin(9 * (w_ - 1))) if w_ > 1 else 0)); o.rotation_euler = [q + (1 - f_) * 4 for q in ro]
    cam_(tw, (-4.6, -7.4, 6.8), (-2.2, -7.2, 6.4), (0, 0, 2.9), (0, 0, 3.0), 32, 34, e, 7, (0, -.6, 3.3))
def s_vol(t, v, u, e): gor(t, lerp(.66, .97, e), site=True, men=False); cam_(gw, (48, -7, 9), (43, -3, 6), (0, 0, -5), (0, 0, -4.5), 28, 28, e)
def s_dead(t, v, u, e):
    stu('lmp'); [vis(q, False) for q in STL]; light((0, 0, -1), 0, (1, 1, 1), .004)
    for k, (o, p) in enumerate(LMPS): f_ = 1 + .18 * math.sin(t * 9 + p) + .10 * math.sin(t * 17 + 2 * p); g_ = ramp(t, K['dead'] - .8 + .012 * k, .5); o.scale = (.030 * g_ + 1e-4, .030 * g_ + 1e-4, .085 * f_ * g_ + 1e-4); o.location.x = -6.5 + (k % 14) * 1.0 + ((k // 14) % 2) * .5 + .006 * math.sin(t * 5 + p)
    [setattr(o.data, 'energy', 46 * ramp(t, K['dead'] - .8, 1.2) * (1 + .06 * math.sin(t * 8 + k))) for k, o in enumerate(LPL)]; q = ramp(t, K['price'] + .2, 14); cam_(tw, (-1.6, -5.2, 1.5), (.9, -8.4, 4.6), (-.9, .2, .30), (.2, 1.0, .1), 38, 30, q, 2.8, lerp(0, 1, 0) or (-.9, .7, .35))
def s_fill(t, v, u, e): gor(t, 1., lake=lerp(-15.4, -6.5, u), men=False, sun=((.50, .30, -.62), 4.0, (1, .88, .70), .14)); cam_(gw, (-34, -9, 7), (-25, -4, 6), (0, 0, -8), (0, 0, -6), 25, 25, e)
def s_only(t, v, u, e): geo(t); look(gg(lerp(38, 33, e), lerp(9, 5, e), lerp(3, 5, e)), gg(0, 0, -5), 27)
def s_che(t, v, u, e): geo(t); look(c2w(lerp(7, 4, u), lerp(25, 22, u), 1.0), c2w(0, 1, -3.6), 27)
def s_kul(t, v, u, e): geo(t, kd=True, sun=((-.45, .55, -.70), 4.4, (1, .93, .82), .12)); k = PIN['kula']; look(k + Vector((-.581, .814, 0)) * lerp(54, 46, e) + Vector((.814, .581, 0)) * lerp(-14, -2, e) + Vector((0, 0, lerp(26, 22, e))), k + Vector((.581, -.814, 0)) * 8 + Vector((0, 0, -4)), 27)
def s_three(t, v, u, e): geo(t, kd=True, sun=((-.45, .55, -.70), 4.4, (1, .93, .82), .12)); [setattr(q, 'hide_render', True) for q in kids(GEO) if q.name.startswith('forest') or q.parent and q.parent.name.startswith('forest')]; look((-660, lerp(-640, -700, e), lerp(1060, 1120, e)), (-660, lerp(-250, -255, e), 0), 28)
def s_rise(t, v, u, e): vai(t, False, -9); cam_(vw, (46, -26, 24), (30, -20, 15), (-12, 0, 0), (-12, 1, 1), 27, 27, e)
def s_vai(t, v, u, e): vai(t, False, -9); cam_(vw, (6, -6.5, 2.0), (-1, -6.2, 2.4), (-16, 4, 4.0), (-16, 6, 4.6), 25, 25, e)
def s_y74(t, v, u, e): vai(t, False, lerp(-.5, 10.1, min(1, v / 5.6) ** .9)); cam_(vw, (12, -24, 15), (6, -21, 16), (-12, 4, 4), (-12, 7, 6), 27, 27, e)
def s_back(t, v, u, e): vai(t, True, lerp(8.5, 1.4, sm(v / (K['ruin'] - K['back'] + 1.2)))); cam_(vw, (10, -24, 13), (2, -17, 6.5), (-12, 5, 3), (-12, 8, 2.5), 27, 28, e)
def s_dark(t, v, u, e): vai(t, True, 1.35); light((-.60, .66, -.30), 4.0, (1, .60, .36), .16); cam_(vw, (-9, -9, 2.9), (-10, -6.5, 2.9), (-12, 10, 3.2), (-12, 10, 3.4), 27, 27, e)
def s_gate(t, v, u, e): geo(t); look(c2w(lerp(3.6, 2.2, u), lerp(14.5, 12.5, u), lerp(1.4, 1.0, u)), c2w(0, 1, -1.3), 30)
def s_nog(t, v, u, e): geo(t); look(gg(lerp(30, 26, e), lerp(-10, -4, e), lerp(-6, -5, e)), gg(0, 0, -5.5), 24)
def s_y18(t, v, u, e): geo(t, wet=True); look(gg(lerp(-15, -11, e), lerp(-15, -11, e), lerp(7, 5.5, e)), gg(3, lerp(4, 6, e), -2.5), 23)
def s_a9(t, v, u, e): geo(t, wet=True); look(c2w(lerp(-13, -7, e), lerp(33, 25, e), lerp(5, 2, e)), c2w(0, 1, -2.6), 29)
def s_one(t, v, u, e): geo(t, [0, 0, ramp(t, K['one'] + .1, .9), 0, 0], wet=True); look(c2w(lerp(3.4, 2.4, e), lerp(15, 13.6, e), lerp(1.4, 1.0, e)), c2w(0, 1.4, -1.6), 28); face()
def s_five(t, v, u, e): geo(t, [1 if i == 2 else ramp(t, K['five'] + 1.0 + .18 * abs(i - 2), .5) for i in range(5)], wet=True); look(c2w(lerp(5.5, 3.2, e), lerp(23, 19.5, e), lerp(-4.4, -3.4, e)), c2w(0, 2.5, lerp(-3.9, -3.3, e)), 25); face()
def s_pool(t, v, u, e):
    stu('pool'); k = min(1, v / max(.5, K['brg'] - K['pool'] - .25)); h_ = max(.02, 1.06 * k); PWT.scale.z = h_; PWT.location.z = h_ / 2; j = tw(0, 0, 0)
    for i, o in enumerate(PSP): f_ = (t * 1.7 + i * .618) % 1; a_ = i * 2.4; r_ = .5 + 1.5 * f_ * (.5 + (i % 5) / 6); o.location = (-3.6 + r_ * math.cos(a_), max(-2.2, min(2.2, r_ * math.sin(a_))), h_ + 1.6 * f_ * (1 - f_) * 2)
    cam_(tw, (4.5, -10.5, 6.0), (1.5, -11.2, 5.6), (-.3, 0, .5), (-.2, 0, .8), 30, 30, e)
def s_brg(t, v, u, e):
    light((-.45, .60, -.62), 2.3, (.90, .95, 1), .20); [setattr(o, 'hide_render', True) for o in RIV.children if o.get('cut')]; BRW.location.y = .05 * math.sin(t * 3); M['rvw'].node_tree.nodes[M['rvw']['mp']].inputs['Location'].default_value = (0, t * 5.5, t * .8); M['bwat'].node_tree.nodes[M['gwat']['mp']].inputs['Location'].default_value = (0, t * 2.4, t * .3); [setattr(o, 'hide_render', True) for o in FOM]
    for o, x0, p0, s_ in BFM: f_ = (t * .42 * s_ + p0) % 1; o.location = (x0 + .3 * math.sin(f_ * 9), 15 - 34 * f_, .56); o.hide_render = True
    look(v2w(lerp(6.9, 5.9, e), -26 + lerp(8.8, 8.1, e), lerp(3.35, 3.0, e)), v2w(lerp(-1, 0, e), -26.5, .4), 25)
def gauge(t, lv, inn, out):
    stu('gau'); h_ = FT(lv); GW.scale.z = h_; GW.location.z = h_ / 2; PTR.location.z = h_; vis(PIN_, inn); PIN_.hide_render = INW.hide_render = not inn; POU.hide_render = OUW.hide_render = not out; INW.scale = (1, 1 + .05 * math.sin(t * 23), 1); OUW.scale = (1, 1 + .06 * math.sin(t * 19), 1)
    for i, o in enumerate(GDR): f_ = (t * 1.5 + i * .618) % 1; a_ = i * 2.4; r_ = .2 + .9 * f_ * (.4 + (i % 5) / 6); o.location = (-2.2 + r_ * math.cos(a_), r_ * math.sin(a_), h_ + .1 + 2.0 * f_ * (1 - f_)); o.hide_render = not inn
def s_down(t, v, u, e): gauge(t, lerp(2401.76, 2397.94, ramp(t, K['down'] + .2, 3.0)), False, True); cam_(tw, (-3.4, -12.0, 4.0), (-1.2, -11.4, 3.8), (.3, 0, 2.5), (.4, 0, 2.6), 29, 30, e)
def s_a16(t, v, u, e): geo(t, [1.] * 5, wet=True); look(c2w(lerp(-6.5, -4.6, e), lerp(22, 18.5, e), lerp(-5.2, -4.4, e)), c2w(.2, 3, -3.9), 25); face()
def s_in25(t, v, u, e): gauge(t, lerp(2399.6, 2402.1, min(1, v / (K['ft'] - K['in25']))), True, t > K['out15'] - .1); cam_(tw, (-3.6, -12.6, 5.4), (1.8, -12.8, 4.9), (-.9, 0, 3.4), (.9, 0, 3.0), 28, 27, e)
def s_ft(t, v, u, e): gauge(t, lerp(2402.1, 2402.2, e), True, True); cam_(tw, (2.4, -9.2, 5.0), (.35, -5.0, 4.5), (-.4, 0, 3.6), (-.25, -1.8, 4.27), 32, 40, ramp(t, K['ft'] + .2, 4.0))
def s_cwc(t, v, u, e): dsk('page'); PG1.hide_render = False; PG2.hide_render = t < K['hc'] - .3; k = ramp(t, K['hc'] - .3, .7); PG2.location = (lerp(6.5, 1.5, k), 0, .03); q = ramp(t, K['hc'] - .4, 1.4); cam_(dw, (-1.2, -3.6, 4.6), (.0, -4.4, 6.2), (-1.3, .1, 0), (.0, .15, 0), 34, 34, q, 6, (0, 0, 0)); cam.location.x += .25 * math.sin(v * .2)
def s_how(t, v, u, e): geo(t); q = lerp(.5, .2, e); look(dn * (52 * math.cos(q)) + al * (52 * math.sin(q)) + Vector((0, 0, 4)), Vector((0, 0, -4)), 25)
def s_nom(t, v, u, e): geo(t); look(gg(lerp(20, 15, e), lerp(5, 4, e), lerp(-12.4, -12.9, e)), gg(0, lerp(-1, 0, e), lerp(-9.5, -10.5, e)), 20)
def s_ph(t, v, u, e): flow(0); look(k2w(lerp(250, 284, e), lerp(-165, -88, e), lerp(-4, -40, e)), k2w(lerp(256, 292, e), 4, lerp(-16, -50, e)), lerp(28, 31, e))
def s_tun(t, v, u, e): flow((t - K['tun']) * 30); look(k2w(lerp(40, 186, e), lerp(-88, -84, e), lerp(18, 6, e)), k2w(lerp(46, 192, e), 4, lerp(-3, -8, e)), 30)
def s_drop(t, v, u, e): flow((t - K['tun']) * 30 + 60 * max(0, v)); look(k2w(lerp(222, 268, e), lerp(-108, -112, e), lerp(-2, -28, e)), k2w(lerp(230, 276, e), 4, lerp(-14, -32, e)), 28)
def s_jet(t, v, u, e): pel(t, K['jet'], 0); cam_(p2w, (-3.4, -5.4, 1.3), (-.9, -5.0, .9), (-.9, -RP + .2, .10), (-.15, -RP + .2, .05), 27, 30, e, 5, (-.9, -RP, 0))
def s_cups(t, v, u, e): pel(t, K['jet'] + 4.4, 1); cam_(p2w, (1.5, -4.2, .9), (2.4, -5.3, 3.3), (-.1, -1.3, .05), (.1, -.5, -.05), 32, 28, e, 6, (0, -1.5, 0))
def s_gen(t, v, u, e): pel(t, K['gen'] - .1, 2); cam_(p2w, (3.6, -7.2, 2.6), (4.6, -7.6, 4.0), (.1, 0, 1.4), (.1, 0, 2.1), 27, 26, ramp(t, K['gen'], 1.6), 7, (0, -1, 2.5))
def hall_(t): light((0, 0, -1), 0, (1, 1, 1), .02); [setattr(q.rotation_euler, 'z', t * 5.2 + i) for i, q in enumerate(ROT)]
def s_six(t, v, u, e): hall_(t); cam_(h2w, (-5, -5.4, 7.8), (-1, -6.2, 6.4), (15, .6, 3), (19, .6, 2.4), 21, 21, e)
def s_aft(t, v, u, e):
    light((-.45, .60, -.62), 4.0, (1, .86, .66), .10); vis(BRG, False); [setattr(o, 'hide_render', True) for o in RIV.children if o.get('cut')]; M['rvw'].node_tree.nodes[M['rvw']['mp']].inputs['Location'].default_value = (0, t * 2.2, t * .3); cam_(v2w, (7.5, -19, 5.4), (3.0, -11.5, 3.4), (-.6, 9, 1.2), (0, 9, 1.9), 25, 25, e)
    for o, (x0, p0, s_) in zip(FOM, FP_): f_ = (t * .16 * s_ + p0) % 1; o.location = (x0 * (1 - .25 * (1 - f_)), 9 - 26 * f_, -.22); o.scale = (.028 * s_, .75 * s_, .010)
def s_oth(t, v, u, e): flow(v * 90 + 150); look(k2w(lerp(150, 168, e), lerp(-215, -200, e), lerp(18, 14, e)), k2w(lerp(160, 172, e), 4, -22), 24)
def room_(t, bk): light((0, 0, -1), 0, (1, 1, 1), .01); FR.rotation_euler.z = -t * 8.2; vis(ACU, False)
def s_unit(t, v, u, e):
    room_(t, 1)
    for k, q in enumerate(BKT): w_ = t - K['l620'] + .1 - k * .06; vis(q, w_ > 0); q.scale = (1, 1, max(.02, bounce(w_ * 1.6)))
    q = ramp(t, K['l620'] - .4, 1.0); cam_(r2w, (.5, -2.25, 1.0), (.1, -2.3, 1.65), (-.1, .25, 1.75), (0, .1, .75), 19, 18, q)
def s_home(t, v, u, e):
    light((.45, .62, -.58), 3.6, (1, .88, .70), .14); [vis(q, False) for q in TKS]; vis(HMAN[0], False)
    for k, q in enumerate(T3): w_ = t - K['home'] - 2.6 - .28 * k; vis(q, w_ > 0); q.scale = (1, 1, max(.03, bounce(w_ * 1.5)))
    cam_(hw, (4.6, -7.4, 2.3), (4.4, -4.6, 1.8), (.6, 7, 1.7), (2.3, 6, 1.4), 27, 27, e)
def s_q(t, v, u, e): geo(t); look(gg(lerp(-30, -44, e), lerp(-24, -12, e), lerp(16, 22, e)), gg(lerp(-60, -70, e), lerp(30, 24, e), 0), 22)
def batt(w_, on=True): stu('bat'); w_ = max(.01, w_); BWT.scale.x = 6.5 * w_; BWT.location.x = -3.25 + 3.25 * w_; BLT.hide_render = not on
def s_bat(t, v, u, e): batt(1 - ramp(t, K['bat'] + 1.0, K['d25'] + .7 - K['bat'] - 1.0) * .985, False); cam_(tw, (-4.2, -10.5, 4.6), (.8, -10.8, 3.6), (0, 0, 2.0), (.1, 0, 2.0), 30, 31, e)
def s_use(t, v, u, e): cit(t, 9); cam_(cw, (-9, -22, 10), (-3, -19, 8), (0, 12, 1), (0, 12, 1.5), 25, 25, e)
def s_qtr(t, v, u, e):
    stu('qtr')
    for k, q in enumerate(QB): w_ = t - K['qtr'] - .05 if k == 0 else t - K['buy'] - .1 - .14 * k; q.hide_render = w_ <= 0; q.scale = (max(.02, bounce(w_ * 1.5)),) * 3
    cam_(tw, (-3.6, -9.5, 3.4), (-.5, -10, 3.2), (-.3, 0, .9), (0, 0, .95), 30, 30, e)
def s_wrth(t, v, u, e): batt(ramp(t, K['wrth'] + .7, 2.2), t > K['wrth'] + 2.0); cam_(tw, (4.2, -10.5, 3.4), (1.2, -10.2, 3.2), (0, 0, 2.0), (.1, 0, 2.0), 31, 32, e)
def cit(t, on): light((-.5, .6, -.35), .55, (.50, .62, 1), .055); [(vis(g_, on > d * 1.5), setattr(g_, 'scale', (1, 1, 1))) for g_, d in CW]
def s_eve(t, v, u, e): cit(t, v * 1.1); cam_(cw, (8, -18, 5), (3, -17, 7.5), (0, 12, 1.5), (0, 14, 1), 25, 25, e)
def s_ph2(t, v, u, e): hall_(t); cam_(h2w, (.2, -5.0, 5.2), (2.2, -4.4, 4.8), (9, 0, 2.6), (11, 0, 2.5), 24, 24, e)
def s_ret(t, v, u, e): gor(t); cam_(Lw, (-1.05, .32, .14), (-.95, .26, .14), (.02, .02, .09), (.0, .02, .095), 46, 50, e, 7, (-.1, 0, .1))
def s_y76(t, v, u, e): geo(t, sun=((-.62, .30, -.50), 4.2, (1, .84, .62), .12)); q = lerp(-.34, .22, e); look(dn * (44 * math.cos(q)) + al * (44 * math.sin(q)) + Vector((0, 0, lerp(-3, 4, e))), Vector((0, 0, -5)), 26)
def s_gone(t, v, u, e): gor(t, 1., lake=-1.5, men=False, sun=((-.40, .62, -.50), 4.0, (1, .70, .46), .14)); cam_(Lw, (.95, .38, .30), (1.35, .48, .40), (-22, -5.2, -1.2), (-22, -5.0, -1.4), 23, 23, e)
def s_tomb(t, v, u, e): geo(t, sun=((-.62, .30, -.38), 3.6, (1, .72, .46), .12)); look(gg(lerp(56, 53, e), lerp(13, 11, e), 9), gg(0, 0, -3), 27)
def s_saw(t, v, u, e): f_ = ramp(t, K['now'] + .1, 1.9); gor(t, f_ * 1.02, lake=lerp(-16, -1.5, ramp(t, K['now'] + .9, 1.6)) if t > K['now'] + .8 else -20, men=t < K['now']); cam_(Lw, (.66, .12, .24), (.80, .22, .30), (-12, -3.0, -.6), (-14, -3.5, -1.1), 23, 23, e, 0)
def s_name(t, v, u, e): geo(t, sun=((-.62, -.55, -.36), 3.0, (1, .62, .36), .17)); look(dn * lerp(45, 33, e) + al * lerp(6, 1.5, e) + Vector((0, 0, lerp(-1.0, -4.5, e))), Vector((0, 0, -5.6)), 27)
SHT = [('tank', HOM, s_tank), ('lake', GEO, s_lake), ('wall', GEO, s_wall), ('w20', SEC, s_w20), ('who', GOR, s_who), ('never', GOR, s_never), ('rew', GOR, s_rew), ('y22', GOR, s_y22), ('john', FOR, s_john), ('kol', FOR, s_kol), ('guide', FOR, s_guide), ('two', GOR, s_two), ('hills', GOR, s_hills), ('river', GOR, s_river), ('idea', GOR, s_idea), ('rep', DSK, s_rep), ('grav', STU, s_grav), ('gift', GOR, s_gift), ('curve', GOR, s_curve), ('paper', DSK, s_paper), ('books', GEO, s_books), ('carry', GEO, s_carry), ('proof', GEO, s_proof), ('cube', STU, s_cube), ('can', GOR, s_can), ('y69', GOR, s_site), ('odd', STU, s_hot), ('blk', GOR, s_blk), ('ice', STU, s_ice), ('vol', GOR, s_vol), ('price', STU, s_dead), ('fill', GOR, s_fill), ('only', GEO, s_only), ('che', GEO, s_che), ('kul', GEO, s_kul), ('three', GEO, s_three), ('rise', VAI, s_rise), ('vai', VAI, s_vai), ('y74', VAI, s_y74), ('back', VAI, s_back), ('dark', VAI, s_dark), ('gate', GEO, s_gate), ('nog', GEO, s_nog), ('y18', GEO, s_y18), ('a9', GEO, s_a9), ('one', GEO, s_one), ('five', GEO, s_five), ('pool', STU, s_pool), ('brg', RIV, s_brg), ('down', STU, s_down), ('a16', GEO, s_a16), ('in25', STU, s_in25), ('ft', STU, s_ft), ('cwc', DSK, s_cwc), ('how', GEO, s_how), ('nom', GEO, s_nom), ('ph', CUT, s_ph), ('tun', CUT, s_tun), ('drop', CUT, s_drop), ('jet', PEL, s_jet), ('cups', PEL, s_cups), ('gen', PEL, s_gen), ('six', HALL, s_six), ('aft', RIV, s_aft), ('oth', CUT, s_oth), ('unit', ROOM, s_unit), ('home', HOM, s_home), ('q', GEO, s_q), ('bat', STU, s_bat), ('shock', CIT, s_use), ('qtr', STU, s_qtr), ('wrth', STU, s_wrth), ('eve', CIT, s_eve), ('ph2', HALL, s_ph2), ('ret', GOR, s_ret), ('y76', GEO, s_y76), ('gone', GOR, s_gone), ('tomb', GEO, s_tomb), ('saw', GOR, s_saw), ('name', GEO, s_name)]
K.setdefault('cups', K['jet'] + 4.4); S = [0] + [K[q[0]] for q in SHT[1:]]; assert S == sorted(S), 'shots out of order'
json.dump([[q[0], round(s, 3)] for q, s in zip(SHT, S)], open(os.path.join(ROOT, 'build', 'long03', 'shots_named.json'), 'w'))
def state(t):
    i = max(k for k, s in enumerate(S) if t >= s - 1e-6); a = S[i]; b = S[i + 1] if i + 1 < len(S) else END; u = min(1, (t - a) / (b - a)); nm, place, f = SHT[i]; [vis(q, q is place) for q in ALLO]; sky.sun_elevation = math.radians(7 if nm in ('name', 'dark', 'tomb', 'gone', 'eve', 'shock') else 32); sky.sun_rotation = math.radians(250 if nm in ('name', 'tomb') else 120)
    for m_ in ('lake', 'river'): M[m_].node_tree.nodes[M[m_]['mp']].inputs['Location'].default_value = (t * .10, t * .06 if place is not GOR else 0, t * .12)
    if place is GOR: M['gwat'].node_tree.nodes[M['gwat']['mp']].inputs['Location'].default_value = (-t * .9, 0, t * .22)
    if place is RIV: vis(BRG, nm == 'brg')
    SUN.visible_glossy = False; f(t, t - a, u, sm(u))
    if os.environ.get('THUMB'):   # cover picture: Kolumban from behind, looking at the dam he never saw
        gor(t, 1., lake=-1.5, men=False, sun=((-.72, .10, -.50), 4.6, (1, .80, .56), .13)); vis(EXP_[0][0], True); EXP_[0][0].location = (.02, .0, EXP_[0][0].location.z); cam_(Lw, (.36, .06, .115), (.36, .06, .115), (-12, -2.35, 2.9), (-12, -2.35, 2.9), 19, 19, 0)
    return dict(n=i + 1, s=nm)
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); P = dict(PIN); P.update(kur=gw(4, 15, 6), kut=gw(4, -15, 6), secb=s2w(sb * U + 1, -.3, -16.8), ph=k2w(302, 0, -54), sh=k2w(262, 0, -34), noz=p2w(-1.7, -RP, .25), c1=tw(-4.1, 0, 2.1), c2=tw(2.7, 0, 3.2), red=tw(-3.3, -1.9, FT(2403)), ptr=tw(-1.4, -1.9, FT(2402.2)), q1=tw(-3.15, -.85, 1.8), q2=tw(1.05, -.85, 1.8), pin=tw(-4.6, 0, 6.5), pou=tw(5.2, 0, 1.6), p1=dw(-1.5, -1.6, 0), p2=dw(1.5, -1.6, 0), chu=vw(-12, 10, 11), topw=gw(0, 0, 2))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
