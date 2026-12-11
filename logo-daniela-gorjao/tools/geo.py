"""Geometria base para o símbolo (grade 100 x 100, y para baixo)."""
from math import *

def P(x, y): return (float(x), float(y))
def f(v): return f"{v:.3f}".rstrip('0').rstrip('.')
def pt(p): return f"{f(p[0])} {f(p[1])}"

def on_circle(c, r, deg):
    """deg medido em sentido horário a partir do leste (y para baixo)."""
    a = radians(deg); return (c[0] + r*cos(a), c[1] + r*sin(a))

def angle(c, p): return degrees(atan2(p[1]-c[1], p[0]-c[0]))

def tangents(p, c, r):
    """Pontos de tangência a partir do ponto externo p no círculo (c, r)."""
    dx, dy = p[0]-c[0], p[1]-c[1]; d = hypot(dx, dy)
    a = atan2(dy, dx); b = acos(r/d)
    return [(c[0]+r*cos(a+s*b), c[1]+r*sin(a+s*b)) for s in (1, -1)]

def arc(r, to, large=0, sweep=1):
    return f"A {f(r)} {f(r)} 0 {large} {sweep} {pt(to)}"

def lerp(a, b, t): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)

def arc_to(c, r, a_from, a_to, cw=True):
    """Arco do ângulo a_from ao a_to (graus, horário a partir do leste, y para baixo).
    Calcula o sinalizador de arco grande pelo vão real percorrido."""
    span = (a_to - a_from) % 360 if cw else (a_from - a_to) % 360
    return f"A {f(r)} {f(r)} 0 {1 if span > 180 else 0} {1 if cw else 0} {pt(on_circle(c, r, a_to))}"
