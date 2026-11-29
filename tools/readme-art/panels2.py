from common import *

COLS = [('NORMAL', '#d8c090'), ('AGNI', '#ff6a1a'), ('VARUNA', '#4aa8ff'), ('VAYU', '#bfffe0'), ('NAGA', '#5cff7a'), ('BRAHMA', '#ffd24a')]

# =============== effectiveness matrix ===============
def matrix():
    W, H = 1280, 790
    ORDER = [0, 1, 2, 3, 5, 7, 6, 4]
    SUB = {0: 'WAVE 1+ · HP {h}', 1: 'WAVE 2+ · HP {h} + 60 SHIELD', 2: 'WAVE 3+ · HP {h}', 3: 'WAVE 4+ · HP {h}',
           5: 'WAVE 5+ · HP {h} · FASTEST', 7: 'WAVE 6+ · HP {h} · REGENERATES', 6: 'WAVE 7+ · HP {h}', 4: 'BOSS · EVERY 5TH WAVE · HP {h}'}
    defs = [PANEL_GRAD,
            lin_grad('wk', [(0, '#5a3708', None), (1, '#a86b10', None)], 0, 0, 1, 1),
            lin_grad('beam', [(0, GOLD2, 0), (.5, GOLD2, .22), (1, GOLD2, 0)], 0, 0, 0, 1),
            lin_grad('gold', [(0, '#ff7a1a', None), (.5, '#ffe08a', None), (1, '#ff7a1a', None)], 0, 0, 1, 0)]
    body = [f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="26" fill="url(#panel)" stroke="{BRONZE}" stroke-opacity=".6" stroke-width="3"/>']
    t, _ = txt(CDEC, 'WHICH ASTRA BREAKS WHICH ASURA', 40, W / 2, 70, 'middle', 'url(#gold)', tracking=5); body.append(t)
    t, _ = txt(CIN6, 'DAMAGE MULTIPLIERS, READ STRAIGHT FROM THE GAME’S OWN TABLE', 21, W / 2, 108, 'middle', '#d7b274', tracking=2); body.append(t)
    X0, PITCH, CWID, CH, Y0, RP = 470, 128, 118, 54, 196, 66
    for j, (nm, col) in enumerate(COLS):
        cx = X0 + j * PITCH + CWID / 2
        t, _ = txt(CIN6, nm, 22, cx, 170, 'middle', col, tracking=2); body.append(t)
        body.append(f'<rect x="{num(cx-30)}" y="178" width="60" height="3" rx="1.5" fill="{col}" opacity=".8"/>')
    cell_i = 0
    for r, k in enumerate(ORDER):
        y = Y0 + r * RP
        boss = (k == 4)
        body.append(f'<rect x="26" y="{y-4}" width="{W-52}" height="{CH+8}" rx="14" fill="{"#1a1208" if boss else "#0e0b08"}" opacity="{.95 if boss else (.9 if r%2==0 else .5)}"/>')
        if boss: body.append(f'<rect x="26" y="{y-4}" width="6" height="{CH+8}" rx="3" fill="{GOLD}"/>')
        t, _ = txt(CDEC, AN[k].upper(), 28, 50, y + 26, 'start', GOLD2 if boss else CREAM, tracking=2); body.append(t)
        t, _ = txt(CIN6, SUB[k].format(h=D[k][2]), 18, 50, y + 48, 'start', '#b79a62', tracking=1); body.append(t)
        for j, v in enumerate(RS[k]):
            x = X0 + j * PITCH; cell_i += 1
            if v == 0:
                body.append(f'<rect x="{x}" y="{y}" width="{CWID}" height="{CH}" rx="10" fill="#2a0a0a" stroke="#ff3b2a" stroke-width="2"><animate attributeName="stroke-opacity" values="1;.35;1" dur="{num(1.4+(cell_i%3)*.3)}s" repeatCount="indefinite"/></rect>')
                body.append(f'<path d="M {x+10} {y+CH-8} L {x+CWID-10} {y+8}" stroke="#ff3b2a" stroke-width="1.5" opacity=".35"/>')
                t, _ = txt(CIN6, 'IMMUNE', 22, x + CWID / 2, y + 34, 'middle', '#ff6a5a', tracking=2); body.append(t)
            elif v < 1:
                a = v
                fill = '#%02x%02x%02x' % (int(16 + a * 20), int(22 + a * 28), int(29 + a * 40))
                body.append(f'<rect x="{x}" y="{y}" width="{CWID}" height="{CH}" rx="10" fill="{fill}" stroke="#3a5470" stroke-width="1.5"/>')
                t, _ = txt(CIN6, f'×{v:g}', 26, x + CWID / 2, y + 33, 'middle', '#8fb4d8', tracking=1); body.append(t)
                body.append(f'<rect x="{x+12}" y="{y+CH-9}" width="{num((CWID-24)*v/1.5)}" height="4" rx="2" fill="#6f9ccc"/>')
            elif v == 1:
                body.append(f'<rect x="{x}" y="{y}" width="{CWID}" height="{CH}" rx="10" fill="#17140f" stroke="#3a3020" stroke-width="1.5"/>')
                t, _ = txt(CIN6, '×1', 26, x + CWID / 2, y + 33, 'middle', '#7a6a4a', tracking=1); body.append(t)
                body.append(f'<rect x="{x+12}" y="{y+CH-9}" width="{num((CWID-24)/1.5)}" height="4" rx="2" fill="#6a5a3a"/>')
            else:
                body.append(f'<rect x="{x}" y="{y}" width="{CWID}" height="{CH}" rx="10" fill="url(#wk)" stroke="#ffd24a" stroke-width="2.5"/>')
                body.append(f'<rect x="{x}" y="{y}" width="{CWID}" height="{CH}" rx="10" fill="#ffd24a" opacity="0"><animate attributeName="opacity" values="0;.3;0" dur="2s" begin="{num((cell_i%7)*.3)}s" repeatCount="indefinite"/></rect>')
                t, _ = txt(CIN6, f'×{v:g}', 28, x + CWID / 2, y + 34, 'middle', '#fff0b0', tracking=1); body.append(t)
                body.append(f'<rect x="{x+12}" y="{y+CH-9}" width="{num((CWID-24)*min(v,1.5)/1.5)}" height="4" rx="2" fill="#ffd24a"/>')
    # scan beam
    body.append(f'<rect x="26" y="{Y0-20}" width="{W-52}" height="46" fill="url(#beam)" opacity="0">'
                + anim('y', [(0, Y0 - 24), (1, Y0 - 24), (6, Y0 + 8 * RP - 30, 'io'), (8, Y0 + 8 * RP - 30)], 8)
                + anim('opacity', [(0, 0), (1, 0), (1.4, 1), (5.6, 1), (6, 0), (8, 0)], 8) + '</rect>')
    # legend
    ly = 752
    items = [('#ff3b2a', 'IMMUNE ×0'), ('#6f9ccc', 'RESISTS BELOW ×1'), ('#6a5a3a', 'NORMAL ×1'), ('#ffd24a', 'WEAK ABOVE ×1')]
    x = 150
    for col, label in items:
        body.append(f'<rect x="{x}" y="{ly-16}" width="22" height="22" rx="6" fill="{col}"/>')
        t, w = txt(CIN6, label, 20, x + 34, ly, 'start', CREAM, tracking=1.5); body.append(t)
        x += 34 + w + 52
    open(OUT + 'matrix.svg', 'w', encoding='utf-8').write(svg(W, H, "\n".join(body), "\n".join(defs),
        'Astra effectiveness matrix. Agnidaitya is immune to Agni and takes double from Varuna; Tataka is immune to Naga; Maricha takes 1.5 times from Vayu; Mayavi 1.4 times from Vayu; Meghnad and Kumbhakarna resist nearly everything.',
        'Rows are asuras in order of arrival; columns are the normal arrow and the five astras.'))

# =============== wave player ===============
def waves():
    W, H, N, STEP = 1280, 690, 15, 1.2
    DUR = N * STEP
    X0, PITCH, BW, BASE, UNIT = 120, 74, 52, 506, 22
    MODS = [None, ('FRENZIED', '#ff7a1a', '×1.3 SPEED'), ('IRONBOUND', '#7aa2c8', '×1.4 HEALTH'), ('FURIOUS', '#e0443a', '×1.3 DAMAGE')]
    defs = [PANEL_GRAD, lin_grad('shine', [(0, '#fff', .35), (1, '#fff', 0)]), lin_grad('bossg', [(0, '#fff0b0', None), (1, '#c8801a', None)]),
            lin_grad('gold', [(0, '#ff7a1a', None), (.5, '#ffe08a', None), (1, '#ff7a1a', None)], 0, 0, 1, 0), GLOW('glow', 3)]
    body = [f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="26" fill="url(#panel)" stroke="{BRONZE}" stroke-opacity=".6" stroke-width="3"/>']
    # gridlines
    for k, lab in [(5, '5'), (10, '10'), (14, '14 CAP')]:
        y = BASE - k * UNIT
        body.append(f'<line x1="{X0-20}" y1="{y}" x2="{W-50}" y2="{y}" stroke="#4a3818" stroke-width="1.5" stroke-dasharray="4 8"/>')
        t, _ = txt(CIN6, lab, 18, X0 - 30, y + 6, 'end', '#8a7448'); body.append(t)
    body.append(f'<rect x="{X0-20}" y="{BASE}" width="{W-50-X0+20}" height="2" fill="{GOLD}" opacity=".6"/>')
    info = []
    for w in range(1, N + 1):
        boss = (w % 5 == 0)
        n = min(14, 2 + 2 * w) - (4 if boss else 0)
        mod = MODS[1 + w % 3] if w > 1 else None
        hi = min(w - 1, 6); newest = AN[UL[hi]].upper()
        x = X0 + (w - 1) * PITCH
        col = mod[1] if mod else '#c8b070'
        h = n * UNIT
        body.append(f'<rect x="{x}" y="{BASE-h}" width="{BW}" height="{h}" rx="6" fill="{col}"/><rect x="{x}" y="{BASE-h}" width="{BW}" height="{h}" rx="6" fill="url(#shine)"/>')
        top = BASE - h
        if boss:
            bh = 38
            body.append(f'<rect x="{x-3}" y="{top-bh-3}" width="{BW+6}" height="{bh}" rx="8" fill="url(#bossg)" stroke="#fff0b0" stroke-width="2"/>')
            fl = f'<g transform="translate({x+BW/2} {top-bh-8})"><g><animateTransform attributeName="transform" type="scale" values="1 1;.88 1.18;1.06 .92;1 1" dur="1s" begin="-{num(w*.13)}s" repeatCount="indefinite"/><path d="M 0 0 C -10 -4 -12 -18 0 -34 C 12 -18 10 -4 0 0 Z" fill="#ff6a1a"/><path d="M 0 -1 C -5 -4 -6 -12 0 -22 C 6 -12 5 -4 0 -1 Z" fill="#ffd24a"/></g></g>'
            body.append(fl)
            body.append(f'<g transform="translate({x+BW/2} {top-bh/2-3})"><path d="M 0 11 C -13 5 -13 -9 0 -15 C 13 -9 13 5 0 11 Z" fill="#1c7a30"><animate attributeName="fill" values="#1c7a30;#5cff7a;#1c7a30" dur="2s" repeatCount="indefinite"/></path><path d="M 0 11 L 0 -11" stroke="#052a0c" stroke-width="1.6"/></g>')
            t, _ = txt(CIN6, f'{n}+1', 20, x + BW / 2, top - bh - 50, 'middle', CREAM, tracking=1); body.append(t)
        if not boss:
            lbl = str(n); ly_ = top - 8
            t, _ = txt(CIN6, lbl, 20, x + BW / 2, ly_, 'middle', CREAM, tracking=1); body.append(t)
        t, _ = txt(CIN6, str(w), 22, x + BW / 2, BASE + 32, 'middle', GOLD2 if boss else CREAM, tracking=1); body.append(t)
        body.append(f'<circle cx="{x+BW/2}" cy="{BASE+54}" r="7" fill="{col if mod else "none"}" stroke="{col}" stroke-width="2"/>')
        # readout group
        dots = ''
        total = n + (1 if boss else 0)
        for i in range(n):
            dx = 1196 - i * 25
            dots += f'<circle cx="{dx}" cy="92" r="8" fill="{col}"/>'
        if boss: dots += f'<circle cx="{1196-n*25}" cy="92" r="13" fill="url(#bossg)" stroke="#fff0b0" stroke-width="2"/>'
        head, _ = txt(CDEC, f'WAVE {w}', 46, 70, 92, 'start', 'url(#gold)', tracking=3)
        det = f'{n} ASURAS' + (' + MEGHNAD' if boss else '') + (f' · {mod[0]}' if mod else ' · NO MODIFIER') + f' · NEWEST: {newest}' + (' · +1 SANJEEVANI' if boss else '')
        dt, _ = txt(CIN6, det, 21, 70, 134, 'start', CREAM, tracking=1.5, maxw=1060)
        s0, s1 = (w - 1) * STEP, w * STEP
        fr = [(0, 0)]
        if s0 > 0: fr += [(s0 - .001, 0, 'lin')]
        fr += [(s0, 1, 'lin'), (s1 - .001, 1, 'lin'), (s1, 0, 'lin'), (DUR, 0, 'lin')] if s1 < DUR else [(s0, 1, 'lin'), (DUR, 1, 'lin')]
        if s0 == 0: fr = [(0, 1, 'lin'), (s1 - .001, 1, 'lin'), (s1, 0, 'lin'), (DUR, 0, 'lin')]
        info.append(f'<g opacity="{1 if w == 1 else 0}">{anim("opacity", fr, DUR)}{head}{dt}{dots}</g>')
    body.append(f'<rect x="40" y="30" width="{W-80}" height="130" rx="18" fill="#0d0a06" stroke="{GOLD}" stroke-opacity=".45" stroke-width="2"/>')
    body.append("".join(info))
    # playhead
    xs = ";".join(str(X0 + i * PITCH - 9) for i in range(N)); kt = ";".join(f"{i/N:.4f}" for i in range(N))
    body.append(f'<rect x="{X0-9}" y="176" width="{BW+18}" height="{BASE-176+68}" rx="12" fill="{GOLD2}" fill-opacity=".10" stroke="{GOLD2}" stroke-opacity=".75" stroke-width="2">'
                f'<animate attributeName="x" calcMode="discrete" values="{xs}" keyTimes="{kt}" dur="{DUR}s" repeatCount="indefinite"/></rect>')
    # legend (two centred rows)
    def meas(label): return CIN6.path(label, 20, 0, 0, 'start', 1.5)[1]
    row1 = [(m[1], f'{m[0]}  {m[2]}') for m in MODS[1:]]
    tot = sum(28 + meas(l) + 46 for _, l in row1) - 46; x = (W - tot) / 2; ly = 624
    for col, label in row1:
        body.append(f'<circle cx="{num(x+9)}" cy="{ly-7}" r="8" fill="{col}"/>')
        t, w = txt(CIN6, label, 20, x + 28, ly, 'start', CREAM, tracking=1.5); body.append(t); x += 28 + w + 46
    l2a, l2b = 'BOSS BLOCK: MEGHNAD, EVERY 5TH WAVE', 'LEAF: SANJEEVANI +1 (MAX 2)'
    tot = 32 + meas(l2a) + 56 + 32 + meas(l2b); x = (W - tot) / 2; ly = 662
    body.append(f'<rect x="{num(x)}" y="{ly-20}" width="20" height="22" rx="5" fill="url(#bossg)"/>')
    t, w = txt(CIN6, l2a, 20, x + 32, ly, 'start', CREAM, tracking=1.5); body.append(t); x += 32 + w + 56
    body.append(f'<path d="M {num(x+10)} {ly+2} C {num(x-4)} {ly-4} {num(x-4)} {ly-20} {num(x+10)} {ly-26} C {num(x+24)} {ly-20} {num(x+24)} {ly-4} {num(x+10)} {ly+2} Z" fill="#5cff7a"/>')
    t, w = txt(CIN6, l2b, 20, x + 36, ly, 'start', CREAM, tracking=1.5); body.append(t)
    open(OUT + 'waves.svg', 'w', encoding='utf-8').write(svg(W, H, "\n".join(body), "\n".join(defs),
        'Wave chart, waves 1 to 15. Asura count is two plus two per wave, capped at fourteen, minus four on boss waves where Meghnad also appears. Modifiers cycle Frenzied, Ironbound, Furious.',
        'A playhead steps through each wave and the readout shows count, modifier and the newest asura type.'))

if __name__ == '__main__':
    matrix(); waves()
    import os
    for f in ('matrix', 'waves'): print(f, os.path.getsize(OUT + f + '.svg'))
