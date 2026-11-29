import io, math, random, re
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

from paths import FONT_DIR as FD

def num(v):
    s = f"{v:.1f}"
    if s.endswith('.0'): s = s[:-2]
    return s

class Font:
    def __init__(self, path, wght=None):
        tt = TTFont(path)
        if wght is not None:
            from fontTools.varLib import instancer
            tt = instancer.instantiateVariableFont(tt, {"wght": wght})
        buf = io.BytesIO(); tt.save(buf); data = buf.getvalue()
        self.tt = TTFont(io.BytesIO(data))
        self.gs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.upem = self.tt['head'].unitsPerEm
        self.hbfont = hb.Font(hb.Face(data))

    def path(self, text, size, x=0, y=0, anchor='start', tracking=0):
        b = hb.Buffer(); b.add_str(text); b.guess_segment_properties()
        hb.shape(self.hbfont, b, {"kern": True, "liga": True})
        infos, poss = b.glyph_infos, b.glyph_positions
        s = size / self.upem
        w = sum(p.x_advance for p in poss) * s + tracking * (len(infos) - 1)
        ox = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
        pen_x = 0.0; parts = []
        for inf, pos in zip(infos, poss):
            name = self.order[inf.codepoint]
            sp = SVGPathPen(self.gs, ntos=num)
            tp = TransformPen(sp, (s, 0, 0, -s, ox + pen_x + pos.x_offset * s, y - pos.y_offset * s))
            self.gs[name].draw(tp)
            c = sp.getCommands()
            if c: parts.append(c)
            pen_x += pos.x_advance * s + tracking
        return " ".join(parts), w

class Reg:
    def __init__(self): self.d = {}; self.n = 0
    def get(self, font, name):
        key = (id(font), name)
        if key not in self.d:
            sp = SVGPathPen(font.gs, ntos=num); font.gs[name].draw(sp)
            self.n += 1; self.d[key] = (f"g{self.n}", sp.getCommands())
        return self.d[key][0]
    def defs(self): return "".join(f'<path id="{i}" d="{d}"/>' for i, d in self.d.values() if d)
    def clear(self): self.d = {}; self.n = 0
REG = Reg()

def _use_g(self, text, size, x=0, y=0, anchor='start', tracking=0, fill='#fff', extra=''):
    b = hb.Buffer(); b.add_str(text); b.guess_segment_properties()
    hb.shape(self.hbfont, b, {"kern": True, "liga": True})
    infos, poss = b.glyph_infos, b.glyph_positions
    s = size / self.upem
    w = sum(p.x_advance for p in poss) * s + tracking * (len(infos) - 1)
    ox = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    pen_x = 0.0; parts = []
    for inf, pos in zip(infos, poss):
        name = self.order[inf.codepoint]
        gid = REG.get(self, name)
        if REG.d[(id(self), name)][1]:
            parts.append(f'<use href="#{gid}" transform="translate({num(ox+pen_x+pos.x_offset*s)} {num(y-pos.y_offset*s)}) scale({s:.5f} {-s:.5f})"/>')
        pen_x += pos.x_advance * s + tracking
    return f'<g fill="{fill}" {extra}>' + "".join(parts) + '</g>', w
Font.use_g = _use_g

TIRO = Font(FD + 'tiro.ttf')
CDEC = Font(FD + 'cinzdec.ttf')
CIN6 = Font(FD + 'cinzel.ttf', wght=600)

EASE = {'lin': '0 0 1 1', 'in': '.5 0 1 .5', 'out': '0 .5 .5 1', 'io': '.45 0 .55 1', 'hold': '0 0 1 1'}

def _norm(frames, dur):
    fr = list(frames)
    if fr[0][0] > 0: fr.insert(0, (0, fr[0][1], 'lin'))
    if fr[-1][0] < dur: fr.append((dur, fr[-1][1], 'lin'))
    return fr

def anim(attr, frames, dur, kind='animate', typ=None, rep='indefinite', extra=''):
    fr = _norm(frames, dur)
    kt = ";".join(num(f[0] / dur * 1000) if False else f"{f[0]/dur:.4f}".rstrip('0').rstrip('.') or "0" for f in fr)
    vals = ";".join(str(f[1]) for f in fr)
    spl = ";".join(EASE[f[2] if len(f) > 2 else 'lin'] for f in fr[1:])
    if kind == 'animateTransform':
        return (f'<animateTransform attributeName="{attr}" type="{typ}" values="{vals}" keyTimes="{kt}" '
                f'keySplines="{spl}" calcMode="spline" dur="{dur}s" repeatCount="{rep}"{extra}/>')
    return (f'<animate attributeName="{attr}" values="{vals}" keyTimes="{kt}" keySplines="{spl}" '
            f'calcMode="spline" dur="{dur}s" repeatCount="{rep}"{extra}/>')

def simple(attr, values, dur, begin=0, kind='animate', typ=None):
    b = f' begin="{begin}s"' if begin else ''
    if kind == 'animateTransform':
        return f'<animateTransform attributeName="{attr}" type="{typ}" values="{values}" dur="{dur}s" repeatCount="indefinite"{b}/>'
    return f'<animate attributeName="{attr}" values="{values}" dur="{dur}s" repeatCount="indefinite"{b}/>'

def svg(w, h, body, defs='', label='', desc=''):
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">\n'
           f'<title>{label}</title><desc>{desc}</desc>\n<defs>\n{defs}\n{REG.defs()}\n</defs>\n{body}\n</svg>\n')
    REG.clear()
    return out

def lin_grad(id, stops, x1=0, y1=0, x2=0, y2=1, units=None):
    u = f' gradientUnits="{units}"' if units else ''
    st = "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else '') + '/>' for o, c, a in stops)
    return f'<linearGradient id="{id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{st}</linearGradient>'

def rad_grad(id, stops, cx=.5, cy=.5, r=.5):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else '') + '/>' for o, c, a in stops)
    return f'<radialGradient id="{id}" cx="{cx}" cy="{cy}" r="{r}">{st}</radialGradient>'

GLOW = lambda id, sd: f'<filter id="{id}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
BLUR = lambda id, sd: f'<filter id="{id}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}"/></filter>'

GOLD = "#ffc23a"; GOLD2 = "#ffe08a"; CREAM = "#ffe9b8"; EMBER = "#ff7a1a"; BRONZE = "#a8711f"
