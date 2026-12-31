# Icona copertina News "home_questions" (31.12.2026): domande tra le ciocche di capelli che aprono la chat.
# Ciocche orizzontali ondulate che si aprono attorno a un fumetto con punto di domanda; due fumetti piccoli di domande
# e uno di risposta. Per articoli su domande frequenti, clichAIr, consulenza online.
# Nessun testo (il punto di domanda e' disegnato), nessuna persona, nessun prodotto.
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY

TONE = "#c9cde0"


def _domanda(p, cx, cy, k, c):  # punto di domanda disegnato: arco, gambo, punto
    r = 40 * k; w = max(4, round(19 * k))
    pts = [(cx + r * math.cos(math.radians(a)), cy - 34 * k + r * math.sin(math.radians(a))) for a in range(190, 416, 4)]
    pts += [(cx + 6 * k, cy + 18 * k), (cx, cy + 34 * k)]
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 1.5))
        for j in range(n + 1):
            p.C(x0 + (x1 - x0) * j / n, y0 + (y1 - y0) * j / n, w / 2, fill=c)
    p.C(cx, cy + 68 * k, w * .62, fill=c)


def _ciocche(p, x0, x1, base, n, passo, w, apri):
    # n fili paralleli; apri = (cx, semilarghezza, semialtezza) zona da lasciare libera
    cx, hw, hh = apri
    for i in range(n):
        o = (i - (n - 1) / 2) * passo
        c = [p.a, TONE, GREY, p.a, TONE][i % 5]
        pts = []
        for s in range(0, 121):
            x = x0 + (x1 - x0) * s / 120
            y = base + o + 26 * math.sin((x - x0) / 118 + i * .10)
            u = max(0.0, 1 - abs(x - cx) / hw); u = u * u * (3 - 2 * u)
            pts.append((x, y + (hh * u) * (1 if o >= 0 else -1)))
        p.L(pts, w=w, c=c)


def draw(p):
    _ciocche(p, 720, 1500, 500, 14, 23, 7, (1110, 400, 132))
    # fumetto grande con la domanda
    p.R([950, 372, 1270, 594], rad=54, fill=p.a)
    p.poly([(1010, 580), (1092, 580), (1000, 652)], p.a)
    _domanda(p, 1110, 478, .92, WHITE)
    # domanda piccola e risposta
    p.R([770, 232, 990, 322], rad=36, fill=WHITE, outline=p.a, w=7)
    p.poly([(812, 316), (860, 316), (806, 354)], p.a)
    p.L([(812, 277), (948, 277)], w=10, c=GREY)
    p.R([1226, 668, 1478, 776], rad=36, fill=WHITE, outline=p.a, w=7)
    p.poly([(1386, 674), (1434, 674), (1440, 636)], p.a)
    p.L([(1266, 704), (1438, 704)], w=10, c=p.a)
    p.L([(1266, 738), (1390, 738)], w=10, c=GREY)
