# Illustrazione "i due codici" per l'articolo News sulle spedizioni DHL Express (19.12.2026), una per lingua.
# Scheda sinistra: codice JD (una scatola, per seguire il pacco). Scheda destra: numero a 10 cifre (tutta la spedizione,
# per cambiare la consegna). Numeri dimostrativi. Nessun logo DHL (Francesco lo voleva: non si riproduce un marchio altrui).
# Colori del tema "platform"; testo grigio scuro, mai nero assoluto.
# Uso: python3 tools/news_dhl_codes_render.py <cartella_out> -> 2612190930_clichair-news-dhl-codici-<lang>.webp (1520x960)
import os, sys
from PIL import Image, ImageDraw, ImageFont

S = 2; W, H = 1520, 960
DARK, LIGHT, WHITE, INK, GREY = "#3b4a8a", "#e5e8f4", "#ffffff", "#2b2b2b", "#7c8193"
F = "/usr/share/fonts/opentype/inter/"
SB, BD, RG = F + "Inter-SemiBold.otf", F + "Inter-Bold.otf", F + "Inter-Regular.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
NB = "\u00a0"
JD, WB = "JD014600001234567890", "1234567890"
TX = {
    "en": dict(title="Two codes, two jobs", l="JD code", ls="one single box", lu="To track the parcel", lw="In the cliCHair shipping email",
               r="10-digit number", rs="the whole shipment", ru="To change the delivery", rw="In the DHL message and tracking page",
               note="Only have the JD code? Search it on dhl.com: the 10 digits appear next to \u201cTracking Code\u201d."),
    "it": dict(title="Due codici, due usi", l="Codice JD", ls="una singola scatola", lu="Per seguire il pacco", lw="Nell'email di spedizione cliCHair",
               r="Numero a 10 cifre", rs="l'intera spedizione", ru="Per cambiare la consegna", rw="Nel messaggio e nel tracciamento DHL",
               note="Hai solo il codice JD? Cercalo su dhl.com: le 10 cifre sono accanto a \u00abCodice di monitoraggio\u00bb."),
    "de": dict(title="Zwei Codes, zwei Aufgaben", l="JD-Code", ls="ein einzelnes Paket", lu="Paket verfolgen", lw="In der Versand-E-Mail von cliCHair",
               r="10-stellige Nummer", rs="die ganze Sendung", ru="Zustellung \u00e4ndern", rw="In der DHL-Nachricht und Sendungsverfolgung",
               note="Nur den JD-Code? Auf dhl.com suchen: Die 10 Ziffern stehen neben \u00abSendungsnummer\u00bb."),
    "fr": dict(title="Deux codes, deux usages", l="Code JD", ls="un seul carton", lu="Pour suivre le colis", lw="Dans l'e-mail d'exp\u00e9dition cliCHair",
               r="Num\u00e9ro \u00e0 10 chiffres", rs="tout l'envoi", ru="Pour modifier la livraison", rw="Dans le message et le suivi DHL",
               note="Vous n'avez que le code JD" + NB + "? Cherchez-le sur dhl.com" + NB + ": les 10 chiffres sont \u00e0 c\u00f4t\u00e9 de \u00ab" + NB + "Code de suivi" + NB + "\u00bb."),
}


def f(path, size): return ImageFont.truetype(path, size * S)


class D:
    def __init__(s, img): s.d = ImageDraw.Draw(img)
    def R(s, b, rad=0, fill=None, outline=None, w=0): s.d.rounded_rectangle([v * S for v in b], radius=rad * S, fill=fill, outline=outline, width=w * S)
    def L(s, pts, w=6, c=DARK): s.d.line([(x * S, y * S) for x, y in pts], fill=c, width=w * S, joint="curve")
    def C(s, cx, cy, r, fill=None, outline=None, w=0): s.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill, outline=outline, width=w * S)
    def P(s, pts, fill): s.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    def tw(s, t, font): return s.d.textlength(t, font=font) / S
    def T(s, x, y, t, font, fill=INK, anchor="la"): s.d.text((x * S, y * S), t, font=font, fill=fill, anchor=anchor)


def box_icon(d, cx, cy, k=1.0, label=True):  # scatola in prospettiva semplice con etichetta a barre
    w, h = 120 * k, 92 * k
    x0, y0 = cx - w / 2, cy - h / 2
    d.P([(x0, y0), (x0 + 26 * k, y0 - 22 * k), (x0 + w + 26 * k, y0 - 22 * k), (x0 + w, y0)], LIGHT)
    d.L([(x0, y0), (x0 + 26 * k, y0 - 22 * k), (x0 + w + 26 * k, y0 - 22 * k), (x0 + w, y0)], w=5)
    d.P([(x0 + w, y0), (x0 + w + 26 * k, y0 - 22 * k), (x0 + w + 26 * k, y0 + h - 22 * k), (x0 + w, y0 + h)], LIGHT)
    d.L([(x0 + w, y0 + h), (x0 + w + 26 * k, y0 + h - 22 * k), (x0 + w + 26 * k, y0 - 22 * k)], w=5)
    d.R([x0, y0, x0 + w, y0 + h], rad=4, fill=WHITE, outline=DARK, w=5)
    d.L([(x0 + w / 2, y0), (x0 + w / 2, y0 + 26 * k)], w=5)
    if label:
        lx, ly = x0 + 18 * k, y0 + 40 * k
        d.R([lx, ly, lx + 62 * k, ly + 38 * k], rad=4, fill=LIGHT, outline=DARK, w=3)
        for i in range(7):
            xx = lx + 8 * k + i * 7 * k
            d.L([(xx, ly + 8 * k), (xx, ly + 30 * k)], w=2 if i % 2 else 3)


def magnifier(d, cx, cy):
    d.C(cx - 6, cy - 6, 15, outline=WHITE, w=5)
    d.L([(cx + 5, cy + 5), (cx + 18, cy + 18)], w=6, c=WHITE)


def phone(d, cx, cy):
    d.R([cx - 13, cy - 21, cx + 13, cy + 21], rad=5, outline=WHITE, w=4)
    d.L([(cx - 4, cy + 14), (cx + 4, cy + 14)], w=3, c=WHITE)
    d.R([cx + 8, cy - 26, cx + 32, cy - 11], rad=5, fill=WHITE)
    d.P([(cx + 12, cy - 12), (cx + 12, cy - 4), (cx + 19, cy - 12)], WHITE)


def card(d, x0, y0, x1, y1, num, title, code, mono_size, sub, where, use, icon, use_icon, t):
    d.R([x0, y0, x1, y1], rad=28, fill=WHITE, outline=DARK, w=4)
    cx = (x0 + x1) / 2
    d.C(x0 + 52, y0 + 52, 26, fill=DARK)
    d.T(x0 + 52, y0 + 53, num, f(BD, 28), fill=WHITE, anchor="mm")
    icon(d, cx)
    d.T(cx, y0 + 270, title, f(BD, 40), anchor="mm")
    fm = f(MONO, mono_size)
    cw = d.tw(code, fm) + 60
    d.R([cx - cw / 2, y0 + 318, cx + cw / 2, y0 + 418], rad=14, fill=LIGHT)
    d.T(cx, y0 + 368, code, fm, fill=DARK, anchor="mm")
    d.T(cx, y0 + 458, "= " + sub, f(RG, 30), fill=GREY, anchor="mm")
    fw = f(RG, 26)
    assert d.tw(where, fw) < (x1 - x0) - 60, where
    d.L([(cx - 40, y0 + 500), (cx + 40, y0 + 500)], w=3, c=LIGHT)
    d.T(cx, y0 + 532, where, fw, fill=INK, anchor="mm")
    fu = f(SB, 30)
    bw = d.tw(use, fu) + 120
    by = y1 - 96
    d.R([cx - bw / 2, by, cx + bw / 2, by + 64], rad=32, fill=DARK)
    use_icon(d, cx - bw / 2 + 44, by + 32)
    d.T(cx - bw / 2 + 82, by + 33, use, fu, fill=WHITE, anchor="lm")


def render(lang, out):
    t = TX[lang]
    img = Image.new("RGB", (W * S, H * S), LIGHT); d = D(img)
    d.T(W / 2, 66, t["title"], f(SB, 46), fill=DARK, anchor="mm")
    y0, y1 = 120, 800

    def one_box(d, cx): box_icon(d, cx - 10, y0 + 150, 1.15)

    def all_boxes(d, cx):
        box_icon(d, cx - 92, y0 + 150, 0.85); box_icon(d, cx + 62, y0 + 150, 0.85)
        d.L([(cx - 160, y0 + 216), (cx - 160, y0 + 228), (cx + 140, y0 + 228), (cx + 140, y0 + 216)], w=5)

    card(d, 60, y0, 730, y1, "1", t["l"], JD, 34, t["ls"], t["lw"], t["lu"], one_box, magnifier, t)
    card(d, 790, y0, 1460, y1, "2", t["r"], WB, 52, t["rs"], t["rw"], t["ru"], all_boxes, phone, t)
    d.L([(738, 460), (782, 460)], w=6)
    d.P([(790, 460), (772, 446), (772, 474)], DARK)
    fn = f(RG, 28)
    note = t["note"]
    assert d.tw(note, fn) < W - 100, (lang, d.tw(note, fn))
    for lbl, wid in ((t["l"], 600), (t["r"], 600)):
        assert d.tw(lbl, f(BD, 40)) < wid, lbl
    for u in (t["lu"], t["ru"]):
        assert d.tw(u, f(SB, 30)) + 120 < 640, u
    d.T(W / 2, 880, note, fn, fill=INK, anchor="mm")
    path = os.path.join(out, "2612190930_clichair-news-dhl-codici-%s.webp" % lang)
    img.resize((W, H), Image.LANCZOS).save(path, "WEBP", quality=90)
    print(path)


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for lang in ("en", "it", "de", "fr"):
        render(lang, out)
