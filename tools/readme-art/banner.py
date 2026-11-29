import random, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from paths import OUT

W, H = 1280, 600
DUR = 10
R = random.Random(108)

# ---- cycle timeline (seconds) ----
T_DRAW0, T_DRAW1, T_REL, T_HIT, T_RESP0, T_RESP1 = 1.0, 3.6, 4.6, 5.25, 8.7, 9.4
AX, AY, AS = 235, 492, 1.3          # archer origin + scale
IMPACT = (1010, 331)                # where the arrow lands (global)
NOCK_X, DRAWN_X = 50, 14
HIT_NX = (IMPACT[0] - AX) / AS - 88  # arrow translate x at impact (arrow tip at head edge)

defs = []
defs.append(lin_grad('sky', [(0, '#04060f', None), (.28, '#101432', None), (.55, '#3a1d3e', None), (.78, '#a8421f', None), (1, '#ff9a3c', None)]))
defs.append(rad_grad('sun', [(0, '#fff2c0', .95), (.35, '#ffc23a', .65), (.7, '#ff7a1a', .28), (1, '#ff7a1a', 0)]))
defs.append(rad_grad('halo', [(0, '#ffb347', .55), (1, '#ffb347', 0)]))
defs.append(rad_grad('fly', [(0, '#fff3b0', 1), (.4, '#ffd24a', .7), (1, '#ffd24a', 0)]))
defs.append(rad_grad('ember', [(0, '#fff3b0', 1), (.5, '#ff9a3c', .8), (1, '#ff5a1a', 0)]))
defs.append(rad_grad('flash', [(0, '#ffffff', 1), (.35, '#ffe08a', .8), (1, '#ff7a1a', 0)]))
defs.append(lin_grad('ground', [(0, '#0a120d', None), (1, '#020403', None)]))
defs.append(lin_grad('trail', [(0, '#ff7a1a', 0), (.6, '#ff9a3c', .7), (1, '#fff3b0', 1)], 0, 0, 1, 0))
defs.append(lin_grad('gold', [(0, '#ff7a1a', None), (.35, '#ffe08a', None), (.5, '#fff6d0', None), (.65, '#ffc23a', None), (1, '#ff6a10', None)], 0, 0, 1, 0))
defs.append(lin_grad('sweep', [(0, '#fff', 0), (.5, '#fff', .95), (1, '#fff', 0)], 0, 0, 1, 0))
defs.append(lin_grad('rule', [(0, GOLD, 0), (.5, GOLD2, 1), (1, GOLD, 0)], 0, 0, 1, 0))
defs.append(GLOW('glow', 6)); defs.append(GLOW('glow2', 3)); defs.append(BLUR('blur10', 10)); defs.append(BLUR('blur4', 4))

body = []
# ---------------- sky ----------------
body.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# stars
for i in range(90):
    x = R.uniform(10, W - 10); y = R.uniform(8, 330)
    if 330 < x < 950 and 60 < y < 270 and R.random() < .6: continue
    r = R.choice([.8, 1, 1.2, 1.6, 2.0]); d = R.uniform(2.2, 5.5); b = -R.uniform(0, 5)
    body.append(f'<circle cx="{num(x)}" cy="{num(y)}" r="{r}" fill="#fff6d8" opacity=".6"><animate attributeName="opacity" values=".15;1;.15" dur="{num(d)}s" begin="{num(b)}s" repeatCount="indefinite"/></circle>')
# shooting star
body.append('<g opacity="0"><line x1="0" y1="0" x2="-90" y2="-30" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'
            '<animateTransform attributeName="transform" type="translate" values="880 70;1180 170;1180 170" keyTimes="0;.12;1" dur="10s" begin="2s" repeatCount="indefinite"/>'
            '<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.04;.12;1" dur="10s" begin="2s" repeatCount="indefinite"/></g>')

# ---------------- rising sun mandala ----------------
SX, SY = 640, 470
body.append(f'<circle cx="{SX}" cy="{SY}" r="330" fill="url(#halo)"><animate attributeName="opacity" values=".7;1;.7" dur="6s" repeatCount="indefinite"/></circle>')
rays = []
for i in range(48):
    a = i * 360 / 48; L = 330 if i % 2 == 0 else 270
    rays.append(f'<path d="M {SX-7} {SY-190} L {SX} {SY-L} L {SX+7} {SY-190} Z" transform="rotate({num(a)} {SX} {SY})" fill="{GOLD}" opacity="{.5 if i%2==0 else .3}"/>')
body.append(f'<g>{"".join(rays)}{simple("transform", f"0 {SX} {SY};360 {SX} {SY}", 140, kind="animateTransform", typ="rotate")}</g>')
petals = []
for i in range(16):
    a = i * 360 / 16
    petals.append(f'<path d="M {SX} {SY-150} C {SX+26} {SY-178} {SX+26} {SY-214} {SX} {SY-236} C {SX-26} {SY-214} {SX-26} {SY-178} {SX} {SY-150} Z" transform="rotate({num(a)} {SX} {SY})" fill="none" stroke="{GOLD2}" stroke-width="1.6" opacity=".55"/>')
body.append(f'<g>{"".join(petals)}{simple("transform", f"360 {SX} {SY};0 {SX} {SY}", 90, kind="animateTransform", typ="rotate")}</g>')
body.append(f'<circle cx="{SX}" cy="{SY}" r="165" fill="url(#sun)"/>')
for r_, o in [(120, .5), (150, .4), (186, .35), (214, .25)]:
    body.append(f'<circle cx="{SX}" cy="{SY}" r="{r_}" fill="none" stroke="{GOLD2}" stroke-width="1.2" stroke-dasharray="3 9" opacity="{o}"><animate attributeName="stroke-dashoffset" values="0;-96" dur="{20+r_//10}s" repeatCount="indefinite"/></circle>')

# ---------------- far mist + back trees ----------------
def tree(x, base, h, col, sway_amp, dur, begin):
    tw = h * .09
    parts = [f'<path d="M {num(x-tw)} {num(base)} L {num(x-tw*.5)} {num(base-h*.55)} L {num(x+tw*.5)} {num(base-h*.55)} L {num(x+tw)} {num(base)} Z"/>']
    n = R.randint(4, 7)
    for _ in range(n):
        cx = x + R.uniform(-h * .26, h * .26); cy = base - h * R.uniform(.55, .92)
        rx = h * R.uniform(.14, .24); ry = rx * R.uniform(.7, .95)
        parts.append(f'<ellipse cx="{num(cx)}" cy="{num(cy)}" rx="{num(rx)}" ry="{num(ry)}"/>')
    a = f'<animateTransform attributeName="transform" type="rotate" values="{-sway_amp} {num(x)} {num(base)};{sway_amp} {num(x)} {num(base)};{-sway_amp} {num(x)} {num(base)}" dur="{num(dur)}s" begin="-{num(begin)}s" repeatCount="indefinite"/>'
    return f'<g fill="{col}">{"".join(parts)}{a}</g>'

# layer A (far)
x = -20
while x < W + 40:
    body.append(tree(x, 520, R.uniform(110, 170), '#1b2433', .5, R.uniform(6, 10), R.uniform(0, 8)))
    x += R.uniform(36, 62)
for k, (y, op, amp, d) in enumerate([(468, .22, 70, 17), (500, .28, -90, 21), (440, .15, 50, 25)]):
    body.append(f'<ellipse cx="{300+k*340}" cy="{y}" rx="420" ry="26" fill="#ffd9a0" opacity="{op}" filter="url(#blur10)"><animateTransform attributeName="transform" type="translate" values="0 0;{amp} 0;0 0" dur="{d}s" repeatCount="indefinite"/></ellipse>')


# ---------------- the asura ----------------
DX, DY = 1062, 331
def demon():
    s = []
    s.append(f'<ellipse cx="{DX}" cy="{DY+120}" rx="170" ry="120" fill="#05080a"/>')                    # shoulders
    s.append(f'<circle cx="{DX}" cy="{DY}" r="56" fill="#05080a"/>')                                    # head
    for sgn in (-1, 1):
        x0 = DX + sgn * 34
        s.append(f'<path d="M {x0} {DY-34} C {x0+sgn*30} {DY-70} {x0+sgn*58} {DY-96} {x0+sgn*70} {DY-132} C {x0+sgn*36} {DY-104} {x0+sgn*10} {DY-80} {x0-sgn*8} {DY-44} Z" fill="#05080a"/>')
        s.append(f'<path d="M {DX+sgn*20} {DY+34} L {DX+sgn*14} {DY+56} L {DX+sgn*8} {DY+34} Z" fill="#e8e0c0" opacity=".85"/>')
    eyes = (f'<g><animate attributeName="opacity" values="1;.55;1" dur="2.2s" repeatCount="indefinite"/>'
            f'<ellipse cx="{DX-20}" cy="{DY-4}" rx="9" ry="5" fill="#ff3b2a" transform="rotate(14 {DX-20} {DY-4})">'
            + anim('fill', [(0, '#ff3b2a'), (T_HIT, '#ff3b2a'), (T_HIT + .05, '#ffffff', 'lin'), (T_HIT + .8, '#ff3b2a', 'out')], DUR) + '</ellipse>'
            f'<ellipse cx="{DX+20}" cy="{DY-4}" rx="9" ry="5" fill="#ff3b2a" transform="rotate(-14 {DX+20} {DY-4})">'
            + anim('fill', [(0, '#ff3b2a'), (T_HIT, '#ff3b2a'), (T_HIT + .05, '#ffffff', 'lin'), (T_HIT + .8, '#ff3b2a', 'out')], DUR) + '</ellipse></g>')
    s.append(eyes)
    s.append(f'<circle cx="{DX}" cy="{DY}" r="60" fill="none" stroke="#ff3b2a" stroke-width="1.5" opacity=".25"/>')
    recoil = anim('transform', [(0, '0 0'), (T_HIT, '0 0'), (T_HIT + .12, '22 -4', 'out'), (T_HIT + 1.1, '0 0', 'io'), (DUR, '0 0')], DUR, 'animateTransform', 'translate')
    fade = anim('opacity', [(0, 1), (T_HIT + .15, 1), (6.5, .12, 'io'), (8.4, .12), (T_RESP1, 1, 'io')], DUR)
    return f'<g opacity="1">{fade}<g>{recoil}{"".join(s)}</g></g>'
body.append(demon())

# ---------------- mid trees (leave a clear window around the asura) ----------------
x = -30
while x < W + 60:
    h = R.uniform(150, 235)
    if 930 < x < 1200: h = R.uniform(70, 104)
    body.append(tree(x, 528, h, '#0c1812', .8, R.uniform(5, 9), R.uniform(0, 8)))
    x += R.uniform(54, 92)
# framing giants
for gx, gh, col in [(-10, 420, '#04080a'), (1318, 400, '#04080a')]:
    body.append(tree(gx, 560, gh, col, .35, 11, R.uniform(0, 8)))

# ---------------- ground ----------------
body.append(f'<rect y="520" width="{W}" height="{H-520}" fill="url(#ground)"/>')
body.append(f'<rect y="516" width="{W}" height="8" fill="#0a120d" opacity=".9"/>')
for i in range(110):
    gx = R.uniform(0, W); gh = R.uniform(14, 34); a = R.uniform(2.5, 5); b = R.uniform(0, 5)
    body.append(f'<path d="M {num(gx-3)} 528 Q {num(gx)} {num(528-gh*.6)} {num(gx+2)} {num(528-gh)} Q {num(gx+4)} {num(528-gh*.5)} {num(gx+3)} 528 Z" fill="#050a07">'
                f'<animateTransform attributeName="transform" type="rotate" values="{-a} {num(gx)} 528;{a} {num(gx)} 528;{-a} {num(gx)} 528" dur="{num(R.uniform(2.5,5))}s" begin="-{num(b)}s" repeatCount="indefinite"/></path>')

# ---------------- Rama ----------------
RAMA = '#05070a'
def poly(d, fill=RAMA, extra=''): return f'<path d="{d}" fill="{fill}" {extra}/>'
def line(x1, y1, x2, y2, w, col=RAMA): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

wood_R, wood_D, wood_O = "M 50 -196 Q 78 -124 50 -52", "M 38 -196 Q 90 -124 38 -52", "M 54 -196 Q 74 -124 54 -52"
str_R, str_D = "M 50 -196 L 50 -124 L 50 -52", "M 38 -196 L 14 -124 L 38 -52"
arm_R, arm_D, arm_O, arm_H = "M 4 -120 L 24 -128 L 50 -124", "M 4 -120 L -6 -131 L 14 -124", "M 4 -120 L -14 -126 L -6 -118", "M 4 -120 L 10 -104 L 18 -90"

rama = []
rama.append('<path d="M 150 528 L 178 500 L 216 490 L 272 494 L 308 514 L 336 528 Z" fill="#0b100d"/><path d="M 178 500 L 216 490 L 272 494 L 300 508" fill="none" stroke="#ffb347" stroke-width="1.5" opacity=".35"/>')
fig = []
fig.append(poly("M -12 -76 L 12 -76 L 17 -40 L 8 -33 L -2 -46 L -12 -33 L -17 -42 Z"))             # dhoti
fig.append(line(-6, -74, -24, -2, 9)); fig.append(line(8, -74, 28, -2, 9))                          # legs
fig.append('<ellipse cx="-28" cy="-1" rx="10" ry="3.5" fill="#05070a"/><ellipse cx="33" cy="-1" rx="10" ry="3.5" fill="#05070a"/>')
fig.append(poly("M -12 -124 L 12 -124 L 8 -72 L -8 -72 Z"))                                          # torso
fig.append('<circle cx="1" cy="-136" r="9.5" fill="#05070a"/>')
fig.append('<path d="M -8 -142 L -6 -160 L 1 -172 L 8 -160 L 10 -142 Z" fill="#05070a" stroke="#ffcf70" stroke-width="1.2" opacity="1"/><circle cx="1" cy="-173" r="2.2" fill="#ffe08a"/>')
fig.append('<path d="M -14 -128 L -23 -152 L -17 -156 L -9 -131 Z" fill="#05070a"/>' + ''.join(f'<line x1="{-22+i*2.6}" y1="{-151-i*.8}" x2="{-24+i*2.6}" y2="{-162-i*.8}" stroke="#2a2218" stroke-width="1.6"/>' for i in range(4)))
fig.append(line(6, -120, 62, -124, 7))                                                                # bow arm
fig.append(f'<path d="{arm_R}" fill="none" stroke="{RAMA}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
           + anim('d', [(0, arm_R), (T_DRAW0, arm_R), (T_DRAW1, arm_D, 'io'), (T_REL, arm_D), (T_REL + .1, arm_O, 'out'), (T_REL + .9, arm_H, 'io'), (8.4, arm_H), (T_RESP1 - .3, arm_R, 'io')], DUR) + '</path>')
fig.append(f'<path d="{wood_R}" fill="none" stroke="#d99a3a" stroke-width="3.4" stroke-linecap="round">'
           + anim('d', [(0, wood_R), (T_DRAW0, wood_R), (T_DRAW1, wood_D, 'io'), (T_REL, wood_D), (T_REL + .08, wood_O, 'out'), (T_REL + .22, wood_R, 'io')], DUR) + '</path>')
fig.append(f'<path d="{str_R}" fill="none" stroke="{CREAM}" stroke-width="1.3" opacity=".9">'
           + anim('d', [(0, str_R), (T_DRAW0, str_R), (T_DRAW1, str_D, 'io'), (T_REL, str_D),
                        (T_REL + .08, "M 54 -196 L 66 -124 L 54 -52", 'out'), (T_REL + .18, "M 49 -196 L 44 -124 L 49 -52", 'io'),
                        (T_REL + .3, "M 50 -196 L 53 -124 L 50 -52", 'io'), (T_REL + .4, str_R, 'io')], DUR) + '</path>')
# nocked arrow (+ fire trail)
ax_frames = [(0, f'{NOCK_X} -124'), (T_DRAW0, f'{NOCK_X} -124'), (T_DRAW1, f'{DRAWN_X} -124', 'io'), (T_REL, f'{DRAWN_X} -124'),
             (T_HIT, f'{num(HIT_NX)} -124', 'in'), (8.5, f'{num(HIT_NX)} -124'), (8.51, f'{NOCK_X} -124'), (DUR, f'{NOCK_X} -124')]
arrow = (f'<g transform="translate({NOCK_X} -124)">'
         + anim('transform', ax_frames, DUR, 'animateTransform', 'translate')
         + anim('opacity', [(0, 0), (T_RESP0, 0), (T_RESP1, 1, 'io'), (T_HIT - .02, 1), (T_HIT, 0)], DUR).replace('keyTimes="', 'keyTimes="') + ''
         + f'<rect x="-210" y="-3.5" width="212" height="7" rx="3.5" fill="url(#trail)" opacity="0">'
         + anim('opacity', [(0, 0), (T_REL - .02, 0), (T_REL + .02, 1), (T_HIT - .02, 1), (T_HIT, 0)], DUR) + '</rect>'
         + '<line x1="0" y1="0" x2="86" y2="0" stroke="#1a0d05" stroke-width="5" opacity=".5" stroke-linecap="round"/>'
         + f'<line x1="0" y1="0" x2="88" y2="0" stroke="#f4e3b5" stroke-width="2.4" stroke-linecap="round"/>'
         + '<path d="M 0 0 L -9 -6 L 6 0 L -9 6 Z M 10 0 L 3 -5 L 15 0 L 3 5 Z" fill="#c8402a"/>'
         + '<path d="M 86 -5 L 106 0 L 86 5 Z" fill="#ffb347"/>'
         + '<circle cx="98" cy="0" r="6" fill="url(#fly)">'
         + anim('r', [(0, 5), (T_DRAW1, 5), (T_REL, 17, 'io'), (T_HIT, 13), (DUR, 13)], DUR) + '</circle></g>')
# the arrow only shows during idle->flight; keep it above the hand
rama_g = f'<g transform="translate({AX} {AY}) scale({AS})">{"".join(fig)}{arrow}</g>'
body.append(f'<circle cx="{AX}" cy="{AY-90}" r="170" fill="url(#halo)" opacity=".55"><animate attributeName="opacity" values=".4;.7;.4" dur="5s" repeatCount="indefinite"/></circle>')
body.append(''.join(rama) + rama_g)

# ---------------- sparks along the flight path ----------------
def t_at(gx):   # time the arrow tip passes global x (ease-in ~ u^2)
    f = max(0, min(1, (gx - (AX + (DRAWN_X + 88) * AS)) / (IMPACT[0] - (AX + (DRAWN_X + 88) * AS))))
    return T_REL + (T_HIT - T_REL) * math.sqrt(f)
for i in range(22):
    gx = R.uniform(360, 980); gy = IMPACT[1] + R.uniform(-10, 10); t0 = t_at(gx); r_ = R.uniform(1.6, 3.6)
    fr = [(0, 0), (max(0, t0 - .01), 0), (t0, 1, 'lin'), (t0 + R.uniform(.7, 1.2), 0, 'out')]
    mv = [(0, '0 0'), (t0, '0 0'), (t0 + 1.1, f'{R.uniform(-8,8):.1f} {R.uniform(10,34):.1f}', 'out')]
    body.append(f'<circle cx="{num(gx)}" cy="{num(gy)}" r="{num(r_)}" fill="#ffb347" opacity="0">' + anim('opacity', fr, DUR)
                + anim('transform', mv, DUR, 'animateTransform', 'translate') + '</circle>')

# ---------------- impact ----------------
ix, iy = IMPACT
imp = [f'<circle cx="0" cy="0" r="10" fill="url(#flash)" opacity="0">' + anim('r', [(0, 10), (T_HIT, 10), (T_HIT + .7, 170, 'out')], DUR) + anim('opacity', [(0, 0), (T_HIT, 0), (T_HIT + .02, 1), (T_HIT + .7, 0, 'out')], DUR) + '</circle>',
       f'<circle cx="0" cy="0" r="10" fill="none" stroke="#ffe08a" stroke-width="6" opacity="0">' + anim('r', [(0, 10), (T_HIT, 10), (T_HIT + 1.0, 190, 'out')], DUR) + anim('stroke-width', [(0, 6), (T_HIT, 6), (T_HIT + 1.0, 1, 'out')], DUR) + anim('opacity', [(0, 0), (T_HIT, 0), (T_HIT + .02, 1), (T_HIT + 1.0, 0, 'out')], DUR) + '</circle>']
rr = ''.join(f'<path d="M 0 -26 L 5 -90 L -5 -90 Z" transform="rotate({i*30})" fill="#ffd24a"/>' for i in range(12))
imp.append(f'<g opacity="0">{rr}' + anim('opacity', [(0, 0), (T_HIT, 0), (T_HIT + .02, .9), (T_HIT + .7, 0, 'out')], DUR)
           + anim('transform', [(0, '0.2'), (T_HIT, '0.2'), (T_HIT + .7, '1.5', 'out')], DUR, 'animateTransform', 'scale') + '</g>')
body.append(f'<g transform="translate({ix} {iy})">{"".join(imp)}</g>')

# embers lifting off the dissolving asura
for i in range(26):
    ex = DX + R.uniform(-60, 60); ey = DY + R.uniform(-50, 70); t0 = T_HIT + R.uniform(.05, 1.1); r_ = R.uniform(1.8, 4)
    body.append(f'<circle cx="{num(ex)}" cy="{num(ey)}" r="{num(r_)}" fill="url(#ember)" opacity="0">'
                + anim('opacity', [(0, 0), (t0, 0), (t0 + .08, 1, 'lin'), (t0 + R.uniform(1.2, 2.2), 0, 'out')], DUR)
                + anim('transform', [(0, '0 0'), (t0, '0 0'), (t0 + 2.2, f'{R.uniform(-30,30):.1f} {-R.uniform(60,150):.1f}', 'out')], DUR, 'animateTransform', 'translate') + '</circle>')

# ---------------- fireflies ----------------
for i in range(26):
    fx = R.uniform(40, W - 40); fy = R.uniform(400, 560); rr_ = R.uniform(14, 40)
    path = f'M 0 0 c {num(rr_)} {num(-rr_*.6)} {num(rr_*2)} {num(rr_*.4)} {num(rr_*2.4)} 0 c {num(-rr_*.4)} {num(rr_)} {num(-rr_*1.8)} {num(rr_*.8)} {num(-rr_*2.4)} 0 z'
    body.append(f'<g transform="translate({num(fx)} {num(fy)})"><circle r="{num(R.uniform(2,3.6))}" fill="url(#fly)"><animateMotion dur="{num(R.uniform(9,18))}s" begin="-{num(R.uniform(0,9))}s" repeatCount="indefinite" path="{path}"/>'
                f'<animate attributeName="opacity" values=".2;1;.2" dur="{num(R.uniform(1.6,3.4))}s" begin="-{num(R.uniform(0,3))}s" repeatCount="indefinite"/></circle></g>')

# ---------------- title block ----------------
dev, devw = TIRO.path('रामायण', 178, 640, 196, 'middle')
sub, subw = CDEC.path('THE RISE OF A LEGEND', 36, 640, 252, 'middle', tracking=10)
om, omw = TIRO.path('॥ श्री राम जय राम ॥', 34, 640, 66, 'middle', tracking=3)
bl, blw = CIN6.path('THE BEURA LABS', 20, 640, 580, 'middle', tracking=12)
body.append(f'<path d="{dev}" fill="#ff7a1a" opacity=".55" filter="url(#blur10)"><animate attributeName="opacity" values=".35;.75;.35" dur="4s" repeatCount="indefinite"/></path>')
body.append(f'<path d="{dev}" fill="url(#gold)"/>')
defs_extra = f'<clipPath id="ttl"><path d="{dev}"/></clipPath><clipPath id="sub"><path d="{sub}"/></clipPath>'
body.append(f'<g clip-path="url(#ttl)"><rect x="-260" y="0" width="240" height="{H}" fill="url(#sweep)" transform="skewX(-18)"><animate attributeName="x" values="-300;1400;1400" keyTimes="0;.55;1" dur="6s" repeatCount="indefinite"/></rect></g>')
body.append(f'<path d="{sub}" fill="{CREAM}" opacity="0.96"/>')
body.append(f'<g clip-path="url(#sub)"><rect x="-200" y="0" width="160" height="{H}" fill="url(#sweep)" transform="skewX(-18)"><animate attributeName="x" values="-300;1400;1400" keyTimes="0;.5;1" dur="6s" begin="1.2s" repeatCount="indefinite"/></rect></g>')
body.append(f'<path d="{om}" fill="{GOLD2}" opacity=".9"><animate attributeName="opacity" values=".55;1;.55" dur="5s" repeatCount="indefinite"/></path>')
# rule ornament
body.append(f'<g><rect x="400" y="277" width="200" height="2" fill="url(#rule)"/><rect x="680" y="277" width="200" height="2" fill="url(#rule)"/>'
            f'<g transform="translate(640 278)"><rect x="-8" y="-8" width="16" height="16" fill="none" stroke="{GOLD2}" stroke-width="2"><animateTransform attributeName="transform" type="rotate" values="45;405" dur="12s" repeatCount="indefinite"/></rect>'
            f'<circle r="3" fill="{GOLD2}"><animate attributeName="r" values="2;4;2" dur="2s" repeatCount="indefinite"/></circle></g></g>')
body.append(f'<path d="{bl}" fill="#d7b274" opacity=".75"/>')
# vignette
defs.append(rad_grad('vig', [(.6, '#000', 0), (1, '#000', .55)], .5, .5, .75))
body.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')

defs.append(defs_extra)
out = svg(W, H, "\n".join(body), "\n".join(defs),
          'रामायण — The Rise of a Legend. Rama draws his golden bow at dusk in Dandakaranya; a flaming arrow flies at a horned asura beneath a rising sun mandala.',
          'Animated banner: fireflies, swaying sal trees, a rotating sun mandala, shimmering title, and a looping bow-draw, arrow flight and impact.')
open(OUT + 'banner.svg', 'w', encoding='utf-8').write(out)
print('banner bytes', len(out.encode()))
