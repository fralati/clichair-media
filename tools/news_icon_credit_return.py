# Icona copertina News "credit_return" (2.1.2027): una parte dell'ordine torna in credito.
# Pacco dell'ordine, anello di ritorno e pila di monete. Nessun testo, cifra o simbolo di valuta.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY


def arc(p, cx, cy, r, a0, a1, w=12):
    n = 60
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
            cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    p.L(pts, w=w)
    # punta orientata lungo la tangente finale
    a = math.radians(a1); s = 1 if a1 > a0 else -1
    tx, ty = -math.sin(a) * s, math.cos(a) * s
    nx, ny = math.cos(a), math.sin(a)
    x, y = pts[-1]
    p.poly([(x + tx * 46, y + ty * 46), (x + nx * 32, y + ny * 32), (x - nx * 32, y - ny * 32)], p.a)


def draw(p):
    # pacco dell'ordine: tre quarti chiari, un quarto pieno (la parte che torna)
    x0, y0, x1, y1 = 640, 360, 940, 640
    p.R([x0, y0, x1, y1], rad=22, fill=WHITE, outline=p.a, w=8)
    p.R([x1 - 75, y0, x1, y1], rad=22, fill=p.a)
    p.R([x1 - 75, y0, x1 - 45, y1], fill=p.a)
    p.L([(x0, y0 + 75), (x1 - 75, y0 + 75)], w=8)
    p.L([(x0 + 45, y0 + 145), (x0 + 175, y0 + 145)], w=9, c=GREY)
    p.L([(x0 + 45, y0 + 190), (x0 + 135, y0 + 190)], w=9, c=GREY)
    # frecce di andata e ritorno
    arc(p, 1085, 500, 205, 222, 308)
    arc(p, 1085, 500, 205, 42, 122)
    # monete del credito
    sx = 1330
    for cy in (620, 578, 536):
        p.R([sx - 105, cy - 30, sx + 105, cy + 30], rad=30, fill=WHITE, outline=p.a, w=8)
    p.C(sx, 430, 72, fill=WHITE, outline=p.a, w=8)
    p.C(sx, 430, 48, fill=p.t, outline=p.a, w=5)
    p.L([(sx - 22, 430), (sx - 5, 448), (sx + 24, 412)], w=9)
