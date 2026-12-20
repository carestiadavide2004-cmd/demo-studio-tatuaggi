import sys, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FONT, OUT = sys.argv[1], sys.argv[2]
f = TTFont(FONT); gs = f.getGlyphSet(); cmap = f.getBestCmap()
TRACK = 70; TOP = 860  # spazio sopra il maiuscolo per il fumo
def glyph_path(ch, x0):
    g = cmap[ord(ch)]; pen = SVGPathPen(gs)
    gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x0, TOP + 750)))
    return pen.getCommands(), gs[g].width
x = 20; parts = []; pos = {}
for i, ch in enumerate('NEROFUMO'):
    d, w = glyph_path(ch, x); parts.append(d); pos[i] = (x, w); x += w + TRACK
W = x - TRACK + 20
# fumo: parte dalla cima dell'asta della F e sale; ondeggia, poi si raddrizza e diventa un ago
fx, fw = pos[4]
x0 = fx + 98   # centro dell'asta della F (Gloock)
y0 = TOP + 2
H = TOP - 40
N = 90
L, R = [], []
for k in range(N + 1):
    t = k / N
    ease = 1 - min(1, max(0, (t - 0.50) / 0.25)) ** 2 * (3 - 2 * min(1, max(0, (t - 0.50) / 0.25)))
    amp = 95 * math.sin(t * math.pi * 2.4) * ease * (0.5 + t)
    cx = x0 + amp
    cy = y0 - H * t
    if t < 0.10: w = 12 + 130 * t
    elif t < 0.62: w = 25 + 7 * math.sin(t * 11)
    elif t < 0.80: w = 25 + 7 * math.sin(0.62 * 11) + (18 - 25 - 7 * math.sin(0.62 * 11)) * (t - 0.62) / 0.18
    else: w = max(0.0, 18 * (1 - (t - 0.80) / 0.20) ** 1.2)
    # normale alla curva
    dt = 1e-3; t2 = min(1, t + dt)
    ease2 = 1 - min(1, max(0, (t2 - 0.50) / 0.25)) ** 2 * (3 - 2 * min(1, max(0, (t2 - 0.50) / 0.25)))
    cx2 = x0 + 95 * math.sin(t2 * math.pi * 2.4) * ease2 * (0.5 + t2); cy2 = y0 - H * t2
    dx, dy = cx2 - cx, cy2 - cy; n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n, dx / n
    L.append((cx + nx * w / 2, cy + ny * w / 2)); R.append((cx - nx * w / 2, cy - ny * w / 2))
pts = L + R[::-1]
smoke = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts) + 'Z'
tip = (x0, y0 - H)
Hs = TOP + 750 + 30
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {Hs}" role="img" aria-label="Nerofumo">
<path class="logo-fumo" d="{smoke}"/>
<path class="logo-testo" d="{' '.join(parts)}"/>
<circle class="logo-goccia" cx="{tip[0]:.1f}" cy="{tip[1]-60:.1f}" r="32"/>
</svg>'''
open(OUT, 'w').write(svg)
print(W, Hs, 'fumo da', x0, y0, 'punta', tip)

# versione con colori fissi (per <img>) + monogramma
col = svg.replace('<path class="logo-fumo"', '<path fill="#E9E1D3" opacity=".88"').replace('<path class="logo-testo"', '<path fill="#EFE8DC"').replace('<circle class="logo-goccia"', '<circle fill="#B8302A"')
open(OUT.replace('.svg', '-colori.svg'), 'w').write(col)
g = cmap[ord('N')]; pen = SVGPathPen(gs)
# N centrata in un quadrato 1000: larghezza glifo 763, altezza 764
s = 0.72; tx = 500 - (763 * s) / 2 + 5 * s; ty = 500 + (750 * s) / 2 - 8
gs[g].draw(TransformPen(pen, (s, 0, 0, -s, tx, ty)))
mono = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><rect width="1000" height="1000" rx="90" fill="#8F1D1D"/><rect x="52" y="52" width="896" height="896" rx="54" fill="none" stroke="#EFE8DC" stroke-opacity=".55" stroke-width="14"/><path fill="#EFE8DC" d="{pen.getCommands()}"/></svg>'''
open(OUT.replace('logo', 'monogramma').replace('-prova', ''), 'w').write(mono)
