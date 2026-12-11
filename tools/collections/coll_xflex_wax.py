# Descrizione collezione Edelstein Xflex Wax (xflex-wax, 674958377341), 11.12.2026, skill clichair-collection-rewriter.
# Fatti dalle schede delle 7 cere attive (le 3 opache ARCHIVED non citate). Strongly Blue: pigmento CI 42090,
# effetto anti-giallo confermato da Francesco l'11.12.2026, scritto come attenuazione visiva dei toni gialli.
import json, re, html as H
H2a = "font-size:1.35em;font-weight:700;line-height:1.3;margin:1.2em 0 .45em;padding-bottom:.25em;border-bottom:1px solid #e3e3e3"
H2b = "font-size:1.35em;font-weight:700;line-height:1.3;margin:1.6em 0 .45em;padding-bottom:.25em;border-bottom:1px solid #e3e3e3"
H3 = "font-size:1.12em;font-weight:700;margin:1.15em 0 .4em"
A = "font-weight:700;color:inherit;text-decoration:underline"
BOX = "margin:1em 0 0;padding:12px 16px;border:1px solid #dcdcdc;border-radius:8px;font-size:.95em"
SUM = "display:flex;justify-content:space-between;align-items:center;gap:12px;list-style:none;cursor:pointer;font-weight:700;padding:12px 16px;background:#f4f4f4;border:1px solid #dcdcdc;border-radius:8px;margin-top:1em"
HANDLES = ["xflex-glowing-hair-wax", "xflex-strongly-hair-wax", "xflex-spider-hair-wax", "xflex-strongly-blue", "xflex-strongly-red", "xflex-glowing-brown", "xflex-glowing-orange"]
NAMES = ["Xflex Glowing Hair Wax", "Xflex Strongly Hair Wax", "Xflex Spider Hair Wax", "Xflex Strongly Blue", "Xflex Strongly Red", "Xflex Glowing Brown", "Xflex Glowing Orange"]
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
  intro="Xflex Wax is the Edelstein hair wax range for shaping, texture and shine, from medium to maximum hold. Seven 100 ml waxes: Glowing, Strongly and the fibre wax Spider, plus tinted versions, including Strongly Blue for grey hair.",
  who=["Short and medium-length cuts: polished, structured, spiky or tousled styles", "Unruly hair that needs maximum hold", "Grey, white or blonde hair with yellowish tones (Strongly Blue)", "Barbershops and salons that finish the cut with wax"],
  items=["medium hold with a shiny finish and argan oil, on damp or dry hair.", "maximum hold with a shiny finish, for structured styles and unruly hair.", "fibre wax with extra strong hold and a semi-gloss finish, for spiky, textured styles.", "maximum hold; its blue pigment visually softens yellowish tones on grey, white and blonde hair.", "the red version of Strongly, maximum hold with a shiny finish.", "medium hold with a brown tint, for brown and dark hair.", "medium hold with an orange tint, for blonde, golden brown and copper hair."],
  res="Defined, textured or polished styles with the hold and finish you choose, that wash out with shampoo.",
  faq=[("Which Xflex wax holds the most?", "Strongly Hair Wax, Strongly Blue and Strongly Red have maximum hold; Spider has an extra strong hold with a fibrous texture; the Glowing waxes have a medium hold."),
       ("Is Strongly Blue suitable for grey hair?", "Yes: its blue pigment visually softens yellowish tones on grey, white and blonde hair and washes out with shampoo. On very light or porous hair, test on a hidden strand first.")],
  mt="Xflex Wax · Hair Wax for Hold and Shine",
  md="Xflex Wax by Edelstein: Glowing, Strongly and Spider hair waxes, tinted versions and Strongly Blue for grey hair. Official Edelstein distributor in Switzerland."),
 "it": dict(
  intro="Xflex Wax è la gamma di cere per capelli Edelstein per modellare, dare texture e lucentezza, dalla tenuta media a quella massima. Sette cere da 100 ml: Glowing, Strongly e la cera fibrosa Spider, più versioni colorate, tra cui Strongly Blue per i capelli grigi.",
  who=["Tagli corti e medi: stili ordinati, strutturati, a punta o spettinati", "Capelli ribelli che hanno bisogno della tenuta massima", "Capelli grigi, bianchi o biondi con toni gialli (Strongly Blue)", "Barbershop e saloni che rifiniscono il taglio con la cera"],
  items=["tenuta media, effetto lucido e olio di argan, su capelli umidi o asciutti.", "tenuta massima con effetto lucido, per stili strutturati e capelli ribelli.", "cera fibrosa con tenuta extra forte ed effetto semi-lucido, per stili a punta e con texture.", "tenuta massima; il suo pigmento blu attenua visivamente i toni gialli su capelli grigi, bianchi e biondi.", "la versione rossa di Strongly, tenuta massima con effetto lucido.", "tenuta media con tinta marrone, per capelli castani e scuri.", "tenuta media con tinta arancione, per capelli biondi, castano dorato e ramati."],
  res="Stili definiti, con texture o ordinati, con la tenuta e l'effetto che scegli, che si lavano via con lo shampoo.",
  faq=[("Quale cera Xflex tiene di più?", "Strongly Hair Wax, Strongly Blue e Strongly Red hanno tenuta massima; Spider ha una tenuta extra forte con texture fibrosa; le cere Glowing hanno tenuta media."),
       ("Strongly Blue è adatta ai capelli grigi?", "Sì: il suo pigmento blu attenua visivamente i toni gialli su capelli grigi, bianchi e biondi e si lava via con lo shampoo. Su capelli molto chiari o porosi, prova prima su una ciocca nascosta.")],
  mt="Xflex Wax · Cere per capelli, tenuta e lucido",
  md="Xflex Wax di Edelstein: cere Glowing, Strongly e Spider, versioni colorate e Strongly Blue per i capelli grigi. Distributore ufficiale Edelstein in Svizzera."),
 "de": dict(
  intro="Xflex Wax ist das Haarwachs-Sortiment von Edelstein zum Formen, für Textur und Glanz, von mittlerem bis maximalem Halt. Sieben Wachse zu 100 ml: Glowing, Strongly und das Faserwachs Spider, dazu getönte Versionen, darunter Strongly Blue für graues Haar.",
  who=["Kurze und mittellange Schnitte: gepflegte, strukturierte, stachelige oder zerzauste Stylings", "Widerspenstiges Haar, das maximalen Halt braucht", "Graues, weisses oder blondes Haar mit Gelbstich (Strongly Blue)", "Barbershops und Salons, die den Schnitt mit Wachs abschliessen"],
  items=["mittlerer Halt, glänzendes Finish und Arganöl, auf feuchtem oder trockenem Haar.", "maximaler Halt mit glänzendem Finish, für strukturierte Stylings und widerspenstiges Haar.", "Faserwachs mit extra starkem Halt und halbglänzendem Finish, für stachelige, texturierte Stylings.", "maximaler Halt; das blaue Pigment schwächt Gelbstiche auf grauem, weissem und blondem Haar optisch ab.", "die rote Version von Strongly, maximaler Halt mit glänzendem Finish.", "mittlerer Halt mit brauner Tönung, für braunes und dunkles Haar.", "mittlerer Halt mit orangefarbener Tönung, für blondes, goldbraunes und kupferfarbenes Haar."],
  res="Definierte, texturierte oder gepflegte Stylings mit dem gewählten Halt und Finish, mit Shampoo auswaschbar.",
  faq=[("Welches Xflex-Wachs hält am stärksten?", "Strongly Hair Wax, Strongly Blue und Strongly Red haben maximalen Halt; Spider hat extra starken Halt mit faseriger Textur; die Glowing-Wachse haben mittleren Halt."),
       ("Eignet sich Strongly Blue für graues Haar?", "Ja: Das blaue Pigment schwächt Gelbstiche auf grauem, weissem und blondem Haar optisch ab und lässt sich mit Shampoo auswaschen. Bei sehr hellem oder porösem Haar zuerst an einer verdeckten Strähne testen.")],
  mt="Xflex Wax · Haarwachs für Halt und Glanz",
  md="Xflex Wax von Edelstein: Glowing-, Strongly- und Spider-Haarwachse, getönte Versionen und Strongly Blue für graues Haar. Offizieller Distributor in der Schweiz."),
 "fr": dict(
  intro="Xflex Wax est la gamme de cires capillaires Edelstein pour modeler, texturer et faire briller, de tenue moyenne à maximale. Sept cires de 100 ml : Glowing, Strongly et la cire fibreuse Spider, plus des versions teintées, dont Strongly Blue pour cheveux gris.",
  who=["Coupes courtes et mi-longues : coiffures nettes, structurées, en pointes ou décoiffées", "Cheveux rebelles qui demandent une tenue maximale", "Cheveux gris, blancs ou blonds aux reflets jaunes (Strongly Blue)", "Barbershops et salons qui terminent la coupe à la cire"],
  items=["tenue moyenne, fini brillant et huile d'argan, sur cheveux humides ou secs.", "tenue maximale au fini brillant, pour coiffures structurées et cheveux rebelles.", "cire fibreuse à tenue extra forte et fini semi-brillant, pour coiffures en pointes et texturées.", "tenue maximale ; son pigment bleu atténue visuellement les reflets jaunes sur cheveux gris, blancs et blonds.", "la version rouge de Strongly, tenue maximale au fini brillant.", "tenue moyenne avec une teinte brune, pour cheveux bruns et foncés.", "tenue moyenne avec une teinte orange, pour cheveux blonds, châtain doré et cuivrés."],
  res="Des coiffures définies, texturées ou nettes, avec la tenue et le fini choisis, qui partent au shampoing.",
  faq=[("Quelle cire Xflex tient le plus ?", "Strongly Hair Wax, Strongly Blue et Strongly Red ont une tenue maximale ; Spider a une tenue extra forte avec une texture fibreuse ; les cires Glowing ont une tenue moyenne."),
       ("Strongly Blue convient-elle aux cheveux gris ?", "Oui : son pigment bleu atténue visuellement les reflets jaunes sur cheveux gris, blancs et blonds et part au shampoing. Sur cheveux très clairs ou poreux, testez d'abord sur une mèche cachée.")],
  mt="Xflex Wax · Cires capillaires, tenue et brillance",
  md="Xflex Wax d'Edelstein : cires Glowing, Strongly et Spider, versions teintées et Strongly Blue pour cheveux gris. Distributeur officiel Edelstein en Suisse."),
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
json.dump(out, open("/home/claude/xg/coll_wax_out.json", "w"), ensure_ascii=False, indent=1)
