"""Converte texto em contornos SVG a partir de fontes variáveis OFL.
Uso: from textpath import text_path
"""
import functools
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os
HERE = os.path.dirname(os.path.abspath(__file__))

@functools.lru_cache(None)
def load(fontfile, wght):
    f = TTFont(os.path.join(HERE, 'fonts', fontfile))
    if 'fvar' in f:
        f = instantiateVariableFont(f, {'wght': wght}, inplace=False)
    return f

def _kern(font, l, r):
    # usa GPOS PairPos simples quando existir (aproximação: só formato 1/2)
    try:
        gpos = font['GPOS'].table
    except KeyError:
        return 0
    for li in gpos.LookupList.Lookup:
        if li.LookupType != 2:
            continue
        for st in li.SubTable:
            if st.Format == 1:
                cov = st.Coverage.glyphs
                if l in cov:
                    ps = st.PairSet[cov.index(l)]
                    for pvr in ps.PairValueRecord:
                        if pvr.SecondGlyph == r and pvr.Value1 and getattr(pvr.Value1, 'XAdvance', None):
                            return pvr.Value1.XAdvance
            elif st.Format == 2:
                if l not in st.Coverage.glyphs:
                    continue
                c1 = st.ClassDef1.classDefs.get(l, 0)
                c2 = st.ClassDef2.classDefs.get(r, 0)
                v = st.Class1Record[c1].Class2Record[c2].Value1
                if v and getattr(v, 'XAdvance', None):
                    return v.XAdvance
    return 0

def text_path(text, fontfile, wght, size, x=0, y=0, tracking=0, kern_extra=None,
              use_kern=True, glyph_override=None):
    """Retorna (d, width). tracking em unidades de em/1000. kern_extra: {'AN': -20} em em/1000.
    glyph_override: {char: callable(pen_d_x, scale) -> d} para substituir um glifo (ex.: til)."""
    font = load(fontfile, wght)
    cmap = font.getBestCmap(); gs = font.getGlyphSet(); upm = font['head'].unitsPerEm
    s = size / upm
    kern_extra = kern_extra or {}
    ds = []; pen_x = 0.0
    names = [cmap[ord(ch)] for ch in text]
    for i, (ch, gn) in enumerate(zip(text, names)):
        if glyph_override and ch in glyph_override:
            ds.append(glyph_override[ch](x + pen_x * s, y, s, gs, gn))
        else:
            sp = SVGPathPen(gs)
            tp = TransformPen(sp, (s, 0, 0, -s, x + pen_x * s, y))
            gs[gn].draw(tp)
            ds.append(sp.getCommands())
        adv = gs[gn].width
        if i < len(text) - 1:
            nxt = names[i + 1]
            if use_kern:
                adv += _kern(font, gn, nxt)
            adv += kern_extra.get(text[i:i+2], 0) * upm / 1000
            adv += tracking * upm / 1000
        pen_x += adv
    return ' '.join(d for d in ds if d), pen_x * s

def ink_bounds(text, fontfile, wght, size, **kw):
    font = load(fontfile, wght); gs = font.getGlyphSet()
    from fontTools.svgLib.path import parse_path
    d, w = text_path(text, fontfile, wght, size, **kw)
    bp = BoundsPen(gs); parse_path(d, bp)
    return bp.bounds, w
