from common import *

# =============== tagline ===============
def tagline():
    W, H, DUR = 1280, 120, 12
    phrases = ['DRAW THE BOW', 'AWAKEN THE ASTRAS', 'HOLD DANDAKARANYA', 'RISE AGAIN']
    defs = [lin_grad('g', [(0, '#ff7a1a', None), (.5, '#ffe08a', None), (1, '#ff7a1a', None)], 0, 0, 1, 0),
            lin_grad('ln', [(0, GOLD, 0), (1, GOLD2, 1)], 0, 0, 1, 0), lin_grad('ln2', [(0, GOLD2, 1), (1, GOLD, 0)], 0, 0, 1, 0)]
    body = []
    for i, ph in enumerate(phrases):
        s = i * 3
        d, w = CDEC.path(ph, 42, 640, 74, 'middle', tracking=14)
        lx = 640 - w / 2 - 30; rx = 640 + w / 2 + 30
        fr_o = [(0, 0)]
        if s > 0: fr_o += [(s - .01, 0, 'lin')]
        fr_o += [(s + .4, 1, 'io'), (s + 2.6, 1, 'lin'), (s + 3.0, 0, 'io')]
        fr_t = [(0, '0 14')]
        if s > 0: fr_t += [(s - .01, '0 14', 'lin')]
        fr_t += [(s + .4, '0 0', 'out'), (s + 2.6, '0 0', 'lin'), (s + 3.0, '0 -14', 'in')]
        g = (f'<g opacity="0">{anim("opacity", fr_o, DUR)}<g transform="translate(0 14)">{anim("transform", fr_t, DUR, "animateTransform", "translate")}'
             f'<path d="{d}" fill="url(#g)"/>'
             f'<rect x="{num(lx-160)}" y="59" width="160" height="2" fill="url(#ln)"/><rect x="{num(rx)}" y="59" width="160" height="2" fill="url(#ln2)"/>'
             f'<rect x="{num(lx-6)}" y="53" width="12" height="12" fill="{GOLD2}" transform="rotate(45 {num(lx)} 59)"/><rect x="{num(rx-6)}" y="53" width="12" height="12" fill="{GOLD2}" transform="rotate(45 {num(rx)} 59)"/>'
             f'</g></g>')
        body.append(g)
    # progress ticks
    for i in range(4):
        x = 640 + (i - 1.5) * 46
        body.append(f'<rect x="{num(x-16)}" y="104" width="32" height="4" rx="2" fill="#3a2a10"/>'
                    f'<rect x="{num(x-16)}" y="104" width="32" height="4" rx="2" fill="{GOLD2}" opacity="0">' + anim('opacity', [(0, 0), (max(0, i * 3 - .01), 0), (i * 3 + .1, 1), (i * 3 + 2.9, 1), (i * 3 + 3, 0)] if i else [(0, 1), (2.9, 1), (3, 0)], DUR) + '</rect>')
    open(OUT + 'tagline.svg', 'w', encoding='utf-8').write(svg(W, H, "\n".join(body), "\n".join(defs), 'Draw the bow. Awaken the astras. Hold Dandakaranya. Rise again.', 'Rotating tagline'))

# =============== divider ===============
def divider():
    W, H, DUR = 1280, 70, 7
    defs = [lin_grad('l', [(0, GOLD, 0), (.5, GOLD2, .9), (1, GOLD, 0)], 0, 0, 1, 0),
            lin_grad('tr', [(0, EMBER, 0), (1, '#fff3b0', 1)], 0, 0, 1, 0), rad_grad('g', [(0, '#fff3b0', 1), (1, '#ffd24a', 0)]), GLOW('glow', 4)]
    body = [f'<rect x="60" y="34" width="1160" height="2" fill="url(#l)"/>']
    # lotus
    pet = ''.join(f'<path d="M 0 0 C 10 -10 10 -22 0 -32 C -10 -22 -10 -10 0 0 Z" transform="rotate({a})" fill="none" stroke="{GOLD2}" stroke-width="2"/>' for a in (-72, -36, 0, 36, 72))
    body.append(f'<g transform="translate(640 46)" filter="url(#glow)">{pet}<animateTransform attributeName="transform" type="scale" additive="sum" values="1;1.08;1" dur="3s" repeatCount="indefinite"/></g>')
    for sx in (-1, 1):
        body.append(f'<rect x="{640+sx*60-5}" y="29" width="10" height="10" fill="{GOLD2}" transform="rotate(45 {640+sx*60} 34)"/>')
    arrow = ('<g><rect x="-110" y="-2.5" width="112" height="5" rx="2.5" fill="url(#tr)"/><line x1="0" y1="0" x2="46" y2="0" stroke="#f4e3b5" stroke-width="2" stroke-linecap="round"/>'
             '<path d="M 44 -4 L 58 0 L 44 4 Z" fill="#ffb347"/><circle cx="54" cy="0" r="8" fill="url(#g)"/></g>')
    body.append(f'<g transform="translate(40 34)">' + anim('transform', [(0, '40 34'), (.1, '40 34'), (3.4, '1250 34', 'in'), (DUR, '1250 34')], DUR, 'animateTransform', 'translate')
                + anim('opacity', [(0, 0), (.1, 1), (3.35, 1), (3.4, 0), (DUR, 0)], DUR) + arrow + '</g>')
    open(OUT + 'divider.svg', 'w', encoding='utf-8').write(svg(W, H, "\n".join(body), "\n".join(defs), 'Ornamental divider: a fire arrow flies across a golden line past a lotus.', ''))

# =============== footer ===============
def footer():
    import random
    R = random.Random(7)
    W, H = 1280, 440
    defs = [lin_grad('bg', [(0, '#060811', None), (.7, '#1a0f1c', None), (1, '#3a1a10', None)]), rad_grad('glow', [(0, '#ffb347', .75), (1, '#ffb347', 0)]),
            lin_grad('gold', [(0, '#ff7a1a', None), (.4, '#ffe08a', None), (.6, '#fff6d0', None), (1, '#ff6a10', None)], 0, 0, 1, 0),
            lin_grad('sweep', [(0, '#fff', 0), (.5, '#fff', .9), (1, '#fff', 0)], 0, 0, 1, 0), BLUR('b', 8)]
    body = [f'<rect width="{W}" height="{H}" rx="26" fill="url(#bg)"/>']
    for i in range(60):
        x = R.uniform(20, W - 20); y = R.uniform(14, 250)
        body.append(f'<circle cx="{num(x)}" cy="{num(y)}" r="{R.choice([.8,1.1,1.5])}" fill="#fff6d8" opacity=".5"><animate attributeName="opacity" values=".1;.9;.1" dur="{num(R.uniform(2.5,6))}s" begin="-{num(R.uniform(0,5))}s" repeatCount="indefinite"/></circle>')
    # mandala
    cx, cy = 640, 300
    pet = ''.join(f'<path d="M {cx} {cy-120} C {cx+22} {cy-148} {cx+22} {cy-184} {cx} {cy-208} C {cx-22} {cy-184} {cx-22} {cy-148} {cx} {cy-120} Z" transform="rotate({i*22.5} {cx} {cy})" fill="none" stroke="{GOLD2}" stroke-width="1.5"/>' for i in range(16))
    body.append(f'<g opacity=".35">{pet}<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="120s" repeatCount="indefinite"/></g>')
    body.append(f'<circle cx="{cx}" cy="{cy}" r="230" fill="none" stroke="{GOLD2}" stroke-width="1" stroke-dasharray="2 10" opacity=".4"><animate attributeName="stroke-dashoffset" values="0;-96" dur="14s" repeatCount="indefinite"/></circle>')
    # title text
    om, _ = TIRO.path('॥ श्री राम जय राम ॥', 50, 640, 92, 'middle', tracking=4)
    body.append(f'<path d="{om}" fill="#ff7a1a" opacity=".5" filter="url(#b)"/><path d="{om}" fill="url(#gold)"/>')
    body.append(f'<clipPath id="oc"><path d="{om}"/></clipPath><g clip-path="url(#oc)"><rect x="-200" y="0" width="200" height="140" fill="url(#sweep)" transform="skewX(-18)"><animate attributeName="x" values="-300;1400;1400" keyTimes="0;.5;1" dur="7s" repeatCount="indefinite"/></rect></g>')
    t, _ = txt(CDEC, 'MAY YOUR ARROWS FLY TRUE', 34, 640, 156, 'middle', CREAM, tracking=8)
    body.append(t)
    # diya row
    n = 9
    for i in range(n):
        x = 130 + i * (W - 260) / (n - 1); sc = 1.0 + .28 * (1 - abs(i - 4) / 4); y = 330; b = i * .43
        flame = (f'<g transform="translate(0 -6)"><g><animateTransform attributeName="transform" type="scale" values="1 1;.9 1.12;1.06 .94;.96 1.08;1 1" dur="{num(1.1+ (i%3)*.18)}s" begin="-{num(b)}s" repeatCount="indefinite"/>'
                 f'<g><animateTransform attributeName="transform" type="skewX" values="0;5;-4;3;0" dur="{num(1.6+(i%2)*.4)}s" begin="-{num(b)}s" repeatCount="indefinite"/>'
                 '<path d="M 0 0 C -15 -8 -17 -30 0 -58 C 17 -30 15 -8 0 0 Z" fill="#ff6a1a"/><path d="M 0 -2 C -9 -8 -10 -22 0 -40 C 10 -22 9 -8 0 -2 Z" fill="#ffc23a"/>'
                 '<path d="M 0 -3 C -4 -8 -4 -15 0 -23 C 4 -15 4 -8 0 -3 Z" fill="#fff6d0"/></g></g></g>')
        lamp = ('<path d="M -40 0 C -40 26 -20 40 0 40 C 20 40 40 26 40 0 C 24 8 -24 8 -40 0 Z" fill="#7a3a14"/>'
                '<path d="M -40 0 C -24 -8 24 -8 40 0 C 24 8 -24 8 -40 0 Z" fill="#a85a1e"/><path d="M 34 -2 C 52 -8 56 -20 50 -26 C 46 -14 40 -8 30 -4 Z" fill="#a85a1e"/>'
                '<path d="M -26 14 C -10 22 10 22 26 14" fill="none" stroke="#ffcf70" stroke-width="1.5" opacity=".6"/>')
        glow = f'<circle cx="0" cy="-30" r="{num(70*sc)}" fill="url(#glow)"><animate attributeName="opacity" values=".55;1;.6;.95;.55" dur="{num(1.3+(i%3)*.2)}s" begin="-{num(b)}s" repeatCount="indefinite"/></circle>'
        spark = ''.join(f'<circle cx="{R.uniform(-8,8):.1f}" cy="-50" r="2" fill="#ffd24a" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="3.2s" begin="{num(b+k*1.1)}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;{R.uniform(-14,14):.1f} -60" dur="3.2s" begin="{num(b+k*1.1)}s" repeatCount="indefinite"/></circle>' for k in range(2))
        body.append(f'<g transform="translate({num(x)} {y}) scale({num(sc)})">{glow}{lamp}{flame}{spark}</g>')
    body.append(f'<rect x="60" y="388" width="1160" height="1.5" fill="{GOLD2}" opacity=".35"/>')
    t, _ = txt(CIN6, 'THE BEURA LABS', 22, 640, 420, 'middle', '#d7b274', tracking=14); body.append(t)
    open(OUT + 'footer.svg', 'w', encoding='utf-8').write(svg(W, H, "\n".join(body), "\n".join(defs), 'Nine clay diyas flicker beneath a rotating mandala. Sri Ram Jai Ram. May your arrows fly true. The Beura Labs.', ''))


# =============== astras ===============
ASTRAS = [
    dict(key='1', name='AGNI', col='#ff6a1a', col2='#ffc23a', cost=12, lines=['BURNS FOR 5 SEC', 'AREA BLAST', 'AGNIDAITYA: IMMUNE']),
    dict(key='2', name='VARUNA', col='#4aa8ff', col2='#9bd4ff', cost=14, lines=['SLOWS FOR 5 SEC', 'AREA BLAST', 'AGNIDAITYA: DOUBLE']),
    dict(key='3', name='VAYU', col='#bfffe0', col2='#7be8b8', cost=18, lines=['HURLS THEM BACK', 'STUNS FOR 0.8 SEC', 'MARICHA: WEAK']),
    dict(key='4', name='NAGA', col='#5cff7a', col2='#b6ff8a', cost=24, lines=['POISON FOR 6 SEC', 'MARICHA TAKES ×1.2', 'TATAKA: IMMUNE']),
    dict(key='5', name='BRAHMA', col='#ffd24a', col2='#fff0b0', cost=70, lines=['HARDEST KNOCKBACK', 'STUNS FOR 0.8 SEC', 'MEGHNAD: ×0.8']),
]
def scene_agni(c):
    fl = "M 0 0 C -52 -4 -58 -62 -20 -104 C -18 -80 -4 -74 2 -96 C 8 -120 -2 -140 -6 -154 C 40 -126 62 -60 40 -24 C 30 -8 14 0 0 0 Z"
    def layer(sc, col, dur, b): return (f'<g transform="scale({sc})"><animateTransform attributeName="transform" type="scale" values="{sc} {sc};{sc*1.06:.3f} {sc*1.14:.3f};{sc*.96:.3f} {sc*.94:.3f};{sc} {sc}" dur="{dur}s" begin="-{b}s" repeatCount="indefinite"/><path d="{fl}" fill="{col}"/></g>')
    s = f'<circle cx="116" cy="120" r="96" fill="url(#ag)"><animate attributeName="opacity" values=".6;1;.65" dur="1.2s" repeatCount="indefinite"/></circle>'
    s += '<g transform="translate(116 192)"><g><animateTransform attributeName="transform" type="skewX" values="0;4;-3;2;0" dur="1.7s" repeatCount="indefinite"/>' + layer(1, '#ff4a12', .9, 0) + layer(.7, '#ff9a2a', .7, .2) + layer(.4, '#fff0a0', .55, .4) + '</g></g>'
    for i in range(10):
        x = 116 + (i - 5) * 9; d = 1.6 + (i % 4) * .4
        s += f'<circle cx="{x}" cy="150" r="{2+(i%3)}" fill="#ffd24a" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="{d}s" begin="{i*.27:.2f}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;{(i%5-2)*10} -110" dur="{d}s" begin="{i*.27:.2f}s" repeatCount="indefinite"/></circle>'
    s += '<rect x="44" y="196" width="144" height="6" rx="3" fill="#1a0a04"/>'
    return s, rad_grad('ag', [(0, '#ff7a1a', .55), (1, '#ff7a1a', 0)])
def scene_varuna(c):
    wave = lambda y, a, col, sp, ph: (f'<path d="M -232 {y} q 29 {-a} 58 0 t 58 0 t 58 0 t 58 0 t 58 0 t 58 0 t 58 0 t 58 0 t 58 0 t 58 0 V 210 H -232 Z" fill="{col}">'
                                      f'<animateTransform attributeName="transform" type="translate" values="{ph} 0;{ph-116} 0" dur="{sp}s" repeatCount="indefinite"/></path>')
    s = '<circle cx="116" cy="108" r="86" fill="#0b2744"/><g clip-path="url(#vc)">' + wave(96, 26, '#2f86d6', 3.4, 0) + wave(112, 20, '#4aa8ff', 2.6, -40) + wave(130, 16, '#8fd0ff', 2.0, -80)
    for i in range(7):
        x = 60 + i * 20; d = 2.4 + (i % 3) * .5
        s += f'<circle cx="{x}" cy="190" r="{2+(i%3)}" fill="#d6f0ff" opacity="0"><animate attributeName="opacity" values="0;.9;0" dur="{d}s" begin="{i*.4:.1f}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;0 -80" dur="{d}s" begin="{i*.4:.1f}s" repeatCount="indefinite"/></circle>'
    s += '</g><circle cx="116" cy="108" r="86" fill="none" stroke="#9bd4ff" stroke-width="3"/>'
    for i, x in enumerate((88, 118, 146)):
        s += (f'<path d="M 0 -14 C 8 -2 8 6 0 8 C -8 6 -8 -2 0 -14 Z" fill="#bfe6ff" opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.8;1" dur="2.1s" begin="{i*.7:.1f}s" repeatCount="indefinite"/>'
              f'<animateTransform attributeName="transform" type="translate" values="{x} 8;{x} 96" dur="2.1s" begin="{i*.7:.1f}s" repeatCount="indefinite"/></path>')
        s += f'<ellipse cx="{x}" cy="100" rx="2" ry="1" fill="none" stroke="#e6f6ff" stroke-width="2" opacity="0"><animate attributeName="rx" values="2;26" dur="2.1s" begin="{i*.7+1.45:.2f}s" repeatCount="indefinite"/><animate attributeName="ry" values="1;7" dur="2.1s" begin="{i*.7+1.45:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.9;0" keyTimes="0;.1;1" dur="2.1s" begin="{i*.7+1.45:.2f}s" repeatCount="indefinite"/></ellipse>'
    return s, '<clipPath id="vc"><circle cx="116" cy="108" r="86"/></clipPath>'
def scene_vayu(c):
    gust = [(52, 22, 150, 28, 3.0), (92, 40, 190, 36, 2.4), (132, 28, 170, 30, 2.8), (170, 52, 150, 24, 3.4)]
    s = ''
    for i, (y, x0, x1, cu, sp) in enumerate(gust):
        d = f'M {x0} {y} H {x1} C {x1+34} {y} {x1+34} {y-cu} {x1+4} {y-cu+4} C {x1-14} {y-cu+8} {x1-12} {y-8} {x1+4} {y-8}'
        col = '#d8ffe8' if i % 2 == 0 else '#7be8b8'
        s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{5-i%2}" stroke-linecap="round" stroke-dasharray="70 300"><animate attributeName="stroke-dashoffset" values="0;-370" dur="{sp}s" repeatCount="indefinite"/></path>'
        s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.5" opacity=".25" stroke-linecap="round"/>'
    for i in range(7):
        pth = f'M 20 {40+i*22} C 90 {10+i*22} 150 {70+i*14} 215 {30+i*20}'
        s += f'<ellipse rx="6" ry="2.6" fill="#8fe8a8"><animateMotion dur="{2.4+i*.3:.1f}s" begin="-{i*.5:.1f}s" repeatCount="indefinite" path="{pth}" rotate="auto"/></ellipse>'
    return s, ''
def scene_naga(c):
    s = '<circle cx="116" cy="112" r="88" fill="url(#ng)"><animate attributeName="opacity" values=".5;.9;.5" dur="3s" repeatCount="indefinite"/></circle>'
    snake = ('<g transform="translate(116 190)"><g><animateTransform attributeName="transform" type="rotate" values="-5 0 0;5 0 0;-5 0 0" dur="3.4s" repeatCount="indefinite"/>'
             '<ellipse cx="0" cy="-6" rx="62" ry="15" fill="#1d6b2c"/><ellipse cx="0" cy="-26" rx="50" ry="14" fill="#25873a"/><ellipse cx="0" cy="-44" rx="38" ry="13" fill="#2fa04a"/>'
             '<path d="M -16 -140 C -42 -132 -56 -104 -44 -84 C -34 -66 -16 -62 -11 -46 L 11 -46 C 16 -62 34 -66 44 -84 C 56 -104 42 -132 16 -140 Z" fill="#2fa04a"/>'
             '<path d="M -14 -126 C -30 -116 -32 -98 -22 -88 M 14 -126 C 30 -116 32 -98 22 -88" fill="none" stroke="#b6ff8a" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
             '<ellipse cx="0" cy="-146" rx="19" ry="14" fill="#34b052"/>'
             '<ellipse cx="-8" cy="-149" rx="3.4" ry="4.6" fill="#ffe94a"><animate attributeName="opacity" values="1;.4;1" dur="1.8s" repeatCount="indefinite"/></ellipse><ellipse cx="8" cy="-149" rx="3.4" ry="4.6" fill="#ffe94a"><animate attributeName="opacity" values="1;.4;1" dur="1.8s" repeatCount="indefinite"/></ellipse>'
             '<path d="M 0 -134 L 0 -122 L -6 -114 M 0 -122 L 6 -114" fill="none" stroke="#ff4a5a" stroke-width="2.4" stroke-linecap="round"><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.1;.3;.4;1" dur="2s" repeatCount="indefinite"/></path></g></g>')
    s += snake
    for i in range(5):
        x = 50 + i * 33
        s += f'<circle cx="{x}" cy="190" r="{3+i%2*2}" fill="#7bff8a" opacity="0"><animate attributeName="opacity" values="0;.8;0" dur="3s" begin="{i*.55:.2f}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;{(i-2)*6} -150" dur="3s" begin="{i*.55:.2f}s" repeatCount="indefinite"/></circle>'
    return s, rad_grad('ng', [(0, '#3dff6a', .4), (1, '#3dff6a', 0)])
def scene_brahma(c):
    cx, cy = 116, 108
    rays = ''.join(f'<path d="M {cx-6} {cy-52} L {cx} {cy-(98 if i%2==0 else 82)} L {cx+6} {cy-52} Z" transform="rotate({i*15} {cx} {cy})" fill="#ffd24a" opacity="{.9 if i%2==0 else .6}"/>' for i in range(24))
    s = f'<circle cx="{cx}" cy="{cy}" r="100" fill="url(#bg1)"><animate attributeName="opacity" values=".6;1;.6" dur="2.4s" repeatCount="indefinite"/></circle>'
    s += f'<g>{rays}<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="24s" repeatCount="indefinite"/></g>'
    s += f'<circle cx="{cx}" cy="{cy}" r="52" fill="url(#bg2)"/><circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="#fff0b0" stroke-width="2"/>'
    om, _ = TIRO.path('ॐ', 66, cx, cy + 22, 'middle'); s += f'<path d="{om}" fill="#5a2a04"/>'
    for i in range(3):
        s += f'<circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="#fff0b0" stroke-width="3" opacity="0"><animate attributeName="r" values="52;108" dur="3s" begin="{i}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="3s" begin="{i}s" repeatCount="indefinite"/></circle>'
    return s, rad_grad('bg1', [(0, '#ffd24a', .5), (1, '#ffd24a', 0)]) + rad_grad('bg2', [(0, '#fffbe0', 1), (.6, '#ffe08a', 1), (1, '#ffb347', 1)])
SCENES = [scene_agni, scene_varuna, scene_vayu, scene_naga, scene_brahma]

def astras():
    W, H, CW, GAP = 1280, 500, 244, 12
    defs = [PANEL_GRAD, GLOW('glow', 3)]
    LS = min(fit(CIN6, ln, CW - 26, 21, 1) for a in ASTRAS for ln in a['lines'])
    body = []
    for i, (a, sc) in enumerate(zip(ASTRAS, SCENES)):
        x = 6 + i * (CW + GAP)
        scene, extra = sc(a); defs.append(extra)
        defs.append(lin_grad(f'cg{i}', [(0, a['col'], None), (1, a['col2'], None)], 0, 0, 1, 1))
        g = [f'<rect x="1.5" y="1.5" width="{CW-3}" height="{H-3-4}" rx="20" fill="url(#panel)" stroke="url(#cg{i})" stroke-width="2.5"/>',
             f'<g transform="translate(6 14)">{scene}</g>']
        g.append(f'<circle cx="30" cy="32" r="19" fill="#0b0f14" stroke="url(#cg{i})" stroke-width="2.5"/>')
        k, _ = txt(CDEC, a['key'], 26, 30, 41, 'middle', a['col2']); g.append(k)
        nm, _ = txt(CDEC, a['name'], 34, CW / 2, 268, 'middle', f'url(#cg{i})', tracking=4, maxw=CW - 30); g.append(nm)
        # energy bar
        g.append(f'<rect x="21" y="290" width="190" height="10" rx="5" fill="#241a10"/><rect x="21" y="290" width="{num(190*a["cost"]/100)}" height="10" rx="5" fill="url(#cg{i})">'
                 f'<animate attributeName="opacity" values=".7;1;.7" dur="2.4s" repeatCount="indefinite"/></rect>')
        et, _ = txt(CIN6, f'ENERGY {a["cost"]} / 100', 20, CW / 2, 330, 'middle', '#d7b274', tracking=2, maxw=CW - 30); g.append(et)
        g.append(f'<rect x="30" y="344" width="{CW-60}" height="1.5" fill="{a["col"]}" opacity=".4"/>')
        for j, ln in enumerate(a['lines']):
            t, _ = txt(CIN6, ln, LS, CW / 2, 382 + j * 40, 'middle', CREAM if j < 2 else a['col2'], tracking=1)
            g.append(t)
        body.append(f'<g transform="translate({x} 0)">{"".join(g)}</g>')
    open(OUT + 'astras.svg', 'w', encoding='utf-8').write(svg(W, H, "\n".join(body), "\n".join(defs), 'The five astras: Agni burns, Varuna slows, Vayu hurls enemies back, Naga poisons, Brahma delivers the hardest knockback. Energy costs 12, 14, 18, 24 and 70.', 'Five animated cards, one per astra'))

if __name__ == '__main__':
    tagline(); divider(); footer(); astras()
    import os
    for f in ('tagline', 'divider', 'footer', 'astras'): print(f, os.path.getsize(OUT + f + '.svg'))
