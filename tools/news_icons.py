# Icone delle copertine cliCHair News (dal 10.11.2026).
# Ogni icona e' una funzione draw(p) con i metodi di P (L linea, R rettangolo, C cerchio, poly, d = ImageDraw).
# Coordinate nella tela 1600x1000, icona centrata attorno a x 1050, area sicura y 220-780.
# Nessun prodotto riconoscibile, nessuna persona, nessun testo.
import math

WHITE = "#ffffff"
GREY = "#9a958d"


def quick(p):  # foglio d'ordine con righe + fulmine
    p.R([760, 230, 1160, 770], rad=24, fill=WHITE, outline=p.a)
    for i, y in enumerate(range(320, 720, 80)):
        p.R([800, y - 18, 836, y + 18], rad=6, fill=p.a if i % 2 == 0 else p.t)
        p.L([(860, y), (1060, y)], w=6, c=GREY); p.L([(1090, y), (1120, y)], w=6)
    p.poly([(1240, 260), (1150, 480), (1225, 480), (1170, 700), (1330, 430), (1250, 430), (1320, 260)], p.a)


def calc(p):  # calcolatrice + tubetto
    p.R([780, 230, 1120, 770], rad=30, fill=WHITE, outline=p.a)
    p.R([820, 270, 1080, 380], rad=12, fill=p.t)
    for r in range(4):
        for c in range(3):
            x = 830 + c * 85; y = 420 + r * 85
            p.R([x, y, x + 60, y + 60], rad=12, fill=p.a if (r == 3 and c == 2) else p.t)
    p.R([1200, 300, 1300, 640], rad=22, fill=WHITE, outline=p.a); p.R([1225, 250, 1275, 302], rad=8, fill=p.a)
    p.poly([(1200, 630), (1300, 630), (1292, 680), (1208, 680)], p.a)


def klarna(p):  # carta + 3 rate
    p.R([760, 280, 1160, 540], rad=26, fill=WHITE, outline=p.a); p.R([760, 340, 1160, 390], fill=p.a)
    p.R([800, 450, 900, 480], rad=6, fill=p.t)
    for i in range(3):
        x = 860 + i * 140; p.C(x, 680, 48, fill=p.a if i == 0 else WHITE, outline=p.a, w=7)
    p.L([(908, 680), (952, 680)], w=6); p.L([(1048, 680), (1092, 680)], w=6)
    p.C(1290, 330, 70, fill=WHITE, outline=p.a, w=7); p.L([(1290, 330), (1290, 285)], w=7); p.L([(1290, 330), (1325, 350)], w=7)


def planb(p):  # bivio
    p.L([(1040, 780), (1040, 560)], w=12)
    p.L([(1040, 560), (860, 330)], w=12); p.L([(1040, 560), (1220, 330)], w=12, c="#c8b58c")
    p.L([(860, 330), (860, 400)], w=12); p.L([(860, 330), (930, 330)], w=12)
    p.L([(1220, 330), (1150, 330)], w=12, c="#c8b58c"); p.L([(1220, 330), (1220, 400)], w=12, c="#c8b58c")
    p.C(1040, 560, 26, fill=p.a)


def collective(p):  # due negozi collegati
    for x0 in (760, 1180):
        p.R([x0, 380, x0 + 220, 620], rad=18, fill=WHITE, outline=p.a)
        p.poly([(x0 - 20, 380), (x0 + 240, 380), (x0 + 210, 300), (x0 + 10, 300)], p.a)
        p.R([x0 + 80, 520, x0 + 140, 620], rad=6, fill=p.t)
    p.L([(990, 500), (1170, 500)], w=10); p.L([(1140, 470), (1170, 500), (1140, 530)], w=10); p.L([(1020, 470), (990, 500), (1020, 530)], w=10)


def niche(p):  # bilancia
    p.L([(1060, 260), (1060, 760)], w=10); p.R([960, 750, 1160, 780], rad=8, fill=p.a)
    p.L([(800, 340), (1320, 300)], w=10)
    p.L([(800, 340), (760, 500)], w=5); p.L([(800, 340), (840, 500)], w=5); p.d.chord([740 * 2, 450 * 2, 860 * 2, 550 * 2], 0, 180, fill=p.a)
    p.L([(1320, 300), (1280, 460)], w=5); p.L([(1320, 300), (1360, 460)], w=5); p.d.chord([1260 * 2, 410 * 2, 1380 * 2, 510 * 2], 0, 180, fill=p.a)
    p.poly([(800, 410), (822, 440), (800, 470), (778, 440)], "#d9c08a")
    p.R([1280, 370, 1360, 452], rad=6, fill="#c8b58c")


def pureverve(p):  # molecola
    def hexa(cx, cy, r, fill):
        pts = [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
        p.poly(pts, fill); p.L(pts + [pts[0]], w=8)
    hexa(960, 420, 110, WHITE); hexa(1150, 530, 110, "#d9c6df"); hexa(960, 640, 110, WHITE)
    for (x, y) in [(1300, 330), (1330, 700)]: p.C(x, y, 30, fill=p.a)
    p.L([(1245, 470), (1290, 350)], w=7); p.L([(1245, 590), (1315, 680)], w=7)


def creators(p):  # stella + rete
    pts = [(1050 + (150 if k % 2 == 0 else 65) * math.cos(math.radians(-90 + 36 * k)),
            470 + (150 if k % 2 == 0 else 65) * math.sin(math.radians(-90 + 36 * k))) for k in range(10)]
    p.poly(pts, WHITE); p.L(pts + [pts[0]], w=8)
    for (x, y) in [(800, 700), (1050, 740), (1300, 700)]:
        p.C(x, y, 34, fill=p.a); p.L([(x, y - 34), (1050, 620)], w=5)


def login(p):  # chiave + lucchetto
    p.R([1060, 440, 1300, 700], rad=24, fill=WHITE, outline=p.a)
    p.d.arc([1110 * 2, 300 * 2, 1250 * 2, 520 * 2], 180, 360, fill=p.a, width=10 * 2)
    p.L([(1110, 410), (1110, 440)], w=10); p.L([(1250, 410), (1250, 440)], w=10)
    p.C(1180, 555, 26, fill=p.a); p.R([1170, 560, 1190, 630], rad=6, fill=p.a)
    p.C(860, 430, 70, fill=WHITE, outline=p.a, w=10); p.L([(900, 490), (990, 640)], w=12); p.L([(950, 575), (990, 550)], w=10); p.L([(975, 615), (1010, 595)], w=10)


def kits(p):  # scatola kit + monete
    p.R([760, 380, 1120, 720], rad=20, fill=WHITE, outline=p.a); p.R([760, 380, 1120, 460], rad=20, fill=p.a)
    p.R([900, 330, 980, 390], rad=10, fill=WHITE, outline=p.a)
    for i, y in enumerate([690, 640, 590, 540]):
        p.R([1180, y, 1340, y + 40], rad=20, fill="#cfc9bf" if i % 2 else WHITE, outline=p.a, w=7)


def retail(p):  # scaffale con flaconi + barre
    p.R([740, 620, 1180, 640], rad=6, fill=p.a)
    for x, h in [(780, 170), (880, 210), (980, 150), (1080, 190)]:
        p.R([x, 620 - h, x + 70, 620], rad=14, fill=WHITE, outline=p.a, w=7); p.R([x + 20, 620 - h - 30, x + 50, 620 - h + 2], rad=5, fill=p.a)
    for i, h in enumerate([90, 150, 220]):
        p.R([1230 + i * 55, 620 - h, 1265 + i * 55, 620], rad=6, fill=p.a if i == 2 else "#cfc9bf")
    p.L([(1220, 400), (1300, 350), (1380, 300)], w=7)


def chat_cart(p):  # fumetto della chat con spunta + carrello pronto (10.11.2026)
    # fumetto
    p.R([740, 240, 1150, 560], rad=40, fill=WHITE, outline=p.a)
    p.poly([(820, 552), (900, 552), (810, 640)], p.a)
    p.poly([(832, 548), (884, 548), (826, 606)], WHITE)
    # spunta nel cerchio
    p.C(850, 400, 58, fill=p.a)
    p.L([(822, 402), (845, 426), (882, 378)], w=11, c=WHITE)
    # righe di testo astratte
    p.L([(940, 360), (1100, 360)], w=12, c=GREY)
    p.L([(940, 420), (1060, 420)], w=12, c=GREY)
    p.L([(940, 480), (1090, 480)], w=12, c="#c9cde0")
    # carrello
    p.L([(1080, 570), (1150, 570), (1200, 725), (1390, 725)], w=11)
    p.poly([(1160, 600), (1420, 600), (1385, 695), (1192, 695)], WHITE)
    p.L([(1160, 600), (1420, 600), (1385, 695), (1192, 695), (1160, 600)], w=9)
    for x in (1240, 1300, 1355):
        p.R([x - 16, 620, x + 16, 678], rad=6, fill=p.a)
    p.C(1230, 755, 22, fill=p.a); p.C(1360, 755, 22, fill=p.a)
    # freccia di ripetizione sopra il carrello
    p.d.arc([1210 * 2, 410 * 2, 1370 * 2, 570 * 2], 200, 340, fill=p.a, width=10 * 2)
    p.poly([(1366, 440), (1395, 490), (1336, 492)], p.a)


def _mix(c1, c2, t):  # miscela due colori esadecimali (t 0 = c1, 1 = c2)
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def colour_fade(p):  # ciocca ondulata che sfuma dal colore pieno al chiaro + gocce d'acqua (12.11.2026)
    n = 40
    path = lambda t: (960 + 70 * math.sin(t * 2.6 * math.pi), 270 + t * 470)
    for i in range(n):
        t = i / (n - 1); x, y = path(t)
        p.C(x, y, 74 - 26 * t, fill=_mix(p.a, "#fbf8fb", min(1, t * 1.15)))
    # fili del capello: tre linee chiare lungo la ciocca
    for off in (-34, 0, 34):
        pts = []
        for i in range(60):
            t = 0.04 + 0.9 * i / 59; x, y = path(t)
            pts.append((x + off * (1 - 0.35 * t), y))
        p.L(pts, w=4, c=_mix(p.a, "#ffffff", 0.45))

    def drop(cx, cy, r):  # goccia: arco + punta, contorno unico
        pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-35, 216, 5)]
        pts.append((cx, cy - r * 2.1))
        p.poly(pts, WHITE); p.L(pts + [pts[0]], w=7)
    drop(1220, 400, 42); drop(1330, 560, 34); drop(1215, 690, 28)


def catalog(p):  # elenco collezioni: sei riquadri per area + pulsanti a pillola delle linee + contrassegno (19.11.2026)
    tone = "#c9cde0"
    for r in range(2):
        for c in range(3):
            x = 760 + c * 195; y = 240 + r * 190
            hi = (r == 0 and c == 0)
            p.R([x, y, x + 165, y + 160], rad=26, fill=p.a if hi else WHITE, outline=p.a, w=7)
            p.R([x + 28, y + 26, x + 137, y + 96], rad=14, fill=WHITE if hi else tone)
            p.L([(x + 34, y + 124), (x + 112, y + 124)], w=9, c=WHITE if hi else GREY)
            p.L([(x + 34, y + 140), (x + 80, y + 140)], w=7, c=tone if hi else "#d6d2ca")
    # pulsanti a pillola delle linee
    xs = [(760, 930), (955, 1085), (1110, 1310)]
    for i, (a, b) in enumerate(xs):
        p.R([a, 650, b, 710], rad=30, fill=p.a if i == 2 else WHITE, outline=p.a, w=6)
        if i != 2:
            p.L([(a + 34, 680), (b - 34, 680)], w=8, c=GREY)
    p.L([(1150, 680), (1240, 680)], w=8, c=WHITE)
    p.poly([(1258, 664), (1282, 680), (1258, 696)], WHITE)
    # contrassegno (etichetta) sul riquadro in alto a destra
    p.R([1270, 222, 1370, 268], rad=12, fill=p.a, outline=WHITE, w=5)
    p.C(1296, 245, 9, fill=WHITE)
    p.L([(1316, 245), (1350, 245)], w=7, c=WHITE)

def winter_care(p):  # inverno: fiocco di neve al centro e tre medaglioni (ciocca, goccia sulla cute, pettine da barba) (24.11.2026)
    cx, cy = 1050, 490
    for k in range(6):
        t = math.radians(k * 60 + 30)
        ex, ey = cx + 120 * math.cos(t), cy + 120 * math.sin(t)
        p.L([(cx, cy), (ex, ey)], w=8)
        bx, by = cx + 78 * math.cos(t), cy + 78 * math.sin(t)
        for s in (-1, 1):
            a2 = t + s * math.radians(40)
            p.L([(bx, by), (bx + 36 * math.cos(a2), by + 36 * math.sin(a2))], w=6)
    p.C(cx, cy, 20, fill=p.a)
    badges = [(810, 320), (1290, 320), (1050, 700)]
    for (x, y) in badges:
        p.L([(x, y), (cx + (x - cx) * 0.42, cy + (y - cy) * 0.42)], w=4, c=p.t)
    for (x, y) in badges:
        p.C(x, y, 82, fill=WHITE, outline=p.a, w=8)
    # 1. ciocca ondulata (capelli)
    x, y = badges[0]
    for off in (-22, 0, 22):
        pts = [(x + off + 14 * math.sin(i / 20 * 2.4 * math.pi), y - 48 + i * 4.8) for i in range(21)]
        p.L(pts, w=6)
    # 2. goccia su linea della cute (cute)
    x, y = badges[1]
    p.L([(x - 50, y + 38), (x + 50, y + 38)], w=6)
    for dx in (-28, 0, 28):
        p.L([(x + dx, y + 38), (x + dx, y + 56)], w=4)
    r = 22
    pts = [(x + r * math.cos(math.radians(a)), y + 4 + r * math.sin(math.radians(a))) for a in range(-35, 216, 5)]
    pts.append((x, y + 4 - r * 2.2))
    p.poly(pts, p.a)
    # 3. pettine da barba (barba)
    x, y = badges[2]
    p.R([x - 50, y - 30, x + 50, y - 6], rad=10, fill=p.t, outline=p.a, w=6)
    for dx in range(-40, 44, 13):
        p.L([(x + dx, y - 6), (x + dx, y + 34)], w=5)


def subscription(p):  # abbonamento: flacone generico dentro un anello di frecce circolari + calendario con spunta (26.11.2026)
    cx, cy, r = 1000, 510, 220
    # anello in due archi con punte di freccia (ciclo di consegne)
    for a0, a1 in ((200, 330), (20, 150)):
        pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 3)]
        p.L(pts, w=12)
        t = math.radians(a1); ex, ey = cx + r * math.cos(t), cy + r * math.sin(t)
        tx, ty = -math.sin(t), math.cos(t)  # direzione tangente (senso orario)
        nx, ny = math.cos(t), math.sin(t)
        bx, by = ex - tx * 10, ey - ty * 10
        p.poly([(ex + tx * 62, ey + ty * 62), (bx + nx * 30, by + ny * 30), (bx - nx * 30, by - ny * 30)], p.a)
    # flacone generico al centro
    p.R([940, 310, 1060, 350], rad=10, fill=p.a)
    p.R([960, 350, 1040, 382], rad=6, fill=p.t, outline=p.a, w=6)
    p.R([920, 380, 1080, 700], rad=34, fill=WHITE, outline=p.a, w=8)
    p.R([950, 480, 1050, 600], rad=12, fill=p.t)
    p.L([(970, 520), (1030, 520)], w=6, c=WHITE); p.L([(970, 560), (1015, 560)], w=6, c=WHITE)
    # calendario con spunta in alto a destra
    x0, y0 = 1270, 250
    p.R([x0, y0, x0 + 170, y0 + 160], rad=18, fill=WHITE, outline=p.a, w=8)
    p.R([x0, y0, x0 + 170, y0 + 44], rad=18, fill=p.a)
    p.R([x0, y0 + 26, x0 + 170, y0 + 44], fill=p.a)
    for dx in (40, 130):
        p.L([(x0 + dx, y0 - 22), (x0 + dx, y0 + 16)], w=10)
    p.L([(x0 + 45, y0 + 102), (x0 + 75, y0 + 130), (x0 + 128, y0 + 72)], w=12)


ICONS = {
    "quick": quick, "calc": calc, "klarna": klarna, "planb": planb, "collective": collective,
    "niche": niche, "pureverve": pureverve, "creators": creators, "login": login, "kits": kits,
    "retail": retail, "chat_cart": chat_cart, "colour_fade": colour_fade,
    "catalog": catalog, "winter_care": winter_care, "subscription": subscription,
}
