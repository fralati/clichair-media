# Icona copertina News "store_credit" (5.12.2026): credito negozio sul conto PRO usato al checkout.
# Scheda del conto con saldo (barra piena) e pila di monete, freccia verso il carrello con spunta.
# Nessun testo, nessuna cifra, nessun simbolo di valuta.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY


def coin(p, cx, cy, r):
    p.C(cx, cy, r, fill=WHITE, outline=p.a, w=7)
    p.C(cx, cy, r - 18, fill=p.t, outline=p.a, w=4)


def draw(p):
    # scheda del conto (account del salone)
    x0, y0, x1, y1 = 620, 290, 1020, 600
    p.R([x0, y0, x1, y1], rad=30, fill=WHITE, outline=p.a, w=8)
    p.R([x0, y0, x1, y0 + 70], rad=30, fill=p.a)
    p.R([x0, y0 + 40, x1, y0 + 70], fill=p.a)
    p.C(x0 + 50, y0 + 35, 16, fill=WHITE)                       # avatar stilizzato del salone
    p.L([(x0 + 85, y0 + 35), (x0 + 200, y0 + 35)], w=8, c=WHITE)
    # saldo: barra piena
    p.R([x0 + 40, y0 + 120, x1 - 40, y0 + 160], rad=20, fill=p.t, outline=p.a, w=6)
    p.R([x0 + 46, y0 + 126, x0 + 260, y0 + 154], rad=14, fill=p.a)
    p.L([(x0 + 40, y0 + 210), (x0 + 230, y0 + 210)], w=9, c=GREY)
    p.L([(x0 + 40, y0 + 250), (x0 + 170, y0 + 250)], w=9, c=GREY)
    # pila di monete sulla scheda
    sx = x1 - 50
    for cy in (y1 + 50, y1 + 18, y1 - 14):
        p.R([sx - 75, cy - 26, sx + 75, cy + 26], rad=26, fill=WHITE, outline=p.a, w=7)
    coin(p, sx, y1 - 90, 52)
    # freccia verso il carrello
    p.L([(1110, 470), (1250, 470)], w=12)
    p.poly([(1285, 470), (1240, 438), (1240, 502)], p.a)
    # carrello
    p.L([(1300, 380), (1340, 380), (1385, 560), (1500, 560)], w=11)
    p.R([1350, 410, 1520, 520], rad=14, fill=WHITE, outline=p.a, w=8)
    p.L([(1395, 465), (1425, 492), (1478, 438)], w=11)
    p.C(1400, 600, 18, fill=p.a)
    p.C(1480, 600, 18, fill=p.a)
