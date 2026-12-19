# Icona copertina News "dhl_delivery" (19.12.2026): consegna gestita dal cliente.
# Pacco con etichetta a barre, percorso tratteggiato che curva verso un segnaposto (nuovo indirizzo),
# telefono con spunta (conferma per SMS). Nessun testo, nessun logo, nessun colore del corriere.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY


def draw(p):
    # pacco in prospettiva
    x0, y0, w, h, dx, dy = 700, 470, 260, 200, 60, -50
    p.poly([(x0, y0), (x0 + dx, y0 + dy), (x0 + w + dx, y0 + dy), (x0 + w, y0)], "#cfd5ea")
    p.L([(x0, y0), (x0 + dx, y0 + dy), (x0 + w + dx, y0 + dy), (x0 + w, y0)], w=8)
    p.poly([(x0 + w, y0), (x0 + w + dx, y0 + dy), (x0 + w + dx, y0 + h + dy), (x0 + w, y0 + h)], "#b9c1df")
    p.L([(x0 + w, y0 + h), (x0 + w + dx, y0 + h + dy), (x0 + w + dx, y0 + dy)], w=8)
    p.R([x0, y0, x0 + w, y0 + h], rad=6, fill=WHITE, outline=p.a, w=8)
    p.L([(x0 + w / 2, y0), (x0 + w / 2, y0 + 60)], w=8)
    lx, ly = x0 + 36, y0 + 90
    p.R([lx, ly, lx + 130, ly + 76], rad=8, fill=p.t, outline=p.a, w=5)
    for i in range(9):
        xx = lx + 16 + i * 12
        p.L([(xx, ly + 16), (xx, ly + 60)], w=4 if i % 3 else 6)
    # percorso tratteggiato che curva verso il segnaposto
    pts = []
    for k in range(0, 61):
        t = k / 60
        bx = (1 - t) ** 2 * 1000 + 2 * (1 - t) * t * 1150 + t ** 2 * 1300
        by = (1 - t) ** 2 * 400 + 2 * (1 - t) * t * 250 + t ** 2 * 330
        pts.append((bx, by))
    for k in range(0, 60, 6):
        p.L(pts[k:k + 4], w=9)
    # segnaposto (nuovo indirizzo)
    cx, cy = 1330, 360
    p.C(cx, cy - 20, 62, fill=p.a)
    p.poly([(cx - 52, cy + 12), (cx + 52, cy + 12), (cx, cy + 100)], p.a)
    p.C(cx, cy - 20, 26, fill=WHITE)
    # telefono con spunta (conferma per SMS)
    tx, ty = 1150, 520
    p.R([tx, ty, tx + 150, ty + 250], rad=26, fill=WHITE, outline=p.a, w=8)
    p.L([(tx + 55, ty + 225), (tx + 95, ty + 225)], w=6)
    p.R([tx + 22, ty + 40, tx + 128, ty + 196], rad=10, fill=p.t)
    p.C(tx + 75, ty + 118, 34, fill=p.a)
    p.L([(tx + 58, ty + 118), (tx + 71, ty + 132), (tx + 94, ty + 104)], w=8, c=WHITE)
    # fumetto del messaggio
    p.R([tx + 120, ty - 40, tx + 260, ty + 40], rad=20, fill=WHITE, outline=p.a, w=6)
    p.poly([(tx + 140, ty + 34), (tx + 170, ty + 34), (tx + 128, ty + 70)], p.a)
    p.L([(tx + 145, ty - 10), (tx + 235, ty - 10)], w=7, c=GREY)
    p.L([(tx + 145, ty + 14), (tx + 205, ty + 14)], w=7, c=GREY)
