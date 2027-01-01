# Icone a linee per le copertine Stories. Ogni funzione riceve p (classe P di stories_cover.py):
# p.a = colore scuro della categoria, p.t = colore chiaro. Niente prodotti riconoscibili, niente persone.
import math

WHITE = "#ffffff"


def flacone(p):
    # flacone generico con goccia
    p.R([1040, 330, 1300, 800], rad=40, fill=WHITE, outline=p.a, w=8)
    p.R([1110, 250, 1230, 330], rad=12, fill=p.a)
    p.R([1135, 200, 1205, 250], rad=8, outline=p.a, w=7)
    p.L([(1080, 470), (1260, 470)], w=6)
    p.L([(1080, 520), (1220, 520)], w=6)
    p.L([(1080, 570), (1240, 570)], w=6)
    p.poly([(1380, 300), (1350, 360), (1410, 360)], fill=p.a)
    p.C(1380, 375, 31, fill=p.a)


def goccia(p):
    # siero / olio: grande goccia con riflesso e piccole gocce
    pts = []
    for i in range(0, 361, 6):
        t = math.radians(i)
        x = 1180 + 170 * math.sin(t)
        y = 560 - 170 * math.cos(t)
        if y < 560 - 80:
            pass
        pts.append((x, y))
    p.C(1180, 590, 170, fill=WHITE, outline=p.a, w=8)
    p.poly([(1180, 250), (1036, 500), (1324, 500)], fill=WHITE)
    p.L([(1180, 250), (1040, 495)], w=8)
    p.L([(1180, 250), (1320, 495)], w=8)
    p.A([1080, 480, 1180, 680], 180, 250, w=10)
    p.C(1400, 330, 26, fill=p.a)
    p.C(1440, 410, 16, fill=p.a)


def cute(p):
    # cute vista in sezione: linea della pelle, follicoli e fusti
    p.R([960, 560, 1400, 760], rad=30, fill=WHITE, outline=p.a, w=8)
    for x in [1020, 1110, 1200, 1290, 1370]:
        p.C(x, 650, 18, outline=p.a, w=6)
        p.L([(x, 632), (x + 20, 400), (x + 60, 300)], w=7)
    p.L([(960, 600), (1400, 600)], w=5, c=p.a)


def ricciolo(p):
    # ricci: tre ciocche a molla affiancate
    for k, x0 in enumerate([1020, 1180, 1340]):
        top = 230 + (k % 2) * 40
        pts = []
        for i in range(0, 1081, 5):
            t = math.radians(i)
            pts.append((x0 + 55 * math.cos(t), top + i * 0.45 + 22 * math.sin(t)))
        p.L(pts, w=8)

def ciocche(p):
    # ventaglio di ciocche colore in toni della categoria
    tones = [p.a, "#8a6b70", "#b8a0a4", "#d9c7ca", WHITE]
    for i, tone in enumerate(tones):
        x = 950 + i * 95
        p.R([x, 260, x + 70, 720], rad=35, fill=tone, outline=p.a, w=6)
    p.R([930, 700, 1430, 780], rad=20, fill=p.a)


def forbici(p):
    # strumenti del salone: forbici e pettine
    p.C(1030, 640, 60, outline=p.a, w=9)
    p.C(1030, 780, 60, outline=p.a, w=9)
    p.L([(1080, 610), (1400, 260)], w=10)
    p.L([(1080, 810), (1400, 260)], w=10)
    p.C(1240, 500, 12, fill=p.a)
    p.R([1260, 600, 1450, 660], rad=12, outline=p.a, w=7)
    for x in range(1275, 1445, 22):
        p.L([(x, 660), (x, 720)], w=6)


def tabella(p):
    # numeri del salone: foglio con tabella e grafico
    p.R([960, 220, 1400, 800], rad=26, fill=WHITE, outline=p.a, w=8)
    p.R([960, 220, 1400, 300], rad=26, fill=p.a)
    p.R([960, 270, 1400, 300], fill=p.a)
    for y in [380, 460, 540]:
        p.L([(1000, y), (1360, y)], w=4, c="#9aa9a0")
    for i, hgt in enumerate([60, 110, 90, 160]):
        x = 1020 + i * 85
        p.R([x, 740 - hgt, x + 50, 740], rad=8, fill=p.a)


def sole(p):
    # sole e onde: estate, piscina, mare
    p.C(1180, 400, 110, fill=WHITE, outline=p.a, w=8)
    for k in range(12):
        t = math.radians(k * 30)
        p.L([(1180 + 150 * math.cos(t), 400 + 150 * math.sin(t)), (1180 + 200 * math.cos(t), 400 + 200 * math.sin(t))], w=8)
    for y in [680, 750]:
        pts = [(x, y + 18 * math.sin((x - 960) / 45)) for x in range(960, 1401, 10)]
        p.L(pts, w=8)


def fiocco(p):
    # inverno: fiocco di neve
    cx, cy = 1180, 500
    for k in range(6):
        t = math.radians(k * 60)
        ex, ey = cx + 260 * math.cos(t), cy + 260 * math.sin(t)
        p.L([(cx, cy), (ex, ey)], w=9)
        for f in [0.55, 0.8]:
            bx, by = cx + 260 * f * math.cos(t), cy + 260 * f * math.sin(t)
            for s in (-1, 1):
                a2 = t + s * math.radians(40)
                p.L([(bx, by), (bx + 60 * math.cos(a2), by + 60 * math.sin(a2))], w=7)
    p.C(cx, cy, 30, fill=p.a)


def rasoio(p):
    # uomo: pettine da barbiere e forbici chiuse
    p.R([960, 260, 1060, 780], rad=18, fill=WHITE, outline=p.a, w=8)
    for y in range(290, 760, 34):
        p.L([(1060, y), (1130, y)], w=7)
    p.C(1290, 300, 52, outline=p.a, w=9)
    p.C(1400, 300, 52, outline=p.a, w=9)
    p.L([(1310, 350), (1350, 790)], w=10)
    p.L([(1380, 350), (1350, 790)], w=10)
    p.C(1345, 470, 11, fill=p.a)

def calendario(p):
    # riordino, abbonamento, tempo tra un appuntamento e l'altro
    p.R([960, 260, 1400, 760], rad=28, fill=WHITE, outline=p.a, w=8)
    p.R([960, 260, 1400, 350], rad=28, fill=p.a)
    p.R([960, 320, 1400, 350], fill=p.a)
    for x in [1060, 1300]:
        p.R([x - 10, 220, x + 10, 290], rad=8, fill=p.a)
    for r in range(3):
        for c in range(5):
            cx, cy = 1020 + c * 80, 420 + r * 100
            if (r, c) == (1, 3):
                p.C(cx, cy, 30, fill=p.a)
            else:
                p.C(cx, cy, 10, fill=p.a)


def ciotola(p):
    # servizio colore: ciotola con crema e pennello, ciocche bianche coperte dal colore
    # ciocche: parte alta bianca, parte bassa colorata
    for k, x in enumerate([985, 1075]):
        top = 250 + k * 30
        p.R([x, top, x + 64, 520], rad=32, fill=WHITE, outline=p.a, w=6)
        p.R([x + 3, top + 120, x + 61, 517], rad=29, fill=p.a)
        p.L([(x + 32, top + 20), (x + 32, top + 100)], w=3)
    # ciotola: corpo a mezza ellisse
    cx, cy, rx, ry = 1210, 600, 200, 150
    body = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(0, 181, 4)]
    p.poly(body, fill=WHITE, outline=p.a, w=8)
    # bordo e crema
    p.R([cx - rx, cy - 34, cx + rx, cy + 34], rad=34, fill=p.t, outline=p.a, w=8)
    # base
    p.R([cx - 70, cy + ry - 6, cx + 70, cy + ry + 22], rad=10, fill=p.a)
    # pennello: setole nella crema e manico inclinato
    p.poly([(1250, 600), (1300, 600), (1318, 545), (1268, 545)], fill=p.a)
    p.L([(1293, 548), (1430, 270)], w=16)
    p.C(1430, 270, 12, fill=p.a)


def berretto(p):
    # inverno: berretto di lana con pompon e treccia lunga che scende, fiocchi di neve
    cx = 1160
    # calotta del berretto (mezza ellisse)
    dome = [(cx + 210 * math.cos(math.radians(a)), 470 + 230 * math.sin(math.radians(a))) for a in range(180, 361, 4)]
    p.poly(dome, fill=WHITE, outline=p.a, w=8)
    # coste della maglia
    for k in range(-3, 4):
        x = cx + k * 52
        top = 470 - 230 * math.sqrt(max(0, 1 - (k * 52 / 210) ** 2)) + 18
        p.L([(x, top), (x, 450)], w=4)
    # risvolto a costine
    p.R([cx - 225, 440, cx + 225, 520], rad=22, fill=p.a)
    for x in range(cx - 195, cx + 200, 30):
        p.L([(x, 452), (x, 508)], w=4, c=p.t)
    # pompon
    p.C(cx, 232, 46, fill=p.t, outline=p.a, w=8)
    # treccia: maglie a foglia inclinate alternativamente, come una treccia vista di fronte
    x0, y = cx + 120, 548
    def leaf(xc, yc, ang):
        pts = []
        for a in range(0, 360, 8):
            t = math.radians(a)
            ex, ey = 26 * math.cos(t), 40 * math.sin(t)
            r = math.radians(ang)
            pts.append((xc + ex * math.cos(r) - ey * math.sin(r), yc + ex * math.sin(r) + ey * math.cos(r)))
        return pts
    for i in range(5):
        yc = y + i * 46
        p.poly(leaf(x0 - 16, yc, -35), fill=p.t, outline=p.a, w=6)
        p.poly(leaf(x0 + 16, yc + 23, 35), fill=p.t, outline=p.a, w=6)
    y = y + 5 * 46 + 10
    p.R([x0 - 26, y - 6, x0 + 26, y + 12], rad=8, fill=p.a)
    for dx in (-18, 0, 18):
        p.L([(x0 + dx * 0.6, y + 12), (x0 + dx, y + 60)], w=5)
    # fiocchi di neve
    for (fx, fy, r) in [(960, 300, 38), (1400, 330, 30), (990, 700, 28)]:
        for k in range(3):
            t = math.radians(k * 60)
            p.L([(fx - r * math.cos(t), fy - r * math.sin(t)), (fx + r * math.cos(t), fy + r * math.sin(t))], w=5)


def balayage(p):
    # balayage: paletta con ciocche scure schiarite verso le punte e pennello piatto che dipinge
    p.R([960, 250, 1330, 740], rad=60, fill=WHITE, outline=p.a, w=8)
    # manico della paletta, stretto e con foro
    p.R([1115, 735, 1175, 830], rad=24, fill=WHITE, outline=p.a, w=8)
    p.C(1145, 800, 10, outline=p.a, w=5)
    # ciocche: parte alta scura, punte schiarite con sfumatura a V
    for k, x in enumerate([1000, 1075, 1150, 1225]):
        top = 280 + (k % 2) * 25
        p.R([x, top, x + 62, 710], rad=31, fill=p.t, outline=p.a, w=6)
        mid = 470 + (k % 2) * 30
        p.R([x + 3, top + 3, x + 59, mid], rad=28, fill=p.a)
        for j in range(3):
            y0 = mid + j * 26
            p.L([(x + 12 + j * 6, y0), (x + 31, y0 + 22), (x + 50 - j * 6, y0)], w=4)
    # pennello piatto: testa con setole che appoggia sull'ultima ciocca, manico verso l'alto a destra
    ang = math.radians(-58)
    cx, cy = 1290, 600
    def rot(dx, dy):
        return (cx + dx * math.cos(ang) - dy * math.sin(ang), cy + dx * math.sin(ang) + dy * math.cos(ang))
    # setole (rettangolo ruotato) e ghiera
    p.poly([rot(-10, -45), rot(60, -45), rot(60, 45), rot(-10, 45)], fill=p.t, outline=p.a, w=7)
    for d in (-25, 0, 25):
        p.L([rot(-8, d), rot(40, d)], w=4)
    p.poly([rot(60, -38), rot(110, -30), rot(110, 30), rot(60, 38)], fill=p.a)
    p.L([rot(110, 0), rot(330, 0)], w=16)
    p.C(*rot(330, 0), 11, fill=p.a)
    # luce sulle punte
    for (sx, sy, r) in [(1420, 700, 24), (1420, 300, 20)]:
        if r:
            p.L([(sx - r, sy), (sx + r, sy)], w=5)
            p.L([(sx, sy - r), (sx, sy + r)], w=5)


def barba(p):
    # uomo, barba in inverno: pettine da barba con goccia d'olio e fiocchi di neve
    # goccia grande
    cx, cy, r = 1180, 400, 95
    p.C(cx, cy, r, fill=WHITE, outline=p.a, w=8)
    p.poly([(cx, 215), (cx - 82, cy - 48), (cx + 82, cy - 48)], fill=WHITE)
    p.L([(cx, 215), (cx - 84, cy - 46)], w=8)
    p.L([(cx, 215), (cx + 84, cy - 46)], w=8)
    p.A([cx - 60, cy - 40, cx + 20, cy + 70], 150, 230, w=9)
    # gocce piccole che cadono sul pettine
    for (x, y, rr) in [(1180, 535, 14), (1120, 520, 9), (1240, 520, 9)]:
        p.C(x, y, rr, fill=p.a)
    # pettine da barba: dorso arrotondato e denti, metà fitti e metà larghi
    p.R([975, 580, 1385, 650], rad=30, fill=p.t, outline=p.a, w=8)
    x = 1000
    while x <= 1362:
        step = 22 if x < 1180 else 34
        p.L([(x, 650), (x, 740)], w=8)
        x += step
    # fiocchi di neve
    for (fx, fy, rr) in [(990, 300, 40), (1385, 330, 32), (1400, 760, 24)]:
        for k in range(3):
            t = math.radians(k * 60)
            p.L([(fx - rr * math.cos(t), fy - rr * math.sin(t)), (fx + rr * math.cos(t), fy + rr * math.sin(t))], w=5)


def massaggio(p):
    # massaggio della cute al lavatesta: spazzola da massaggio con setole, linea della cute con follicoli, bolle di schiuma
    # cute in basso
    p.R([960, 610, 1400, 770], rad=30, fill=WHITE, outline=p.a, w=8)
    p.L([(960, 650), (1400, 650)], w=5)
    for x in [1010, 1090, 1170, 1250, 1330]:
        p.C(x, 700, 14, outline=p.a, w=5)
        p.L([(x, 686), (x + 8, 650)], w=5)
    # spazzola: corpo ovale con setole
    cx, cy = 1180, 430
    p.C(cx, cy, 165, fill=WHITE, outline=p.a, w=8)
    p.C(cx, cy, 120, outline=p.t, w=4)
    for r, n in [(0, 1), (55, 8), (110, 14)]:
        for k in range(n):
            t = math.radians(k * 360 / n + (12 if r == 110 else 0))
            x, y = cx + r * math.cos(t), cy + r * math.sin(t)
            p.C(x, y, 13, fill=p.a)
    # impugnatura ad anello in alto
    p.A([cx - 70, 200, cx + 70, 330], 180, 360, w=10)
    # movimento circolare: arco in basso a destra con punta di freccia
    R = 205
    p.A([cx - R, cy - R, cx + R, cy + R], 25, 85, w=6)
    a = math.radians(25)
    tx, ty = cx + R * math.cos(a), cy + R * math.sin(a)
    dx, dy = math.sin(a), -math.cos(a)
    nx, ny = math.cos(a), math.sin(a)
    p.poly([(tx + 34 * dx, ty + 34 * dy), (tx + 18 * nx, ty + 18 * ny), (tx - 18 * nx, ty - 18 * ny)], fill=p.a)
    # bolle di schiuma
    for (bx, by, r) in [(1385, 300, 30), (1415, 375, 18), (985, 560, 22), (1370, 560, 16)]:
        p.C(bx, by, r, fill=p.t, outline=p.a, w=5)


def crespo(p):
    # inverno e crespo: ciocche mosse con piccoli fili crespi, pettine a denti larghi, fiocco di neve
    # ciocche mosse
    for k in range(5):
        x0 = 1040 + k * 52
        pts = []
        for i in range(0, 461, 4):
            y = 250 + i
            pts.append((x0 + 26 * math.sin(math.radians(i * 1.3 + k * 25)), y))
        p.L(pts, w=8)
    # fili crespi intorno alle ciocche (piccoli archi corti)
    for (fx, fy, s) in [(995, 330, 1), (1010, 450, -1), (990, 580, 1), (1290, 300, -1), (1305, 420, 1), (1295, 540, -1), (1280, 650, 1)]:
        pts = [(fx + j * 4 * s, fy + 14 * math.sin(math.radians(j * 40))) for j in range(0, 10)]
        p.L(pts, w=5)
    # pettine a denti larghi
    p.R([1000, 735, 1330, 775], rad=12, fill=p.a)
    for x in range(1022, 1300, 38):
        p.R([x, 765, x + 16, 830], rad=7, fill=p.a)
    # fiocco di neve
    fx, fy, r = 1400, 290, 44
    for k in range(3):
        t = math.radians(k * 60)
        p.L([(fx - r * math.cos(t), fy - r * math.sin(t)), (fx + r * math.cos(t), fy + r * math.sin(t))], w=6)
    p.C(fx, fy, 8, fill=p.a)


def piastra(p):  # lisciatura con la piastra: ciocche mosse sopra, lisce sotto (04.12.2026)
    # lisciatura: ciocche mosse sopra la piastra, lisce sotto; piastra generica chiusa sulle ciocche, scintilla di lucentezza
    xs = [1060, 1110, 1160, 1210, 1260]
    for k, x0 in enumerate(xs):
        pts = [(x0 + 22 * math.sin(math.radians(i * 1.6 + k * 30)), 230 + i) for i in range(0, 231, 4)]
        p.L(pts, w=8)
        p.L([(pts[-1][0], 460), (x0, 520)], w=8)
        p.L([(x0, 560), (x0, 810)], w=8)
    # piastra: due bracci con piastre, cerniera a destra, cavo
    p.R([990, 455, 1400, 505], rad=22, fill=WHITE, outline=p.a, w=8)
    p.R([990, 545, 1400, 595], rad=22, fill=WHITE, outline=p.a, w=8)
    p.R([1010, 500, 1330, 515], rad=6, fill=p.a)
    p.R([1010, 535, 1330, 550], rad=6, fill=p.a)
    p.C(1405, 525, 34, fill=p.t, outline=p.a, w=8)
    p.L([(1435, 535), (1460, 600), (1440, 680), (1465, 760)], w=7)
    # scintilla
    sx, sy = 1360, 720
    for t in (0, 90):
        a = math.radians(t)
        p.L([(sx - 34 * math.cos(a), sy - 34 * math.sin(a)), (sx + 34 * math.cos(a), sy + 34 * math.sin(a))], w=7)
    for t in (45, 135):
        a = math.radians(t)
        p.L([(sx - 18 * math.cos(a), sy - 18 * math.sin(a)), (sx + 18 * math.cos(a), sy + 18 * math.sin(a))], w=5)


def _luccichio(p, cx, cy, r, w=None):
    # luccichio a quattro punte
    k = r * 0.28
    p.poly([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill=p.a)

def fiala(p):  # trattamento in fiala e lucentezza (08.12.2026)
    # trattamento in fiala e lucentezza: fiala monodose, ciocca lunga con riflessi di luce
    # fiala a sinistra
    x0, x1 = 960, 1090
    p.R([x0, 430, x1, 760], rad=34, fill=WHITE, outline=p.a, w=8)
    p.R([x0 + 8, 600, x1 - 8, 752], rad=26, fill=p.t)
    p.poly([(x0 + 18, 432), (x1 - 18, 432), (1050, 380), (1000, 380)], fill=WHITE, outline=p.a, w=8)
    p.R([998, 330, 1052, 384], rad=10, fill=p.a)
    p.R([1008, 270, 1042, 332], rad=12, fill=WHITE, outline=p.a, w=7)
    p.L([(x0 + 26, 500), (x0 + 26, 570)], w=6)
    # ciocca lunga ondulata a destra
    left, right = [], []
    for i in range(0, 41):
        y = 230 + i * 14
        dx = 34 * math.sin(i / 40 * math.pi * 2.2)
        wdt = 70 - i * 0.9
        left.append((1270 + dx - wdt, y)); right.append((1270 + dx + wdt, y))
    p.poly(left + right[::-1], fill=WHITE, outline=p.a, w=8)
    for off in (-30, 0, 30):
        pts = []
        for i in range(2, 39):
            y = 230 + i * 14
            dx = 34 * math.sin(i / 40 * math.pi * 2.2)
            pts.append((1270 + dx + off * (1 - i / 60), y))
        p.L(pts, w=4)
    # fascia di luce sulla ciocca
    band = []
    for i in range(12, 19):
        y = 230 + i * 14
        dx = 34 * math.sin(i / 40 * math.pi * 2.2)
        band.append((1270 + dx, y))
    p.L([(x - 40, y) for x, y in band], w=10, c=p.t)
    # luccichii
    _luccichio(p, 1410, 330, 34)
    _luccichio(p, 1440, 470, 22)
    _luccichio(p, 1150, 300, 26)
    _luccichio(p, 1400, 640, 26)


def _vial(p, cx, cy, deg, h=230, wd=78):
    # fiala generica inclinata (senza etichetta), collo verso il basso a destra o sinistra
    a = math.radians(deg)
    ux, uy = math.sin(a), -math.cos(a)   # asse della fiala (verso il fondo)
    vx, vy = math.cos(a), math.sin(a)    # larghezza
    def pt(s, t):
        return (cx + ux * s + vx * t, cy + uy * s + vy * t)
    body = [pt(0, -wd / 2), pt(h, -wd / 2), pt(h + 14, -wd / 2 + 14), pt(h + 14, wd / 2 - 14), pt(h, wd / 2), pt(0, wd / 2)]
    p.poly(body, fill=WHITE, outline=p.a, w=8)
    # collo e tappo
    neck = [pt(0, -wd / 4), pt(-36, -wd / 5), pt(-36, wd / 5), pt(0, wd / 4)]
    p.poly(neck, fill=WHITE, outline=p.a, w=7)
    # liquido verso il collo (la fiala versa)
    liq = [pt(6, -wd / 2 + 7), pt(h * 0.42, -wd / 2 + 7), pt(h * 0.42, wd / 2 - 7), pt(6, wd / 2 - 7)]
    p.poly(liq, fill=p.t)


def mousse(p):  # trattamento bifase miscelato in mousse (11.12.2026)
    # servizio di cura in salone: due fiale generiche che versano in una ciotola con mousse
    cx, cy, rx, ry = 1180, 640, 230, 160
    body = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(0, 181, 4)]
    p.poly(body, fill=WHITE, outline=p.a, w=8)
    # mousse a nuvola sopra il bordo
    bumps = [(cx - 160, cy - 40, 62), (cx - 80, cy - 90, 78), (cx + 20, cy - 110, 86), (cx + 115, cy - 80, 74), (cx + 180, cy - 34, 52)]
    for x, y, r in bumps:
        p.C(x, y, r, fill=WHITE, outline=p.a, w=8)
    for x, y, r in bumps:
        p.C(x, y, r - 8, fill=WHITE)
    p.R([cx - rx, cy - 30, cx + rx, cy + 30], rad=30, fill=p.t, outline=p.a, w=8)
    # piccole bolle nella mousse
    for x, y, r in [(cx - 70, cy - 110, 10), (cx + 30, cy - 140, 13), (cx + 110, cy - 95, 9), (cx - 140, cy - 60, 8), (cx + 60, cy - 70, 7)]:
        p.C(x, y, r, outline=p.a, w=4)
    # base
    p.R([cx - 80, cy + ry - 6, cx + 80, cy + ry + 22], rad=10, fill=p.a)
    # due fiale inclinate che versano
    _vial(p, 1070, 300, -40)
    _vial(p, 1290, 300, 40)
    # gocce che cadono nella ciotola
    for x, y in [(1110, 385), (1250, 385)]:
        p.poly([(x, y - 26), (x - 16, y), (x + 16, y)], fill=p.a)
        p.C(x, y + 6, 17, fill=p.a)


def casco(p):  # casco da motorino con visiera curva, busta e fiocchi di neve: cute sotto il casco d'inverno (15.12.2026)
    cx, cy, rx, ry = 1150, 470, 225, 225
    el = lambda a, k=1.0: (cx + rx * k * math.cos(math.radians(a)), cy + ry * k * math.sin(math.radians(a)))
    # calotta di profilo (guarda a destra): nuca arrotondata, apertura del viso a destra
    shell = [el(a) for a in range(128, 349, 3)]
    face = [(1262, 432), (1236, 462), (1228, 520), (1238, 590), (1250, 640)]
    outline = shell + face + [(1010, 640)]
    p.poly(outline, fill=WHITE)
    # visiera: mezzaluna trasparente davanti all'apertura, incernierata sulla tempia
    visor = [el(a, 1.03) for a in range(-24, 34, 3)]
    inner = [(1330, 606), (1262, 590), (1240, 520), (1246, 465), (1268, 400)]
    p.poly(visor + inner, fill=p.t, outline=p.a, w=7)
    p.L([(1322, 470), (1330, 530)], w=5, c=WHITE)
    p.L(shell[:-4], w=8)
    p.L([shell[-5], (1262, 400)], w=8)
    p.L([(1262, 400), (1234, 462), (1226, 520), (1236, 590), (1248, 640)], w=8)
    # cerniera
    p.C(1236, 420, 22, fill=p.a)
    # fascia decorativa che segue la calotta
    for k in (0.74, 0.62):
        p.L([el(a, k) for a in range(172, 300, 3)], w=5)
    # bordo inferiore imbottito
    p.R([996, 624, 1262, 668], rad=22, fill=p.a)
    # cinturino
    p.L([(1150, 664), (1178, 726), (1226, 664)], w=7)
    p.R([1160, 716, 1196, 744], rad=8, fill=p.a)
    # busta
    p.R([1300, 660, 1450, 764], rad=12, fill=WHITE, outline=p.a, w=7)
    p.L([(1306, 670), (1375, 722), (1444, 670)], w=6)
    # fiocchi di neve
    for (fx, fy, r) in [(1410, 270, 34), (925, 270, 28), (945, 730, 30)]:
        for k in range(3):
            t = math.radians(k * 60)
            p.L([(fx - r * math.cos(t), fy - r * math.sin(t)), (fx + r * math.cos(t), fy + r * math.sin(t))], w=5)


def chignon(p):  # chignon per le feste: chignon con ciocche avvolte, due forcine, fuoco d'artificio (18.12.2026)
    cx, cy, r = 1150, 520, 175
    # base: capelli raccolti verso lo chignon (semiellisse morbida con ciocche convergenti)
    bx, by, brx, bry = cx, cy + 250, 290, 190
    base = [(bx + brx * math.cos(math.radians(a)), by + bry * math.sin(math.radians(a))) for a in range(180, 361, 3)]
    p.poly(base, fill=WHITE, outline=p.a, w=8)
    p.L([(bx - brx, by), (bx + brx, by)], w=8)
    for k in (-215, -130, -45, 45, 130, 215):
        p.L([(bx + k, by - 8), (cx + k * 0.35, cy + 60)], w=5)
    # chignon
    p.C(cx, cy, r, fill=WHITE, outline=p.a, w=8)
    # ciocche avvolte: spirale
    pts = []
    for i in range(0, 760, 4):
        t = math.radians(i)
        rr = 18 + i * 0.19
        pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t) * 0.92))
    p.L(pts, w=6)
    # fascia di luce
    p.A([cx - 140, cy - 140, cx + 140, cy + 140], 200, 250, w=10, c=p.t)
    # due forcine: estremita' chiusa fuori, gambe (una dritta, una ondulata) dentro lo chignon
    for (xe, ye, ang) in [(1395, 300, 145), (1440, 430, 170)]:
        a = math.radians(ang)
        ux, uy = math.cos(a), math.sin(a)
        vx, vy = -uy, ux
        n = 200
        L1 = [(xe + ux * s_, ye + uy * s_) for s_ in range(0, n + 1, 5)]
        L2 = [(xe + ux * s_ + vx * (20 + (5 * math.sin(s_ / 9) if s_ > 30 else 0)), ye + uy * s_ + vy * (20 + (5 * math.sin(s_ / 9) if s_ > 30 else 0))) for s_ in range(0, n + 1, 5)]
        p.L(L1, w=7)
        p.L(L2, w=7)
        mx, my = xe + vx * 10, ye + vy * 10
        p.A([mx - 10, my - 10, mx + 10, my + 10], 0, 360, w=7)
    # fuoco d'artificio in alto a sinistra
    fx, fy = 950, 285
    for k in range(12):
        t = math.radians(k * 30)
        p.L([(fx + 30 * math.cos(t), fy + 30 * math.sin(t)), (fx + 78 * math.cos(t), fy + 78 * math.sin(t))], w=6)
    p.C(fx, fy, 10, fill=p.a)
    _luccichio(p, 1440, 600, 30)
    _luccichio(p, 1300, 250, 20)
    _luccichio(p, 1060, 230, 18)


def domanda(p):  # la domanda della cliente: fumetto con punto interrogativo e risposta con ciocca e luccichio (01.01.2027)
    # fumetto grande: la domanda
    p.R([950, 230, 1300, 530], rad=60, fill=WHITE, outline=p.a, w=8)
    p.poly([(1020, 522), (1020, 615), (1110, 522)], fill=WHITE)
    p.L([(1020, 526), (1020, 615), (1110, 526)], w=8)
    # punto interrogativo
    p.A([1068, 282, 1182, 396], 180, 90, w=18)
    p.L([(1125, 379), (1125, 430)], w=18)
    p.C(1125, 474, 14, fill=p.a)
    # fumetto piccolo: la risposta, con una ciocca lucida
    p.R([1150, 500, 1440, 740], rad=54, fill=p.a)
    p.poly([(1320, 730), (1390, 730), (1390, 812)], fill=p.a)
    for off in (-34, 0, 34):
        pts = []
        for i in range(0, 41):
            x = 1196 + i * 3.6
            pts.append((x, 620 + off + 20 * math.sin(i / 40 * math.pi * 2)))
        p.L(pts, w=7, c=WHITE)
    for cx, cy, r in ((1388, 592, 26), (1384, 664, 15)):
        k = r * 0.28
        p.poly([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill=WHITE)


ICONS = {f.__name__: f for f in [flacone, goccia, cute, ricciolo, ciocche, forbici, tabella, sole, fiocco, rasoio, calendario, ciotola, berretto, balayage, barba, massaggio, crespo, piastra, fiala, mousse, casco, chignon, domanda]}
