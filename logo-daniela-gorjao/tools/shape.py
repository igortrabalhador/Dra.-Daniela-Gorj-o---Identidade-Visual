"""Operações vetoriais: traço -> contorno, booleanas (skia-pathops)."""
import pathops
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen

CAPS = {'butt': pathops.LineCap.BUTT_CAP, 'round': pathops.LineCap.ROUND_CAP, 'square': pathops.LineCap.SQUARE_CAP}
JOINS = {'miter': pathops.LineJoin.MITER_JOIN, 'round': pathops.LineJoin.ROUND_JOIN, 'bevel': pathops.LineJoin.BEVEL_JOIN}

def from_d(d):
    p = pathops.Path(); parse_path(d, p.getPen()); return p

def to_d(p, prec=3):
    sp = SVGPathPen(None, ntos=lambda v: (f"{v:.{prec}f}").rstrip('0').rstrip('.'))
    p.draw(sp); return sp.getCommands()

def stroke(d, w, cap='butt', join='round'):
    p = from_d(d); p.stroke(w, CAPS[cap], JOINS[join], 4); p.convertConicsToQuads(); p.simplify(); return p

def _op(a, b, op):
    return pathops.op(a, b, op, fix_winding=True)
def union(*ps):
    out = ps[0]
    for q in ps[1:]: out = _op(out, q, pathops.PathOp.UNION)
    return out
def diff(a, b): return _op(a, b, pathops.PathOp.DIFFERENCE)
def inter(a, b): return _op(a, b, pathops.PathOp.INTERSECTION)
def fill(d):
    p = from_d(d); p.simplify(); return p

def nib(d, width, angle_deg, thin=0.0, steps=500):
    """Traço de pena chata: varre um segmento de comprimento `width` inclinado em `angle_deg`
    ao longo do caminho. `thin` dá uma espessura mínima (pena com bico arredondado)."""
    from svgpathtools import parse_path as spp
    from math import cos, sin, radians
    path = spp(d)
    a = radians(angle_deg); hx, hy = cos(a)*width/2, sin(a)*width/2
    pts = [path.point(i/steps) for i in range(steps+1)]
    acc = pathops.Path(); pen = acc.getPen()
    for p, q in zip(pts, pts[1:]):
        quad = [(p.real-hx, p.imag-hy), (p.real+hx, p.imag+hy), (q.real+hx, q.imag+hy), (q.real-hx, q.imag-hy)]
        # orientação consistente
        area = sum(quad[i][0]*quad[(i+1)%4][1]-quad[(i+1)%4][0]*quad[i][1] for i in range(4))
        if area < 0: quad = quad[::-1]
        pen.moveTo(quad[0]); [pen.lineTo(v) for v in quad[1:]]; pen.closePath()
    acc.simplify()
    if thin:
        acc = union(acc, stroke(d, thin, 'butt'))
    return acc

def vstroke(d, wfunc, n=240, miter=True):
    """Traço de espessura variável. wfunc(s) recebe s em [0,1] (fração do comprimento total)
    e devolve a espessura. Cada segmento vira um polígono; nas quinas entra uma cunha em esquadria."""
    from svgpathtools import parse_path as spp
    path = spp(d); L = path.length(); acc_len = 0.0; polys = []; ends = []
    for seg in path:
        sl = seg.length(); k = max(8, int(n * sl / L))
        left, right = [], []
        for i in range(k + 1):
            t = i / k
            p = seg.point(t); dv = seg.derivative(t); dv = dv / abs(dv)
            nv = complex(-dv.imag, dv.real)
            w = wfunc((acc_len + sl * t) / L, dv) / 2
            left.append(p + nv * w); right.append(p - nv * w)
        ends.append((left[0], right[0], left[-1], right[-1], seg.derivative(0), seg.derivative(1), seg.point(0), seg.point(1)))
        poly = left + right[::-1]
        polys.append([(z.real, z.imag) for z in poly])
        acc_len += sl
    if miter:
        for a, b in zip(ends, ends[1:]):
            pa, pb = a[7], b[6]
            if abs(pa - pb) > 1e-6: continue
            da, db = a[5] / abs(a[5]), b[4] / abs(b[4])
            cross = da.real * db.imag - da.imag * db.real
            pairs = [(a[3], b[1])] if cross > 0 else [(a[2], b[0])]   # só o lado externo da quina
            for ea, sb in pairs:
                # interseção das retas ea + t*da e sb - u*db
                den = (da.real * (-db.imag)) - (da.imag * (-db.real))
                if abs(den) < 1e-9: continue
                r = sb - ea; t = (r.real * (-db.imag) - r.imag * (-db.real)) / den
                m = ea + da * t
                polys.append([(pa.real, pa.imag), (ea.real, ea.imag), (m.real, m.imag), (sb.real, sb.imag)])
    acc = None
    for poly in polys:
        p = pathops.Path(); pen = p.getPen()
        area = sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
        if area < 0: poly = poly[::-1]
        pen.moveTo(poly[0]); [pen.lineTo(v) for v in poly[1:]]; pen.closePath()
        p.simplify()
        acc = p if acc is None else union(acc, p)
    return acc

def disc(c, r):
    x, y = c
    return fill(f"M {x-r} {y} A {r} {r} 0 1 0 {x+r} {y} A {r} {r} 0 1 0 {x-r} {y} Z")

def poly(pts):
    p = pathops.Path(); pen = p.getPen()
    area = sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
    if area < 0: pts = pts[::-1]
    pen.moveTo(pts[0]); [pen.lineTo(v) for v in pts[1:]]; pen.closePath(); return p

def band(co, ro, ci, ri):
    """Faixa entre dois círculos (externo e interno fora de centro): espessura variável."""
    return diff(disc(co, ro), disc(ci, ri))

def sector(c, r, a0, a1, cw=True, n=64):
    """Polígono em leque do centro c, de a0 a a1 (graus), raio r; usado como máscara."""
    from math import cos, sin, radians
    span = (a1 - a0) % 360 if cw else -((a0 - a1) % 360)
    pts = [c] + [(c[0] + r*cos(radians(a0 + span*i/n)), c[1] + r*sin(radians(a0 + span*i/n))) for i in range(n+1)]
    return poly(pts)
