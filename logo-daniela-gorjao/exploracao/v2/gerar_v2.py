"""Exploração v2: linguagem de construção geométrica (círculos tangentes, 45°, terminais em gota).
Grade de trabalho: quadrado-base de lado S com canto superior esquerdo em (0,0); o desenho é
centralizado opticamente numa caixa 100 x 100 na saída."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools'))
from geo import *
from shape import *
import pathops

S = 50.0
W = 5.8                      # traço: cerca de 7,7% da largura do símbolo
BALL = 0.62 * W              # raio do terminal em gota

def ball(p, r=BALL):
    x, y = p
    return fill(f"M {f(x-r)} {f(y)} A {f(r)} {f(r)} 0 1 0 {f(x+r)} {f(y)} A {f(r)} {f(r)} 0 1 0 {f(x-r)} {f(y)} Z")

TL, TR, BR, BL = (0, 0), (S, 0), (S, S), (0, S)
CT, CR, R = (S/2, 0), (S, S/2), S/2          # lóbulo superior e lóbulo direito (semicírculos)

def bounds(p):
    from fontTools.pens.boundsPen import BoundsPen
    bp = BoundsPen(None); p.draw(bp); return bp.bounds

def place(p, box=100, margin=12, optical_dy=0.0):
    """Escala e centraliza no quadro 100 x 100."""
    x0, y0, x1, y1 = bounds(p); w, h = x1-x0, y1-y0
    k = (box - 2*margin) / max(w, h)
    tx = (box - w*k)/2 - x0*k; ty = (box - h*k)/2 - y0*k + optical_dy
    q = pathops.Path(); pen = q.getPen()
    from fontTools.pens.transformPen import TransformPen
    p.draw(TransformPen(pen, (k, 0, 0, k, tx, ty))); return q

V = {}

# T1 · DG inclinado, monolinha: haste do D à esquerda, abertura e barra do G no entalhe
def t1(bar=0.48, start=-28):
    d = (f"M {pt(on_circle(CT, R, start))} {arc_to(CT, R, start, 180, False)} "
         f"L {pt(BL)} L {pt(BR)} {arc_to(CR, R, 90, -90, False)} L {f(S*(1-bar))} 0")
    sh = stroke(d, W, 'butt', 'miter')
    return union(sh, ball(on_circle(CT, R, start)), ball((S*(1-bar), 0)))
V['T1'] = t1

# T2 · D inclinado fechado: o entalhe vira um respiro entre dois terminais
def t2():
    a, b = -30, -60
    d = (f"M {pt(on_circle(CT, R, a))} {arc_to(CT, R, a, 180, False)} "
         f"L {pt(BL)} L {pt(BR)} {arc_to(CR, R, 90, b, False)}")
    return union(stroke(d, W, 'butt', 'miter'), ball(on_circle(CT, R, a)), ball(on_circle(CR, R, b)))
V['T2'] = t2

if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    for k in (sys.argv[1:] or V):
        p = place(V[k]())
        open(os.path.join(out, f'v2-{k}.svg'), 'w').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="#fff"/><path d="{to_d(p)}" fill="#000"/></svg>')
    print('ok')
