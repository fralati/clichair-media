# Generatore articolo News "Pagine dei marchi" (giro automatico del 10.12.2026, formato 4 Piattaforma,
# precedenza al rilascio v3 r4.5.0.12 del 9.12.2026).
# Fatti dalle pagine su Shopify (corpi EN/IT/DE/FR delle 4 pagine), dal sito (verifica web-fetch del 10.12.2026:
# "Discover the brand ->", "Discover NIKA->", "Scopri il marchio ->") e dalla nota
# claude/2612090510_clichair-pulsante-scopri-marchio-collezioni.md (etichette IT/DE/FR del codice dei blocchi).
# Nessun protocollo, tempo, rapporto, INCI, prezzo o percentuale.
# Uso: python3 news_brand_pages_article_gen.py <cartella_out> [url_cdn_illustrazione]
# Scrive <out>/<lingua>.json con title, summary_html, body_html, meta_title, meta_description, handle.
import json, os, re, sys
from html.entities import codepoint2name

NB = " "
IMG = "https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2612100824_clichair-news-brand-pages-passi.webp"
IMG_W, IMG_H = 1520, 1240


def ent(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o < 128: out.append(ch)
        elif o == 0xA0: out.append("&nbsp;")
        elif o in codepoint2name: out.append("&%s;" % codepoint2name[o])
        else: out.append("&#%d;" % o)
    return "".join(out)


ART_HANDLES = {
    "collections": {"en": "new-collection-pages-all-brands", "it": "nuove-pagine-collezione-tutti-i-marchi",
                    "de": "neue-kollektionsseiten-alle-marken", "fr": "nouvelles-pages-collection-toutes-les-marques"},
    "grace": {"en": "grace-color-guide-shades-activators", "it": "grace-color-guida-nuance-activator",
              "de": "grace-color-anleitung-nuancen-activator", "fr": "grace-color-guide-nuances-activator"},
    "vibrant": {"en": "vibrant-color-guide-chart-oxidizer", "it": "vibrant-color-guida-cartella-oxidizer",
                "de": "vibrant-color-anleitung-farbkarte-oxidizer", "fr": "vibrant-color-guide-nuancier-oxidizer"},
    "clichair": {"en": "clichair-ai-consultant", "it": "clichair-consulente-ai",
                 "de": "clichair-ai-berater", "fr": "clichair-conseiller-ai"},
}
PAGES = {"nika": "nika-hair-beauty-excellence", "cz": "code-zero-hair-interpreters",
         "ed": "edelstein-hair-cosmetics-factory", "lk": "liss-komplex"}

T = {}
T["en"] = dict(
    pre="", handle="new-brand-pages-nika-code-zero-edelstein",
    title="New brand pages: NIKA, Code Zero, Edelstein and Liss Komplex",
    summary="NIKA, Code Zero and Edelstein now have their own page on cliCHair: the brand, all its lines, salon and home, short answers.",
    meta_title="NIKA, Code Zero and Edelstein brand pages | cliCHair",
    meta_desc="NIKA, Code Zero, Edelstein and Liss Komplex, one page each: the brand, all its lines, salon and home products and short answers, in 4 languages.",
    img_alt="Four numbered steps: the main menu with the last item selected, a brand logo with the link and arrow, a collection header with the dark button, and the brand page with its sections and line cards.",
    intro="Since 9 December 2026, the brands {nika}, {cz} and {ed} each have their own page on cliCHair, plus a page for {lk}, the smoothing line by Edelstein. On one page you see who the brand is, all its lines, what is for the salon and what is for home, and short answers to the most common questions.",
    h1="What do you find on a brand page?",
    p1="The NIKA, Code Zero and Edelstein pages have the same four parts, listed at the top under <strong>On this page</strong>:",
    parts=[("The brand:", "where it comes from and what it stands for, with a link to all its products."),
           ("The lines:", "one card per line, with a photo, who it is for and a button to its collection. NIKA and Code Zero have nine lines each, Edelstein six."),
           ("Salon and home:", "what is reserved for hairdressers with a verified PRO account (treatments, colour, backbar sizes) and what everyone can buy for home."),
           ("Questions:", "short answers to what salons and clients ask most often.")],
    p1b="Further down you find a row of products from the range. The Liss Komplex page follows the same idea for a single line: how the smoothing system works, how the salon service and the home routine fit together, the kits and the questions.",
    h2="How do I get to a brand page?",
    steps=["In the main menu, open <strong>BRANDS</strong>: the All collections page opens.",
           "Next to a brand logo, select <strong>Discover NIKA</strong> (or Code Zero, Edelstein).",
           "Already in a brand collection, for example {c_nika}? Under the introduction, select <strong>Discover the brand</strong>. In the {c_lk} collection the button says <strong>Discover the line</strong>.",
           "On the brand page, choose a line and open its collection, or go straight to the questions."],
    h3="Who are the brand pages for?",
    home=("If you look after your hair at home,", "the page helps you see which line fits your hair before you open the products. The ingredients (INCI) are on each product page, and {cl}, the AI assistant of cliCHair, can suggest a routine from a description of your hair."),
    cl_txt="clichAIr",
    salon=("If you run a salon,", "you see in one place the treatments, colour and backbar sizes reserved for PRO accounts. After logging in, you reorder them from your PRO home with the Quick order. {pro}"),
    pro_txt="Discover the PRO advantages",
    h4="Where can I read more?",
    more="To choose shades and developers, read our guides on {grace} and {vibrant}. The collection pages and the BRANDS menu are explained in {coll}.",
    grace_txt="NIKA Grace Color", vibrant_txt="Code Zero Vibrant Color",
    coll_txt="New collection pages: find brands and products faster",
    box_t="Key facts",
    box=["Four pages: NIKA, Code Zero, Edelstein and the Liss Komplex line.",
         "Online since 9 December 2026, in English, Italian, German and French.",
         "Four parts: the brand, the lines, salon and home, questions.",
         "From the menu: BRANDS, then Discover next to the logo. From a brand collection: Discover the brand.",
         "Free to read, no login needed."],
    h_faq="Frequently asked questions",
    faq=[("Do I need an account to read the brand pages?", "No. The pages are open to everyone. Products reserved for salons are ordered with a verified PRO account."),
         ("Which brands have a page?", "NIKA, Code Zero and Edelstein, plus Liss Komplex, the smoothing line by Edelstein."),
         ("Are the pages in my language?", "Yes: English, Italian, German and French, like the rest of clichair.ch."),
         ("Where do I find the ingredients of a product?", "On each product page, in the INCI list. The brand page leads you to the right line, then to the products.")],
)
T["it"] = dict(
    pre="/it", handle="pagine-marchi-nika-code-zero-edelstein",
    title="Pagine dei marchi: NIKA, Code Zero, Edelstein e Liss Komplex",
    summary="NIKA, Code Zero ed Edelstein hanno ora la loro pagina su cliCHair: il marchio, tutte le linee, salone e casa, risposte brevi.",
    meta_title="Pagine dei marchi NIKA, Code Zero, Edelstein | cliCHair",
    meta_desc="NIKA, Code Zero, Edelstein e Liss Komplex in una pagina ciascuno: il marchio, tutte le linee, prodotti per il salone e per casa, domande frequenti.",
    img_alt="Quattro passi numerati: il menu principale con l'ultima voce scelta, il logo di un marchio con il collegamento e la freccia, la testata di una collezione con il pulsante scuro e la pagina del marchio con le sezioni e le schede delle linee.",
    intro="Dal 9 dicembre 2026 i marchi {nika}, {cz} ed {ed} hanno ciascuno la propria pagina su cliCHair, più una pagina per {lk}, la linea di lisciatura di Edelstein. In una sola pagina vedi chi è il marchio, tutte le sue linee, cosa è per il salone e cosa per casa, e risposte brevi alle domande più frequenti.",
    h1="Cosa trovi nella pagina di un marchio?",
    p1="Le pagine di NIKA, Code Zero ed Edelstein hanno le stesse quattro parti, elencate in alto sotto <strong>In questa pagina</strong>:",
    parts=[("Il marchio:", "da dove viene e cosa rappresenta, con un collegamento a tutti i suoi prodotti."),
           ("Le linee:", "una scheda per linea, con una foto, per chi è e un pulsante verso la sua collezione. NIKA e Code Zero hanno nove linee ciascuno, Edelstein sei."),
           ("Salone e casa:", "cosa è riservato ai parrucchieri con un account PRO verificato (trattamenti, colore, formati da salone) e cosa possono comprare tutti per casa."),
           ("Domande:", "risposte brevi a ciò che saloni e clienti chiedono più spesso.")],
    p1b="Più in basso trovi una fila di prodotti della gamma. La pagina di Liss Komplex segue la stessa idea per una sola linea: come funziona il sistema di lisciatura, come si legano il servizio in salone e la routine a casa, i kit e le domande.",
    h2="Come arrivo alla pagina di un marchio?",
    steps=["Nel menu principale apri <strong>MARCHI</strong>: si apre la pagina Tutte le collezioni.",
           "Accanto al logo di un marchio scegli <strong>Scopri NIKA</strong> (oppure Code Zero, Edelstein).",
           "Sei già nella collezione di un marchio, per esempio {c_nika}? Sotto l'introduzione scegli <strong>Scopri il marchio</strong>. Nella collezione {c_lk} il pulsante dice <strong>Scopri la linea</strong>.",
           "Nella pagina del marchio scegli una linea e apri la sua collezione, oppure vai subito alle domande."],
    h3="A chi servono le pagine dei marchi?",
    home=("Se ti prendi cura dei capelli a casa,", "la pagina ti aiuta a capire quale linea fa per i tuoi capelli prima di aprire i prodotti. Gli ingredienti (INCI) sono su ogni scheda prodotto e {cl}, l'assistente AI di cliCHair, può suggerirti una routine partendo dalla descrizione dei tuoi capelli."),
    cl_txt="clichAIr",
    salon=("Se hai un salone,", "vedi in un solo posto i trattamenti, il colore e i formati da salone riservati agli account PRO. Dopo l'accesso li riordini dalla tua home PRO con l'Ordine rapido. {pro}"),
    pro_txt="Scopri i vantaggi PRO",
    h4="Dove posso approfondire?",
    more="Per scegliere nuance e sviluppatori leggi le nostre guide su {grace} e {vibrant}. Le pagine collezione e il menu MARCHI sono spiegati in {coll}.",
    grace_txt="NIKA Grace Color", vibrant_txt="Code Zero Vibrant Color",
    coll_txt="Nuove pagine collezione: tutti i marchi a colpo d'occhio",
    box_t="In breve",
    box=["Quattro pagine: NIKA, Code Zero, Edelstein e la linea Liss Komplex.",
         "Online dal 9 dicembre 2026, in italiano, inglese, tedesco e francese.",
         "Quattro parti: il marchio, le linee, salone e casa, domande.",
         "Dal menu: MARCHI, poi Scopri accanto al logo. Dalla collezione di un marchio: Scopri il marchio.",
         "Si leggono liberamente, senza accesso."],
    h_faq="Domande frequenti",
    faq=[("Serve un account per leggere le pagine dei marchi?", "No. Le pagine sono aperte a tutti. I prodotti riservati ai saloni si ordinano con un account PRO verificato."),
         ("Quali marchi hanno una pagina?", "NIKA, Code Zero ed Edelstein, più Liss Komplex, la linea di lisciatura di Edelstein."),
         ("Le pagine sono nella mia lingua?", "Sì: italiano, inglese, tedesco e francese, come il resto di clichair.ch."),
         ("Dove trovo gli ingredienti di un prodotto?", "Su ogni scheda prodotto, nell'elenco INCI. La pagina del marchio ti porta alla linea giusta e poi ai prodotti.")],
)
T["de"] = dict(
    pre="/de", handle="markenseiten-nika-code-zero-edelstein",
    title="Neue Markenseiten: NIKA, Code Zero, Edelstein und Liss Komplex",
    summary="NIKA, Code Zero und Edelstein haben jetzt eine eigene Seite bei cliCHair: die Marke, alle Linien, Salon und Zuhause, kurze Antworten.",
    meta_title="Markenseiten NIKA, Code Zero, Edelstein | cliCHair",
    meta_desc="NIKA, Code Zero, Edelstein und Liss Komplex auf je einer Seite: die Marke, alle Linien, Produkte für Salon und Zuhause und kurze Antworten.",
    img_alt="Vier nummerierte Schritte: das Hauptmenü mit dem letzten Punkt ausgewählt, ein Markenlogo mit Link und Pfeil, der Kopf einer Kollektion mit der dunklen Schaltfläche und die Markenseite mit Abschnitten und Linienkarten.",
    intro="Seit dem 9. Dezember 2026 haben die Marken {nika}, {cz} und {ed} bei cliCHair je eine eigene Seite, dazu eine Seite für {lk}, die Glättungslinie von Edelstein. Auf einer Seite sehen Sie, wer die Marke ist, alle ihre Linien, was für den Salon und was für zu Hause ist, und kurze Antworten auf die häufigsten Fragen.",
    h1="Was finden Sie auf einer Markenseite?",
    p1="Die Seiten von NIKA, Code Zero und Edelstein haben dieselben vier Teile, oben aufgelistet unter <strong>Auf dieser Seite</strong>:",
    parts=[("Die Marke:", "woher sie kommt und wofür sie steht, mit einem Link zu allen ihren Produkten."),
           ("Die Linien:", "eine Karte pro Linie, mit Foto, für wen sie ist und einer Schaltfläche zur Kollektion. NIKA und Code Zero haben je neun Linien, Edelstein sechs."),
           ("Salon und Zuhause:", "was Coiffeuren mit einem verifizierten PRO-Konto vorbehalten ist (Behandlungen, Farbe, Salongrössen) und was alle für zu Hause kaufen können."),
           ("Fragen:", "kurze Antworten auf das, was Salons und Kundinnen am häufigsten fragen.")],
    p1b="Weiter unten finden Sie eine Reihe von Produkten aus dem Sortiment. Die Seite von Liss Komplex folgt derselben Idee für eine einzige Linie: wie das Glättungssystem funktioniert, wie Salonservice und Pflege zu Hause zusammenpassen, die Kits und die Fragen.",
    h2="Wie gelange ich zu einer Markenseite?",
    steps=["Öffnen Sie im Hauptmenü <strong>MARKEN</strong>: Die Seite mit allen Kollektionen öffnet sich.",
           "Wählen Sie neben einem Markenlogo <strong>NIKA entdecken</strong> (oder Code Zero, Edelstein).",
           "Sie sind schon in der Kollektion einer Marke, zum Beispiel {c_nika}? Wählen Sie unter der Einleitung <strong>Die Marke entdecken</strong>. In der Kollektion {c_lk} heisst die Schaltfläche <strong>Die Linie entdecken</strong>.",
           "Wählen Sie auf der Markenseite eine Linie und öffnen Sie ihre Kollektion, oder springen Sie direkt zu den Fragen."],
    h3="Für wen sind die Markenseiten gedacht?",
    home=("Wenn Sie Ihre Haare zu Hause pflegen,", "hilft Ihnen die Seite zu sehen, welche Linie zu Ihren Haaren passt, bevor Sie die Produkte öffnen. Die Inhaltsstoffe (INCI) stehen auf jeder Produktseite, und {cl}, der AI-Assistent von cliCHair, schlägt Ihnen anhand einer Beschreibung Ihrer Haare eine Routine vor."),
    cl_txt="clichAIr",
    salon=("Wenn Sie einen Salon führen,", "sehen Sie an einem Ort die Behandlungen, Farben und Salongrössen, die PRO-Konten vorbehalten sind. Nach dem Login bestellen Sie sie auf Ihrer PRO-Startseite mit der Schnellbestellung nach. {pro}"),
    pro_txt="Die PRO-Vorteile entdecken",
    h4="Wo kann ich mehr lesen?",
    more="Für die Wahl von Nuancen und Entwicklern lesen Sie unsere Anleitungen zu {grace} und {vibrant}. Die Kollektionsseiten und das Menü MARKEN erklären wir in {coll}.",
    grace_txt="NIKA Grace Color", vibrant_txt="Code Zero Vibrant Color",
    coll_txt="Neue Kollektionsseiten: alle Marken auf einen Blick",
    box_t="Auf einen Blick",
    box=["Vier Seiten: NIKA, Code Zero, Edelstein und die Linie Liss Komplex.",
         "Online seit dem 9. Dezember 2026, auf Deutsch, Englisch, Italienisch und Französisch.",
         "Vier Teile: die Marke, die Linien, Salon und Zuhause, Fragen.",
         "Über das Menü: MARKEN, dann entdecken neben dem Logo. Aus einer Markenkollektion: Die Marke entdecken.",
         "Frei lesbar, ohne Login."],
    h_faq="Häufige Fragen",
    faq=[("Brauche ich ein Konto, um die Markenseiten zu lesen?", "Nein. Die Seiten sind für alle offen. Produkte, die Salons vorbehalten sind, bestellen Sie mit einem verifizierten PRO-Konto."),
         ("Welche Marken haben eine Seite?", "NIKA, Code Zero und Edelstein, dazu Liss Komplex, die Glättungslinie von Edelstein."),
         ("Gibt es die Seiten in meiner Sprache?", "Ja: Deutsch, Englisch, Italienisch und Französisch, wie der Rest von clichair.ch."),
         ("Wo finde ich die Inhaltsstoffe eines Produkts?", "Auf jeder Produktseite, in der INCI-Liste. Die Markenseite führt Sie zur passenden Linie und dann zu den Produkten.")],
)
T["fr"] = dict(
    pre="/fr", handle="pages-marques-nika-code-zero-edelstein",
    title="Pages des marques~: NIKA, Code Zero, Edelstein et Liss Komplex",
    summary="NIKA, Code Zero et Edelstein ont désormais leur page sur cliCHair~: la marque, les lignes, salon et maison, réponses courtes.",
    meta_title="Pages des marques NIKA, Code Zero, Edelstein | cliCHair",
    meta_desc="NIKA, Code Zero, Edelstein et Liss Komplex, une page chacune~: la marque, toutes les lignes, produits pour le salon et la maison, questions fréquentes.",
    img_alt="Quatre étapes numérotées~: le menu principal avec le dernier élément choisi, le logo d'une marque avec le lien et la flèche, l'en-tête d'une collection avec le bouton foncé et la page de la marque avec ses sections et ses fiches de lignes.",
    intro="Depuis le 9 décembre 2026, les marques {nika}, {cz} et {ed} ont chacune leur page sur cliCHair, ainsi qu'une page pour {lk}, la ligne de lissage d'Edelstein. Sur une seule page, vous voyez qui est la marque, toutes ses lignes, ce qui est pour le salon et ce qui est pour la maison, et des réponses courtes aux questions les plus fréquentes.",
    h1="Que trouvez-vous sur la page d'une marque~?",
    p1="Les pages de NIKA, Code Zero et Edelstein ont les mêmes quatre parties, listées en haut sous <strong>Sur cette page</strong>~:",
    parts=[("La marque~:", "d'où elle vient et ce qu'elle défend, avec un lien vers tous ses produits."),
           ("Les lignes~:", "une fiche par ligne, avec une photo, pour qui elle est faite et un bouton vers sa collection. NIKA et Code Zero ont neuf lignes chacune, Edelstein six."),
           ("Salon et maison~:", "ce qui est réservé aux coiffeurs avec un compte PRO vérifié (soins, coloration, formats salon) et ce que tout le monde peut acheter pour la maison."),
           ("Questions~:", "des réponses courtes à ce que les salons et les clients demandent le plus souvent.")],
    p1b="Plus bas, vous trouvez une rangée de produits de la gamme. La page de Liss Komplex suit la même idée pour une seule ligne~: comment fonctionne le système de lissage, comment le service au salon et la routine à la maison s'enchaînent, les kits et les questions.",
    h2="Comment arriver à la page d'une marque~?",
    steps=["Dans le menu principal, ouvrez <strong>MARQUES</strong>~: la page de toutes les collections s'ouvre.",
           "À côté du logo d'une marque, choisissez <strong>Découvrir NIKA</strong> (ou Code Zero, Edelstein).",
           "Vous êtes déjà dans la collection d'une marque, par exemple {c_nika}~? Sous l'introduction, choisissez <strong>Découvrir la marque</strong>. Dans la collection {c_lk}, le bouton indique <strong>Découvrir la gamme</strong>.",
           "Sur la page de la marque, choisissez une ligne et ouvrez sa collection, ou allez directement aux questions."],
    h3="À qui servent les pages des marques~?",
    home=("Si vous prenez soin de vos cheveux à la maison,", "la page vous aide à voir quelle ligne convient à vos cheveux avant d'ouvrir les produits. Les ingrédients (INCI) figurent sur chaque fiche produit, et {cl}, l'assistant AI de cliCHair, peut vous proposer une routine à partir de la description de vos cheveux."),
    cl_txt="clichAIr",
    salon=("Si vous tenez un salon,", "vous voyez au même endroit les soins, la coloration et les formats salon réservés aux comptes PRO. Après la connexion, vous les recommandez depuis votre accueil PRO avec la Commande rapide. {pro}"),
    pro_txt="Découvrir les avantages PRO",
    h4="Où en savoir plus~?",
    more="Pour choisir les nuances et les révélateurs, lisez nos guides sur {grace} et {vibrant}. Les pages collection et le menu MARQUES sont expliqués dans {coll}.",
    grace_txt="NIKA Grace Color", vibrant_txt="Code Zero Vibrant Color",
    coll_txt="Pages collection~: toutes les marques d'un coup d'œil",
    box_t="En bref",
    box=["Quatre pages~: NIKA, Code Zero, Edelstein et la ligne Liss Komplex.",
         "En ligne depuis le 9 décembre 2026, en français, anglais, allemand et italien.",
         "Quatre parties~: la marque, les lignes, salon et maison, questions.",
         "Depuis le menu~: MARQUES, puis Découvrir à côté du logo. Depuis la collection d'une marque~: Découvrir la marque.",
         "Lecture libre, sans connexion."],
    h_faq="Questions fréquentes",
    faq=[("Faut-il un compte pour lire les pages des marques~?", "Non. Les pages sont ouvertes à tous. Les produits réservés aux salons se commandent avec un compte PRO vérifié."),
         ("Quelles marques ont une page~?", "NIKA, Code Zero et Edelstein, ainsi que Liss Komplex, la ligne de lissage d'Edelstein."),
         ("Les pages sont-elles dans ma langue~?", "Oui~: français, anglais, allemand et italien, comme le reste de clichair.ch."),
         ("Où trouver les ingrédients d'un produit~?", "Sur chaque fiche produit, dans la liste INCI. La page de la marque vous mène à la bonne ligne, puis aux produits.")],
)


def build(lang, img_url=IMG):
    t = T[lang]; pre = t["pre"]
    nb = lambda s: s.replace("~", NB)          # testo semplice (titoli, meta, JSON-LD)
    hb = lambda s: ent(s.replace("~", NB))    # HTML del body
    def a(href, txt):
        return '<a href="%s%s">%s</a>' % (pre, href, hb(txt))
    links = dict(
        nika=a("/pages/" + PAGES["nika"], "NIKA"), cz=a("/pages/" + PAGES["cz"], "Code Zero"),
        ed=a("/pages/" + PAGES["ed"], "Edelstein"), lk=a("/pages/" + PAGES["lk"], "Liss Komplex"),
        c_nika=a("/collections/nika", "NIKA"), c_lk=a("/collections/liss-komplex", "Liss Komplex"),
        cl=a("/blogs/news/" + ART_HANDLES["clichair"][lang], t["cl_txt"]),
        pro=a("/pages/professionals", t["pro_txt"]),
        grace=a("/blogs/news/" + ART_HANDLES["grace"][lang], t["grace_txt"]),
        vibrant=a("/blogs/news/" + ART_HANDLES["vibrant"][lang], t["vibrant_txt"]),
        coll=a("/blogs/news/" + ART_HANDLES["collections"][lang], t["coll_txt"]),
    )
    def fill(s):
        # i segnaposto {x} restano intatti dentro hb (ASCII), poi si sostituiscono con i link
        return hb(s).format(**links)
    h = []
    h.append("<p>%s</p>" % fill(t["intro"]))
    h.append("<h2>%s</h2>" % hb(t["h1"]))
    h.append("<p>%s</p>" % fill(t["p1"]))
    h.append("<ol>" + "".join("<li><strong>%s</strong> %s</li>" % (hb(k), hb(v)) for k, v in t["parts"]) + "</ol>")
    h.append("<p>%s</p>" % hb(t["p1b"]))
    h.append("<h2>%s</h2>" % hb(t["h2"]))
    h.append("<ol>" + "".join("<li>%s</li>" % fill(s) for s in t["steps"]) + "</ol>")
    h.append('<p><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" style="width:100%%;max-width:640px;height:auto;display:block;margin:0 auto;border-radius:8px"></p>'
             % (img_url, hb(t["img_alt"]).replace('"', "&quot;"), IMG_W, IMG_H))
    h.append("<h2>%s</h2>" % hb(t["h3"]))
    h.append("<p><strong>%s</strong> %s</p>" % (hb(t["home"][0]), fill(t["home"][1])))
    h.append("<p><strong>%s</strong> %s</p>" % (hb(t["salon"][0]), fill(t["salon"][1])))
    h.append("<h2>%s</h2>" % hb(t["h4"]))
    h.append("<p>%s</p>" % fill(t["more"]))
    h.append('<div style="border:1px solid #e2dfd8;background:#f7f6f4;border-radius:12px;padding:18px 22px;margin:28px 0">'
             '<p><strong>%s</strong></p><ul>%s</ul></div>' % (hb(t["box_t"]), "".join("<li>%s</li>" % hb(x) for x in t["box"])))
    h.append("<h2>%s</h2>" % hb(t["h_faq"]))
    for q, r in t["faq"]:
        h.append("<h3>%s</h3><p>%s</p>" % (hb(q), hb(r)))
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": nb(q), "acceptedAnswer": {"@type": "Answer", "text": nb(r)}} for q, r in t["faq"]]}
    h.append('<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))
    body = "\n".join(h)
    return dict(title=nb(t["title"]), summary_html="<p>%s</p>" % hb(t["summary"]), body_html=body,
                meta_title=nb(t["meta_title"]), meta_description=nb(t["meta_desc"]), handle=t["handle"])


def check(lang, d):
    errs = []
    for k in ("title", "meta_title", "meta_description", "summary_html", "body_html"):
        v = d[k]
        if "—" in v or "–" in v or "&mdash;" in v or "&ndash;" in v: errs.append("trattino lungo in " + k)
        if lang == "de" and ("ß" in v or "&szlig;" in v): errs.append("eszett in " + k)
        if "{" in re.sub(r"<script.*?</script>", "", v, flags=re.S) and k == "body_html": errs.append("segnaposto rimasto")
    if lang == "fr":
        plain = re.sub(r"<[^>]+>", "", re.sub(r"<script.*?</script>", "", d["body_html"], flags=re.S))
        if re.search(r"[^\s;](?<!&nbsp)[:;?!](\s|$)", plain.replace("&nbsp;", " ")):
            for m in re.finditer(r".{12}[^ ][:?!;](\s|$)", plain.replace("&nbsp;", " ")):
                if "http" not in m.group(0) and "&" not in m.group(0): errs.append("FR spazio: " + m.group(0))
        for k in ("title", "meta_title", "meta_description"):
            if re.search(r" [:?!;]", d[k]): errs.append("FR spazio normale in " + k)
    if len(d["meta_title"]) > 62: errs.append("meta_title %d" % len(d["meta_title"]))
    if len(d["meta_description"]) > 158: errs.append("meta_desc %d" % len(d["meta_description"]))
    s = re.sub(r"<[^>]+>", "", d["summary_html"])
    import html as H
    if len(H.unescape(s)) > 150: errs.append("summary %d" % len(H.unescape(s)))
    return errs


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    img = sys.argv[2] if len(sys.argv) > 2 else IMG
    os.makedirs(out, exist_ok=True)
    for lang in ("en", "it", "de", "fr"):
        d = build(lang, img)
        e = check(lang, d)
        words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", "", d["body_html"], flags=re.S)).split())
        import html as H
        print(lang, "title", len(d["title"]), "meta", len(d["meta_title"]), len(d["meta_description"]),
              "summary", len(H.unescape(re.sub(r"<[^>]+>", "", d["summary_html"]))), "parole", words, "errori", e)
        json.dump(d, open(os.path.join(out, lang + ".json"), "w"), ensure_ascii=False, indent=1)
