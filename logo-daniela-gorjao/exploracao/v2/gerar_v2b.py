"""v2b: símbolos construídos como áreas (círculos fora de centro + polígonos), não como traços."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools'))
from geo import *
from shape import *
from gerar_v2 import place, ball, S
import pathops

def save(name, p):
    out = os.path.dirname(os.path.abspath(__file__))
    q = place(p)
    open(os.path.join(out, f'v2-{name}.svg'), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="#fff"/><path d="{to_d(q)}" fill="#000"/></svg>')

# ---------- N1 · DG inclinado, modulado ----------
# quadrado-base 0..S; lóbulo superior sobre o lado de cima, lóbulo direito sobre o lado direito
def n1(Wst=6.4, Wmin=1.6, bar=0.5, term=-22):
    h = Wst/2
    CT, CR, R = (S/2, 0), (S, S/2), S/2
    # lóbulo superior: grosso junto à haste (180°), afina até o terminal perto do entalhe
    off = (Wst - Wmin)/2
    top = band(CT, R + h, (CT[0] + off*0.9, CT[1] + off*0.25), R - h + off*0.35)
    top = inter(top, sector(CT, R + 10, 180, term, cw=True))
    # lóbulo direito: grosso embaixo (90°), afina subindo para o entalhe, onde vira a barra
    right = band(CR, R + h, (CR[0] - off*0.15, CR[1] - off*0.9), R - h + off*0.2)
    right = inter(right, sector(CR, R + 10, -90, 90, cw=True))
    stem = poly([(-h, 0), (h, 0), (h, S), (-h, S)])
    base = poly([(0, S - h), (S, S - h), (S, S + h), (0, S + h)])
    corner = poly([(-h, S + h), (-h, S - 1), (1, S + h)])          # canto externo vivo (a ponta)
    # cunha sólida no canto interno da ponta, com borda côncava
    k = 9.0
    wedge = diff(poly([(h, S - h), (h, S - h - k), (h + k, S - h)]), disc((h + k, S - h - k), k))
    wb = Wmin + 0.6
    barp = poly([(S*(1-bar), -wb/2), (S + 0.5, -wb/2), (S + 0.5, wb/2), (S*(1-bar), wb/2)])
    t_end = on_circle(CT, R, term)
    return union(top, right, stem, base, corner, wedge, barp, ball((S*(1-bar), 0), wb*0.95), ball(t_end, Wmin*1.25))

# ---------- N2 · D inclinado fechado, modulado (entalhe como respiro) ----------
def n2(Wst=6.4, Wmin=1.6):
    h = Wst/2; CT, CR, R = (S/2, 0), (S, S/2), S/2; off = (Wst - Wmin)/2
    top = inter(band(CT, R + h, (CT[0] + off*0.9, CT[1] + off*0.25), R - h + off*0.35), sector(CT, R + 10, 180, -20, cw=True))
    right = inter(band(CR, R + h, (CR[0] - off*0.25, CR[1] - off*0.9), R - h + off*0.35), sector(CR, R + 10, -70, 90, cw=True))
    stem = poly([(-h, 0), (h, 0), (h, S), (-h, S)]); base = poly([(0, S - h), (S, S - h), (S, S + h), (0, S + h)])
    corner = poly([(-h, S + h), (-h, S - 1), (1, S + h)])
    k = 9.0; wedge = diff(poly([(h, S - h), (h, S - h - k), (h + k, S - h)]), disc((h + k, S - h - k), k))
    return union(top, right, stem, base, corner, wedge, ball(on_circle(CT, R, -20), Wmin*1.25), ball(on_circle(CR, R, -70), Wmin*1.25))

if __name__ == '__main__':
    save('N1', n1()); save('N2', n2()); print('ok')
