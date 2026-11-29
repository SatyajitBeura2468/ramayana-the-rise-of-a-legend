from common import *

def controls():
    W, H = 1280, 590
    STEP = 1.7
    steps = [
        (['W', 'S'], 'WALK', ['W forward, S back']),
        (['A', 'D'], 'TURN RAMA', ['A and D turn him,', 'the camera follows']),
        (['SPACE'], 'JUMP', ['Space leaps']),
        (['SHIFT'], 'RUN', ['Hold Shift to sprint']),
        (['Q'], 'AIM', ['Q toggles aim', 'with lock-on assist']),
        (['E'], 'SINGLE SHOT', ['Hold E to draw the bow,', 'release to fire']),
        (['F'], 'RAPID SHOTS', ['Hold F for', 'continuous fire']),
        (['X'], 'RAKSHA SHIELD', ['X costs 25 energy,', 'lasts 1.4 s, recharges in 6 s']),
        (['0'], 'NORMAL ARROW', ['0 costs no energy']),
        (['1', '2', '3', '4', '5'], 'THE ASTRAS', ['1 Agni · 2 Varuna · 3 Vayu', '4 Naga · 5 Brahma']),
        (['R'], 'RISE AGAIN', ['R after a fall', 'restarts the run']),
        (['V'], 'SETTINGS', ['V opens the panel:', 'mouse sensitivity, shadows']),
        (['MOUSE'], 'LOOK AROUND', ['The mouse is an optional', 'extra camera look']),
    ]
    N = len(steps); DUR = round(N * STEP, 2)
    defs = [PANEL_GRAD, lin_grad('gold', [(0, '#ff7a1a', None), (.5, '#ffe08a', None), (1, '#ff7a1a', None)], 0, 0, 1, 0),
            lin_grad('keyg', [(0, '#ffe08a', None), (1, '#ff9a2a', None)]), GLOW('glow', 5)]
    body = [f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="26" fill="url(#panel)" stroke="{BRONZE}" stroke-opacity=".6" stroke-width="3"/>']
    U = 88; KW = 80; KH = 76
    keys = {}  # label -> (x, y, w)
    row0 = ['0', '1', '2', '3', '4', '5']
    for i, k in enumerate(row0): keys[k] = (50 + i * U, 40, KW)
    for i, k in enumerate(['Q', 'W', 'E', 'R']): keys[k] = (94 + i * U, 136, KW)
    for i, k in enumerate(['A', 'S', 'D', 'F']): keys[k] = (116 + i * U, 232, KW)
    keys['SHIFT'] = (50, 328, 150)
    keys['X'] = (208, 328, KW); keys['V'] = (384, 328, KW)
    keys['SPACE'] = (140, 424, 430)
    # dim ghost keys for realism
    for gx in [296]:
        body.append(f'<rect x="{gx}" y="328" width="{KW}" height="{KH}" rx="12" fill="#0f0c08" stroke="#2a2012" stroke-width="2"/>')
    # which key lights in which step
    press = {}
    for i, (ks, *_r) in enumerate(steps):
        for k in ks: press.setdefault(k, []).append(i)
    for k, (x, y, w) in keys.items():
        if k == 'MOUSE': continue
        lab = k
        size = 30 if len(k) == 1 else 22
        cream, _ = txt(CIN6, lab, size, x + w / 2, y + 48, 'middle', CREAM, tracking=1)
        dark, _ = txt(CIN6, lab, size, x + w / 2, y + 48, 'middle', '#2a1604', tracking=1)
        fr_o = [(0, 0)]; fr_c = [(0, 1)]; fr_t = [(0, '0 0')]
        for i in press.get(k, []):
            s = i * STEP
            fr_o += [(max(.001, s + .05 - .001), 0, 'lin'), (s + .15, 1, 'out'), (s + STEP - .25, 1, 'lin'), (s + STEP - .1, 0, 'io')]
            fr_c += [(max(.001, s + .05 - .001), 1, 'lin'), (s + .15, 0, 'out'), (s + STEP - .25, 0, 'lin'), (s + STEP - .1, 1, 'io')]
            fr_t += [(max(.001, s + .05 - .001), '0 0', 'lin'), (s + .15, '0 5', 'out'), (s + STEP - .25, '0 5', 'lin'), (s + STEP - .1, '0 0', 'io')]
        g = (f'<g>{anim("transform", fr_t, DUR, "animateTransform", "translate")}'
             f'<rect x="{x}" y="{y+6}" width="{w}" height="{KH}" rx="12" fill="#07050a"/>'
             f'<rect x="{x}" y="{y}" width="{w}" height="{KH}" rx="12" fill="#1a150e" stroke="#5a4420" stroke-width="2"/>'
             f'<rect x="{x}" y="{y}" width="{w}" height="{KH}" rx="12" fill="url(#keyg)" opacity="0" filter="url(#glow)">{anim("opacity", fr_o, DUR)}</rect>'
             f'<g>{anim("opacity", fr_c, DUR)}{cream}</g><g opacity="0">{anim("opacity", fr_o, DUR)}{dark}</g></g>')
        body.append(g)
    PX, PY, PW, PH = 700, 40, 540, 510
    body.append(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="22" fill="#0d0a06" stroke="{GOLD}" stroke-opacity=".45" stroke-width="2"/>')
    cx = PX + PW / 2
    for i, (ks, title, desc) in enumerate(steps):
        s0, s1 = i * STEP, (i + 1) * STEP
        grp = []
        if ks == ['MOUSE']:
            grp.append(f'<g transform="translate({cx} 190)"><rect x="-52" y="-78" width="104" height="156" rx="50" fill="#1a150e" stroke="#ffc23a" stroke-width="4"/>'
                       f'<line x1="0" y1="-78" x2="0" y2="-20" stroke="#ffc23a" stroke-width="3"/><line x1="-52" y1="-20" x2="52" y2="-20" stroke="#ffc23a" stroke-width="3"/>'
                       f'<rect x="-7" y="-60" width="14" height="28" rx="7" fill="#ffe08a"><animate attributeName="opacity" values="1;.3;1" dur="1s" repeatCount="indefinite"/></rect></g>')
        else:
            n = len(ks); kw = 130 if n == 1 and len(ks[0]) == 1 else (250 if ks == ['SPACE'] else (180 if ks == ['SHIFT'] else (96 if n >= 5 else 130)))
            gap = 16; tot = n * kw + (n - 1) * gap; x = cx - tot / 2
            for k in ks:
                grp.append(f'<rect x="{num(x)}" y="116" width="{kw}" height="130" rx="20" fill="url(#keyg)" filter="url(#glow)"/>')
                size = 64 if len(k) == 1 else 38
                if n >= 5: size = 52
                t, _ = txt(CIN6, k, size, x + kw / 2, 116 + 82, 'middle', '#2a1604', tracking=2); grp.append(t)
                x += kw + gap
        t, _ = txt(CDEC, title, 40, cx, 318, 'middle', 'url(#gold)', tracking=4, maxw=PW - 60); grp.append(t)
        grp.append(f'<rect x="{cx-70}" y="336" width="140" height="2" fill="{GOLD2}" opacity=".6"/>')
        for j, ln in enumerate(desc):
            t, _ = txt(CIN6, ln, 24, cx, 380 + j * 36, 'middle', CREAM, tracking=1, maxw=PW - 50); grp.append(t)
        fr = [(0, 0)]
        if s0 > 0: fr += [(s0 - .001, 0, 'lin')]
        fr += [(s0 + .01, 1, 'lin'), (s1 - .01, 1, 'lin'), (s1, 0, 'lin'), (DUR, 0, 'lin')] if s1 < DUR else [(s0 + .01, 1, 'lin'), (DUR, 1, 'lin')]
        if s0 == 0: fr = [(0, 1, 'lin'), (s1 - .01, 1, 'lin'), (s1, 0, 'lin'), (DUR, 0, 'lin')]
        body.append(f'<g opacity="{1 if i == 0 else 0}">{anim("opacity", fr, DUR)}{"".join(grp)}</g>')
    # step dots
    for i in range(N):
        x = cx + (i - (N - 1) / 2) * 30
        fr = [(0, 0)] + ([(i * STEP - .001, 0, 'lin')] if i else []) + [(i * STEP + .01, 1, 'lin'), ((i + 1) * STEP - .01, 1, 'lin'), ((i + 1) * STEP, 0, 'lin'), (DUR, 0, 'lin')]
        if i == 0: fr = [(0, 1, 'lin'), (STEP - .01, 1, 'lin'), (STEP, 0, 'lin'), (DUR, 0, 'lin')]
        body.append(f'<circle cx="{num(x)}" cy="520" r="7" fill="#3a2a10"/><circle cx="{num(x)}" cy="520" r="7" fill="{GOLD2}" opacity="{1 if i==0 else 0}">{anim("opacity", fr, DUR)}</circle>')
    open(OUT + 'controls.svg', 'w', encoding='utf-8').write(svg(W, H, "\n".join(body), "\n".join(defs),
        'Animated keyboard showing every control: W S walk, A D turn, Space jump, Shift run, Q aim, E single shot, F rapid shots, X Raksha shield, 0 to 5 arrows and astras, R rise again, V settings, mouse look.',
        'Keys press in sequence while a panel names the action.'))

if __name__ == '__main__':
    controls()
    import os; print(os.path.getsize(OUT + 'controls.svg'))
