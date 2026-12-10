# Passi per tools/steps_strip.py (--steps-file), articolo News "pagine dei marchi" (10.12.2026).
# menu_marchi: barra del menu con l'ultima voce (Marchi) evidenziata e il puntatore.
# scopri_logo: riquadro del marchio nell'elenco collezioni, logo e collegamento con freccia nel cerchio.
# scopri_testata: testata di una collezione con il pulsante scuro a pillola sotto l'introduzione.
# pagina_marchio: pagina del marchio con fascia, indice a 4 sezioni e schede delle linee.
# Nessuna parola, nessun logo vero, nessun prodotto riconoscibile.
WHITE = "#ffffff"
GREY = "#b9b4ab"
TONE = "#c9cde0"


def _cursor(p, x, y):
    p.poly([(x, y), (x, y + 70), (x + 18, y + 54), (x + 32, y + 84), (x + 46, y + 77), (x + 32, y + 48), (x + 56, y + 46)],
           fill=WHITE, outline=p.a, w=5)


def menu_marchi(p):
    p.R([90, 150, 610, 230], rad=20, fill=WHITE, outline=p.a, w=7)
    xs = [(112, 162), (176, 226), (240, 290), (304, 354), (368, 418), (432, 482)]
    for a, b in xs:
        p.L([(a, 190), (b, 190)], w=8, c=GREY)
    p.R([500, 166, 594, 214], rad=24, fill=p.a)
    p.L([(520, 190), (574, 190)], w=8, c=WHITE)
    # pagina che si apre sotto: riquadri delle aree
    p.R([150, 270, 550, 480], rad=24, fill=WHITE, outline=p.a, w=6)
    for r in range(2):
        for c in range(3):
            x = 180 + c * 120; y = 295 + r * 90
            p.R([x, y, x + 100, y + 70], rad=12, fill=TONE if (r, c) != (1, 2) else p.a)
    _cursor(p, 548, 196)


def scopri_logo(p):
    p.R([110, 130, 590, 470], rad=28, fill=WHITE, outline=p.a, w=7)
    # logo del marchio (riquadro pieno senza scritte)
    p.R([150, 170, 330, 260], rad=14, fill=p.a)
    p.L([(180, 215), (300, 215)], w=12, c=WHITE)
    # collegamento: linea del verbo + nome a contorno + freccia nel cerchio
    p.L([(150, 310), (210, 310)], w=9, c=p.a)
    p.R([224, 292, 330, 328], rad=8, outline=p.a, w=4)
    p.C(362, 310, 22, fill=p.a)
    p.L([(350, 310), (372, 310)], w=5, c=WHITE)
    p.poly([(376, 310), (364, 301), (364, 319)], WHITE)
    # pulsanti delle linee a destra
    for i in range(4):
        y = 175 + i * 70
        p.R([400, y, 560, y + 48], rad=24, fill=WHITE, outline=p.a, w=5)
        p.L([(425, y + 24), (520, y + 24)], w=7, c=GREY)
    p.R([150, 380, 360, 430], rad=24, fill=TONE)
    _cursor(p, 372, 318)


def scopri_testata(p):
    p.R([100, 130, 600, 470], rad=28, fill=WHITE, outline=p.a, w=7)
    p.L([(140, 185), (360, 185)], w=16, c=p.a)                       # titolo della collezione
    p.L([(140, 230), (400, 230)], w=7, c=GREY)
    p.L([(140, 255), (370, 255)], w=7, c=GREY)
    # pulsante scuro a pillola
    p.R([140, 290, 380, 346], rad=28, fill=p.a)
    p.L([(168, 318), (310, 318)], w=8, c=WHITE)
    p.poly([(352, 318), (334, 306), (334, 330)], WHITE)
    # scorciatoie a larghezza uguale
    for c in range(3):
        x = 140 + c * 130
        p.R([x, 380, x + 115, 420], rad=20, fill=WHITE, outline=p.a, w=4)
    # illustrazione d'area a destra
    p.R([430, 170, 570, 330], rad=20, fill=TONE)
    p.C(500, 240, 38, fill=WHITE)
    _cursor(p, 330, 324)


def pagina_marchio(p):
    x0, y0, x1, y1 = 130, 110, 570, 500
    p.R([x0, y0, x1, y1], rad=26, fill=WHITE, outline=p.a, w=7)
    p.R([x0, y0, x1, y0 + 90], rad=26, fill=p.a)
    p.R([x0, y0 + 60, x1, y0 + 90], fill=p.a)
    p.L([(x0 + 34, y0 + 45), (x0 + 210, y0 + 45)], w=11, c=WHITE)
    for k in range(4):
        cx = x0 + 46 + k * 100
        p.C(cx, y0 + 125, 13, fill=p.a if k == 1 else WHITE, outline=p.a, w=4)
        p.L([(cx + 22, y0 + 125), (cx + 66, y0 + 125)], w=5, c=GREY)
    for r in range(2):
        for c in range(2):
            sx = x0 + 34 + c * 196; sy = y0 + 165 + r * 110
            p.R([sx, sy, sx + 176, sy + 95], rad=14, fill=WHITE, outline=p.a, w=4)
            p.R([sx + 12, sy + 12, sx + 62, sy + 83], rad=8, fill=TONE)
            p.L([(sx + 76, sy + 34), (sx + 156, sy + 34)], w=7, c=p.a)
            p.L([(sx + 76, sy + 60), (sx + 136, sy + 60)], w=5, c=GREY)


STEPS = {"menu_marchi": menu_marchi, "scopri_logo": scopri_logo,
         "scopri_testata": scopri_testata, "pagina_marchio": pagina_marchio}
