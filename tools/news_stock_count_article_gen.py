# Generatore articolo News "Inventario del salone" (giro automatico del 24.12.2026, formato 3 Professionisti).
# Fatti: obbligo di inventario dal portale PMI della Confederazione (kmu.admin.ch, letto il 24.12.2026), data ed etichetta dei
# cosmetici dal Laboratorio cantonale di Berna (KL 3.1.25), funzioni e nomi dei pulsanti dagli articoli News
# "Quick Order" e "Type your order" letti da Shopify il 24.12.2026.
# Nessun protocollo, dose, rapporto, tempo di posa, INCI, prezzo o percentuale. "~" = spazio non separabile (FR).
# Uso: python3 tools/news_stock_count_article_gen.py <cartella_out>
import json, os, re, sys, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_brand_pages_article_gen import ent, check, NB

IMG = "https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2612240826_clichair-news-salon-stock-count-passi.webp"
IMG_W, IMG_H = 2260, 1240
ART = {
    "qo": {"en": "quick-order-clichair-pro", "it": "ordine-rapido-clichair-pro", "de": "schnellbestellung-clichair-pro", "fr": "commande-rapide-clichair-pro"},
    "ty": {"en": "type-your-order-clichair-pro", "it": "scrivi-ordine-clichair-pro", "de": "bestellung-schreiben-clichair-pro", "fr": "ecrire-commande-clichair-pro"},
    "cc": {"en": "colour-chart-order-hair-colour-salon", "it": "cartella-colori-ordinare-tinte-salone", "de": "farbkarte-haarfarbe-bestellen-salon", "fr": "nuancier-commander-coloration-salon"},
    "er": {"en": "earn-on-retail-clichair-pro", "it": "guadagna-con-la-rivendita-clichair-pro", "de": "verdienen-am-weiterverkauf-clichair-pro", "fr": "gagnez-sur-la-revente-clichair-pro"},
    "od": {"en": "ordering-salon-products-online-doubts", "it": "ordinare-online-salone-dubbi", "de": "coiffeurbedarf-online-bestellen-bedenken", "fr": "commander-produits-coiffure-en-ligne-doutes"},
}
KMU = {"en": "https://www.kmu.admin.ch/en/compulsory-accounting",
       "it": "https://www.kmu.admin.ch/it/contabilita-obbligatoria-chi-ha-lobbligo-di-tenere-una-contabilita",
       "de": "https://www.kmu.admin.ch/de/buchhaltungspflicht-fuer-handelsgesellschaften",
       "fr": "https://www.kmu.admin.ch/fr/comptabilite-obligatoire-lobligation-de-tenir-une-comptabilite"}

T = {}
T["en"] = dict(
    pre="", handle="salon-stock-count-year-end",
    title="Year-end stock count for your hair salon, in 6 steps",
    summary="Choose one day, count by group, keep open products apart, check the dates, note quantity and purchase price, then reorder what is missing.",
    meta_title="Hair salon stock count: how to do it in 6 steps",
    meta_desc="How to do the year-end stock count in your hair salon: colour, retail and open products, what to write down, minimum stock and what to reorder.",
    img_alt="Six numbered steps: a calendar with one day chosen, a shelf divided into three groups, tubes counted with tally marks and an open bottle kept apart, a label checked with a magnifying glass, a list with quantities and values, a shelf with a minimum level and a cart.",
    intro="To do the stock count in a hair salon, choose one day, divide the products into three groups (salon use, retail, tools), count the closed pieces and keep the open ones apart. For each product write down the quantity and the purchase price. Then compare what you have with your minimum and reorder only what is missing.",
    intro2="The end of the year is the usual moment, but the method works on any quiet day. Here it is step by step, with a simple way to set your minimum stock.",
    h1="Does a hair salon in Switzerland have to do a stock count?",
    p1="It depends on the legal form and the turnover. According to the {kmu} of the Swiss Confederation, an inventory is part of full accounting. This applies to companies such as the Sàrl/GmbH and the SA/AG, and to sole proprietorships and partnerships with a turnover of at least CHF 500'000 in the last financial year.",
    kmu_txt="SME portal",
    p1b="Below that figure, sole proprietorships and partnerships can keep simplified accounts: income, expenses and assets. A list of what is on your shelves is useful there too, because it is part of what the salon owns. Your accountant can tell you exactly what is needed in your case.",
    h2="How do you count the stock in a salon, in 6 steps?",
    steps=[("Choose one day.", "Pick a day close to the end of your financial year, when the salon is closed or quiet. If you count a few days earlier or later, note what comes in and goes out in between."),
           ("Divide into three groups.", "Salon use (colour, developer, large sizes for the basin), retail products for clients, tools and accessories. Each group gets its own list, so two people can work at the same time."),
           ("Count closed pieces, keep open ones apart.", "Go by brand, line and size. Count colour shade by shade. For open products write down an estimate, for example \"half full\", on a separate line."),
           ("Check date and condition.", "The packaging of a cosmetic product shows either a best-before date or how many months it can be used after opening. Set aside what is past its time or has changed in smell, colour or texture."),
           ("Write down quantity and purchase price.", "Take the price from your invoices, not the price on the shelf. Ask your accountant whether to note it with or without VAT and how to treat open products."),
           ("Compare with your minimum and reorder.", "What is below the minimum goes on the order list. What has not moved since the last count does not.")],
    h3="How do you set a minimum stock?",
    p3="A minimum is the quantity below which you reorder. You can work it out product by product:",
    formula="Pieces used per week × weeks between two orders + a small reserve = minimum.",
    p3b="An example with made-up figures: you use 3 tubes of a shade per week and order every 2 weeks. That makes 6 tubes. Add 2 as a reserve and your minimum is 8. Do this first for the ten products you use most: they are the ones you cannot do without on a Saturday.",
    h4="What does the count tell you about your salon?",
    find=[("Products that always run out:", "the minimum is too low. Raise it instead of placing urgent orders."),
          ("Shades you hardly ever open:", "buy them only when an appointment calls for them. The money stays in the till, not on the shelf."),
          ("Retail products that stand still:", "ask yourself whether the team really recommends them. If not, give the space to something you use in the service. In {er} you see the margin on each product before you buy it."),
          ("Duplicates:", "two products with the same job in two brands take up twice the shelf space. Decide which one stays.")],
    er_txt="Earn on retail",
    h5="How do you turn the count into an order on cliCHair?",
    p5="With a PRO account you find {qo} on the homepage after logging in. After the count, these functions help:",
    tools=[("MY PRODUCTS", "shows only what you have already ordered on cliCHair, with the quantity and date of your last order. It is a good starting point for your list."),
           ("TYPE YOUR ORDER", "turns your list into an order: you write or paste one line per product, for example \"3 Vibrant 7.1\", and check the products it recognises. {ty}"),
           ("REORDER NOW", "suggests what you usually reorder around this time, based on your orders."),
           ("The colour chart", "lets you add Grace Color and Vibrant Color shade by shade. {cc}")],
    ty_txt="How to type your order", cc_txt="How to order from the colour chart",
    p5b="One thing to know: Quick Order knows your orders, not your shelves. It cannot see how many tubes are left in the drawer. That is why the count comes first and the order second.",
    p5c="New to ordering online for the salon? We answered the most common questions in {od}.",
    od_txt="Ordering online for your salon: doubts and honest answers",
    box_t="Key facts",
    box=["Three groups: salon use, retail, tools and accessories.",
         "Closed pieces are counted, open products are estimated on a separate line.",
         "For each product: quantity and purchase price from the invoice.",
         "Minimum stock: weekly use × weeks between orders + reserve.",
         "Full accounting, which includes an inventory: companies such as Sàrl/GmbH and SA/AG, and sole proprietorships from CHF 500'000 turnover."],
    h_faq="Frequently asked questions",
    faq=[("How often should a salon count its stock?", "Once a year in full, at the end of the financial year. For colour and the products you use most, a short check before each order saves you from surprises."),
         ("Do open tubes and bottles count?", "Write them on a separate line with an estimate. Your accountant decides whether and how they are valued in the accounts."),
         ("Can I do the count before 31 December?", "Yes, if you note what comes in and goes out until the closing date. If your financial year ends on another day, that day counts."),
         ("Does cliCHair manage my salon's stock?", "No. Quick Order shows your past orders and what you usually reorder. You count what is on your shelves yourself.")],
    end="No PRO account yet? Registration is free, with no obligation to buy: {pro}. Already registered? {login}.",
    pro_txt="activate your PRO account", login_txt="Log in and open Quick Order",
)
T["it"] = dict(
    pre="/it", handle="inventario-salone-parrucchiere-fine-anno",
    title="Inventario di fine anno in salone: come farlo in 6 passi",
    summary="Scegli un giorno, conta per gruppi, tieni a parte i prodotti aperti, controlla le date, annota quantità e prezzo, poi riordina ciò che manca.",
    meta_title="Inventario del salone da parrucchiere: come farlo in 6 passi",
    meta_desc="Come fare l'inventario di fine anno in salone: colore, rivendita e prodotti aperti, cosa annotare, scorta minima e cosa riordinare.",
    img_alt="Sei passi numerati: un calendario con un giorno scelto, uno scaffale diviso in tre gruppi, tubi contati con le stanghette e un flacone aperto tenuto a parte, un'etichetta controllata con la lente, una lista con quantità e valori, uno scaffale con il livello minimo e un carrello.",
    intro="Per fare l'inventario in un salone scegli un giorno, dividi i prodotti in tre gruppi (uso in salone, rivendita, strumenti), conta i pezzi chiusi e tieni a parte quelli aperti. Per ogni prodotto annota la quantità e il prezzo d'acquisto. Poi confronta quello che hai con la tua scorta minima e riordina solo ciò che manca.",
    intro2="La fine dell'anno è il momento classico, ma il metodo vale in qualsiasi giorno tranquillo. Eccolo passo per passo, con un modo semplice per fissare la scorta minima.",
    h1="Un salone in Svizzera è obbligato a fare l'inventario?",
    p1="Dipende dalla forma giuridica e dalla cifra d'affari. Secondo il {kmu} della Confederazione, l'inventario fa parte della contabilità completa. Questa vale per società come Sagl e SA, e per ditte individuali e società di persone con una cifra d'affari di almeno CHF 500'000 nell'ultimo esercizio.",
    kmu_txt="portale PMI",
    p1b="Sotto questa soglia, ditte individuali e società di persone possono tenere una contabilità semplificata: entrate, uscite e patrimonio. Un elenco di quello che hai sugli scaffali è utile anche lì, perché fa parte di ciò che il salone possiede. Il tuo fiduciario sa dirti con precisione che cosa serve nel tuo caso.",
    h2="Come si fa l'inventario in salone, in 6 passi?",
    steps=[("Scegli un giorno.", "Prendi un giorno vicino alla chiusura dell'esercizio, con il salone chiuso o tranquillo. Se conti qualche giorno prima o dopo, annota quello che entra ed esce nel frattempo."),
           ("Dividi in tre gruppi.", "Uso in salone (colore, ossidante, formati grandi per il lavatesta), prodotti da rivendere, strumenti e accessori. Ogni gruppo ha la sua lista, così potete lavorare in due."),
           ("Conta i pezzi chiusi, tieni a parte quelli aperti.", "Procedi per marca, linea e formato. Il colore si conta nuance per nuance. Per i prodotti aperti scrivi una stima, per esempio \"a metà\", su una riga separata."),
           ("Controlla data e stato.", "La confezione di un cosmetico riporta una data di durata minima oppure per quanti mesi si può usare dopo l'apertura. Metti da parte ciò che ha superato il termine o che ha cambiato odore, colore o consistenza."),
           ("Annota quantità e prezzo d'acquisto.", "Il prezzo si prende dalle fatture, non dallo scaffale. Chiedi al tuo fiduciario se indicarlo con o senza IVA e come trattare i prodotti aperti."),
           ("Confronta con la scorta minima e riordina.", "Quello che è sotto il minimo va nella lista dell'ordine. Quello che non si è mosso dall'ultimo inventario no.")],
    h3="Come si fissa una scorta minima?",
    p3="La scorta minima è la quantità sotto la quale riordini. La calcoli prodotto per prodotto:",
    formula="Pezzi usati a settimana × settimane tra un ordine e l'altro + una piccola riserva = scorta minima.",
    p3b="Un esempio con cifre inventate: di una nuance usi 3 tubi a settimana e ordini ogni 2 settimane. Fanno 6 tubi. Aggiungi 2 di riserva e la scorta minima è 8. Comincia dai dieci prodotti che usi di più: sono quelli che non possono mancare di sabato.",
    h4="Che cosa ti dice l'inventario sul tuo salone?",
    find=[("Prodotti che finiscono sempre:", "la scorta minima è troppo bassa. Alzala, invece di fare ordini urgenti."),
          ("Nuance che non apri quasi mai:", "comprale solo quando un appuntamento le richiede. I soldi restano in cassa e non sullo scaffale."),
          ("Prodotti da rivendita fermi:", "chiediti se il team li consiglia davvero. Se no, dai quello spazio a qualcosa che usi nel servizio. Con {er} vedi il margine di ogni prodotto prima di comprarlo."),
          ("Doppioni:", "due prodotti con la stessa funzione in due marche occupano il doppio dello spazio. Decidi quale resta.")],
    er_txt="Guadagna con la rivendita",
    h5="Come trasformi l'inventario in un ordine su cliCHair?",
    p5="Con un account PRO, dopo l'accesso trovi l'{qo} in homepage. Dopo l'inventario ti aiutano queste funzioni:",
    tools=[("I MIEI", "mostra solo quello che hai già ordinato su cliCHair, con quantità e data dell'ultimo ordine. È un buon punto di partenza per la tua lista."),
           ("SCRIVI L'ORDINE", "trasforma la lista in un ordine: scrivi o incolli una riga per prodotto, per esempio \"3 Vibrant 7.1\", e controlli i prodotti riconosciuti. {ty}"),
           ("DA RIORDINARE", "propone quello che di solito riordini in questo periodo, calcolato sui tuoi ordini."),
           ("La cartella colori", "ti fa aggiungere Grace Color e Vibrant Color nuance per nuance. {cc}")],
    ty_txt="Come scrivere l'ordine", cc_txt="Come ordinare dalla cartella colori",
    p5b="Una cosa da sapere: l'Ordine rapido conosce i tuoi ordini, non i tuoi scaffali. Non può vedere quanti tubi restano nel cassetto. Per questo prima si conta e poi si ordina.",
    p5c="Non hai mai ordinato online per il salone? Abbiamo risposto alle domande più comuni in {od}.",
    od_txt="Ordinare online per il salone: dubbi e risposte oneste",
    box_t="In breve",
    box=["Tre gruppi: uso in salone, rivendita, strumenti e accessori.",
         "I pezzi chiusi si contano, i prodotti aperti si stimano su una riga separata.",
         "Per ogni prodotto: quantità e prezzo d'acquisto preso dalla fattura.",
         "Scorta minima: consumo settimanale × settimane tra gli ordini + riserva.",
         "Contabilità completa, che comprende l'inventario: società come Sagl e SA, e ditte individuali da CHF 500'000 di cifra d'affari."],
    h_faq="Domande frequenti",
    faq=[("Ogni quanto si fa l'inventario in salone?", "Una volta all'anno per intero, alla chiusura dell'esercizio. Per il colore e i prodotti che usi di più, un breve controllo prima di ogni ordine evita sorprese."),
         ("I tubi e i flaconi aperti si contano?", "Scrivili su una riga separata con una stima. Se e come valutarli in contabilità lo decide il tuo fiduciario."),
         ("Posso fare l'inventario prima del 31 dicembre?", "Sì, se annoti quello che entra ed esce fino alla data di chiusura. Se il tuo esercizio finisce in un altro giorno, conta quel giorno."),
         ("cliCHair gestisce il magazzino del mio salone?", "No. L'Ordine rapido mostra i tuoi ordini passati e quello che di solito riordini. Quello che c'è sugli scaffali lo conti tu.")],
    end="Non hai ancora un account PRO? La registrazione è gratuita e senza obbligo di acquisto: {pro}. Sei già registrato? {login}.",
    pro_txt="attiva il tuo account PRO", login_txt="Accedi e apri l'Ordine rapido",
)
T["de"] = dict(
    pre="/de", handle="inventur-coiffeursalon-jahresende",
    title="Inventur im Coiffeursalon: So geht es in 6 Schritten",
    summary="Einen Tag wählen, nach Gruppen zählen, Offenes trennen, Datum prüfen, Menge und Einkaufspreis notieren, dann nachbestellen, was fehlt.",
    meta_title="Inventur im Coiffeursalon: Anleitung in 6 Schritten",
    meta_desc="So machen Sie die Inventur im Coiffeursalon: Farbe, Verkauf und offene Produkte zählen, was Sie notieren, Mindestbestand und Nachbestellung.",
    img_alt="Sechs nummerierte Schritte: ein Kalender mit einem gewählten Tag, ein in drei Gruppen geteiltes Regal, mit Strichen gezählte Tuben und eine offene Flasche daneben, ein mit der Lupe geprüftes Etikett, eine Liste mit Mengen und Werten, ein Regal mit Mindestbestand und ein Warenkorb.",
    intro="Für die Inventur im Coiffeursalon wählen Sie einen Tag, teilen die Produkte in drei Gruppen (Gebrauch im Salon, Verkauf, Werkzeuge), zählen die geschlossenen Stücke und halten die offenen getrennt. Notieren Sie zu jedem Produkt die Menge und den Einkaufspreis. Dann vergleichen Sie den Bestand mit Ihrem Mindestbestand und bestellen nur nach, was fehlt.",
    intro2="Üblich ist die Inventur am Jahresende, die Methode funktioniert aber an jedem ruhigen Tag. Hier ist sie Schritt für Schritt, mit einem einfachen Weg zum Mindestbestand.",
    h1="Muss ein Coiffeursalon in der Schweiz eine Inventur machen?",
    p1="Das hängt von der Rechtsform und vom Umsatz ab. Laut {kmu} des Bundes gehört ein Inventar zur vollständigen Buchführung. Diese gilt für Gesellschaften wie GmbH und AG sowie für Einzelunternehmen und Personengesellschaften mit einem Umsatz von mindestens CHF 500'000 im letzten Geschäftsjahr.",
    kmu_txt="KMU-Portal",
    p1b="Darunter genügt für Einzelunternehmen und Personengesellschaften eine vereinfachte Buchhaltung: Einnahmen, Ausgaben und Vermögenslage. Eine Liste Ihrer Vorräte ist auch dann nützlich, denn sie gehören zum Vermögen des Salons. Was in Ihrem Fall genau nötig ist, sagt Ihnen Ihre Treuhänderin oder Ihr Treuhänder.",
    h2="Wie macht man die Inventur im Salon, in 6 Schritten?",
    steps=[("Einen Tag wählen.", "Nehmen Sie einen Tag nahe am Ende des Geschäftsjahres, an dem der Salon geschlossen oder ruhig ist. Zählen Sie einige Tage früher oder später, notieren Sie, was dazwischen ein- und ausgeht."),
           ("In drei Gruppen teilen.", "Gebrauch im Salon (Farbe, Oxidant, grosse Grössen für den Waschplatz), Verkaufsprodukte für die Kundschaft, Werkzeuge und Zubehör. Jede Gruppe erhält ihre eigene Liste, so können zwei Personen gleichzeitig zählen."),
           ("Geschlossene Stücke zählen, offene trennen.", "Gehen Sie nach Marke, Linie und Grösse vor. Farbe zählen Sie Nuance für Nuance. Offene Produkte schätzen Sie, zum Beispiel \"halb voll\", auf einer eigenen Zeile."),
           ("Datum und Zustand prüfen.", "Auf der Verpackung eines Kosmetikprodukts steht entweder ein Mindesthaltbarkeitsdatum oder wie viele Monate es nach dem Öffnen verwendbar ist. Legen Sie beiseite, was darüber ist oder sich in Geruch, Farbe oder Konsistenz verändert hat."),
           ("Menge und Einkaufspreis notieren.", "Nehmen Sie den Preis von Ihren Rechnungen, nicht vom Regal. Klären Sie mit der Treuhand, ob Sie ihn mit oder ohne MwSt. notieren und wie offene Produkte behandelt werden."),
           ("Mit dem Mindestbestand vergleichen und nachbestellen.", "Was darunter liegt, kommt auf die Bestellliste. Was sich seit der letzten Inventur nicht bewegt hat, nicht.")],
    h3="Wie legt man einen Mindestbestand fest?",
    p3="Der Mindestbestand ist die Menge, unter der Sie nachbestellen. Sie berechnen ihn Produkt für Produkt:",
    formula="Verbrauch pro Woche × Wochen zwischen zwei Bestellungen + kleine Reserve = Mindestbestand.",
    p3b="Ein Beispiel mit erfundenen Zahlen: Sie brauchen 3 Tuben einer Nuance pro Woche und bestellen alle 2 Wochen. Das sind 6 Tuben. Mit 2 Tuben Reserve liegt Ihr Mindestbestand bei 8. Beginnen Sie mit den zehn Produkten, die Sie am meisten brauchen: Sie dürfen an einem Samstag nicht fehlen.",
    h4="Was verrät die Inventur über Ihren Salon?",
    find=[("Produkte, die ständig ausgehen:", "Der Mindestbestand ist zu tief. Erhöhen Sie ihn, statt dringend nachzubestellen."),
          ("Nuancen, die Sie kaum öffnen:", "Kaufen Sie sie nur, wenn ein Termin sie verlangt. So bleibt das Geld in der Kasse und nicht im Regal."),
          ("Verkaufsprodukte, die stehen bleiben:", "Fragen Sie sich, ob das Team sie wirklich empfiehlt. Wenn nicht, geben Sie den Platz einem Produkt, das Sie in der Behandlung verwenden. Mit {er} sehen Sie die Marge jedes Produkts vor dem Kauf."),
          ("Doppelte Produkte:", "Zwei Produkte mit derselben Aufgabe von zwei Marken brauchen doppelt so viel Platz. Entscheiden Sie, welches bleibt.")],
    er_txt="Verdienen Sie am Weiterverkauf",
    h5="Wie wird aus der Inventur eine Bestellung bei cliCHair?",
    p5="Mit einem PRO-Konto finden Sie nach der Anmeldung die {qo} auf der Startseite. Nach der Inventur helfen Ihnen diese Funktionen:",
    tools=[("MEINE", "zeigt nur, was Sie bei cliCHair schon bestellt haben, mit Menge und Datum der letzten Bestellung. Das ist ein guter Ausgangspunkt für Ihre Liste."),
           ("BESTELLUNG SCHREIBEN", "macht aus der Liste eine Bestellung: Sie schreiben oder fügen eine Zeile pro Produkt ein, zum Beispiel \"3 Vibrant 7.1\", und prüfen die erkannten Produkte. {ty}"),
           ("JETZT NACHBESTELLEN", "schlägt vor, was Sie um diese Zeit meist nachbestellen, berechnet aus Ihren Bestellungen."),
           ("Die Farbkarte:", "Hier fügen Sie Grace Color und Vibrant Color Nuance für Nuance hinzu. {cc}")],
    ty_txt="So schreiben Sie die Bestellung", cc_txt="So bestellen Sie über die Farbkarte",
    p5b="Gut zu wissen: Die Schnellbestellung kennt Ihre Bestellungen, nicht Ihre Regale. Sie sieht nicht, wie viele Tuben noch in der Schublade liegen. Darum wird zuerst gezählt und dann bestellt.",
    p5c="Sie haben noch nie online für den Salon bestellt? Die häufigsten Fragen beantworten wir in {od}.",
    od_txt="Coiffeurbedarf online bestellen: Bedenken und ehrliche Antworten",
    box_t="Auf einen Blick",
    box=["Drei Gruppen: Gebrauch im Salon, Verkauf, Werkzeuge und Zubehör.",
         "Geschlossene Stücke werden gezählt, offene Produkte auf einer eigenen Zeile geschätzt.",
         "Zu jedem Produkt: Menge und Einkaufspreis gemäss Rechnung.",
         "Mindestbestand: Verbrauch pro Woche × Wochen zwischen den Bestellungen + Reserve.",
         "Vollständige Buchführung mit Inventar: Gesellschaften wie GmbH und AG sowie Einzelunternehmen ab CHF 500'000 Umsatz."],
    h_faq="Häufige Fragen",
    faq=[("Wie oft braucht ein Salon eine Inventur?", "Einmal im Jahr vollständig, am Ende des Geschäftsjahres. Bei Farbe und den meistgebrauchten Produkten erspart Ihnen eine kurze Kontrolle vor jeder Bestellung Überraschungen."),
         ("Zählen offene Tuben und Flaschen mit?", "Notieren Sie sie auf einer eigenen Zeile mit einer Schätzung. Ob und wie sie in der Buchhaltung bewertet werden, entscheidet Ihre Treuhand."),
         ("Kann ich die Inventur vor dem 31. Dezember machen?", "Ja, wenn Sie notieren, was bis zum Abschlusstag ein- und ausgeht. Endet Ihr Geschäftsjahr an einem anderen Tag, gilt dieser."),
         ("Verwaltet cliCHair das Lager meines Salons?", "Nein. Die Schnellbestellung zeigt Ihre früheren Bestellungen und was Sie meist nachbestellen. Was in Ihren Regalen steht, zählen Sie selbst.")],
    end="Noch kein PRO-Konto? Die Registrierung ist kostenlos und ohne Kaufverpflichtung: {pro}. Schon registriert? {login}.",
    pro_txt="PRO-Konto aktivieren", login_txt="Anmelden und Schnellbestellung öffnen",
)
T["fr"] = dict(
    pre="/fr", handle="inventaire-salon-de-coiffure-fin-annee",
    title="Inventaire du salon de coiffure~: comment faire en 6 étapes",
    summary="Un jour choisi, un comptage par groupe, les produits ouverts à part, les dates vérifiées, quantité et prix notés, puis la commande.",
    meta_title="Inventaire d'un salon de coiffure~: la méthode en 6 étapes",
    meta_desc="Comment faire l'inventaire de fin d'année au salon~: coloration, revente, produits ouverts, stock minimum et ce qu'il faut recommander.",
    img_alt="Six étapes numérotées~: un calendrier avec un jour choisi, une étagère divisée en trois groupes, des tubes comptés avec des bâtonnets et un flacon ouvert mis à part, une étiquette vérifiée à la loupe, une liste avec quantités et valeurs, une étagère avec un niveau minimum et un panier.",
    intro="Pour faire l'inventaire d'un salon de coiffure, choisissez un jour, répartissez les produits en trois groupes (usage au salon, revente, outils), comptez les pièces fermées et mettez à part celles qui sont ouvertes. Pour chaque produit, notez la quantité et le prix d'achat. Comparez ensuite avec votre stock minimum et ne recommandez que ce qui manque.",
    intro2="La fin de l'année est le moment habituel, mais la méthode fonctionne n'importe quel jour calme. La voici étape par étape, avec une façon simple de fixer votre stock minimum.",
    h1="Un salon de coiffure en Suisse doit-il faire un inventaire~?",
    p1="Cela dépend de la forme juridique et du chiffre d'affaires. Selon le {kmu} de la Confédération, l'inventaire fait partie de la comptabilité complète. Celle-ci concerne les sociétés comme la Sàrl et la SA, ainsi que les raisons individuelles et les sociétés de personnes avec un chiffre d'affaires d'au moins CHF 500'000 lors du dernier exercice.",
    kmu_txt="portail PME",
    p1b="En dessous, les raisons individuelles et les sociétés de personnes peuvent tenir une comptabilité simplifiée~: recettes, dépenses et patrimoine. Une liste de ce que vous avez sur les étagères reste utile, car ces produits font partie de ce que le salon possède. Votre fiduciaire vous dira précisément ce qu'il faut dans votre cas.",
    h2="Comment faire l'inventaire du salon, en 6 étapes~?",
    steps=[("Choisissez un jour.", "Prenez un jour proche de la fin de votre exercice, quand le salon est fermé ou calme. Si vous comptez quelques jours avant ou après, notez ce qui entre et sort entre-temps."),
           ("Répartissez en trois groupes.", "Usage au salon (coloration, oxydant, grands formats pour le bac), produits de revente, outils et accessoires. Chaque groupe a sa liste, vous pouvez donc compter à deux."),
           ("Comptez les pièces fermées, mettez à part les ouvertes.", "Avancez par marque, gamme et format. La coloration se compte nuance par nuance. Pour les produits ouverts, écrivez une estimation, par exemple «~à moitié plein~», sur une ligne séparée."),
           ("Vérifiez la date et l'état.", "L'emballage d'un cosmétique indique soit une date de durabilité minimale, soit le nombre de mois d'utilisation après ouverture. Écartez ce qui a dépassé ce délai ou dont l'odeur, la couleur ou la texture a changé."),
           ("Notez la quantité et le prix d'achat.", "Prenez le prix sur vos factures, pas sur l'étagère. Demandez à votre fiduciaire s'il faut le noter avec ou sans TVA et comment traiter les produits ouverts."),
           ("Comparez avec le stock minimum et recommandez.", "Ce qui est en dessous va sur la liste de commande. Ce qui n'a pas bougé depuis le dernier inventaire n'y va pas.")],
    h3="Comment fixer un stock minimum~?",
    p3="Le stock minimum est la quantité en dessous de laquelle vous recommandez. Il se calcule produit par produit~:",
    formula="Pièces utilisées par semaine × semaines entre deux commandes + une petite réserve = stock minimum.",
    p3b="Un exemple avec des chiffres inventés~: vous utilisez 3 tubes d'une nuance par semaine et vous commandez toutes les 2 semaines. Cela fait 6 tubes. Ajoutez 2 tubes de réserve et votre stock minimum est de 8. Commencez par les dix produits que vous utilisez le plus~: ce sont eux qui ne doivent pas manquer un samedi.",
    h4="Que vous apprend l'inventaire sur votre salon~?",
    find=[("Les produits toujours en rupture~:", "le stock minimum est trop bas. Augmentez-le au lieu de commander en urgence."),
          ("Les nuances que vous n'ouvrez presque jamais~:", "achetez-les seulement quand un rendez-vous le demande. L'argent reste dans la caisse et non sur l'étagère."),
          ("Les produits de revente qui ne bougent pas~:", "demandez-vous si l'équipe les conseille vraiment. Sinon, donnez la place à un produit que vous utilisez pendant la prestation. Avec {er}, vous voyez la marge de chaque produit avant de l'acheter."),
          ("Les doublons~:", "deux produits qui ont le même rôle dans deux marques prennent deux fois plus de place. Décidez lequel reste.")],
    er_txt="Gagnez sur la revente",
    h5="Comment transformer l'inventaire en commande sur cliCHair~?",
    p5="Avec un compte PRO, vous trouvez la {qo} sur la page d'accueil après la connexion. Après l'inventaire, ces fonctions vous aident~:",
    tools=[("MES PRODUITS", "n'affiche que ce que vous avez déjà commandé sur cliCHair, avec la quantité et la date de la dernière commande. C'est un bon point de départ pour votre liste."),
           ("ÉCRIRE LA COMMANDE", "transforme la liste en commande~: vous écrivez ou collez une ligne par produit, par exemple «~3 Vibrant 7.1~», et vous vérifiez les produits reconnus. {ty}"),
           ("À RECOMMANDER", "propose ce que vous recommandez d'habitude à cette période, calculé sur vos commandes."),
           ("Le nuancier", "vous permet d'ajouter Grace Color et Vibrant Color nuance par nuance. {cc}")],
    ty_txt="Comment écrire la commande", cc_txt="Comment commander depuis le nuancier",
    p5b="À savoir~: la Commande rapide connaît vos commandes, pas vos étagères. Elle ne voit pas combien de tubes restent dans le tiroir. C'est pourquoi on compte d'abord et on commande ensuite.",
    p5c="Vous n'avez jamais commandé en ligne pour le salon~? Nous avons répondu aux questions les plus courantes dans {od}.",
    od_txt="Commander en ligne pour le salon~: doutes et réponses honnêtes",
    box_t="En bref",
    box=["Trois groupes~: usage au salon, revente, outils et accessoires.",
         "Les pièces fermées se comptent, les produits ouverts s'estiment sur une ligne séparée.",
         "Pour chaque produit~: la quantité et le prix d'achat de la facture.",
         "Stock minimum~: consommation par semaine × semaines entre les commandes + réserve.",
         "Comptabilité complète, avec inventaire~: sociétés comme la Sàrl et la SA, et raisons individuelles dès CHF 500'000 de chiffre d'affaires."],
    h_faq="Questions fréquentes",
    faq=[("À quelle fréquence faire l'inventaire d'un salon~?", "Une fois par an au complet, à la fin de l'exercice. Pour la coloration et les produits les plus utilisés, un court contrôle avant chaque commande évite les surprises."),
         ("Faut-il compter les tubes et flacons ouverts~?", "Notez-les sur une ligne séparée avec une estimation. Votre fiduciaire décide s'il faut les évaluer dans la comptabilité, et comment."),
         ("Puis-je faire l'inventaire avant le 31 décembre~?", "Oui, si vous notez ce qui entre et sort jusqu'à la date de clôture. Si votre exercice se termine un autre jour, c'est ce jour qui compte."),
         ("cliCHair gère-t-il le stock de mon salon~?", "Non. La Commande rapide montre vos commandes passées et ce que vous recommandez d'habitude. Ce qui se trouve sur vos étagères, c'est vous qui le comptez.")],
    end="Pas encore de compte PRO~? L'inscription est gratuite et sans obligation d'achat~: {pro}. Déjà inscrit~? {login}.",
    pro_txt="activez votre compte PRO", login_txt="Connectez-vous et ouvrez la Commande rapide",
)
QO = {"en": "Quick Order", "it": "Ordine rapido", "de": "Schnellbestellung", "fr": "Commande rapide"}


def build(lang):
    t = T[lang]; pre = t["pre"]
    nb = lambda s: s.replace("~", NB)
    hb = lambda s: ent(s.replace("~", NB))
    a = lambda href, txt: '<a href="%s%s">%s</a>' % (pre, href, hb(txt))
    n = lambda k, txt: a("/blogs/news/" + ART[k][lang], txt)
    links = dict(kmu='<a href="%s" target="_blank" rel="noopener">%s</a>' % (KMU[lang], hb(t["kmu_txt"])),
                 qo=n("qo", QO[lang]), ty=n("ty", t["ty_txt"]) + ".", cc=n("cc", t["cc_txt"]) + ".", er=n("er", t["er_txt"]),
                 od=n("od", t["od_txt"]), pro=a("/pages/professionals", t["pro_txt"]), login=a("/pages/pro-login", t["login_txt"]))
    fill = lambda s: hb(s).format(**links)
    li = lambda rows: "".join("<li><strong>%s</strong> %s</li>" % (hb(k), fill(v)) for k, v in rows)
    h2 = lambda k: "<h2>%s</h2>" % hb(t[k])
    p = lambda k: "<p>%s</p>" % fill(t[k])
    h = [p("intro"), p("intro2"), h2("h1"), p("p1"), p("p1b"),
         h2("h2"), "<ol>%s</ol>" % li(t["steps"]),
         '<p><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" style="width:100%%;max-width:640px;height:auto;display:block;margin:0 auto;border-radius:8px"></p>'
         % (IMG, hb(t["img_alt"]), IMG_W, IMG_H),
         h2("h3"), p("p3"), "<p><strong>%s</strong></p>" % hb(t["formula"]), p("p3b"),
         h2("h4"), "<ul>%s</ul>" % li(t["find"]),
         h2("h5"), p("p5"), "<ul>%s</ul>" % li(t["tools"]), p("p5b"), p("p5c"),
         '<div style="border:1px solid #e2dfd8;background:#f7f6f4;border-radius:12px;padding:18px 22px;margin:28px 0">'
         '<p><strong>%s</strong></p><ul>%s</ul></div>' % (hb(t["box_t"]), "".join("<li>%s</li>" % hb(x) for x in t["box"])),
         h2("h_faq")]
    h += ["<h3>%s</h3><p>%s</p>" % (hb(q), hb(r)) for q, r in t["faq"]]
    h.append(p("end"))
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": nb(q), "acceptedAnswer": {"@type": "Answer", "text": nb(r)}} for q, r in t["faq"]]}
    h.append('<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))
    return dict(title=nb(t["title"]), summary_html="<p>%s</p>" % hb(t["summary"]), body_html="\n".join(h),
                meta_title=nb(t["meta_title"]), meta_description=nb(t["meta_desc"]), handle=t["handle"])


if __name__ == "__main__":
    import hashlib
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for lang in ("en", "it", "de", "fr"):
        d = build(lang); e = check(lang, d)
        if lang == "fr":
            e += re.findall(r".{10} [:;?!»]", H.unescape(json.dumps(d, ensure_ascii=False)))
            e += re.findall(r"\w[:;?!](?=[\s<])", H.unescape(re.sub(r"<script.*?</script>|style=\"[^\"]*\"", "", d["body_html"], flags=re.S)))
        if len(d["meta_title"]) > 60 or len(d["meta_description"]) > 155 or len(d["title"]) > 60: e.append("lunghezze")
        plain = re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", "", d["body_html"], flags=re.S))
        print(lang, "titolo", len(d["title"]), "meta", len(d["meta_title"]), len(d["meta_description"]), "summary",
              len(H.unescape(re.sub(r"<[^>]+>", "", d["summary_html"]))), "parole", len(plain.split()), "errori", e)
        json.dump(d, open(os.path.join(out, lang + ".json"), "w"), ensure_ascii=False, indent=1)
        f = os.path.join(out, "body_%s.html" % lang); open(f, "w").write(d["body_html"])
        print("  sha256:%s:%s" % (hashlib.sha256(d["body_html"].encode()).hexdigest(), os.path.abspath(f)))
