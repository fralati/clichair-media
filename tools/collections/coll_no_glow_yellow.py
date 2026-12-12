# Descrizione collezione Code Zero No Glow Yellow (no-glow-yellow, 665958416765), 12.12.2026, skill clichair-collection-rewriter.
# Fatti dalle schede lette il 12.12.2026 (vedi tools/line_page_no_glow_yellow.py): shampoo pH 5.5 e maschera pH 4.0, entrambi con
# CI 60730 (Acid Violet 43) e CI 60725; shampoo con solfati (niente "senza solfati"); niente "sigillante", "chiude la cuticola", "setosi".
# Riquadro PRO: avviso "in parte" (Shampoo 1000, Mask 1000 e Protocol solo PRO; decisione di Francesco del 12.12.2026 di tenerlo).
import json, re, html as H
H2a = "font-size:1.35em;font-weight:700;line-height:1.3;margin:1.2em 0 .45em;padding-bottom:.25em;border-bottom:1px solid #e3e3e3"
H2b = "font-size:1.35em;font-weight:700;line-height:1.3;margin:1.6em 0 .45em;padding-bottom:.25em;border-bottom:1px solid #e3e3e3"
H3 = "font-size:1.12em;font-weight:700;margin:1.15em 0 .4em"
A = "font-weight:700;color:inherit;text-decoration:underline"
BOX = "margin:1em 0 0;padding:12px 16px;border:1px solid #dcdcdc;border-radius:8px;font-size:.95em"
SUM = "display:flex;justify-content:space-between;align-items:center;gap:12px;list-style:none;cursor:pointer;font-weight:700;padding:12px 16px;background:#f4f4f4;border:1px solid #dcdcdc;border-radius:8px;margin-top:1em"
HANDLES = ["no-glow-yellow-shampoo-300", "no-glow-yellow-mask-300", "ngy-blonde-silver-ritual", "no-glow-yellow-shampoo-1000", "no-glow-yellow-mask-1000", "ngy-blonde-silver-protocol"]
NAMES = ["No Glow Yellow Shampoo 300", "No Glow Yellow Mask 300", "NGY Blonde & Silver Ritual", "No Glow Yellow Shampoo 1000", "No Glow Yellow Mask 1000", "NGY Blonde & Silver Protocol"]
UI = {
 "en": dict(pre="", row="Read the guide: products, who it's for and FAQ", h=["Who it's for", "What's in this collection", "The result", "FAQ"],
            close="From cliCHair, official Code Zero distributor in Switzerland.",
            pro='Some products in this collection are reserved for verified professionals with a PRO account and are visible only after logging in. <a href="/pages/professionals" style="%s">Discover the PRO advantages</a> or <a href="/pages/pro-login" style="%s">register as a PRO</a>.' % (A, A)),
 "it": dict(pre="/it", row="Leggi la guida: prodotti, per chi è e FAQ", h=["Per chi è", "Cosa contiene", "Il risultato", "FAQ"],
            close="Da cliCHair, distributore ufficiale Code Zero in Svizzera.",
            pro='Alcuni prodotti di questa collezione sono riservati ai professionisti con account PRO verificato e sono visibili solo dopo l\'accesso. <a href="/it/pages/professionals" style="%s">Scopri i vantaggi PRO</a> oppure <a href="/it/pages/pro-login" style="%s">registrati come PRO</a>.' % (A, A)),
 "de": dict(pre="/de", row="Zum Ratgeber: Produkte, für wen und FAQ", h=["Für wen", "Was diese Kollektion enthält", "Das Ergebnis", "FAQ"],
            close="Von cliCHair, offizieller Code-Zero-Distributor in der Schweiz.",
            pro='Einige Produkte dieser Kollektion sind verifizierten Profis mit PRO-Konto vorbehalten und erst nach der Anmeldung sichtbar. <a href="/de/pages/professionals" style="%s">Entdecken Sie die PRO-Vorteile</a> oder <a href="/de/pages/pro-login" style="%s">registrieren Sie sich als PRO</a>.' % (A, A)),
 "fr": dict(pre="/fr", row="Lire le guide : produits, pour qui et FAQ", h=["Pour qui", "Ce que contient cette collection", "Le résultat", "FAQ"],
            close="Par cliCHair, distributeur officiel Code Zero en Suisse.",
            pro='Certains produits de cette collection sont réservés aux professionnels disposant d\'un compte PRO vérifié et ne sont visibles qu\'après connexion. <a href="/fr/pages/professionals" style="%s">Découvrez les avantages PRO</a> ou <a href="/fr/pages/pro-login" style="%s">devenez membre PRO</a>.' % (A, A)),
}
C = {
 "en": dict(
  intro="Code Zero No Glow Yellow is the anti-yellow line for blonde, bleached, grey and white hair. A pH 5.5 shampoo and a pH 4.0 mask, both with violet pigments, help neutralise visible yellow tones, in home and salon sizes.",
  who=["Blonde or highlighted hair that turns yellow", "Bleached hair that needs a cool tone between services", "Grey and white hair with yellowish reflections", "Salons offering a toning service at the wash basin"],
  items=["step 1, toning shampoo with violet pigments, pH 5.5.", "step 2, toning mask with violet pigments and rice bran, soybean and safflower oils, pH 4.0.", "the home kit with Shampoo 300 and Mask 300.", "the salon size of the toning shampoo.", "the salon size of the toning mask.", "the salon kit with Shampoo 1000 and Mask 1000."],
  res="A cooler blonde and clearer silver reflections, refreshed at each use.",
  faq=[("Why two steps?", "Shampoo and mask both contain violet pigments, CI 60730 (Acid Violet 43) and CI 60725: the mask, at pH 4.0, adds a second toning step after the shampoo."),
       ("Does it work on grey hair?", "Yes. The line is designed for blonde, bleached, grey and white hair with visible yellow tones; on very light or porous hair, test on a strand first.")],
  mt="Code Zero No Glow Yellow · Purple Shampoo & Mask",
  md="Code Zero No Glow Yellow: violet shampoo and pH 4.0 mask that help neutralise yellow tones on blonde, bleached and grey hair. Shop at cliCHair Switzerland."),
 "it": dict(
  intro="Code Zero No Glow Yellow è la linea antigiallo per capelli biondi, decolorati, grigi e bianchi. Uno shampoo a pH 5.5 e una maschera a pH 4.0, entrambi con pigmenti viola, aiutano a neutralizzare i toni gialli visibili, in formato casa e salone.",
  who=["Capelli biondi o con mèches che ingialliscono", "Capelli decolorati che hanno bisogno di un tono freddo tra un servizio e l'altro", "Capelli grigi e bianchi con riflessi giallastri", "Saloni che offrono un servizio tonalizzante al lavatesta"],
  items=["passaggio 1, shampoo tonalizzante con pigmenti viola, pH 5.5.", "passaggio 2, maschera tonalizzante con pigmenti viola e oli di crusca di riso, soia e cartamo, pH 4.0.", "il kit per casa con Shampoo 300 e Mask 300.", "il formato salone dello shampoo tonalizzante.", "il formato salone della maschera tonalizzante.", "il kit per il salone con Shampoo 1000 e Mask 1000."],
  res="Un biondo più freddo e riflessi argento più netti, rinnovati a ogni utilizzo.",
  faq=[("Perché due passaggi?", "Shampoo e maschera contengono entrambi pigmenti viola, CI 60730 (Acid Violet 43) e CI 60725: la maschera, a pH 4.0, aggiunge un secondo passaggio tonalizzante dopo lo shampoo."),
       ("Funziona sui capelli grigi?", "Sì. La linea è pensata per capelli biondi, decolorati, grigi e bianchi con toni gialli visibili; sui capelli molto chiari o porosi fai prima una prova su ciocca.")],
  mt="Code Zero No Glow Yellow · Shampoo antigiallo",
  md="Code Zero No Glow Yellow: shampoo antigiallo viola e maschera a pH 4.0 per capelli biondi, decolorati e grigi, casa e salone. Scoprili su cliCHair Svizzera."),
 "de": dict(
  intro="Code Zero No Glow Yellow ist die Anti-Gelbstich-Linie für blondes, blondiertes, graues und weisses Haar. Ein Shampoo mit pH 5.5 und eine Maske mit pH 4.0, beide mit violetten Pigmenten, helfen, sichtbare Gelbstiche zu neutralisieren, für zu Hause und den Salon.",
  who=["Blondes oder gesträhntes Haar mit Gelbstich", "Blondiertes Haar, das zwischen den Behandlungen einen kühlen Ton braucht", "Graues und weisses Haar mit gelblichen Reflexen", "Salons mit einem tönenden Service am Waschbecken"],
  items=["Schritt 1, tönendes Shampoo mit violetten Pigmenten, pH 5.5.", "Schritt 2, tönende Maske mit violetten Pigmenten und Reiskleie-, Soja- und Distelöl, pH 4.0.", "das Heim-Kit mit Shampoo 300 und Mask 300.", "die Salongrösse des tönenden Shampoos.", "die Salongrösse der tönenden Maske.", "das Salon-Kit mit Shampoo 1000 und Mask 1000."],
  res="Ein kühleres Blond und klarere Silberreflexe, bei jeder Anwendung aufgefrischt.",
  faq=[("Warum zwei Schritte?", "Shampoo und Maske enthalten beide violette Pigmente, CI 60730 (Acid Violet 43) und CI 60725: Die Maske mit pH 4.0 ergänzt nach dem Shampoo einen zweiten tönenden Schritt."),
       ("Wirkt es auch bei grauem Haar?", "Ja. Die Linie ist für blondes, blondiertes, graues und weisses Haar mit sichtbarem Gelbstich gedacht; bei sehr hellem oder porösem Haar zuerst einen Strähnentest machen.")],
  mt="Code Zero No Glow Yellow · Silbershampoo & Maske",
  md="Code Zero No Glow Yellow: Silbershampoo und Maske mit pH 4.0, die Gelbstich bei blondem, blondiertem und grauem Haar mildern helfen. Bei cliCHair Schweiz."),
 "fr": dict(
  intro="Code Zero No Glow Yellow est la gamme déjaunissante pour cheveux blonds, décolorés, gris et blancs. Un shampooing à pH 5.5 et un masque à pH 4.0, tous deux aux pigments violets, aident à neutraliser les reflets jaunes visibles, en format maison et salon.",
  who=["Cheveux blonds ou méchés qui jaunissent", "Cheveux décolorés qui ont besoin d'un ton froid entre deux prestations", "Cheveux gris et blancs aux reflets jaunâtres", "Salons qui proposent un service déjaunissant au bac"],
  items=["étape 1, shampooing déjaunissant aux pigments violets, pH 5.5.", "étape 2, masque déjaunissant aux pigments violets et aux huiles de son de riz, de soja et de carthame, pH 4.0.", "le kit maison avec Shampoo 300 et Mask 300.", "le format salon du shampooing déjaunissant.", "le format salon du masque déjaunissant.", "le kit salon avec Shampoo 1000 et Mask 1000."],
  res="Un blond plus froid et des reflets argentés plus nets, ravivés à chaque utilisation.",
  faq=[("Pourquoi deux étapes ?", "Le shampooing et le masque contiennent tous deux des pigments violets, CI 60730 (Acid Violet 43) et CI 60725 : le masque, à pH 4.0, ajoute une seconde étape déjaunissante après le shampooing."),
       ("Fonctionne-t-il sur cheveux gris ?", "Oui. La gamme est pensée pour les cheveux blonds, décolorés, gris et blancs aux reflets jaunes visibles ; sur cheveux très clairs ou poreux, faites d'abord un test sur mèche.")],
  mt="Code Zero No Glow Yellow · Shampooing déjaunissant",
  md="Code Zero No Glow Yellow : shampooing violet déjaunissant et masque à pH 4.0 pour cheveux blonds, décolorés et gris, maison et salon. Sur cliCHair Suisse."),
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
json.dump(out, open("/home/claude/ngyc/coll_out.json", "w"), ensure_ascii=False, indent=1)
