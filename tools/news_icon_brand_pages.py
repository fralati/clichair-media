# Icona copertina News "brand_pages" (10.12.2026): pagine dei marchi.
# Pila di pagine (una per marchio) con quella davanti aperta: fascia scura in alto, indice a 4 sezioni,
# schede delle linee con riquadro immagine, e un collegamento a pillola con freccia nel cerchio che porta dentro.
# Nessun testo, nessun logo, nessun prodotto riconoscibile.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY

TONE = "#c9cde0"


def draw(p):
    # pagine dietro (gli altri marchi)
    for i, (dx, dy) in enumerate(((96, -66), (64, -44), (32, -22))):
        x0, y0 = 760 + dx, 250 + dy
        p.R([x0, y0, x0 + 520, y0 + 520], rad=30, fill=WHITE, outline=p.a, w=6)
        p.R([x0, y0, x0 + 520, y0 + 56], rad=30, fill=TONE)
        p.R([x0, y0 + 30, x0 + 520, y0 + 56], fill=TONE)
    # pagina davanti
    x0, y0, x1, y1 = 760, 250, 1280, 770
    p.R([x0, y0, x1, y1], rad=30, fill=WHITE, outline=p.a, w=8)
    p.R([x0, y0, x1, y0 + 120], rad=30, fill=p.a)
    p.R([x0, y0 + 80, x1, y0 + 120], fill=p.a)
    p.L([(x0 + 44, y0 + 50), (x0 + 250, y0 + 50)], w=12, c=WHITE)       # titolo del marchio
    p.L([(x0 + 44, y0 + 84), (x0 + 180, y0 + 84)], w=7, c=TONE)
    # indice a 4 sezioni (pallini numerati senza cifre)
    for k in range(4):
        cx = x0 + 60 + k * 120
        p.C(cx, y0 + 160, 15, fill=p.a if k == 1 else WHITE, outline=p.a, w=5)
        p.L([(cx + 26, y0 + 160), (cx + 80, y0 + 160)], w=6, c=GREY)
    # schede delle linee (2 x 2)
    for r in range(2):
        for c in range(2):
            sx = x0 + 44 + c * 230; sy = y0 + 210 + r * 150
            p.R([sx, sy, sx + 200, sy + 125], rad=16, fill=WHITE, outline=p.a, w=5)
            p.R([sx + 14, sy + 14, sx + 76, sy + 110], rad=10, fill=TONE)
            p.L([(sx + 92, sy + 42), (sx + 176, sy + 42)], w=8, c=p.a)
            p.L([(sx + 92, sy + 70), (sx + 160, sy + 70)], w=6, c=GREY)
            p.L([(sx + 92, sy + 92), (sx + 140, sy + 92)], w=6, c=GREY)
    # collegamento "scopri" a pillola con freccia nel cerchio, che entra nella pagina
    bx0, by0, bx1, by1 = 1150, 690, 1470, 770
    p.R([bx0, by0, bx1, by1], rad=40, fill=WHITE, outline=p.a, w=7)
    p.L([(bx0 + 40, 730), (bx0 + 180, 730)], w=10, c=p.a)
    p.C(bx1 - 48, 730, 28, fill=p.a)
    p.L([(bx1 - 62, 730), (bx1 - 34, 730)], w=6, c=WHITE)
    p.poly([(bx1 - 30, 730), (bx1 - 44, 719), (bx1 - 44, 741)], WHITE)
