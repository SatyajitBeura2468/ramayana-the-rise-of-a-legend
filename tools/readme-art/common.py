import re, sys, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from paths import ROOT, OUT

_raw = ''.join(open(p, encoding='utf-8', errors='ignore').read() for p in sorted(glob.glob(os.path.join(ROOT, 'game-parts', 'part-*.txt'))))
_s = re.sub(r'[A-Za-z0-9+/=]{200,}', 'BLOB', _raw)
RS = eval(re.search(r"RS=(\[\[.*?\]\]),UL=", _s).group(1))
UL = eval(re.search(r"UL=(\[[\d,]+\])", _s).group(1))
D = eval(re.search(r"D=(\[\[0x.*?\]\]),bar=", _s).group(1))
AN = eval(re.search(r"AN=(\[.*?\]),RG=", _s).group(1))

def fit(font, text, maxw, size, tracking=0):
    while size > 14:
        d, w = font.path(text, size, 0, 0, 'start', tracking)
        if w <= maxw: break
        size -= 1
    return size

def txt(font, text, size, x, y, anchor, fill, tracking=0, maxw=None, extra=''):
    if maxw: size = fit(font, text, maxw, size, tracking)
    if fill.startswith('url('):
        d, w = font.path(text, size, x, y, anchor, tracking)
        return f'<path d="{d}" fill="{fill}" {extra}/>', w
    return font.use_g(text, size, x, y, anchor, tracking, fill, extra)

def frame(w, h, accent='#a8711f', rx=22):
    return (f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="{rx}" fill="url(#panel)" stroke="{accent}" stroke-opacity=".55" stroke-width="3"/>')

PANEL_GRAD = lin_grad('panel', [(0, '#14100c', None), (1, '#07090c', None)])

def visible_window(t0, t1, dur, fade=.2):
    fr = [(0, 0)]
    if t0 > 0: fr.append((max(0, t0 - fade), 0, 'lin'))
    fr += [(t0, 1, 'io'), (t1 - fade, 1, 'lin'), (t1, 0, 'io')] if t0 > 0 else [(.001, 1, 'io'), (t1 - fade, 1, 'lin'), (t1, 0, 'io')]
    return anim('opacity', fr, dur)
