"""Gera os esboços da Fase 2 (preto sobre branco, grade 100 x 100)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from geo import *
from shape import *

W = 4.6          # espessura base: próxima da haste do Montserrat 400 na escala da assinatura
GAP = 2.2        # respiro de cada lado no entrelaçamento

def tang(b, c, r, side):
    ts = tangents(b, c, r); return min(ts, key=lambda p: p[0]) if side == 'L' else max(ts, key=lambda p: p[0])

def knock(shape, d, w=W + 2 * GAP):
    return diff(shape, stroke(d, w))

LC, RC, R, B = (31.5, 40), (68.5, 40), 18.5, (50, 88)
TL, TR = tang(B, LC, R, 'L'), tang(B, RC, R, 'R')
N = (50, 40)
S = {}
from math import radians, cos, sin, atan2, degrees, hypot, acos

def interlock(shape, path_under, over_d, w=W, gap=GAP, wu=None):
    """Abre o respiro no traço de baixo onde o traço de cima passa."""
    cut = inter(stroke(over_d, w + 2*gap), stroke(path_under, (wu or W) + 0.02, 'butt'))
    keep = inter(shape, diff(stroke(over_d, w + 0.4), stroke(path_under, (wu or W) + 0.02, 'butt')))
    top = inter(shape, stroke(over_d, w + 0.4))
    # o traço de cima é recomposto inteiro no cruzamento; só o de baixo perde o respiro
    under_band = stroke(path_under, (wu or W) + 0.02, 'butt')
    over_only = diff(top, diff(under_band, stroke(over_d, w + 0.4)))
    return union(diff(shape, cut), inter(shape, stroke(over_d, w * 0.5 + 0.01 + w * 0.5)) if False else diff(shape, cut), over_core(shape, over_d, w))

def over_core(shape, over_d, w):
    """Região do traço de cima: o próprio traço, recortado do desenho."""
    return inter(shape, stroke(over_d, w + 0.3, 'butt'))

def circ_inter(c1, r1, c2, r2):
    dx, dy = c2[0]-c1[0], c2[1]-c1[1]; d = hypot(dx, dy)
    a = (r1*r1 - r2*r2 + d*d) / (2*d); h = (r1*r1 - a*a) ** .5
    mx, my = c1[0] + a*dx/d, c1[1] + a*dy/d
    return [(mx + h*dy/d, my - h*dx/d), (mx - h*dy/d, my + h*dx/d)]

# silhueta assimétrica (direções A2, C, D): lóbulo menor à esquerda, maior à direita
SL, SR1, BR, BR2, SB = (33.5, 44), 15, (63, 37.5), 21.5, (48.5, 88)
STL, STR = tang(SB, SL, SR1, 'L'), tang(SB, BR, BR2, 'R')
X = min(circ_inter(SL, SR1, BR, BR2), key=lambda p: p[1])   # cruzamento superior dos dois lóbulos
aS, aB = angle(SL, X), angle(BR, X)
aTL, aTR = angle(SL, STL), angle(BR, STR)

# A1 · Monograma G: o coração abre no alto à direita e a barra entra como no G do Montserrat
def a1():
    t0 = on_circle(RC, R, -38)
    d = f"M {pt(t0)} {arc(R, N, 0, 0)} {arc(R, TL, 1, 0)} L {pt(B)} L {pt(TR)} L {f(TR[0]-11)} {f(TR[1])}"
    return stroke(d, W, 'butt', 'miter')
S['A1'] = a1

# A2 · Monograma G sobre a silhueta assimétrica
def a2():
    t0 = on_circle(BR, BR2, -32)
    d = (f"M {pt(t0)} {arc_to(BR, BR2, -32, aB, False)} "
         f"{arc_to(SL, SR1, aS, aTL, False)} L {pt(SB)} L {pt(STR)} L {f(STR[0]-12)} {f(STR[1])}")
    return stroke(d, W, 'butt', 'miter')
S['A2'] = a2

def loop_heart(lc, rc, r, b, k, rk, drop):
    tl, tr = tang(b, lc, r, 'L'), tang(b, rc, r, 'R')
    n1 = on_circle(lc, r, 0); n2 = on_circle(rc, r, 180)
    q1 = (k[0] + rk, k[1]); q2 = (k[0] - rk, k[1])
    d = (f"M {pt(b)} L {pt(tl)} {arc(r, n1, 1, 1)} "
         f"C {f(n1[0])} {f(n1[1]+drop)} {f(q1[0])} {f(q1[1]-drop)} {pt(q1)} "
         f"{arc(rk, q2, 0, 1)} "
         f"C {f(q2[0])} {f(q2[1]-drop)} {f(n2[0])} {f(n2[1]+drop)} {pt(n2)} "
         f"{arc(r, tr, 1, 1)} Z")
    # trecho que passa por cima (o que sai da volta e sobe ao lóbulo direito)
    over = f"M {pt(q2)} C {f(q2[0])} {f(q2[1]-drop)} {f(n2[0])} {f(n2[1]+drop)} {pt(n2)}"
    under = f"M {pt(n1)} C {f(n1[0])} {f(n1[1]+drop)} {f(q1[0])} {f(q1[1]-drop)} {pt(q1)}"
    s = stroke(d, W, 'butt', 'miter')
    return interlock(s, under, over)

# B1 · Nó no entalhe: um traço só; cada lóbulo passa do entalhe e cruza o outro (as duas circulações se encontram)
def b1():
    lc, rc, r, b = (31.3, 40), (68.7, 40), 18.3, (50, 89)
    tl, tr = tang(b, lc, r, 'L'), tang(b, rc, r, 'R')
    atl, atr = angle(lc, tl), angle(rc, tr)
    eL, eR = 52, 128          # quanto cada lóbulo avança além do entalhe
    d = (f"M {pt(on_circle(lc, r, eL))} {arc_to(lc, r, eL, atl, False)} L {pt(b)} "
         f"L {pt(tr)} {arc_to(rc, r, atr, eR, False)}")
    s = stroke(d, W, 'butt', 'miter')
    under = f"M {pt(on_circle(lc, r, eL))} {arc_to(lc, r, eL, -10, False)}"
    over = f"M {pt(on_circle(rc, r, 175))} {arc_to(rc, r, 175, 200, True)}"
    # o cruzamento acontece abaixo do entalhe; localizar e abrir respiro só no traço esquerdo
    return interlock(s, under, f"M {pt(on_circle(rc, r, 160))} {arc_to(rc, r, 160, 215, True)}")
S['B1'] = b1

# B2 · Laço da circulação: no entalhe o traço desce, dá uma volta e sobe ao outro lóbulo
def b2():
    return loop_heart((31.3, 39), (68.7, 39), 18.3, (50, 89), (50, 57), 6.5, 8)
S['B2'] = b2

# C1 · Arco aórtico com encaixe: o arco passa por cima do lóbulo menor e pousa dentro dele
def c1():
    eSa, eAa = aS + 50, aB - 36           # o menor segue por baixo e termina dentro do maior; o arco pousa no menor
    eS = on_circle(SL, SR1, eSa); d = PATH_C(eSa, eAa)
    s = stroke(d, W, 'butt', 'miter')
    under = f"M {pt(eS)} {arc_to(SL, SR1, angle(SL, eS), aS - 25, False)}"
    over = f"M {pt(on_circle(BR, BR2, aB - 9))} {arc(BR2, on_circle(BR, BR2, aB + 9), 0, 1)}"
    return interlock(s, under, over)
S['C1'] = c1

# C2 · Arco aórtico contido: o arco pousa sobre o lóbulo menor, que termina escondido sob ele
def c2():
    eSa, eAa = aS, aB - 26                     # o menor termina escondido no cruzamento
    eS = on_circle(SL, SR1, eSa); d = PATH_C(eSa, eAa)
    s = stroke(d, W, 'butt', 'miter')
    under = f"M {pt(eS)} {arc_to(SL, SR1, angle(SL, eS), aS - 25, False)}"
    over = f"M {pt(on_circle(BR, BR2, aB - 9))} {arc(BR2, on_circle(BR, BR2, aB + 9), 0, 1)}"
    return interlock(s, under, over)
S['C2'] = c2

def PATH_C(eSa, eAa):
    return (f"M {pt(on_circle(SL, SR1, eSa))} {arc_to(SL, SR1, eSa, aTL, False)} L {pt(SB)} "
            f"L {pt(STR)} {arc_to(BR, BR2, aTR, eAa, False)}")

# D1 · Abraço: o arco (médica) em traço pleno envolve o lóbulo menor (paciente) em traço fino
def d1():
    eSa, eAa = aS + 50, aB - 36
    eS = on_circle(SL, SR1, eSa); d = PATH_C(eSa, eAa)
    from svgpathtools import parse_path as spp
    p = spp(d); L = p.length()
    s_tip = (p[0].length() + p[1].length()) / L
    wf = lambda s, dv: 2.2 if (s < s_tip - 1e-3 or (abs(s - s_tip) < 1e-3 and dv.imag > 0)) else 6.4
    sh = vstroke(d, wf)
    under = f"M {pt(eS)} {arc_to(SL, SR1, angle(SL, eS), aS - 25, False)}"
    over = f"M {pt(on_circle(BR, BR2, aB - 9))} {arc(BR2, on_circle(BR, BR2, aB + 9), 0, 1)}"
    return interlock(sh, under, over, w=6.4, gap=1.8, wu=2.2)
S['D1'] = d1

# D2 · Abraço caligráfico: espessura segue a direção do traço (pena a 45°), sem cara de sombra
def d2():
    eSa, eAa = aS + 50, aB - 36
    eS = on_circle(SL, SR1, eSa); d = PATH_C(eSa, eAa)
    nibv = complex(cos(radians(45)), sin(radians(45)))
    def wf(s, dv):
        c = abs(dv.real * nibv.imag - dv.imag * nibv.real)   # |sen| entre traço e pena
        return 1.9 + 4.9 * c ** 1.4
    sh = vstroke(d, wf, n=400)
    under = f"M {pt(eS)} {arc_to(SL, SR1, angle(SL, eS), aS - 25, False)}"
    over = f"M {pt(on_circle(BR, BR2, aB - 9))} {arc(BR2, on_circle(BR, BR2, aB + 9), 0, 1)}"
    return interlock(sh, under, over, w=6.8, gap=1.8, wu=6.8)
S['D2'] = d2

def svg(path_d, bg='#fff', fg='#000', size=None):
    s = f' width="{size}" height="{size}"' if size else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"{s}>'
            f'<rect width="100" height="100" fill="{bg}"/><path d="{path_d}" fill="{fg}"/></svg>')

if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    names = sys.argv[1:] or list(S)
    for k in names:
        d = to_d(S[k]())
        open(os.path.join(out, f'esboco-{k}.svg'), 'w').write(svg(d))
    print('ok', names)
