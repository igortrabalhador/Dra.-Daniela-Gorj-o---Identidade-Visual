"""Folha de contato: python3 contact.py out.png arq1.svg arq2.svg ... (com 24px abaixo)"""
import sys, re, cairosvg, os
out, files = sys.argv[1], sys.argv[2:]
cols = 4; cell = 300
rows = (len(files)+cols-1)//cols
parts = []
for i, fn in enumerate(files):
    s = open(fn).read()
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
    x, y = (i % cols)*cell, (i//cols)*(cell+60)
    parts.append(f'<g transform="translate({x+25},{y+10}) scale(2.5)">{inner}</g>')
    parts.append(f'<g transform="translate({x+25},{y+265}) scale(0.24)">{inner}</g>')
    parts.append(f'<g transform="translate({x+60},{y+265}) scale(0.16)">{inner}</g>')
    parts.append(f'<text x="{x+150}" y="{y+285}" font-family="sans-serif" font-size="18">{os.path.basename(fn)}</text>')
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols*cell}" height="{rows*(cell+60)}"><rect width="100%" height="100%" fill="#eee"/>{"".join(parts)}</svg>'
cairosvg.svg2png(bytestring=svg.encode(), write_to=out)
