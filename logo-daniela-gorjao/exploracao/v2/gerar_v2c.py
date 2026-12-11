"""v2c: traço uniforme, terminais arredondados, curvas sempre tangentes às retas, cunha sólida na ponta."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools'))
from geo import *
from shape import *
from gerar_v2 import place
import pathops
from math import cos, sin, radians, sqrt
from fontTools.pens.transformPen import TransformPen

OUT = os.path.dirname(os.path.abspath(__file__))
W = 6.2

def rot(p, deg, c=(0, 0)):
    q = pathops.Path(); a = radians(deg)
    m = (cos(a), sin(a), -sin(a), cos(a), c[0] - c[0]*cos(a) + c[1]*sin(a), c[1] - c[0]*sin(a) - c[1]*cos(a))
    p.draw(TransformPen(q.getPen(), m)); return q

def save(name, p):
    q = place(p)
    open(os.path.join(OUT, f'v2-{name}.svg'), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="#fff"/><path d="{to_d(q)}" fill="#000"/></svg>')

def wedge(corner, d1, d2, k, w=W):
    """Cunha sólida no canto interno entre dois traços que partem de `corner` nas direções d1, d2
    (vetores unitários). A borda livre é um arco côncavo de raio k."""
    import math
    # vértice interno do canto (bissetriz), pontos a distância k ao longo das bordas internas
    nx1, ny1 = -d1[1], d1[0]; nx2, ny2 = -d2[1], d2[0]
    # escolher normais que apontam para dentro do ângulo
    bis = (d1[0]+d2[0], d1[1]+d2[1])
    if nx1*bis[0]+ny1*bis[1] < 0: nx1, ny1 = -nx1, -ny1
    if nx2*bis[0]+ny2*bis[1] < 0: nx2, ny2 = -nx2, -ny2
    h = w/2
    # canto interno = interseção das bordas internas
    p1 = (corner[0]+nx1*h, corner[1]+ny1*h); p2 = (corner[0]+nx2*h, corner[1]+ny2*h)
    den = d1[0]*d2[1]-d1[1]*d2[0]
    t = ((p2[0]-p1[0])*d2[1]-(p2[1]-p1[1])*d2[0]) / den
    ic = (p1[0]+d1[0]*t, p1[1]+d1[1]*t)
    a = (ic[0]+d1[0]*k, ic[1]+d1[1]*k); b = (ic[0]+d2[0]*k, ic[1]+d2[1]*k)
    # centro do arco côncavo: ponto que dista k de a e b, do lado de fora do triângulo
    cx, cy = a[0]+d2[0]*k, a[1]+d2[1]*k
    return diff(poly([ic, a, b]), disc((cx, cy), k * 1.0))

# ======== D inclinado (o coração girado 45°: o lado esquerdo vira a haste do D) ========
S = 50.0; CT, CR, R = (S/2, 0), (S, S/2), S/2
def dg_tilt(bar=0.46, term=-24, with_bar=True, right_end=-90):
    d = (f"M {pt(on_circle(CT, R, term))} {arc_to(CT, R, term, 180, False)} L 0 {f(S)} L {f(S)} {f(S)} "
         f"{arc_to(CR, R, 90, right_end, False)}" + (f" L {f(S*(1-bar))} 0" if with_bar else ""))
    sh = stroke(d, W, 'round', 'miter')
    return union(sh, wedge((0, S), (0, -1), (1, 0), 8))

# ======== vertical: losango + semicírculos (coração geométrico clássico) ========
A = 36.0
B, L, T, Rr = (50, 88), (50-A, 88-A), (50, 88-2*A), (50+A, 88-A)
ML, MR = ((L[0]+T[0])/2, (L[1]+T[1])/2), ((T[0]+Rr[0])/2, (T[1]+Rr[1])/2)
rho = A / sqrt(2)
s2 = 1/sqrt(2)

# G vertical: o lóbulo direito abre no alto, a barra entra a 45°; o lóbulo esquerdo flui para a aresta
def g_up(open_a=-20, bar=0.42):
    # traço 1: começa no terminal do lóbulo direito, contorna por cima até T, desce pela diagonal até L
    # (o lóbulo direito flui tangente para a diagonal interna T->L, como uma espinha)
    d1 = f"M {pt(on_circle(MR, rho, open_a))} {arc_to(MR, rho, open_a, -135, False)} L {pt(L)} L {pt(B)} L {pt(Rr)}"
    # barra do G: de R para dentro, ao longo de R->T
    bx = (Rr[0] + (T[0]-Rr[0])*bar, Rr[1] + (T[1]-Rr[1])*bar)
    # lóbulo esquerdo: de L sobe pelo semicírculo e termina perto do entalhe, sobre a diagonal
    d2 = f"M {pt(L)} {arc_to(ML, rho, 135, -60, True)}"
    sh = union(stroke(d1 + f" {arc_to(MR, rho, 45, 18, False)}", W, 'round', 'miter'),
               stroke(f"M {pt(Rr)} L {pt(bx)}", W, 'round'), stroke(d2, W, 'round'))
    return union(sh, wedge(B, (-s2, -s2), (s2, -s2), 9))

# D vertical em contraste: haste reta = aresta esquerda; bojo = os dois lóbulos; entalhe como respiro
def d_up():
    d = (f"M {pt(on_circle(ML, rho, -58))} {arc_to(ML, rho, -58, 135, False)} L {pt(B)} L {pt(Rr)} "
         f"{arc_to(MR, rho, 45, -120, False)}")
    return union(stroke(d, W, 'round', 'miter'), wedge(B, (-s2, -s2), (s2, -s2), 9))

if __name__ == '__main__':
    save('P1-DG-inclinado', dg_tilt())
    save('P2-D-inclinado', dg_tilt(with_bar=False, right_end=-62))
    save('P3-DG-italico', rot(dg_tilt(), -22, (25, 25)))
    save('P4-D-italico', rot(dg_tilt(with_bar=False, right_end=-62), -22, (25, 25)))
    save('P5-G-vertical', g_up())
    save('P6-D-vertical', d_up())
    save('R1-DG-italico', rot(dg_tilt(bar=0.40), -30, (25, 25)))
    save('R2-DG-italico-22', rot(dg_tilt(bar=0.40), -22, (25, 25)))
    save('R3-D-italico', rot(dg_tilt(with_bar=False, right_end=-62), -30, (25, 25)))
    save('R4-DG-reto', dg_tilt(bar=0.40))
    print('ok')
