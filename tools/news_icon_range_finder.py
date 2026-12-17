# Icona copertina News "range_finder" (17.12.2026): quale linea per quale capello.
# Tre tondi con una ciocca (liscia, mossa, riccia), ognuno collegato con una freccia alla pagina della sua linea.
# Nessun testo, nessun logo, nessuna persona, nessun prodotto riconoscibile.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY

TONE = "#c9cde0"


def _ciocca(p, cx, cy, kind):
    if kind == 2:  # riccia: due spirali con anelli visibili
        for k, col in ((-1, GREY), (1, p.a)):
            for i in range(0, 601):
                t = i / 600.0
                a = t * math.pi * 10
                x = cx + k * 30 + 19 * math.sin(a)
                y = cy - 50 + 100 * t + 13 * math.cos(a)
                p.C(x, y, 3.5, fill=col)
        return
    for k in range(-2, 3):
        col = p.a if k % 2 == 0 else GREY
        for i in range(0, 401):
            t = i / 400.0
            x = cx + k * 17 + (11 * math.sin(t * math.pi * 3) if kind == 1 else 0)
            p.C(x, cy - 60 + 120 * t, 4, fill=col)


def draw(p):
    for i in range(3):
        cy = 300 + i * 200
        # ciocca nel tondo
        p.C(800, cy, 88, fill=WHITE, outline=p.a, w=8)
        _ciocca(p, 800, cy, i)
        # freccia
        p.L([(912, cy), (1010, cy)], w=8)
        p.poly([(1034, cy), (1006, cy - 18), (1006, cy + 18)], p.a)
        # pagina della linea: fascia, righe e tre passi della routine
        x0, y0, x1, y1 = 1060, cy - 84, 1470, cy + 84
        p.R([x0, y0, x1, y1], rad=24, fill=WHITE, outline=p.a, w=8)
        p.R([x0 + 24, y0 + 26, x0 + 140, y1 - 26], rad=14, fill=p.a if i == 1 else TONE)
        p.L([(x0 + 170, y0 + 46), (x0 + 340, y0 + 46)], w=11)
        p.L([(x0 + 170, y0 + 76), (x0 + 372, y0 + 76)], w=7, c=GREY)
        for k in range(3):
            cx = x0 + 184 + k * 66
            p.C(cx, y0 + 124, 15, fill=p.a if k <= 0 else WHITE, outline=p.a, w=5)
            if k < 2:
                p.L([(cx + 22, y0 + 124), (cx + 44, y0 + 124)], w=5, c=GREY)
