# Icona copertina News "ingredient" (22.12.2026): articoli sugli ingredienti, tema ingredients.
# Beuta con liquido e bollicine, molecola a esagoni e foglia. Nessun testo, nessun prodotto riconoscibile.
import math

WHITE = "#ffffff"
TONE = "#a9cdd2"


def hexagon(cx, cy, r):
    return [(cx + r * math.cos(math.radians(60 * k - 90)), cy + r * math.sin(math.radians(60 * k - 90))) for k in range(6)]


def curve(a, c, b, n=40):
    return [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * c[0] + t * t * b[0],
             (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * c[1] + t * t * b[1]) for t in (k / n for k in range(n + 1))]


def draw(p):
    # beuta
    body = [(880, 270), (880, 440), (735, 710), (752, 758), (1128, 758), (1145, 710), (1000, 440), (1000, 270)]
    p.poly(body, WHITE)
    p.poly([(810, 570), (1070, 570), (1145, 710), (1128, 758), (752, 758), (735, 710)], TONE)
    p.L([(810, 570), (1070, 570)], w=7)
    p.L(body, w=10)
    p.R([848, 236, 1032, 278], rad=21, fill=WHITE, outline=p.a, w=9)
    for cx, cy, r in ((860, 660, 20), (950, 700, 14), (1000, 630, 26), (930, 520, 13), (955, 465, 9)):
        p.C(cx, cy, r, fill=WHITE, outline=p.a, w=6)
    # molecola
    r = 82; dx = r * math.sqrt(3)
    h1, h2 = (1215, 372), (1215 + dx, 372)
    for cx, cy in (h1, h2):
        h = hexagon(cx, cy, r); p.poly(h, WHITE)
    for cx, cy in (h1, h2):
        h = hexagon(cx, cy, r); p.L(h + h[:2], w=9)
    a = hexagon(*h1, r - 22); p.L([a[1], a[2]], w=6); p.L([a[3], a[4]], w=6); p.L([a[5], a[0]], w=6)
    top = hexagon(*h2, r)[0]; low = hexagon(*h1, r)[3]
    p.L([top, (top[0], top[1] - 48)], w=9); p.C(top[0], top[1] - 62, 22, fill=p.a)
    p.L([low, (low[0], low[1] + 44)], w=9); p.C(low[0], low[1] + 58, 22, fill=TONE, outline=p.a, w=7)
    # foglia
    s, e = (1225, 750), (1440, 570)
    leaf = curve(s, (1210, 580), e) + curve(e, (1440, 750), s)
    p.poly(leaf, TONE); p.L(leaf + leaf[:2], w=9)
    p.L([(1190, 780), (1385, 616)], w=8)
    for x, y, ux, uy, vx, vy in ((1282, 703, 1278, 655, 1330, 706), (1334, 659, 1332, 614, 1380, 660)):
        p.L([(ux, uy), (x, y), (vx, vy)], w=6)
