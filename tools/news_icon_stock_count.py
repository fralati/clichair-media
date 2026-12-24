# Icona copertina News "stock_count" (24.12.2026): inventario del salone.
# Scaffale a tre ripiani con flaconi, tubi e barattoli generici, davanti una lista di conteggio con spunte e matita.
# Nessun testo, nessun logo, nessuna persona, nessun prodotto riconoscibile.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY

TONE = "#dcc9a0"


def _flacone(p, x, base, h=96, w=44, fill=WHITE):
    p.R([x, base - h, x + w, base], rad=10, fill=fill, outline=p.a, w=6)
    p.R([x + w * .28, base - h - 20, x + w * .72, base - h], rad=4, fill=p.a)


def _barattolo(p, x, base, w=76, h=54, fill=WHITE):
    p.R([x, base - h, x + w, base], rad=10, fill=fill, outline=p.a, w=6)
    p.R([x - 4, base - h - 16, x + w + 4, base - h + 4], rad=6, fill=p.a)


def _tubo(p, x, base, h=88, w=36, fill=WHITE):
    p.poly([(x, base - h), (x + w, base - h), (x + w - 6, base - 16), (x + 6, base - 16)], p.a)
    p.poly([(x + 6, base - h + 7), (x + w - 6, base - h + 7), (x + w - 11, base - 22), (x + 11, base - 22)], fill)
    p.R([x + 7, base - 18, x + w - 7, base], rad=3, fill=p.a)


def draw(p):
    # scaffale
    p.R([760, 236, 1230, 770], rad=20, fill=WHITE, outline=p.a, w=9)
    rip = [400, 570, 740]
    for y in rip:
        p.L([(764, y), (1226, y)], w=9)
    b = 394
    for i, x in enumerate((792, 850, 908, 966)):
        _flacone(p, x, b, fill=TONE if i in (0, 2) else WHITE)
    for i, x in enumerate((1040, 1134)):
        _barattolo(p, x, b, fill=TONE if i else WHITE)
    b = 564
    for i in range(9):
        _tubo(p, 790 + i * 47, b, fill=(TONE, WHITE, GREY)[i % 3])
    b = 734
    for i, x in enumerate((792, 886)):
        _barattolo(p, x, b, fill=WHITE if i else TONE)
    _flacone(p, 984, b, fill=WHITE)
    # lista di conteggio
    x0, y0, x1, y1 = 1070, 350, 1420, 790
    p.R([x0 - 14, y0 - 14, x1 + 14, y1 + 14], rad=34, fill=p.t)
    p.R([x0, y0, x1, y1], rad=24, fill=WHITE, outline=p.a, w=9)
    p.R([x0 + 105, y0 - 26, x1 - 105, y0 + 30], rad=14, fill=p.a)
    for i in range(5):
        y = y0 + 92 + i * 68
        done = i < 3
        p.R([x0 + 36, y - 20, x0 + 76, y + 20], rad=9, fill=p.a if done else WHITE, outline=p.a, w=6)
        if done:
            p.L([(x0 + 45, y), (x0 + 53, y + 9), (x0 + 67, y - 9)], w=6, c=WHITE)
        p.L([(x0 + 100, y), (x0 + (215, 190, 225, 180, 205)[i], y)], w=9, c=p.a if done else GREY)
        for k in range((4, 2, 3, 0, 0)[i]):  # stanghette del conteggio
            p.L([(x0 + 252 + k * 17, y - 15), (x0 + 252 + k * 17, y + 15)], w=6)
    # matita
    p.poly([(1392, 700), (1424, 726), (1510, 620), (1478, 594)], p.a)
    p.poly([(1401, 700), (1422, 717), (1486, 638), (1465, 621)], TONE)
    p.poly([(1392, 700), (1424, 726), (1376, 746)], p.a)
