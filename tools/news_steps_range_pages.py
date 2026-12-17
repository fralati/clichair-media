# Passi per tools/steps_strip.py (--steps-file), articolo News "pagine delle linee" (17.12.2026).
# menu_marchi e linea_testata: ripresi da news_steps_brand_pages.py.
# scegli_linea: riquadro del marchio nell'elenco collezioni, con una delle linee a destra scelta.
# pagina_linea: pagina della linea con testata e pulsante, indice a 4 sezioni, passi della routine e prodotti.
# Nessuna parola, nessun logo vero, nessun prodotto riconoscibile.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_steps_brand_pages import WHITE, GREY, TONE, _cursor, menu_marchi, scopri_testata


def scegli_linea(p):
    p.R([110, 130, 590, 470], rad=28, fill=WHITE, outline=p.a, w=7)
    p.R([150, 170, 330, 260], rad=14, fill=TONE)
    p.L([(180, 215), (300, 215)], w=12, c=WHITE)
    p.L([(150, 310), (300, 310)], w=8, c=GREY)
    p.L([(150, 340), (260, 340)], w=8, c=GREY)
    for i in range(4):
        y = 175 + i * 70
        on = i == 1
        p.R([380, y, 560, y + 48], rad=24, fill=p.a if on else WHITE, outline=p.a, w=5)
        p.L([(408, y + 24), (510, y + 24)], w=7, c=WHITE if on else GREY)
    _cursor(p, 520, 276)


def pagina_linea(p):
    x0, y0, x1, y1 = 130, 100, 570, 510
    p.R([x0, y0, x1, y1], rad=26, fill=WHITE, outline=p.a, w=7)
    p.R([x0, y0, x1, y0 + 120], rad=26, fill=p.a)
    p.R([x0, y0 + 80, x1, y0 + 120], fill=p.a)
    p.L([(x0 + 34, y0 + 38), (x0 + 230, y0 + 38)], w=12, c=WHITE)
    p.R([x0 + 34, y0 + 66, x0 + 170, y0 + 98], rad=16, fill=WHITE)
    p.R([x0 + 300, y0 + 24, x0 + 404, y0 + 98], rad=12, fill=TONE)
    for k in range(4):
        cx = x0 + 46 + k * 100
        p.C(cx, y0 + 152, 12, fill=p.a if k == 1 else WHITE, outline=p.a, w=4)
        p.L([(cx + 22, y0 + 152), (cx + 64, y0 + 152)], w=5, c=GREY)
    # passi della routine
    for k in range(3):
        cx = x0 + 90 + k * 130
        p.C(cx, y0 + 222, 32, fill=TONE)
        p.poly([(cx, y0 + 198), (cx - 12, y0 + 226), (cx + 12, y0 + 226)], p.a)
        p.C(cx, y0 + 228, 12, fill=p.a)
        if k < 2:
            p.L([(cx + 46, y0 + 222), (cx + 84, y0 + 222)], w=5)
    # prodotti della linea
    for c in range(3):
        sx = x0 + 34 + c * 130
        p.R([sx, y0 + 280, sx + 112, y0 + 384], rad=14, fill=WHITE, outline=p.a, w=4)
        p.R([sx + 14, y0 + 294, sx + 98, y0 + 344], rad=8, fill=TONE)
        p.L([(sx + 20, y0 + 364), (sx + 80, y0 + 364)], w=6, c=p.a)


STEPS = {"menu_marchi": menu_marchi, "scegli_linea": scegli_linea,
         "linea_testata": scopri_testata, "pagina_linea": pagina_linea}
