# Icona copertina News "shade_chart" (30.11.2026): cartella colori ordinabile.
# Griglia di nuance (righe = altezza di tono, colonne = riflesso), stelle sulle nuance gia' ordinate,
# una nuance scelta con il numero dei tubi, flacone di ossidante a destra con indicatore del livello.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY

def star(p, cx, cy, r, c):
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36); rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    p.poly(pts, c)

def draw(p):
    x0, y0, cw, ch, gx, gy = 700, 250, 118, 84, 22, 26
    # intestazione colonne e righe
    for c in range(4):
        x = x0 + 70 + c * (cw + gx)
        p.L([(x + 30, y0 - 4), (x + cw - 30, y0 - 4)], w=7, c=GREY)
    stars = {(0, 0), (0, 2), (1, 1), (2, 0), (2, 3)}
    for r in range(4):
        y = y0 + 30 + r * (ch + gy)
        p.R([x0, y + 14, x0 + 44, y + ch - 14], rad=10, fill=p.a)
        for c in range(4):
            x = x0 + 70 + c * (cw + gx)
            on = (r == 1 and c == 2)
            p.R([x, y, x + cw, y + ch], rad=18, fill=p.a if on else WHITE, outline=p.a, w=6)
            p.L([(x + 34, y + 34), (x + cw - 34, y + 34)], w=9, c=WHITE if on else p.a)
            p.L([(x + 42, y + 58), (x + cw - 42, y + 58)], w=6, c=GREY if not on else p.t)
            if (r, c) in stars:
                star(p, x + 20, y + 20, 11, p.a if not on else WHITE)
            if on:
                p.C(x + cw - 4, y + 4, 26, fill=WHITE, outline=p.a, w=6)
                p.L([(x + cw - 4, y - 8), (x + cw - 4, y + 16)], w=6)  # cifra stilizzata
    # flacone ossidante 1000 ml con livello
    bx = 1330
    p.R([bx + 30, 300, bx + 90, 336], rad=8, fill=p.a)
    p.R([bx, 334, bx + 120, 660], rad=28, fill=WHITE, outline=p.a, w=8)
    p.R([bx + 16, 470, bx + 104, 644], rad=16, fill=p.t)
    for k, yy in enumerate((400, 440, 480, 520, 560, 600)):
        p.L([(bx + 120 - 30, yy), (bx + 120 - 12, yy)], w=5)
