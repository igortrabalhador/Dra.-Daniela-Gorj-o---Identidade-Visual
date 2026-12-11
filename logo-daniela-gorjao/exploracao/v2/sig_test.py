import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools'))
from gerar_v2c import *
from textpath import text_path, ink_bounds
import cairosvg
F = 'Montserrat[wght].ttf'
def sig(sym_d, x0, y0, scale=1.0):
    """Assinatura vertical: símbolo 100x100 (taupe) acima, nome verde, descritor taupe escuro."""
    name = 'DANIELA GORJÃO'; size = 40
    (nx0, ny0, nx1, ny1), nw = ink_bounds(name, F, 400, size, tracking=-15)
    nd, _ = text_path(name, F, 400, size, tracking=-15)
    (cx0, _, cx1, _), _ = ink_bounds('CARDIOLOGIA', F, 400, 11, tracking=0)
    # tracking do descritor para casar a largura do nome
    tr = ((nx1-nx0) - (cx1-cx0)) / 10 / 11 * 1000
    cd, _ = text_path('CARDIOLOGIA', F, 400, 11, tracking=tr)
    sw = 118
    g = (f'<g transform="translate({x0},{y0}) scale({scale})">'
         f'<path d="{sym_d}" fill="#A28D7C" transform="translate({(nx1+nx0)/2 - sw/2},0) scale({sw/100})"/>'
         f'<path d="{nd}" fill="#0E3935" transform="translate(0,{sw+66})"/>'
         f'<path d="{cd}" fill="#76624F" transform="translate({nx0},{sw+66+25})"/></g>')
    return g, nx1
V = [
 ('R1 · D+G itálico (−30°, barra 40%)', place(rot(dg_tilt(bar=0.40), -30, (25, 25)))),
 ('R2 · D+G itálico (−22°, barra 40%)', place(rot(dg_tilt(bar=0.40), -22, (25, 25)))),
 ('R3 · D itálico, sem barra (−30°)', place(rot(dg_tilt(with_bar=False, right_end=-62), -30, (25, 25)))),
 ('R4 · D+G reto (haste vertical)', place(dg_tilt(bar=0.40))),
]
parts = []
for i, (lab, p) in enumerate(V):
    d = to_d(p); x = (i % 2) * 640 + 20; y = (i // 2) * 470 + 20
    parts.append(f'<rect x="{x}" y="{y}" width="300" height="440" fill="#fff"/>')
    parts.append(f'<g transform="translate({x+30},{y+30}) scale(2.4)"><path d="{d}" fill="#111"/></g>')
    for j, sz in enumerate((16, 24, 32, 48)):
        parts.append(f'<g transform="translate({x+30+j*62},{y+330})"><g transform="scale({sz/100})"><path d="{d}" fill="#111"/></g></g>')
    parts.append(f'<rect x="{x+310}" y="{y}" width="310" height="440" fill="#F4EFE8"/>')
    g, _ = sig(d, x + 330, y + 90, 0.72)
    parts.append(g)
    parts.append(f'<text x="{x}" y="{y+462}" font-family="sans-serif" font-size="14" fill="#333">{lab}</text>')
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1300" height="980"><rect width="100%" height="100%" fill="#e9e6e1"/>{"".join(parts)}</svg>'
cairosvg.svg2png(bytestring=svg.encode(), write_to='/tmp/claude-0/s/505621093349/scratchpad/sig2.png')
print('ok')
