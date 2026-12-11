# Descrizione collezione Edelstein Xflex Gel (xflex-gel, 674958279037), 11.12.2026, skill clichair-collection-rewriter.
# Fatti dalle schede delle 8 gel attive lette l'11.12.2026 (Lux & Fix e' ARCHIVED: non citata).
import json, re, html as H
H2a = "font-size:1.35em;font-weight:700;line-height:1.3;margin:1.2em 0 .45em;padding-bottom:.25em;border-bottom:1px solid #e3e3e3"
H2b = "font-size:1.35em;font-weight:700;line-height:1.3;margin:1.6em 0 .45em;padding-bottom:.25em;border-bottom:1px solid #e3e3e3"
H3 = "font-size:1.12em;font-weight:700;margin:1.15em 0 .4em"
A = "font-weight:700;color:inherit;text-decoration:underline"
BOX = "margin:1em 0 0;padding:12px 16px;border:1px solid #dcdcdc;border-radius:8px;font-size:.95em"
SUM = "display:flex;justify-content:space-between;align-items:center;gap:12px;list-style:none;cursor:pointer;font-weight:700;padding:12px 16px;background:#f4f4f4;border:1px solid #dcdcdc;border-radius:8px;margin-top:1em"
HANDLES = ["xflex-rebel-hair-gel", "xflex-amber-hair-gel", "xflex-aquae-hair-gel", "xflex-coolstyle-hair-gel", "xflex-fruit-hair-gel", "xflex-wax-gel", "xflex-glaze-spray", "xflex-black-gel-grey-coverage-clichair"]
NAMES = ["Xflex Rebel Hair Gel", "Xflex Amber Hair Gel", "Xflex Aquae Hair Gel", "Xflex Coolstyle Hair Gel", "Xflex Fruit Hair Gel", "Xflex Wax Gel", "Xflex Glaze Spray Gel", "Xflex Black Gel"]
UI = {
 "en": dict(pre="", row="Read the guide: products, who it's for and FAQ", h=["Who it's for", "What's in this collection", "The result", "FAQ"],
            close="From cliCHair, official Edelstein distributor in Switzerland.",
            pro='Are you a hair professional? With a verified PRO account you get net salon prices and access to the full professional catalogue. <a href="/pages/professionals" style="%s">Discover the PRO advantages</a> or <a href="/pages/pro-login" style="%s">register as a PRO</a>.' % (A, A)),
 "it": dict(pre="/it", row="Leggi la guida: prodotti, per chi è e FAQ", h=["Per chi è", "Cosa contiene", "Il risultato", "FAQ"],
            close="Da cliCHair, distributore ufficiale Edelstein in Svizzera.",
            pro='Sei un professionista? Con l\'account PRO verificato accedi ai prezzi netti per saloni e al catalogo professionale completo. <a href="/it/pages/professionals" style="%s">Scopri i vantaggi PRO</a> oppure <a href="/it/pages/pro-login" style="%s">registrati come PRO</a>.' % (A, A)),
 "de": dict(pre="/de", row="Zum Ratgeber: Produkte, für wen und FAQ", h=["Für wen", "Was diese Kollektion enthält", "Das Ergebnis", "FAQ"],
            close="Von cliCHair, offizieller Edelstein-Distributor in der Schweiz.",
            pro='Sind Sie Profi? Mit einem verifizierten PRO-Konto erhalten Sie Netto-Salonpreise und Zugang zum kompletten Profi-Sortiment. <a href="/de/pages/professionals" style="%s">Entdecken Sie die PRO-Vorteile</a> oder <a href="/de/pages/pro-login" style="%s">registrieren Sie sich als PRO</a>.' % (A, A)),
 "fr": dict(pre="/fr", row="Lire le guide : produits, pour qui et FAQ", h=["Pour qui", "Ce que contient cette collection", "Le résultat", "FAQ"],
            close="Par cliCHair, distributeur officiel Edelstein en Suisse.",
            pro='Vous êtes professionnel ? Avec un compte PRO vérifié, vous accédez aux prix nets salon et au catalogue professionnel complet. <a href="/fr/pages/professionals" style="%s">Découvrez les avantages PRO</a> ou <a href="/fr/pages/pro-login" style="%s">devenez membre PRO</a>.' % (A, A)),
}
C = {
 "en": dict(
  intro="Xflex Gel is the Edelstein hair gel range for defined, shiny styles, from strong to extreme hold. Five 500 ml gels, a wax-gel, a spray gel and a black gel that temporarily masks grey, for barbershops, salons and home.",
  who=["Short and medium-length cuts: slick-backs, side partings, spikes and textured crops", "A wet look on damp hair or sharper definition on dry hair", "Grey or salt-and-pepper hair to darken temporarily while styling", "Barbershops and salons that finish the cut with gel"],
  items=["ultra strong hold, with a UV filter, 500 ml.", "extreme hold, with hydrolysed wool, 500 ml.", "extra strong hold, with panthenol and vitamins C and E, 500 ml.", "extra strong hold, the same formula as Aquae with another fragrance, 500 ml.", "extra strong hold with a fruity fragrance, 500 ml.", "wax-gel hybrid with strong hold and shine, 200 ml.", "spray gel with a memory effect and a UV filter, 200 ml.", "black-pigmented gel that masks grey temporarily, 100 ml."],
  res="Defined styles with a shiny finish, at the hold you choose, that wash out with shampoo.",
  faq=[("Which Xflex gel holds the most?", "Amber has extreme hold and Rebel ultra strong hold; Aquae, Coolstyle and Fruit are extra strong, and Wax Gel is strong."),
       ("Does Black Gel colour the hair?", "Only temporarily: the black pigment masks grey while styling and goes with the next shampoo. Avoid contact with the eyes.")],
  mt="Xflex Gel · Hair Gels for Hold and Shine",
  md="Xflex Gel by Edelstein: extra strong, ultra strong and extreme hair gels, a wax-gel, a spray gel and Black Gel for grey hair. Official distributor in Switzerland."),
 "it": dict(
  intro="Xflex Gel è la gamma di gel per capelli Edelstein per stili definiti e lucidi, dalla tenuta forte a quella estrema. Cinque gel da 500 ml, un cera-gel, un gel spray e un gel nero che maschera temporaneamente i bianchi, per barbershop, saloni e casa.",
  who=["Tagli corti e medi: slick back, riga laterale, punte e crop con texture", "Effetto bagnato su capelli umidi o definizione più netta su capelli asciutti", "Capelli bianchi o sale e pepe da scurire temporaneamente durante lo styling", "Barbershop e saloni che rifiniscono il taglio con il gel"],
  items=["tenuta ultra forte, con filtro UV, 500 ml.", "tenuta estrema, con lana idrolizzata, 500 ml.", "tenuta extra forte, con pantenolo e vitamine C ed E, 500 ml.", "tenuta extra forte, la stessa formula di Aquae con un'altra profumazione, 500 ml.", "tenuta extra forte con profumo fruttato, 500 ml.", "ibrido cera-gel con tenuta forte e lucentezza, 200 ml.", "gel spray con effetto memoria e filtro UV, 200 ml.", "gel con pigmento nero che maschera temporaneamente i bianchi, 100 ml."],
  res="Stili definiti con finitura lucida, alla tenuta che scegli, che si lavano via con lo shampoo.",
  faq=[("Quale gel Xflex tiene di più?", "Amber ha tenuta estrema e Rebel ultra forte; Aquae, Coolstyle e Fruit sono extra forti e Wax Gel è forte."),
       ("Black Gel colora i capelli?", "Solo temporaneamente: il pigmento nero maschera i bianchi durante lo styling e va via con lo shampoo successivo. Evita il contatto con gli occhi.")],
  mt="Xflex Gel · Gel per capelli, tenuta e lucido",
  md="Xflex Gel di Edelstein: gel per capelli extra forti, ultra forti ed estremi, un cera-gel, un gel spray e Black Gel per i bianchi. Distributore ufficiale in Svizzera."),
 "de": dict(
  intro="Xflex Gel ist das Haargel-Sortiment von Edelstein für definierte, glänzende Stylings, von starkem bis extremem Halt. Fünf Gele zu 500 ml, ein Wachs-Gel, ein Sprühgel und ein schwarzes Gel, das graues Haar vorübergehend kaschiert, für Barbershop, Salon und zu Hause.",
  who=["Kurze und mittellange Schnitte: Slick-back, Seitenscheitel, Spikes und texturierte Crops", "Wet-Look auf feuchtem Haar oder präzisere Definition auf trockenem Haar", "Graues oder graumeliertes Haar, das beim Stylen vorübergehend dunkler wirken soll", "Barbershops und Salons, die den Schnitt mit Gel abschliessen"],
  items=["ultra starker Halt, mit UV-Filter, 500 ml.", "extremer Halt, mit hydrolysierter Wolle, 500 ml.", "extra starker Halt, mit Panthenol und den Vitaminen C und E, 500 ml.", "extra starker Halt, dieselbe Formel wie Aquae mit anderem Duft, 500 ml.", "extra starker Halt mit fruchtigem Duft, 500 ml.", "Wachs-Gel-Hybrid mit starkem Halt und Glanz, 200 ml.", "Sprühgel mit Memory-Effekt und UV-Filter, 200 ml.", "Gel mit schwarzem Pigment, das graues Haar vorübergehend kaschiert, 100 ml."],
  res="Definierte Stylings mit glänzendem Finish, im gewählten Halt, mit Shampoo auswaschbar.",
  faq=[("Welches Xflex-Gel hält am stärksten?", "Amber hat extremen und Rebel ultra starken Halt; Aquae, Coolstyle und Fruit sind extra stark, Wax Gel ist stark."),
       ("Färbt Black Gel das Haar?", "Nur vorübergehend: Das schwarze Pigment kaschiert graues Haar beim Stylen und geht mit der nächsten Haarwäsche weg. Kontakt mit den Augen vermeiden.")],
  mt="Xflex Gel · Haargel für Halt und Glanz",
  md="Xflex Gel von Edelstein: Haargele mit extra starkem, ultra starkem und extremem Halt, Wachs-Gel, Sprühgel und Black Gel für graues Haar. Offizieller Distributor."),
 "fr": dict(
  intro="Xflex Gel est la gamme de gels capillaires Edelstein pour des coiffures définies et brillantes, de tenue forte à extrême. Cinq gels de 500 ml, une cire-gel, un gel en spray et un gel noir qui masque temporairement les cheveux blancs, pour barbershop, salon et maison.",
  who=["Coupes courtes et mi-longues : slick back, raie sur le côté, pointes et coupes texturées", "Effet mouillé sur cheveux humides ou définition plus nette sur cheveux secs", "Cheveux gris ou poivre et sel à foncer temporairement en se coiffant", "Barbershops et salons qui terminent la coupe au gel"],
  items=["tenue ultra forte, avec filtre UV, 500 ml.", "tenue extrême, à la laine hydrolysée, 500 ml.", "tenue extra forte, avec panthénol et vitamines C et E, 500 ml.", "tenue extra forte, même formule qu'Aquae avec un autre parfum, 500 ml.", "tenue extra forte au parfum fruité, 500 ml.", "hybride cire-gel à tenue forte et brillance, 200 ml.", "gel en spray à effet mémoire avec filtre UV, 200 ml.", "gel au pigment noir qui masque temporairement les cheveux blancs, 100 ml."],
  res="Des coiffures définies au fini brillant, avec la tenue choisie, qui partent au shampoing.",
  faq=[("Quel gel Xflex tient le plus ?", "Amber a une tenue extrême et Rebel une tenue ultra forte ; Aquae, Coolstyle et Fruit sont extra forts et Wax Gel est fort."),
       ("Black Gel colore-t-il les cheveux ?", "Seulement temporairement : le pigment noir masque les cheveux blancs en coiffant et part au shampoing suivant. Éviter le contact avec les yeux.")],
  mt="Xflex Gel · Gels coiffants, tenue et brillance",
  md="Xflex Gel d'Edelstein : gels extra forts, ultra forts et extrêmes, cire-gel, gel en spray et Black Gel pour cheveux gris. Distributeur officiel en Suisse."),
}

def ent(s, lang):
    if lang == "en":
        return s
    # FR: espace insecable avant : ; ? ! (texte seulement)
    if lang == "fr":
        s = re.sub(r" ([:;?!])", " \\1", s)
    out = []
    for ch in s:
        if ord(ch) > 127:
            out.append("&nbsp;" if ch == " " else "&%s;" % H.entities.codepoint2name[ord(ch)])
        else:
            out.append(ch)
    return "".join(out)

def build(lang):
    u, c = UI[lang], C[lang]
    t = lambda s: ent(s, lang)
    b = '<p>%s %s</p>' % (t(c["intro"]), t(u["close"]))
    b += '<p style="%s">%s</p>' % (BOX, t(u["pro"]))
    b += '<details><summary style="%s"><span>%s</span><span aria-hidden="true" style="font-size:1.5em;font-weight:400;line-height:1">+</span></summary>' % (SUM, t(u["row"]))
    b += '<h2 style="%s">%s</h2><ul>%s</ul>' % (H2a, t(u["h"][0]), "".join("<li>%s</li>" % t(x) for x in c["who"]))
    b += '<h2 style="%s">%s</h2><ul>%s</ul>' % (H2b, t(u["h"][1]), "".join('<li><a href="%s/products/%s" style="%s">%s</a>: %s</li>' % (u["pre"], h, A, n, t(x)) for h, n, x in zip(HANDLES, NAMES, c["items"])))
    b += '<h2 style="%s">%s</h2><p>%s</p>' % (H2b, t(u["h"][2]), t(c["res"]))
    b += '<h2 style="%s">%s</h2>' % (H2b, t(u["h"][3]))
    for q, a in c["faq"]:
        b += '<h3 style="%s">%s</h3><p>%s</p>' % (H3, t(q), t(a))
    b += "</details>"
    if lang == "fr":
        b = b.replace("</a>: ", "</a>&nbsp;: ")
    mt, md = c["mt"], c["md"]
    if lang == "fr":
        mt = re.sub(r" ([:;?!])", " \\1", mt); md = re.sub(r" ([:;?!])", " \\1", md)
    return b, mt, md

out = {}
for L in ("en", "it", "de", "fr"):
    b, mt, md = build(L)
    words = len((C[L]["intro"] + " " + UI[L]["close"]).split())
    txt = re.sub("<[^>]+>", " ", H.unescape(b))
    errs = []
    if not b.isascii(): errs.append("non-ascii")
    for bad in ("—", "–", "ß", "%", "CHF", "guarant", "100", "exclusi", "esclusiv"):
        if bad in txt and bad != "100": errs.append(bad)
    if len(mt) > 60: errs.append("mt %d" % len(mt))
    if not 120 <= len(md) <= 165: errs.append("md %d" % len(md))
    print(L, "intro parole", words, "tot parole", len(txt.split()), "len", len(b), "mt", len(mt), "md", len(md), errs)
    out[L] = dict(body=b, mt=mt, md=md)
json.dump(out, open("/home/claude/xg/coll_out.json", "w"), ensure_ascii=False, indent=1)
