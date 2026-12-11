import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools'))
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from gerar_v2c import dg_tilt, place, to_d
from textpath import text_path, ink_bounds
import cairosvg
OUT = os.path.join(H, '..', '..', 'entrega-r4')
F = 'Montserrat[wght].ttf'
VERDE, TAUPE, TAUPE_TXT = '#0E3935', '#A28D7C', '#76624F'
sym = to_d(place(dg_tilt(bar=0.40), margin=3))

def write(name, svg, png_w=2048):
    open(os.path.join(OUT, name + '.svg'), 'w').write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, name + '.png'), output_width=png_w)

# símbolo isolado
for nome, cor in (('taupe', TAUPE), ('verde', VERDE), ('preto', '#000000')):
    write(f'simbolo-{nome}', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path d="{sym}" fill="{cor}"/></svg>')

# assinatura vertical (texto em contornos)
size = 40
KERN = {'LA': 38}   # par LA colava com o tracking fechado
(nx0, ny0, nx1, ny1), _ = ink_bounds('DANIELA GORJÃO', F, 400, size, tracking=-15, kern_extra=KERN)
nd, _ = text_path('DANIELA GORJÃO', F, 400, size, tracking=-15, kern_extra=KERN)
(cx0, _, cx1, _), _ = ink_bounds('CARDIOLOGIA', F, 400, 11)
tr = ((nx1 - nx0) - (cx1 - cx0)) / 10 / 11 * 1000
cd, _ = text_path('CARDIOLOGIA', F, 400, 11, tracking=tr)
(dx0, _, dx1, _), _ = ink_bounds('CARDIOLOGIA', F, 400, 11, tracking=tr)
sw = 92; pad = 10
y_name = sw + 58; y_desc = y_name + 25
W = (nx1 - nx0) + 2 * pad; Hh = y_desc + 2 + pad
def assinatura(c_sym, c_name, c_desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {Hh + pad:.2f}">'
            f'<path d="{sym}" fill="{c_sym}" transform="translate({W/2 - sw/2:.2f},{pad}) scale({sw/100})"/>'
            f'<path d="{nd}" fill="{c_name}" transform="translate({pad - nx0:.2f},{pad + y_name})"/>'
            f'<path d="{cd}" fill="{c_desc}" transform="translate({pad - dx0:.2f},{pad + y_desc})"/></svg>')
write('assinatura-principal', assinatura(TAUPE, VERDE, TAUPE_TXT))
write('assinatura-branca', assinatura('#FFFFFF', '#FFFFFF', '#FFFFFF'))
write('assinatura-preta', assinatura('#000000', '#000000', '#000000'))
print('ok')
