# Passi per tools/steps_strip.py (--steps-file), articolo News "inventario del salone" (24.12.2026).
# giorno: un solo giorno scelto sul calendario · scaffale_diviso: tre zone (uso in salone, banco, accessori) · conta: tubi e stanghette · data: flacone, data e orologio
# lista: quantita' e valore per riga · minimo: livello minimo sullo scaffale e carrello.
# Nessuna parola, nessun prodotto riconoscibile.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_icons import WHITE, GREY
from news_icon_stock_count import _flacone, _barattolo, _tubo, TONE


def giorno(p):  # calendario con un solo giorno scelto
    p.R([150, 120, 550, 490], rad=24, fill=WHITE, outline=p.a, w=8)
    p.R([150, 120, 550, 195], rad=24, fill=p.a)
    p.R([150, 170, 550, 195], fill=p.a)
    for x in (240, 460): p.L([(x, 96), (x, 146)], w=14)
    for r in range(4):
        for c in range(6):
            if (r, c) != (3, 3): p.C(200 + c * 60, 238 + r * 62, 9, fill=GREY)
    p.C(380, 424, 40, fill=p.a)
    p.L([(362, 424), (375, 438), (399, 410)], w=9, c=WHITE)


def scaffale_diviso(p):
    for i in range(3):
        x0 = 78 + i * 188
        p.R([x0, 130, x0 + 168, 470], rad=18, fill=WHITE, outline=p.a, w=7)
        p.R([x0, 130, x0 + 168, 176], rad=18, fill=(p.a, TONE, GREY)[i])
        for y in (320, 460):
            p.L([(x0 + 14, y), (x0 + 154, y)], w=6)
    for y in (317, 457):
        for k in range(3): _tubo(p, 94 + k * 46, y, fill=TONE if k == 1 else WHITE)
        for k in range(2): _flacone(p, 294 + k * 62, y, h=80, fill=TONE if k else WHITE)
    for y in (317, 457):  # pettini generici
        p.R([474, y - 78, 604, y - 54], rad=8, fill=p.a)
        for k in range(8): p.L([(484 + k * 16, y - 56), (484 + k * 16, y - 18)], w=6)


def conta(p):
    for k in range(5):
        _tubo(p, 96 + k * 62, 290, h=150, w=50, fill=TONE if k % 2 else WHITE)
    p.L([(80, 298), (420, 298)], w=8)
    # contati: gruppo da cinque
    for k in range(4): p.L([(120 + k * 40, 350), (120 + k * 40, 460)], w=11)
    p.L([(98, 450), (264, 360)], w=11)
    # aperto, a parte
    p.L([(470, 140), (470, 470)], w=5, c=GREY)
    _flacone(p, 520, 380, h=200, w=96)
    p.R([530, 290, 606, 370], rad=8, fill=TONE)
    p.L([(530, 290), (606, 290)], w=6)


def data(p):
    _flacone(p, 130, 460, h=270, w=150)
    p.R([156, 290, 254, 400], rad=10, fill=TONE)
    p.L([(172, 326), (238, 326)], w=8); p.L([(172, 360), (218, 360)], w=8)
    p.C(300, 372, 74, outline=p.a, w=11, fill=None)
    p.L([(350, 426), (398, 474)], w=20)
    p.R([430, 150, 600, 310], rad=18, fill=WHITE, outline=p.a, w=7)
    p.R([430, 150, 600, 194], rad=18, fill=p.a)
    for r in range(2):
        for c in range(4):
            on = r == 1 and c == 2
            p.C(462 + c * 35, 226 + r * 44, 11, fill=p.a if on else GREY)
    p.C(516, 408, 56, fill=WHITE, outline=p.a, w=7)
    p.L([(516, 408), (516, 372)], w=7); p.L([(516, 408), (542, 420)], w=7)


def lista(p):
    p.R([130, 110, 570, 490], rad=22, fill=WHITE, outline=p.a, w=7)
    p.R([270, 86, 430, 136], rad=12, fill=p.a)
    for i in range(4):
        y = 190 + i * 74
        p.R([160, y - 22, 204, y + 22], rad=8, fill=(TONE, WHITE, GREY, TONE)[i], outline=p.a, w=5)
        p.L([(226, y), (340 - (i % 2) * 24, y)], w=8, c=GREY)
        for k in range((3, 1, 4, 2)[i]): p.L([(376 + k * 16, y - 16), (376 + k * 16, y + 16)], w=6)
        for k in range(2): p.C(490 + k * 22, y, 17, fill=TONE if k else WHITE, outline=p.a, w=5)


def minimo(p):
    p.R([80, 130, 330, 470], rad=18, fill=WHITE, outline=p.a, w=7)
    p.L([(94, 460), (316, 460)], w=6)
    for k in range(3): _flacone(p, 104 + k * 72, 456, h=(210, 80, 170)[k], w=54, fill=TONE if k != 1 else WHITE)
    for k in range(9): p.L([(66 + k * 32, 318), (84 + k * 32, 318)], w=8)
    p.L([(362, 318), (420, 318)], w=8); p.poly([(446, 318), (416, 300), (416, 336)], p.a)
    # carrello
    p.L([(448, 226), (480, 226), (510, 380), (616, 380)], w=9)
    p.poly([(488, 256), (640, 256), (616, 346), (505, 346)], p.a)
    p.poly([(500, 266), (627, 266), (609, 336), (513, 336)], TONE)
    p.C(526, 416, 17, fill=p.a); p.C(602, 416, 17, fill=p.a)


STEPS = {f.__name__: f for f in (giorno, scaffale_diviso, conta, data, lista, minimo)}
