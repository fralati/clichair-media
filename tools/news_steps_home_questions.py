# Passi per tools/steps_strip.py (--steps-file), articolo News "15 domande in homepage" (31.12.2026).
# home_domande: homepage con foto in alto e ciocche con le domande sotto; tocca_domanda: una domanda accesa tra i capelli
# con il cursore; chat_risposta: chat aperta con domanda gia' inviata e risposta; chat_dettagli: la conversazione continua.
# Nessuna parola, nessun logo, nessuna persona, nessun prodotto riconoscibile.
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_steps_brand_pages import WHITE, GREY, TONE, _cursor


def _filo(p, x0, x1, y, c, w=5, f=60.0, a=9, cx=None, hw=1, hh=0):
    pts = []
    for s in range(81):
        x = x0 + (x1 - x0) * s / 80
        u = 0 if cx is None else max(0.0, 1 - abs(x - cx) / hw)
        pts.append((x, y + a * math.sin((x - x0) / f) + hh * u * u * (3 - 2 * u)))
    p.L(pts, w=w, c=c)


def home_domande(p):
    x0, y0, x1, y1 = 120, 100, 580, 510
    p.R([x0, y0, x1, y1], rad=26, fill=WHITE, outline=p.a, w=7)
    p.R([x0 + 24, y0 + 24, x1 - 24, y0 + 170], rad=16, fill=TONE)
    p.R([x0 + 110, y0 + 112, x1 - 110, y0 + 148], rad=18, fill=WHITE)
    p.L([(x0 + 134, y0 + 130), (x0 + 250, y0 + 130)], w=6, c=GREY)
    for r in range(3):
        y = y0 + 222 + r * 62
        for k in (-17, 17):
            _filo(p, x0 + 22, x1 - 22, y + k, TONE if k < 0 else GREY, w=4)
        for k, (a, b) in enumerate(((50 + r * 22, 170 + r * 22), (230 + r * 14, 390 + r * 14))):
            p.L([(x0 + a, y), (x0 + min(b, 430), y)], w=11)


def tocca_domanda(p):
    for i, o in enumerate((-150, -118, -86, 86, 118, 150)):
        _filo(p, 70, 630, 305 + o * .62, [TONE, GREY, p.a, p.a, GREY, TONE][i], w=6, f=95.0, a=10, cx=350, hw=300, hh=46 if o > 0 else -46)
    p.R([165, 252, 535, 358], rad=53, fill=p.a)
    p.L([(218, 305), (482, 305)], w=16, c=WHITE)
    _cursor(p, 452, 330)


def _chat(p):
    p.R([170, 90, 530, 520], rad=34, fill=WHITE, outline=p.a, w=7)
    p.R([170, 90, 530, 160], rad=34, fill=p.a)
    p.R([170, 128, 530, 160], fill=p.a)
    p.C(212, 126, 15, fill=WHITE)
    p.L([(244, 126), (370, 126)], w=9, c=WHITE)


def chat_risposta(p):
    _chat(p)
    p.R([310, 188, 504, 242], rad=26, fill=p.a)
    p.L([(338, 215), (476, 215)], w=9, c=WHITE)
    p.R([196, 268, 452, 484], rad=26, fill=TONE)
    for i, w in enumerate((200, 176, 196, 120)):
        y = 306 + i * 44
        p.C(224, y, 6, fill=p.a)
        p.L([(244, y), (244 + w * .9, y)], w=9, c=p.a if i == 0 else WHITE)


def chat_dettagli(p):
    _chat(p)
    p.R([196, 184, 400, 234], rad=24, fill=TONE); p.L([(222, 209), (372, 209)], w=8, c=WHITE)
    p.R([330, 252, 504, 302], rad=24, fill=p.a); p.L([(356, 277), (478, 277)], w=8, c=WHITE)
    p.R([196, 320, 430, 396], rad=24, fill=TONE); p.L([(222, 346), (400, 346)], w=8, c=p.a); p.L([(222, 372), (350, 372)], w=8, c=WHITE)
    p.R([196, 436, 504, 490], rad=27, fill=WHITE, outline=p.a, w=5)
    p.L([(224, 463), (330, 463)], w=7, c=GREY)
    p.L([(344, 448), (344, 478)], w=5)
    p.C(472, 463, 19, fill=p.a); p.poly([(465, 453), (465, 473), (483, 463)], WHITE)


STEPS = {"home_domande": home_domande, "tocca_domanda": tocca_domanda,
         "chat_risposta": chat_risposta, "chat_dettagli": chat_dettagli}
