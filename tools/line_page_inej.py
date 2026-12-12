# Dati della pagina gamma Code Zero INEJ (12.12.2026) per tools/line_page_gen.py.
# Fonti: schede Shopify lette il 12.12.2026 dei 19 prodotti della collezione bio-collection (tutti ACTIVE e pubblici) e catalogo
# ufficiale INEJ Pure (PDF inviato da Francesco il 12.12.2026), usato solo per la struttura delle linee: claim del catalogo NON ripresi
# ("organic/certified", "SLS/SLES free", "silicone free", "prevents hair loss", "repairs", "guaranteed").
# Tensioattivi dagli INCI: Sodium Laureth Sulfate in Anti-Age e Remedy Shampoo; Ammonium Lauryl Sulfate negli altri 5 shampoo.
# Mai scrivere "senza solfati" ne' "senza SLES/SLS"; la FAQ lo dice in chiaro.
# Uso dalle schede: shampoo 2-3 minuti; conditioner 3-5 minuti sulle lunghezze evitando la cute; maschere 5-10 minuti, 1-2 volte a settimana;
# sieri Anti-Dandruff e Loss Control sulla cute senza risciacquo; Color Protect Serum sulle lunghezze senza risciacquo;
# Detox Scrub sulla cute umida 3-5 minuti prima dello shampoo, una volta a settimana, su pelle integra.
# Formati: shampoo, conditioner, maschere 500 ml; sieri 100 ml; Detox 150 ml. Stesso flacone per salone e casa.
# Loss Control e Anti-Dandruff sono cosmetici: nota dermatologo. Niente "bio/organic" come claim (FAQ dichiara che non lo diciamo).
# Hero: kit Color Protect tra foglie verdi. Fascia: kit Smooth con lavanda. Carte: kit per linea; Remedy e Detox schede prodotto.
NB = " "
NAME = "Code Zero INEJ"
VERSION_DATE = "2026-12-12"
TEMPLATE = "gamma"
DATAFILE = "line_page_inej.py"
PREFIX = "inej"
COLL = "bio-collection"
HANDLE = "code-zero-inej"
LINKS = {
    "cz": "/pages/code-zero-hair-interpreters",
    "ngy": "/pages/code-zero-no-glow-yellow",
    "ship": "/policies/shipping-policy",
}
EXTRA_CSS = ("@media (min-width:1001px){.cca.cca-P .cca-pillars{grid-template-columns:repeat(4,minmax(0,1fr))!important}}"
             "@media (min-width:750px){.cca.cca-P .cca-hero-media{right:44%!important}}"
             ".cca.cca-P .cca-band-img img{object-position:center 50%!important}")
CDN = "https://cdn.shopify.com/s/files/1/0275/5326/7850/files/"
HERO = {"url": CDN + "600x600_kit_inej_color-protect_01-2.jpg?v=1710544328", "w": 2134, "h": 2134, "pos": "40% center"}
BAND = {"url": CDN + "600x600_kit_inej_smooth_01-2.jpg?v=1710544504&width=1024", "w": 1024, "h": 1024}
CARDS = [
    {"href": "/collections/inej-anti-age", "url": CDN + "600x600_kit_inej_anti-age_01-2.jpg?v=1710544130&width=480", "cover": True},
    {"href": "/collections/inej-color-protect", "url": CDN + "600x600_kit_inej_color-protect_01-2.jpg?v=1710544328&width=480", "cover": True},
    {"href": "/collections/inej-dry", "url": CDN + "600x600_kit_inej_dry-hair_01-3-2.jpg?v=1710544436&width=480", "cover": True},
    {"href": "/collections/inej-smooth", "url": CDN + "600x600_kit_inej_smooth_01-2.jpg?v=1710544504&width=480", "cover": True},
    {"href": "/collections/inej-loss-control", "url": CDN + "600x600_kit_inej_loss-control_01-2-2.jpg?v=1710544557&width=480", "cover": True},
    {"href": "/collections/inej-dandruff", "url": CDN + "600x600_kit_inej_dandruff_01-2.jpg?v=1710542913&width=480", "cover": True},
    {"href": "/products/inej-remedy-shampoo", "url": CDN + "600x600_cz_inej_oily_01-2_902cae89-29b9-441a-8acb-01983a5685dd.png?v=1710543298&width=480", "cover": True},
    {"href": "/products/inej-detox", "url": CDN + "600x600_cz_inej_detox_scrub_01-2-2_ffda0a0c-a6e9-4e24-ab9f-721e16b40065.png?v=1710543582&width=480", "cover": True},
]

T = {}
T["en"] = dict(
    hero=dict(eye="Code Zero · Care line", title="INEJ", sub="Care for every hair and scalp need",
              points=["Eight lines for lengths and scalp", "Shampoo, conditioner, mask, serum and scrub", "The same bottle at the basin and at home"],
              shop="Shop the range", pro="Activate your PRO account", note="Free · online verification", login="Already registered? Log in",
              alt="Code Zero INEJ Color Protect shampoo, conditioner, mask and serum among green leaves"),
    pre="", page_title="Code Zero INEJ",
    meta_title="Code Zero INEJ: hair and scalp care line | cliCHair",
    meta_description="Code Zero INEJ: eight care lines for mature, coloured, dry, frizzy, fine, oily or dandruff-prone hair. Shampoos, masks, serums and a scalp scrub.",
    facts=[("Eight lines", "One for each hair or scalp need"), ("19 products", "Shampoos, conditioners, masks, serums, scrub"),
           ("Plant oils and extracts", "Named in the INCI of every product"), ("500 ml", "Shampoos, conditioners and masks, salon and home")],
    nav=["On this page", "The line", "The routine", "The lines", "Questions"],
    h1="One care line, a routine for every hair and scalp",
    intro=['INEJ is the <a href="{cz}">Code Zero</a> care line organised by need: eight lines for mature, colour-treated, dry, frizzy, fine, dandruff-prone and oily hair, plus a scalp scrub. Each formula pairs a conditioning base with plant oils and extracts named in its INCI, such as wheat germ, camellia, sweet almond, shea, lavender and rosehip.',
           'Shampoos, conditioners and masks come in 500 ml, the serums in 100 ml and the Detox Scrub in 150 ml. The same bottle is used at the wash basin and at home, so the salon service and the home routine work with the same products.'],
    shop="Shop INEJ",
    h2="One routine, adapted to each line",
    lead2="The steps and times come from the product pages; each line uses the steps it has.",
    note="INEJ products are cosmetics: for a persistent scalp problem or noticeable hair loss, ask a dermatologist. Use the Detox Scrub only on intact skin. Always read and follow the instructions and warnings on the packaging.",
    steps=[("Scalp · weekly", "INEJ Detox Scrub", "Once a week on the damp scalp before the wash: massage for 3-5 minutes, then rinse. In the salon it opens the scalp ritual for oily hair, followed by INEJ Remedy Shampoo."),
           ("Wash", "Shampoo of the line", "On wet hair, worked into a lather and left for 2-3 minutes, with a scalp massage for Anti-Dandruff and Loss Control. Rinse thoroughly."),
           ("Lengths", "Conditioner or mask", "Conditioner on lengths and ends for 3-5 minutes, avoiding the scalp; or the mask for 5-10 minutes, once or twice a week. Rinse."),
           ("Scalp · leave-on", "Anti-Dandruff or Loss Control Serum", "After the wash, on the towel-dried scalp without rinsing, with a light massage, following the rhythm on the product page."),
           ("Finish", "INEJ Color Protect Serum", "A few pumps on the lengths of colour-treated hair, without rinsing, before the blow-dry.")],
    band_alt="Code Zero INEJ Smooth shampoo, conditioner and mask surrounded by lavender",
    h3="Eight lines, one for each need",
    lead3="Choose by hair or scalp: each line has its own shampoo and the steps that complete it.",
    pillars_label="INEJ lines",
    cards=[dict(title="INEJ Anti-Age", sub="For all hair types and frequent washing.", alt="Code Zero INEJ Anti-Age line with wheat ears",
                li=["Shampoo, conditioner and mask, 500 ml.", "Wheat germ oil and mandarin peel oil; pomegranate seed oil and oat in conditioner and mask."], link="See Anti-Age"),
           dict(title="INEJ Color Protect", sub="For colour-treated and chemically treated hair.", alt="Code Zero INEJ Color Protect line",
                li=["Shampoo, conditioner and mask in 500 ml, leave-in serum in 100 ml.", "Camellia and hemp seed oils; apricot kernel oil in conditioner, mask and serum."], link="See Color Protect"),
           dict(title="INEJ Dry Hair", sub="For dry, dull hair.", alt="Code Zero INEJ Dry Hair line",
                li=["Shampoo, conditioner and mask, 500 ml.", "Sweet almond oil, shea butter and mallow extract; soy protein in conditioner and mask."], link="See Dry Hair"),
           dict(title="INEJ Smooth", sub="For dry, frizz-prone, hard-to-manage hair.", alt="Code Zero INEJ Smooth line with lavender",
                li=["Shampoo, conditioner and mask, 500 ml.", "Rice and soy proteins with lavender oil; sesame oil and panthenol in conditioner and mask."], link="See Smooth"),
           dict(title="INEJ Loss Control", sub="For fine, weak-looking hair.", alt="Code Zero INEJ Loss Control line",
                li=["Shampoo in 500 ml, leave-on scalp serum in 100 ml.", "Lupine protein, caffeine and ginseng root extract, with eucalyptus and thyme oils."], link="See Loss Control"),
           dict(title="INEJ Anti-Dandruff", sub="For a scalp prone to dandruff.", alt="Code Zero INEJ Anti-Dandruff line",
                li=["Shampoo in 500 ml, leave-on scalp serum in 100 ml.", "Piroctone Olamine helps reduce visible flakes; rosehip oil and burdock root extract."], link="See Anti-Dandruff"),
           dict(title="INEJ Remedy", sub="For oily hair and scalps that get oily quickly.", alt="Code Zero INEJ Remedy Shampoo 500 ml",
                li=["Shampoo, 500 ml.", "Eucalyptus, rosemary and lavender oils, birch leaf extract and macadamia oil."], link="See Remedy"),
           dict(title="INEJ Detox", sub="Pre-shampoo scalp scrub.", alt="Code Zero INEJ Detox Scrub 150 ml",
                li=["150 ml, once a week before the shampoo.", "Hazel and sweet almond shell powders with eucalyptus, rosemary and lavender oils."], link="See Detox")],
    h4="INEJ: the essentials",
    lead4="Short answers to what salons and clients ask most often.",
    faq=[("What is Code Zero INEJ?", "INEJ is the Code Zero care line with eight lines by need: Anti-Age, Color Protect, Dry Hair, Smooth, Loss Control, Anti-Dandruff, Remedy for oily hair and the Detox scalp scrub. The 19 products come in the same sizes for the wash basin and for home use."),
         ("Which line should I choose?", "Coloured hair: Color Protect. Dry, dull hair: Dry Hair. Frizz: Smooth. Fine, weak-looking hair: Loss Control. Flakes: Anti-Dandruff. Roots that get oily quickly: Remedy with the Detox Scrub. All hair types and frequent washing: Anti-Age."),
         ("Are INEJ products organic?", "INEJ formulas are built around plant oils and extracts, all listed in the full INCI on each product page. We do not present the line as organic or certified organic."),
         ("Do the INEJ shampoos contain sulfates?", "Yes. As the INCI shows, the shampoos use Sodium Laureth Sulfate (Anti-Age and Remedy) or Ammonium Lauryl Sulfate (the other lines)."),
         ("Is Loss Control a treatment against hair loss?", "No. Loss Control is a cosmetic line for fine, weak-looking hair: lupine protein gives more body, and caffeine and ginseng root extract are classics of invigorating scalp rituals. For noticeable or persistent hair loss, ask a dermatologist."),
         ("How is the Detox Scrub used?", "Once a week on the damp scalp before the shampoo: massage for 3-5 minutes, then rinse. Use it only on intact skin.")],
    final=dict(h="The right care for each need, in the salon and at home",
               p="Ask clichAIr from the AIr badge on every page, or on WhatsApp. Private clients order without registering; professionals activate their PRO account for free, verified online.",
               links='Discover the <a href="{cz}">Code Zero</a> brand, the <a href="{ngy}">No Glow Yellow</a> line, or read the <a href="{ship}">shipping conditions</a>.',
               pro="PRO account"),
)
T["it"] = dict(
    hero=dict(eye="Code Zero · Linea di cura", title="INEJ", sub="Una cura per ogni esigenza di capelli e cute",
              points=["Otto linee per lunghezze e cute", "Shampoo, balsamo, maschera, siero e scrub", "Lo stesso flacone al lavatesta e a casa"],
              shop="Acquista la gamma", pro="Attiva il tuo account PRO", note="Gratis · verifica online", login="Già registrato? Accedi",
              alt="Shampoo, balsamo, maschera e siero Code Zero INEJ Color Protect tra foglie verdi"),
    pre="/it", page_title="Code Zero INEJ",
    meta_title="Code Zero INEJ: linea di cura capelli e cute | cliCHair",
    meta_description="Code Zero INEJ: otto linee di cura per capelli maturi, colorati, secchi, crespi, sottili, grassi o con forfora. Shampoo, maschere, sieri e scrub.",
    facts=[("Otto linee", "Una per ogni esigenza di capelli o cute"), ("19 prodotti", "Shampoo, balsami, maschere, sieri, scrub"),
           ("Oli ed estratti vegetali", "Indicati nell'INCI di ogni prodotto"), ("500 ml", "Shampoo, balsami e maschere, salone e casa")],
    nav=["In questa pagina", "La linea", "La routine", "Le linee", "Domande"],
    h1="Una linea di cura, una routine per ogni capello e ogni cute",
    intro=['INEJ è la linea di cura <a href="{cz}">Code Zero</a> organizzata per esigenza: otto linee per capelli maturi, colorati, secchi, crespi, sottili, con forfora e grassi, più uno scrub per la cute. Ogni formula unisce una base condizionante a oli ed estratti vegetali indicati nel suo INCI, come germe di grano, camelia, mandorla dolce, karité, lavanda e rosa canina.',
           'Shampoo, balsami e maschere sono da 500 ml, i sieri da 100 ml e il Detox Scrub da 150 ml. Lo stesso flacone si usa al lavatesta e a casa: il servizio in salone e la routine a casa lavorano con gli stessi prodotti.'],
    shop="Acquista INEJ",
    h2="Una routine, adattata a ogni linea",
    lead2="Passaggi e tempi vengono dalle schede prodotto; ogni linea usa i passaggi che ha.",
    note="I prodotti INEJ sono cosmetici: per un problema della cute che persiste o una caduta evidente, rivolgiti a un dermatologo. Usa il Detox Scrub solo su pelle integra. Leggi e segui sempre le istruzioni e le avvertenze sulla confezione.",
    steps=[("Cute · ogni settimana", "INEJ Detox Scrub", "Una volta a settimana sulla cute umida prima del lavaggio: massaggia per 3-5 minuti, poi risciacqua. In salone apre il rituale della cute per capelli grassi, seguito da INEJ Remedy Shampoo."),
           ("Lavaggio", "Shampoo della linea", "Sui capelli bagnati, emulsionato e lasciato agire 2-3 minuti, con un massaggio della cute per Anti-Dandruff e Loss Control. Risciacqua bene."),
           ("Lunghezze", "Balsamo o maschera", "Il balsamo su lunghezze e punte per 3-5 minuti, evitando la cute; oppure la maschera per 5-10 minuti, una o due volte a settimana. Risciacqua."),
           ("Cute · senza risciacquo", "Siero Anti-Dandruff o Loss Control", "Dopo il lavaggio, sulla cute tamponata e senza risciacquo, con un leggero massaggio, seguendo il ritmo indicato nella scheda prodotto."),
           ("Finitura", "INEJ Color Protect Serum", "Qualche erogazione sulle lunghezze dei capelli colorati, senza risciacquo, prima dell'asciugatura.")],
    band_alt="Shampoo, balsamo e maschera Code Zero INEJ Smooth circondati dalla lavanda",
    h3="Otto linee, una per ogni esigenza",
    lead3="Scegli in base a capelli o cute: ogni linea ha il suo shampoo e i passaggi che lo completano.",
    pillars_label="Linee INEJ",
    cards=[dict(title="INEJ Anti-Age", sub="Per tutti i tipi di capelli e lavaggi frequenti.", alt="Linea Code Zero INEJ Anti-Age con spighe di grano",
                li=["Shampoo, balsamo e maschera, 500 ml.", "Olio di germe di grano e olio di buccia di mandarino; olio di semi di melograno e avena in balsamo e maschera."], link="Scopri Anti-Age"),
           dict(title="INEJ Color Protect", sub="Per capelli colorati e trattati chimicamente.", alt="Linea Code Zero INEJ Color Protect",
                li=["Shampoo, balsamo e maschera da 500 ml, siero senza risciacquo da 100 ml.", "Oli di semi di camelia e di canapa; olio di nocciolo di albicocca in balsamo, maschera e siero."], link="Scopri Color Protect"),
           dict(title="INEJ Dry Hair", sub="Per capelli secchi e opachi.", alt="Linea Code Zero INEJ Dry Hair",
                li=["Shampoo, balsamo e maschera, 500 ml.", "Olio di mandorla dolce, burro di karité ed estratto di malva; proteine di soia in balsamo e maschera."], link="Scopri Dry Hair"),
           dict(title="INEJ Smooth", sub="Per capelli secchi, crespi e difficili da gestire.", alt="Linea Code Zero INEJ Smooth con lavanda",
                li=["Shampoo, balsamo e maschera, 500 ml.", "Proteine di riso e soia con olio di lavanda; olio di sesamo e pantenolo in balsamo e maschera."], link="Scopri Smooth"),
           dict(title="INEJ Loss Control", sub="Per capelli sottili e dall'aspetto debole.", alt="Linea Code Zero INEJ Loss Control",
                li=["Shampoo da 500 ml, siero per la cute senza risciacquo da 100 ml.", "Proteine di lupino, caffeina ed estratto di radice di ginseng, con oli di eucalipto e timo."], link="Scopri Loss Control"),
           dict(title="INEJ Anti-Dandruff", sub="Per una cute soggetta a forfora.", alt="Linea Code Zero INEJ Anti-Dandruff",
                li=["Shampoo da 500 ml, siero per la cute senza risciacquo da 100 ml.", "La Piroctone Olamine aiuta a ridurre le scaglie visibili; olio di rosa canina ed estratto di radice di bardana."], link="Scopri Anti-Dandruff"),
           dict(title="INEJ Remedy", sub="Per capelli grassi e cute che si ungono in fretta.", alt="Code Zero INEJ Remedy Shampoo 500 ml",
                li=["Shampoo, 500 ml.", "Oli di eucalipto, rosmarino e lavanda, estratto di foglie di betulla e olio di macadamia."], link="Scopri Remedy"),
           dict(title="INEJ Detox", sub="Scrub per la cute prima dello shampoo.", alt="Code Zero INEJ Detox Scrub 150 ml",
                li=["150 ml, una volta a settimana prima dello shampoo.", "Polveri di guscio di nocciola e di mandorla dolce con oli di eucalipto, rosmarino e lavanda."], link="Scopri Detox")],
    h4="INEJ: l'essenziale",
    lead4="Risposte brevi alle domande più frequenti di saloni e clienti.",
    faq=[("Che cos'è Code Zero INEJ?", "INEJ è la linea di cura Code Zero con otto linee per esigenza: Anti-Age, Color Protect, Dry Hair, Smooth, Loss Control, Anti-Dandruff, Remedy per capelli grassi e lo scrub per la cute Detox. I 19 prodotti hanno gli stessi formati per il lavatesta e per l'uso a casa."),
         ("Quale linea scegliere?", "Capelli colorati: Color Protect. Capelli secchi e opachi: Dry Hair. Crespo: Smooth. Capelli sottili e dall'aspetto debole: Loss Control. Scaglie visibili: Anti-Dandruff. Radici che si ungono in fretta: Remedy con il Detox Scrub. Tutti i tipi di capelli e lavaggi frequenti: Anti-Age."),
         ("I prodotti INEJ sono biologici?", "Le formule INEJ sono costruite attorno a oli ed estratti vegetali, tutti indicati nell'INCI completo di ogni scheda prodotto. Non presentiamo la linea come biologica né come biologica certificata."),
         ("Gli shampoo INEJ contengono solfati?", "Sì. Come mostra l'INCI, gli shampoo usano Sodium Laureth Sulfate (Anti-Age e Remedy) o Ammonium Lauryl Sulfate (le altre linee)."),
         ("Loss Control è un trattamento contro la caduta?", "No. Loss Control è una linea cosmetica per capelli sottili e dall'aspetto debole: le proteine di lupino danno più corpo, caffeina ed estratto di radice di ginseng sono classici dei rituali tonificanti per la cute. Per una caduta evidente o che persiste, rivolgiti a un dermatologo."),
         ("Come si usa il Detox Scrub?", "Una volta a settimana sulla cute umida prima dello shampoo: massaggia per 3-5 minuti, poi risciacqua. Usalo solo su pelle integra.")],
    final=dict(h="La cura giusta per ogni esigenza, in salone e a casa",
               p="Chiedi a clichAIr dal badge AIr su ogni pagina, o su WhatsApp. I clienti privati ordinano senza registrarsi; i professionisti attivano gratis il loro account PRO, verificato online.",
               links='Scopri il marchio <a href="{cz}">Code Zero</a>, la linea <a href="{ngy}">No Glow Yellow</a>, o leggi le <a href="{ship}">condizioni di spedizione</a>.',
               pro="Account PRO"),
)
T["de"] = dict(
    hero=dict(eye="Code Zero · Pflegelinie", title="INEJ", sub="Pflege für jedes Haar- und Kopfhautbedürfnis",
              points=["Acht Linien für Längen und Kopfhaut", "Shampoo, Conditioner, Maske, Serum und Peeling", "Dieselbe Flasche am Waschbecken und zu Hause"],
              shop="Sortiment entdecken", pro="PRO-Konto aktivieren", note="Kostenlos · Online-Verifizierung", login="Schon registriert? Anmelden",
              alt="Code Zero INEJ Color Protect Shampoo, Conditioner, Maske und Serum zwischen grünen Blättern"),
    pre="/de", page_title="Code Zero INEJ",
    meta_title="Code Zero INEJ: Pflegelinie für Haar und Kopfhaut | cliCHair",
    meta_description="Code Zero INEJ: acht Pflegelinien für reifes, coloriertes, trockenes, krauses, feines, fettiges Haar oder Schuppen. Shampoos, Masken, Seren, Peeling.",
    facts=[("Acht Linien", "Eine für jedes Haar- oder Kopfhautbedürfnis"), ("19 Produkte", "Shampoos, Conditioner, Masken, Seren, Peeling"),
           ("Pflanzenöle und Extrakte", "Im INCI jedes Produkts angegeben"), ("500 ml", "Shampoos, Conditioner und Masken, Salon und Zuhause")],
    nav=["Auf dieser Seite", "Die Linie", "Die Routine", "Die Linien", "Fragen"],
    h1="Eine Pflegelinie, eine Routine für jedes Haar und jede Kopfhaut",
    intro=['INEJ ist die <a href="{cz}">Code Zero</a> Pflegelinie, nach Bedürfnis geordnet: acht Linien für reifes, coloriertes, trockenes, krauses, feines, zu Schuppen neigendes und fettiges Haar, dazu ein Kopfhautpeeling. Jede Formel verbindet eine pflegende Basis mit Pflanzenölen und Extrakten aus ihrem INCI, etwa Weizenkeim, Kamelie, Süssmandel, Shea, Lavendel und Hagebutte.',
           'Shampoos, Conditioner und Masken gibt es in 500 ml, die Seren in 100 ml und das Detox Scrub in 150 ml. Dieselbe Flasche wird am Waschbecken und zu Hause verwendet: Salonservice und Heimroutine arbeiten mit denselben Produkten.'],
    shop="INEJ entdecken",
    h2="Eine Routine, an jede Linie angepasst",
    lead2="Schritte und Zeiten stammen aus den Produktseiten; jede Linie nutzt die Schritte, die sie hat.",
    note="INEJ-Produkte sind Kosmetika: Bei anhaltenden Kopfhautproblemen oder deutlichem Haarausfall wenden Sie sich an eine Dermatologin oder einen Dermatologen. Das Detox Scrub nur auf intakter Haut anwenden. Lesen und befolgen Sie immer die Anweisungen und Warnhinweise auf der Verpackung.",
    steps=[("Kopfhaut · wöchentlich", "INEJ Detox Scrub", "Einmal pro Woche vor der Haarwäsche auf die feuchte Kopfhaut: 3-5 Minuten einmassieren, dann ausspülen. Im Salon eröffnet es das Kopfhautritual für fettiges Haar, gefolgt von INEJ Remedy Shampoo."),
           ("Wäsche", "Shampoo der Linie", "Auf das nasse Haar, aufschäumen und 2-3 Minuten einwirken lassen, bei Anti-Dandruff und Loss Control mit Kopfhautmassage. Gründlich ausspülen."),
           ("Längen", "Conditioner oder Maske", "Den Conditioner 3-5 Minuten in Längen und Spitzen, ohne die Kopfhaut; oder die Maske 5-10 Minuten, ein- bis zweimal pro Woche. Ausspülen."),
           ("Kopfhaut · ohne Ausspülen", "Anti-Dandruff oder Loss Control Serum", "Nach der Wäsche auf die handtuchtrockene Kopfhaut, ohne Ausspülen, mit leichter Massage, im Rhythmus der Produktseite."),
           ("Finish", "INEJ Color Protect Serum", "Ein paar Pumpstösse in die Längen von coloriertem Haar, ohne Ausspülen, vor dem Föhnen.")],
    band_alt="Code Zero INEJ Smooth Shampoo, Conditioner und Maske, umgeben von Lavendel",
    h3="Acht Linien, eine für jedes Bedürfnis",
    lead3="Wählen Sie nach Haar oder Kopfhaut: Jede Linie hat ihr eigenes Shampoo und die passenden weiteren Schritte.",
    pillars_label="INEJ-Linien",
    cards=[dict(title="INEJ Anti-Age", sub="Für alle Haartypen und häufiges Waschen.", alt="Code Zero INEJ Anti-Age Linie mit Weizenähren",
                li=["Shampoo, Conditioner und Maske, 500 ml.", "Weizenkeimöl und Mandarinenschalenöl; Granatapfelsamenöl und Hafer in Conditioner und Maske."], link="Anti-Age entdecken"),
           dict(title="INEJ Color Protect", sub="Für coloriertes und chemisch behandeltes Haar.", alt="Code Zero INEJ Color Protect Linie",
                li=["Shampoo, Conditioner und Maske in 500 ml, Leave-in-Serum in 100 ml.", "Kamelien- und Hanfsamenöl; Aprikosenkernöl in Conditioner, Maske und Serum."], link="Color Protect entdecken"),
           dict(title="INEJ Dry Hair", sub="Für trockenes, glanzloses Haar.", alt="Code Zero INEJ Dry Hair Linie",
                li=["Shampoo, Conditioner und Maske, 500 ml.", "Süssmandelöl, Sheabutter und Malvenextrakt; Sojaprotein in Conditioner und Maske."], link="Dry Hair entdecken"),
           dict(title="INEJ Smooth", sub="Für trockenes, krauses, schwer bändigbares Haar.", alt="Code Zero INEJ Smooth Linie mit Lavendel",
                li=["Shampoo, Conditioner und Maske, 500 ml.", "Reis- und Sojaproteine mit Lavendelöl; Sesamöl und Panthenol in Conditioner und Maske."], link="Smooth entdecken"),
           dict(title="INEJ Loss Control", sub="Für feines, schwach wirkendes Haar.", alt="Code Zero INEJ Loss Control Linie",
                li=["Shampoo in 500 ml, Kopfhautserum ohne Ausspülen in 100 ml.", "Lupinenprotein, Koffein und Ginsengwurzelextrakt, mit Eukalyptus- und Thymianöl."], link="Loss Control entdecken"),
           dict(title="INEJ Anti-Dandruff", sub="Für eine zu Schuppen neigende Kopfhaut.", alt="Code Zero INEJ Anti-Dandruff Linie",
                li=["Shampoo in 500 ml, Kopfhautserum ohne Ausspülen in 100 ml.", "Piroctone Olamine hilft, sichtbare Schuppen zu reduzieren; Hagebuttenöl und Klettenwurzelextrakt."], link="Anti-Dandruff entdecken"),
           dict(title="INEJ Remedy", sub="Für fettiges Haar und schnell fettende Kopfhaut.", alt="Code Zero INEJ Remedy Shampoo 500 ml",
                li=["Shampoo, 500 ml.", "Eukalyptus-, Rosmarin- und Lavendelöl, Birkenblattextrakt und Macadamiaöl."], link="Remedy entdecken"),
           dict(title="INEJ Detox", sub="Kopfhautpeeling vor dem Shampoo.", alt="Code Zero INEJ Detox Scrub 150 ml",
                li=["150 ml, einmal pro Woche vor dem Shampoo.", "Haselnuss- und Süssmandelschalenpulver mit Eukalyptus-, Rosmarin- und Lavendelöl."], link="Detox entdecken")],
    h4="INEJ: das Wichtigste",
    lead4="Kurze Antworten auf die häufigsten Fragen von Salons und Kundinnen.",
    faq=[("Was ist Code Zero INEJ?", "INEJ ist die Code Zero Pflegelinie mit acht Linien nach Bedürfnis: Anti-Age, Color Protect, Dry Hair, Smooth, Loss Control, Anti-Dandruff, Remedy für fettiges Haar und das Kopfhautpeeling Detox. Die 19 Produkte gibt es in denselben Grössen für das Waschbecken und für zu Hause."),
         ("Welche Linie passt?", "Coloriertes Haar: Color Protect. Trockenes, glanzloses Haar: Dry Hair. Frizz: Smooth. Feines, schwach wirkendes Haar: Loss Control. Sichtbare Schuppen: Anti-Dandruff. Schnell fettende Ansätze: Remedy mit dem Detox Scrub. Alle Haartypen und häufiges Waschen: Anti-Age."),
         ("Sind INEJ-Produkte Bio?", "Die INEJ-Formeln bauen auf Pflanzenölen und Extrakten auf, die alle im vollständigen INCI jeder Produktseite stehen. Wir bezeichnen die Linie nicht als Bio und nicht als zertifizierte Biokosmetik."),
         ("Enthalten die INEJ-Shampoos Sulfate?", "Ja. Wie das INCI zeigt, verwenden die Shampoos Sodium Laureth Sulfate (Anti-Age und Remedy) oder Ammonium Lauryl Sulfate (die übrigen Linien)."),
         ("Ist Loss Control eine Behandlung gegen Haarausfall?", "Nein. Loss Control ist eine kosmetische Linie für feines, schwach wirkendes Haar: Lupinenprotein gibt mehr Fülle, Koffein und Ginsengwurzelextrakt sind Klassiker belebender Kopfhautrituale. Bei deutlichem oder anhaltendem Haarausfall wenden Sie sich an eine Dermatologin oder einen Dermatologen."),
         ("Wie wird das Detox Scrub angewendet?", "Einmal pro Woche vor dem Shampoo auf die feuchte Kopfhaut: 3-5 Minuten einmassieren, dann ausspülen. Nur auf intakter Haut anwenden.")],
    final=dict(h="Die passende Pflege für jedes Bedürfnis, im Salon und zu Hause",
               p="Fragen Sie clichAIr über das AIr-Badge auf jeder Seite oder per WhatsApp. Privatkundinnen und -kunden bestellen ohne Registrierung; Profis aktivieren ihr PRO-Konto kostenlos, online verifiziert.",
               links='Entdecken Sie die Marke <a href="{cz}">Code Zero</a>, die Linie <a href="{ngy}">No Glow Yellow</a> oder lesen Sie die <a href="{ship}">Versandbedingungen</a>.',
               pro="PRO-Konto"),
)
T["fr"] = dict(
    hero=dict(eye="Code Zero · Ligne de soin", title="INEJ", sub="Un soin pour chaque besoin des cheveux et du cuir chevelu",
              points=["Huit lignes pour les longueurs et le cuir chevelu", "Shampooing, après-shampooing, masque, sérum et gommage", "Le même flacon au bac et à la maison"],
              shop="Découvrir la gamme", pro="Activer votre compte PRO", note="Gratuit · vérification en ligne", login="Déjà inscrit ? Se connecter",
              alt="Shampooing, après-shampooing, masque et sérum Code Zero INEJ Color Protect parmi des feuilles vertes"),
    pre="/fr", page_title="Code Zero INEJ",
    meta_title="Code Zero INEJ : soins cheveux et cuir chevelu | cliCHair",
    meta_description="Code Zero INEJ : huit lignes de soin pour cheveux matures, colorés, secs, frisés, fins, gras ou à pellicules. Shampooings, masques, sérums et gommage.",
    facts=[("Huit lignes", "Une pour chaque besoin des cheveux ou du cuir chevelu"), ("19 produits", "Shampooings, après-shampooings, masques, sérums, gommage"),
           ("Huiles et extraits végétaux", "Indiqués dans l'INCI de chaque produit"), ("500 ml", "Shampooings, après-shampooings et masques, salon et maison")],
    nav=["Sur cette page", "La ligne", "La routine", "Les lignes", "Questions"],
    h1="Une ligne de soin, une routine pour chaque cheveu et chaque cuir chevelu",
    intro=['INEJ est la ligne de soin <a href="{cz}">Code Zero</a> organisée par besoin : huit lignes pour cheveux matures, colorés, secs, frisés, fins, à tendance pelliculaire et gras, plus un gommage du cuir chevelu. Chaque formule associe une base démêlante à des huiles et extraits végétaux indiqués dans son INCI, comme le germe de blé, le camélia, l\'amande douce, le karité, la lavande et l\'églantier.',
           'Les shampooings, après-shampooings et masques existent en 500 ml, les sérums en 100 ml et le Detox Scrub en 150 ml. Le même flacon sert au bac et à la maison : le service au salon et la routine à domicile utilisent les mêmes produits.'],
    shop="Découvrir INEJ",
    h2="Une routine, adaptée à chaque ligne",
    lead2="Les étapes et les temps viennent des fiches produits ; chaque ligne utilise les étapes dont elle dispose.",
    note="Les produits INEJ sont des cosmétiques : en cas de problème persistant du cuir chevelu ou de chute marquée, consultez un dermatologue. N'utilisez le Detox Scrub que sur une peau intacte. Lisez et respectez toujours les instructions et les avertissements figurant sur l'emballage.",
    steps=[("Cuir chevelu · chaque semaine", "INEJ Detox Scrub", "Une fois par semaine sur le cuir chevelu humide avant le lavage : massez 3-5 minutes, puis rincez. Au salon, il ouvre le rituel du cuir chevelu pour cheveux gras, suivi d'INEJ Remedy Shampoo."),
           ("Lavage", "Shampooing de la ligne", "Sur cheveux mouillés, émulsionné et laissé agir 2-3 minutes, avec un massage du cuir chevelu pour Anti-Dandruff et Loss Control. Rincez soigneusement."),
           ("Longueurs", "Après-shampooing ou masque", "L'après-shampooing sur les longueurs et les pointes 3-5 minutes, en évitant le cuir chevelu ; ou le masque 5-10 minutes, une à deux fois par semaine. Rincez."),
           ("Cuir chevelu · sans rinçage", "Sérum Anti-Dandruff ou Loss Control", "Après le lavage, sur le cuir chevelu essoré, sans rinçage, avec un léger massage, selon le rythme indiqué sur la fiche produit."),
           ("Finition", "INEJ Color Protect Serum", "Quelques pressions sur les longueurs des cheveux colorés, sans rinçage, avant le brushing.")],
    band_alt="Shampooing, après-shampooing et masque Code Zero INEJ Smooth entourés de lavande",
    h3="Huit lignes, une pour chaque besoin",
    lead3="Choisissez selon les cheveux ou le cuir chevelu : chaque ligne a son shampooing et les étapes qui le complètent.",
    pillars_label="Lignes INEJ",
    cards=[dict(title="INEJ Anti-Age", sub="Pour tous types de cheveux et les lavages fréquents.", alt="Ligne Code Zero INEJ Anti-Age avec des épis de blé",
                li=["Shampooing, après-shampooing et masque, 500 ml.", "Huile de germe de blé et huile d'écorce de mandarine ; huile de pépins de grenade et avoine dans l'après-shampooing et le masque."], link="Découvrir Anti-Age"),
           dict(title="INEJ Color Protect", sub="Pour cheveux colorés et traités chimiquement.", alt="Ligne Code Zero INEJ Color Protect",
                li=["Shampooing, après-shampooing et masque en 500 ml, sérum sans rinçage en 100 ml.", "Huiles de graines de camélia et de chanvre ; huile de noyau d'abricot dans l'après-shampooing, le masque et le sérum."], link="Découvrir Color Protect"),
           dict(title="INEJ Dry Hair", sub="Pour cheveux secs et ternes.", alt="Ligne Code Zero INEJ Dry Hair",
                li=["Shampooing, après-shampooing et masque, 500 ml.", "Huile d'amande douce, beurre de karité et extrait de mauve ; protéine de soja dans l'après-shampooing et le masque."], link="Découvrir Dry Hair"),
           dict(title="INEJ Smooth", sub="Pour cheveux secs, frisottants et difficiles à discipliner.", alt="Ligne Code Zero INEJ Smooth avec de la lavande",
                li=["Shampooing, après-shampooing et masque, 500 ml.", "Protéines de riz et de soja avec huile de lavande ; huile de sésame et panthénol dans l'après-shampooing et le masque."], link="Découvrir Smooth"),
           dict(title="INEJ Loss Control", sub="Pour cheveux fins à l'aspect affaibli.", alt="Ligne Code Zero INEJ Loss Control",
                li=["Shampooing en 500 ml, sérum du cuir chevelu sans rinçage en 100 ml.", "Protéine de lupin, caféine et extrait de racine de ginseng, avec huiles d'eucalyptus et de thym."], link="Découvrir Loss Control"),
           dict(title="INEJ Anti-Dandruff", sub="Pour un cuir chevelu à tendance pelliculaire.", alt="Ligne Code Zero INEJ Anti-Dandruff",
                li=["Shampooing en 500 ml, sérum du cuir chevelu sans rinçage en 100 ml.", "La Piroctone Olamine aide à réduire les pellicules visibles ; huile d'églantier et extrait de racine de bardane."], link="Découvrir Anti-Dandruff"),
           dict(title="INEJ Remedy", sub="Pour cheveux gras et cuirs chevelus qui regraissent vite.", alt="Code Zero INEJ Remedy Shampoo 500 ml",
                li=["Shampooing, 500 ml.", "Huiles d'eucalyptus, de romarin et de lavande, extrait de feuilles de bouleau et huile de macadamia."], link="Découvrir Remedy"),
           dict(title="INEJ Detox", sub="Gommage du cuir chevelu avant le shampooing.", alt="Code Zero INEJ Detox Scrub 150 ml",
                li=["150 ml, une fois par semaine avant le shampooing.", "Poudres de coque de noisette et d'amande douce avec huiles d'eucalyptus, de romarin et de lavande."], link="Découvrir Detox")],
    h4="INEJ : l'essentiel",
    lead4="Des réponses courtes aux questions les plus fréquentes des salons et des clients.",
    faq=[("Qu'est-ce que Code Zero INEJ ?", "INEJ est la ligne de soin Code Zero avec huit lignes par besoin : Anti-Age, Color Protect, Dry Hair, Smooth, Loss Control, Anti-Dandruff, Remedy pour cheveux gras et le gommage du cuir chevelu Detox. Les 19 produits existent dans les mêmes formats pour le bac et pour la maison."),
         ("Quelle ligne choisir ?", "Cheveux colorés : Color Protect. Cheveux secs et ternes : Dry Hair. Frisottis : Smooth. Cheveux fins à l'aspect affaibli : Loss Control. Pellicules visibles : Anti-Dandruff. Racines qui regraissent vite : Remedy avec le Detox Scrub. Tous types de cheveux et lavages fréquents : Anti-Age."),
         ("Les produits INEJ sont-ils bio ?", "Les formules INEJ sont construites autour d'huiles et d'extraits végétaux, tous indiqués dans l'INCI complet de chaque fiche produit. Nous ne présentons pas la ligne comme bio ni comme bio certifiée."),
         ("Les shampooings INEJ contiennent-ils des sulfates ?", "Oui. Comme l'indique l'INCI, les shampooings utilisent du Sodium Laureth Sulfate (Anti-Age et Remedy) ou de l'Ammonium Lauryl Sulfate (les autres lignes)."),
         ("Loss Control est-il un traitement contre la chute ?", "Non. Loss Control est une ligne cosmétique pour cheveux fins à l'aspect affaibli : la protéine de lupin donne plus de corps, la caféine et l'extrait de racine de ginseng sont des classiques des rituels tonifiants du cuir chevelu. En cas de chute marquée ou persistante, consultez un dermatologue."),
         ("Comment utiliser le Detox Scrub ?", "Une fois par semaine sur le cuir chevelu humide avant le shampooing : massez 3-5 minutes, puis rincez. À utiliser uniquement sur une peau intacte.")],
    final=dict(h="Le bon soin pour chaque besoin, au salon et à la maison",
               p="Demandez à clichAIr depuis le badge AIr sur chaque page, ou sur WhatsApp. Les clients particuliers commandent sans inscription ; les professionnels activent gratuitement leur compte PRO, vérifié en ligne.",
               links='Découvrez la marque <a href="{cz}">Code Zero</a>, la ligne <a href="{ngy}">No Glow Yellow</a>, ou lisez les <a href="{ship}">conditions de livraison</a>.',
               pro="Compte PRO"),
)

import re as _re


def _fr(v):
    if isinstance(v, str):
        return _re.sub(r" ([:;?!])", NB + r"\1", v)
    if isinstance(v, list):
        return [_fr(x) for x in v]
    if isinstance(v, tuple):
        return tuple(_fr(x) for x in v)
    if isinstance(v, dict):
        return {k: _fr(x) for k, x in v.items()}
    return v


T["fr"] = _fr(T["fr"])
