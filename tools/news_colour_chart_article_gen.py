# Generatore articolo News "Cartella colori dell'Ordine rapido" (30.11.2026)
# Testi EN/IT/DE/FR, illustrazione HTML (replica semplificata della cartella colori Vibrant, testi presi dal codice del blocco
# Ordine rapido v2.0, ai_gen_block_d2f64aa su v3 r4.5.0.11), FAQ con JSON-LD. Uscita: out/<lang>.json
import json, os, re, html
from html.entities import codepoint2name

L = ['en', 'it', 'de', 'fr']
PFX = {'en': '', 'it': '/it', 'de': '/de', 'fr': '/fr'}
NEWS = {  # handle per lingua
 'qo':  {'en':'quick-order-clichair-pro','it':'ordine-rapido-clichair-pro','de':'schnellbestellung-clichair-pro','fr':'commande-rapide-clichair-pro'},
 'tyo': {'en':'type-your-order-clichair-pro','it':'scrivi-ordine-clichair-pro','de':'bestellung-schreiben-clichair-pro','fr':'ecrire-commande-clichair-pro'},
 'fx':  {'en':'colour-formulator-clichair-pro','it':'formulatore-colore-clichair-pro','de':'rezepturfinder-farbe-clichair-pro','fr':'formulateur-couleur-clichair-pro'},
 'kit': {'en':'kits-that-pay-off-clichair-pro','it':'kit-che-fanno-guadagnare-clichair-pro','de':'kits-die-sich-rechnen-clichair-pro','fr':'des-kits-qui-rapportent-clichair-pro'},
 'rs':  {'en':'earn-on-retail-clichair-pro','it':'guadagna-con-la-rivendita-clichair-pro','de':'verdienen-am-weiterverkauf-clichair-pro','fr':'gagnez-sur-la-revente-clichair-pro'},
 'gr':  {'en':'grace-color-guide-shades-activators','it':'grace-color-guida-nuance-activator','de':'grace-color-anleitung-nuancen-activator','fr':'grace-color-guide-nuances-activator'},
 'vb':  {'en':'vibrant-color-guide-chart-oxidizer','it':'vibrant-color-guida-cartella-oxidizer','de':'vibrant-color-anleitung-farbkarte-oxidizer','fr':'vibrant-color-guide-nuancier-oxidizer'},
}
GIULIA = {'en':'stories-giulia-and-the-numbers-behind-her-salon','it':'stories-giulia-e-i-conti-del-suo-salone','de':'stories-giulia-und-die-zahlen-ihres-salons','fr':'stories-giulia-et-les-chiffres-de-son-salon'}
def news(k, l): return f"{PFX[l]}/blogs/news/{NEWS[k][l]}"
def story(l): return f"{PFX[l]}/blogs/blog/{GIULIA[l]}"

# ---------- etichette dell'interfaccia (dal codice del blocco) ----------
UI = {
 'en': dict(list='List', chart='Colour chart', hint='Tap a shade to add one tube. ★ = shades you have already ordered.', tone='Level',
            miss='About 400 ml missing, 1000 ml bottles: 1. Choose the volumes:', dev='Developer'),
 'it': dict(list='Lista', chart='Cartella colori', hint='Tocca una nuance per aggiungere un tubo. ★ = nuance che hai già ordinato.', tone='Tono',
            miss='Mancano circa 400 ml, cioè flaconi da 1000 ml: 1. Scegli i volumi:', dev='Ossidante'),
 'de': dict(list='Liste', chart='Farbkarte', hint='Tippen Sie auf eine Nuance, um eine Tube hinzuzufügen. ★ = bereits bestellte Nuancen.', tone='Tonhöhe',
            miss='Es fehlen etwa 400 ml, Flaschen zu 1000 ml: 1. Wählen Sie die Volumen:', dev='Oxidant'),
 'fr': dict(list='Liste', chart='Nuancier', hint='Touchez une nuance pour ajouter un tube. ★ = nuances déjà commandées.', tone='Hauteur de ton',
            miss='Il manque environ 400 ml, flacons de 1000 ml : 1. Choisissez les volumes :', dev='Oxydant'),
}
# parte reale della cartella Vibrant Color (nuance in catalogo il 30.11.2026), stelle e quantità di esempio
ROWS = [(6, [['6.0'], ['6.1'], ['6.29'], ['6.3', '6.38']]),
        (7, [['7.0'], ['7.1', '7.11'], ['7.23', '7.25'], ['7.3', '7.38']]),
        (8, [['8.0'], ['8.1', '8.13'], ['8.23'], ['8.3', '8.38']])]
STAR = {'6.0', '6.3', '7.0', '7.1', '7.3', '8.0', '8.1'}
QTY = {'7.0': 2, '7.1': 1, '8.0': 1}
VOLS = [0, 10, 20, 30, 40]

CSS = ('<style>.ccx{max-width:640px;margin:24px auto 8px;padding:14px;border:1px solid #dcdad2;border-radius:16px;background:#fff;color:#333;font-size:13px;box-sizing:border-box}'
 '.ccx *{box-sizing:border-box}.ccx-sg{display:inline-flex;gap:2px;padding:3px;border-radius:999px;background:#f1efea}'
 '.ccx-pl{display:inline-block;padding:7px 13px;border-radius:999px;font-size:12px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;white-space:nowrap}'
 '.ccx-pl.on{background:#333;color:#fff}.ccx-bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0}.ccx-hint{opacity:.75}'
 '.ccx-sc{overflow-x:auto;border:1px solid #e6e3dc;border-radius:10px}.ccx-g{display:grid;grid-template-columns:64px 84px 156px 156px 156px;min-width:616px}'
 '.ccx-g>div{border-top:1px solid #e6e3dc;padding:4px 2px;white-space:nowrap}.ccx-g>.h{border-top:0;padding:8px;font-size:12px;font-weight:600;background:#f6f5f1;color:rgba(51,51,51,.75)}'
 '.ccx-g>.lv,.ccx-g>.h0{position:sticky;left:0;z-index:1;background:#f6f5f1;border-right:1px solid #e6e3dc}.ccx-g>.h0{white-space:normal;font-size:11px;line-height:1.2}'
 '.ccx-g>.lv{display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:700}'
 '.ccx-c{position:relative;display:inline-flex;flex-direction:column;align-items:center;justify-content:center;min-width:62px;height:44px;margin:5px;padding:3px 8px;border-radius:10px;line-height:1.15;background:#fff;color:#333;border:1px solid #ccc8bf}'
 '.ccx-c b{font-size:13.5px}.ccx-c i{font-style:normal;font-size:10.5px;opacity:.75}.ccx-c.on{background:#333;color:#fff;border-color:#333;box-shadow:inset 3px 0 0 #a20000}'
 '.ccx-c s{position:absolute;top:2px;left:5px;font-size:9px;color:#a20000;text-decoration:none}.ccx-c.on s{color:#fff}'
 '.ccx-c u{position:absolute;top:-8px;right:-8px;min-width:21px;height:21px;padding:0 5px;border-radius:999px;background:#a20000;color:#fff;font-size:11px;font-weight:700;text-decoration:none;display:flex;align-items:center;justify-content:center}'
 '.ccx-dv{margin-top:12px;padding:10px 14px;border:1px solid #ccc8bf;border-left:3px solid #a20000;border-radius:10px;font-size:13.5px}'
 '.ccx-b{display:inline-block;margin:6px 6px 0 0;padding:6px 11px;border:1px solid #333;border-radius:999px;font-size:12px;font-weight:600;white-space:nowrap}</style>')

def chip(code):
    on = code in QTY
    return (f'<span class="ccx-c{" on" if on else ""}">' + ('<s>★</s>' if code in STAR else '') + f'<b>{code}</b><i>100 ml</i>'
            + (f'<u>{QTY[code]}</u>' if on else '') + '</span>')

def illustration(l, alt):
    u = UI[l]
    pl = lambda t, on: f'<span class="ccx-pl{" on" if on else ""}">{t}</span>'
    h = CSS + f'<div class="ccx" role="img" aria-label="{html.escape(alt, quote=True)}">'
    h += f'<span class="ccx-sg">{pl(u["list"], 0)}{pl(u["chart"], 1)}</span>'
    h += f'<div class="ccx-bar"><span class="ccx-sg">{pl("Grace Color", 0)}{pl("Vibrant Color", 1)}</span><span class="ccx-hint">{u["hint"]}</span></div>'
    h += '<div class="ccx-sc"><div class="ccx-g"><div class="h h0">' + u['tone'] + '</div>' + ''.join(f'<div class="h">{c}</div>' for c in ['.0', '.1', '.2', '.3'])
    for lv, cells in ROWS:
        h += f'<div class="lv">{lv}</div>' + ''.join('<div>' + ''.join(chip(c) for c in cell) + '</div>' for cell in cells)
    h += '</div>'
    h += '</div>'
    h += f'<div class="ccx-dv"><b>{u["dev"]}.</b> {u["miss"]}<div>' + ''.join(f'<span class="ccx-b">+ {v} vol</span>' for v in VOLS) + '</div></div>'
    return h + '</div>'

# ---------- testi ----------
T = {}
T['en'] = dict(
 title='Ordering hair colour for your salon from the colour chart',
 handle='colour-chart-order-hair-colour-salon',
 meta_title='Order hair colour from the colour chart | cliCHair PRO',
 meta_desc='In Quick Order, Grace Color and Vibrant Color have a colour chart: tap a shade to add a tube, ★ marks your shades and the developer is calculated.',
 summary='In Quick Order, Grace Color and Vibrant Color are laid out like a colour chart: tap a shade to add a tube and see how much developer you need.',
 alt='cliCHair Quick Order, Vibrant Color colour chart: levels 6 to 8 by reflect, three shades chosen with the number of tubes, stars on the shades already ordered and the developer box underneath',
 caption='The Vibrant Color chart in Quick Order, with an example order: stars on the shades already ordered, three shades chosen and the developer box. When you log in you see your own stars and your prices.',
 caption2='In Grace Color the columns also show the name of the reflect, and 60 ml and 100 ml tubes are separate boxes. On smaller screens the chart scrolls sideways.',
 intro=['Colourists think in levels and reflects, not in alphabetical lists. That is why, in <strong>Quick Order</strong>, Grace Color by NIKA and Vibrant Color by Code Zero also have a <strong>colour chart</strong>: the shades are laid out like on the printed chart, one row per level and one column per reflect. You tap a shade and one tube goes into the order.',
        'The ★ shows the shades you have already ordered, and under the chart Quick Order tells you how much developer the tubes need, before you go to the cart.'],
 h_where='Where to find it',
 where='Log in with your PRO account: on the homepage you find <strong>Quick Order</strong>. At the top, the <strong>LIST</strong> and <strong>COLOUR CHART</strong> switch changes the view. Choose COLOUR CHART, then <strong>GRACE COLOR</strong> or <strong>VIBRANT COLOR</strong>. In the list view, the Grace Color and Vibrant Color lines also have an "Open the colour chart" button.',
 h_read='How to read the chart',
 read=['<strong>Rows are levels.</strong> The number on the left is the level, from the darkest to the lightest, followed by the special rows of the line.',
       '<strong>Columns are reflects.</strong> Each column groups the shades by the first number after the point: .0, .1, .2 and so on. In Grace Color the column also shows the name of the reflect, for example Natural, Ash or Golden.',
       '<strong>Each box is one product.</strong> You see the shade and the tube size. A box marked "sold out" cannot be chosen for now; "cart: 2" means that shade is already in your cart.',
       '<strong>The ★ marks your shades.</strong> It comes from your past orders: at a glance you see the shades you use and the ones you have never tried.'],
 read_after='Under the chart you find the number of shades of the line in the catalogue, the <strong>Specials</strong> (products of the line outside the grid) and the developer bottles of the line, by volume.',
 h_how='How to order, in 3 steps',
 how=['<strong>Tap a shade.</strong> Each tap adds one tube: the box turns dark and a red number shows how many tubes are in the order. The − button removes one.',
      '<strong>Check the developer.</strong> Under the chart, a box tells you how much developer the tubes in the order need, how much is already in the order and how many 1000 ml bottles are missing. With the + 10 vol, + 20 vol buttons and so on you add the volumes you use.',
      '<strong>Press ADD TO CART.</strong> The tubes chosen in the chart are in the order together with the products chosen in the list: nothing goes into the cart before that.'],
 h_dev='How the developer is calculated',
 dev='Quick Order multiplies the tubes of the order by the mixing ratio of the line, taken from the product protocols, with a different ratio for the shades whose protocol requires it, and subtracts the developer already in the order. It is an estimate for the tubes you are buying: if you already have bottles in the salon, you decide whether to add more. Ratios and volumes are explained line by line in the guides:',
 dev_links=[('gr', 'NIKA Grace Color: how to choose the shade, the Activator and the right amount'),
            ('vb', 'Code Zero Vibrant Color: how to read the chart, choose the shade and the Oxidizer volume')],
 h_when='When it helps',
 when=['<strong>Monthly colour restock:</strong> open the chart, look at your ★ shades and tap the ones running low.',
       '<strong>A new line or a new colourist:</strong> the whole range on one screen, in the order everyone knows from the printed chart.',
       '<strong>On your phone:</strong> the chart scrolls sideways and the level column stays in place.',
       '<strong>Together with the other ways to order:</strong> REPEAT LAST ORDER for the usual products, TYPE YOUR ORDER when the list is already in your head ("3 vibrant 7.0"), the chart when you want to see the shades.'],
 h_story='Stories from salons',
 story=('Stories: Giulia and the Numbers Behind Her Salon', 'how a salon owner worked out what her colour services cost and restocked Grace Color from the chart'),
 h_tools='The other tools in your PRO area',
 tools=[('qo', 'Quick Order', 'the whole catalogue on one page, with your last orders'),
        ('tyo', 'Type your order', 'write or paste the order like a message and Quick Order recognises the products'),
        ('fx', 'Colour formulator', 'from the starting hair to the desired colour, with mix, doses, protocol and the products to order'),
        ('kit', 'Kits that pay off', 'what each service kit earns you'),
        ('rs', 'Earn on retail', 'your margin on every product sold at the counter')],
 faq=[('Which lines have the colour chart?', 'Grace Color by NIKA and Vibrant Color by Code Zero. The other products stay in the Quick Order list.'),
      ('Does a tap put the tube in the cart?', 'No. It adds one tube to the order in Quick Order; the tubes go into the cart when you press ADD TO CART.'),
      ('What does the ★ mean?', 'You have already ordered that shade: it comes from your past orders.'),
      ('Is the developer added automatically?', 'No. Quick Order calculates how much you need and you choose the volumes with the + buttons, or skip them if you have enough in the salon.'),
      ('I do not see the COLOUR CHART button.', 'You need a verified PRO account and you must be logged in. The switch is at the top of Quick Order, on the homepage.')],
 cta1=('Do not have a PRO account yet? Registration is free and with no obligation to buy:', 'Activate your PRO account'),
 cta2=('Already have an account?', 'Log in and open the colour chart'),
)
T['it'] = dict(
 title='Ordinare le tinte per il salone dalla cartella colori',
 handle='cartella-colori-ordinare-tinte-salone',
 meta_title='Ordinare le tinte dalla cartella colori | cliCHair PRO',
 meta_desc="Nell'Ordine rapido Grace Color e Vibrant Color hanno la cartella colori: tocchi una nuance e aggiungi un tubo, ★ per le tue nuance, ossidante calcolato.",
 summary="Nell'Ordine rapido Grace Color e Vibrant Color sono disposte come in una cartella colori: tocchi una nuance per aggiungere un tubo e vedi quanto ossidante serve.",
 alt="Ordine rapido di cliCHair, cartella colori Vibrant Color: toni da 6 a 8 per riflesso, tre nuance scelte con il numero dei tubi, stelle sulle nuance già ordinate e il riquadro dell'ossidante sotto",
 caption="La cartella Vibrant Color nell'Ordine rapido, con un ordine di esempio: stelle sulle nuance già ordinate, tre nuance scelte e il riquadro dell'ossidante. Quando accedi vedi le tue stelle e i tuoi prezzi.",
 caption2='In Grace Color le colonne mostrano anche il nome del riflesso, e i tubi da 60 ml e da 100 ml sono riquadri separati. Sugli schermi più piccoli la cartella scorre di lato.',
 intro=["Chi fa il colore ragiona per toni e riflessi, non per elenchi in ordine alfabetico. Per questo nell'<strong>Ordine rapido</strong> Grace Color di NIKA e Vibrant Color di Code Zero hanno anche la <strong>cartella colori</strong>: le nuance sono disposte come sulla cartella stampata, una riga per tono e una colonna per riflesso. Tocchi una nuance e un tubo va nell'ordine.",
        "La ★ indica le nuance che hai già ordinato e, sotto la cartella, l'Ordine rapido ti dice quanto ossidante serve per i tubi, prima di andare al carrello."],
 h_where='Dove la trovi',
 where="Accedi con il tuo account PRO: nella homepage trovi l'<strong>Ordine rapido</strong>. In alto, il selettore <strong>LISTA</strong> e <strong>CARTELLA COLORI</strong> cambia la vista. Scegli CARTELLA COLORI, poi <strong>GRACE COLOR</strong> o <strong>VIBRANT COLOR</strong>. Nella vista a lista, le linee Grace Color e Vibrant Color hanno anche il pulsante \"Apri la cartella colori\".",
 h_read='Come si legge la cartella',
 read=["<strong>Le righe sono i toni.</strong> Il numero a sinistra è il tono, dal più scuro al più chiaro, seguito dalle righe speciali della linea.",
       "<strong>Le colonne sono i riflessi.</strong> Ogni colonna raggruppa le nuance per il primo numero dopo il punto: .0, .1, .2 e così via. In Grace Color la colonna mostra anche il nome del riflesso, per esempio Naturale, Cenere o Dorato.",
       "<strong>Ogni riquadro è un prodotto.</strong> Vedi la nuance e il formato del tubo. Un riquadro con \"esaurito\" per ora non si può scegliere; \"carrello: 2\" vuol dire che quella nuance è già nel tuo carrello.",
       "<strong>La ★ segna le tue nuance.</strong> Viene dai tuoi ordini passati: a colpo d'occhio vedi le nuance che usi e quelle che non hai mai provato."],
 read_after="Sotto la cartella trovi il numero di nuance della linea in catalogo, gli <strong>Speciali</strong> (i prodotti della linea fuori dalla griglia) e i flaconi di ossidante della linea, per volume.",
 h_how='Come ordinare, in 3 passi',
 how=["<strong>Tocca una nuance.</strong> Ogni tocco aggiunge un tubo: il riquadro diventa scuro e un numero rosso indica quanti tubi sono nell'ordine. Con il pulsante − ne togli uno.",
      "<strong>Controlla l'ossidante.</strong> Sotto la cartella, un riquadro ti dice quanto ossidante serve per i tubi dell'ordine, quanto ce n'è già nell'ordine e quanti flaconi da 1000 ml mancano. Con i pulsanti + 10 vol, + 20 vol e così via aggiungi i volumi che usi.",
      "<strong>Premi AGGIUNGI AL CARRELLO.</strong> I tubi scelti nella cartella sono nell'ordine insieme ai prodotti scelti nella lista: niente va nel carrello prima."],
 h_dev="Come si calcola l'ossidante",
 dev="L'Ordine rapido moltiplica i tubi dell'ordine per il rapporto di miscela della linea, preso dai protocolli dei prodotti, con un rapporto diverso per le nuance il cui protocollo lo richiede, e toglie l'ossidante già presente nell'ordine. È una stima per i tubi che stai comprando: se in salone hai già dei flaconi, decidi tu se aggiungerne. Rapporti e volumi sono spiegati linea per linea nelle guide:",
 dev_links=[('gr', "NIKA Grace Color: come scegliere la nuance, l'Activator e la dose giusta"),
            ('vb', "Code Zero Vibrant Color: come leggere la cartella, scegliere la nuance e il volume dell'Oxidizer")],
 h_when='Quando ti aiuta',
 when=["<strong>La scorta colore del mese:</strong> apri la cartella, guardi le nuance con la ★ e tocchi quelle che stanno finendo.",
       "<strong>Una linea nuova o una colorista nuova:</strong> tutta la gamma in una schermata, nell'ordine che tutti conoscono dalla cartella stampata.",
       "<strong>Dal telefono:</strong> la cartella scorre di lato e la colonna dei toni resta ferma.",
       "<strong>Insieme agli altri modi di ordinare:</strong> RIPETI ULTIMO ORDINE per i prodotti di sempre, SCRIVI L'ORDINE quando la lista ce l'hai già in testa (\"3 vibrant 7.0\"), la cartella quando vuoi vedere le nuance."],
 h_story='Storie dai saloni',
 story=('Stories: Giulia e i conti del suo salone', 'come una titolare ha scoperto quanto le costano i servizi colore e ha rifatto la scorta di Grace Color dalla cartella'),
 h_tools='Gli altri strumenti della tua area PRO',
 tools=[('qo', 'Ordine rapido', 'tutto il catalogo in una pagina, con i tuoi ultimi ordini'),
        ('tyo', "Scrivi l'ordine", "scrivi o incolla l'ordine come un messaggio e l'Ordine rapido riconosce i prodotti"),
        ('fx', 'Formulatore colore', 'dai capelli di partenza al colore desiderato, con miscela, dosi, protocollo e prodotti da ordinare'),
        ('kit', 'Kit che fanno guadagnare', 'quanto ti rende ogni kit servizio'),
        ('rs', 'Guadagna con la rivendita', 'il tuo margine su ogni prodotto venduto al banco')],
 faq=[('Quali linee hanno la cartella colori?', "Grace Color di NIKA e Vibrant Color di Code Zero. Gli altri prodotti restano nella lista dell'Ordine rapido."),
      ('Un tocco mette il tubo nel carrello?', "No. Aggiunge un tubo all'ordine nell'Ordine rapido; i tubi vanno nel carrello quando premi AGGIUNGI AL CARRELLO."),
      ('Che cosa vuol dire la ★?', 'Hai già ordinato quella nuance: viene dai tuoi ordini passati.'),
      ("L'ossidante si aggiunge da solo?", "No. L'Ordine rapido calcola quanto ne serve e tu scegli i volumi con i pulsanti +, oppure non li aggiungi se in salone ne hai abbastanza."),
      ('Non vedo il pulsante CARTELLA COLORI.', "Serve un account PRO verificato e devi aver fatto l'accesso. Il selettore è in alto nell'Ordine rapido, nella homepage.")],
 cta1=('Non hai ancora un account PRO? La registrazione è gratuita e senza obbligo di acquisto:', 'Attiva il tuo account PRO'),
 cta2=('Hai già un account?', 'Accedi e apri la cartella colori'),
)
T['de'] = dict(
 title='Haarfarbe für den Salon über die Farbkarte bestellen',
 handle='farbkarte-haarfarbe-bestellen-salon',
 meta_title='Haarfarbe über die Farbkarte bestellen | cliCHair PRO',
 meta_desc='In der Schnellbestellung haben Grace Color und Vibrant Color eine Farbkarte: Nuance antippen, Tube hinzufügen, ★ für Ihre Nuancen, Oxidant berechnet.',
 summary='In der Schnellbestellung sind Grace Color und Vibrant Color wie auf einer Farbkarte angeordnet: Nuance antippen, Tube hinzufügen und sehen, wie viel Oxidant nötig ist.',
 alt='cliCHair Schnellbestellung, Farbkarte Vibrant Color: Tonhöhen 6 bis 8 nach Reflex, drei gewählte Nuancen mit der Anzahl Tuben, Sterne auf den bereits bestellten Nuancen und darunter das Feld zum Oxidant',
 caption='Die Farbkarte Vibrant Color in der Schnellbestellung, mit einer Beispielbestellung: Sterne auf bereits bestellten Nuancen, drei gewählte Nuancen und das Feld zum Oxidant. Nach dem Anmelden sehen Sie Ihre eigenen Sterne und Ihre Preise.',
 caption2='Bei Grace Color zeigen die Spalten auch den Namen des Reflexes, und Tuben zu 60 ml und 100 ml sind getrennte Felder. Auf kleineren Bildschirmen lässt sich die Farbkarte seitlich verschieben.',
 intro=['Coloristen denken in Tonhöhen und Reflexen, nicht in alphabetischen Listen. Deshalb haben Grace Color von NIKA und Vibrant Color von Code Zero in der <strong>Schnellbestellung</strong> auch eine <strong>Farbkarte</strong>: Die Nuancen sind wie auf der gedruckten Farbkarte angeordnet, eine Zeile pro Tonhöhe und eine Spalte pro Reflex. Sie tippen auf eine Nuance, und eine Tube kommt in die Bestellung.',
        'Der ★ zeigt die Nuancen, die Sie bereits bestellt haben, und unter der Farbkarte sagt Ihnen die Schnellbestellung, wie viel Oxidant die Tuben brauchen, bevor Sie zum Warenkorb gehen.'],
 h_where='Wo Sie sie finden',
 where='Melden Sie sich mit Ihrem PRO-Konto an: Auf der Startseite finden Sie die <strong>Schnellbestellung</strong>. Oben wechselt der Schalter <strong>LISTE</strong> und <strong>FARBKARTE</strong> die Ansicht. Wählen Sie FARBKARTE, dann <strong>GRACE COLOR</strong> oder <strong>VIBRANT COLOR</strong>. In der Listenansicht haben die Linien Grace Color und Vibrant Color zusätzlich die Schaltfläche «Farbkarte öffnen».',
 h_read='So lesen Sie die Farbkarte',
 read=['<strong>Die Zeilen sind die Tonhöhen.</strong> Die Zahl links ist die Tonhöhe, von der dunkelsten zur hellsten, gefolgt von den Spezialzeilen der Linie.',
       '<strong>Die Spalten sind die Reflexe.</strong> Jede Spalte fasst die Nuancen nach der ersten Zahl nach dem Punkt zusammen: .0, .1, .2 und so weiter. Bei Grace Color zeigt die Spalte auch den Namen des Reflexes, zum Beispiel Natur, Asch oder Gold.',
       '<strong>Jedes Feld ist ein Produkt.</strong> Sie sehen die Nuance und die Tubengrösse. Ein Feld mit «ausverkauft» kann vorerst nicht gewählt werden; «Warenkorb: 2» bedeutet, dass diese Nuance schon in Ihrem Warenkorb liegt.',
       '<strong>Der ★ markiert Ihre Nuancen.</strong> Er stammt aus Ihren bisherigen Bestellungen: Auf einen Blick sehen Sie die Nuancen, die Sie verwenden, und jene, die Sie noch nie ausprobiert haben.'],
 read_after='Unter der Farbkarte finden Sie die Anzahl Nuancen der Linie im Katalog, die <strong>Spezial</strong>-Produkte (Produkte der Linie ausserhalb des Rasters) und die Oxidant-Flaschen der Linie, nach Volumen.',
 h_how='So bestellen Sie, in 3 Schritten',
 how=['<strong>Tippen Sie auf eine Nuance.</strong> Jedes Antippen fügt eine Tube hinzu: Das Feld wird dunkel, und eine rote Zahl zeigt, wie viele Tuben in der Bestellung sind. Mit der Schaltfläche − entfernen Sie eine.',
      '<strong>Prüfen Sie den Oxidant.</strong> Unter der Farbkarte zeigt ein Feld, wie viel Oxidant die Tuben der Bestellung brauchen, wie viel schon in der Bestellung ist und wie viele Flaschen zu 1000 ml fehlen. Mit den Schaltflächen + 10 vol, + 20 vol und so weiter fügen Sie die Volumen hinzu, die Sie verwenden.',
      '<strong>Tippen Sie auf IN DEN WARENKORB.</strong> Die in der Farbkarte gewählten Tuben sind zusammen mit den in der Liste gewählten Produkten in der Bestellung: Vorher kommt nichts in den Warenkorb.'],
 h_dev='So wird der Oxidant berechnet',
 dev='Die Schnellbestellung multipliziert die Tuben der Bestellung mit dem Mischverhältnis der Linie aus den Produktprotokollen, mit einem anderen Verhältnis für die Nuancen, deren Protokoll es verlangt, und zieht den Oxidant ab, der schon in der Bestellung ist. Es ist eine Schätzung für die Tuben, die Sie kaufen: Wenn Sie im Salon schon Flaschen haben, entscheiden Sie, ob Sie weitere hinzufügen. Mischverhältnisse und Volumen sind Linie für Linie in den Anleitungen erklärt:',
 dev_links=[('gr', 'NIKA Grace Color: die richtige Nuance, den Activator und die passende Menge wählen'),
            ('vb', 'Code Zero Vibrant Color: die Farbkarte lesen, die Nuance und das Oxidizer-Volumen wählen')],
 h_when='Wann sie hilft',
 when=['<strong>Der monatliche Farbvorrat:</strong> Öffnen Sie die Farbkarte, schauen Sie auf Ihre ★-Nuancen und tippen Sie jene an, die zur Neige gehen.',
       '<strong>Eine neue Linie oder eine neue Coloristin:</strong> das ganze Sortiment auf einem Bildschirm, in der Reihenfolge, die alle von der gedruckten Farbkarte kennen.',
       '<strong>Auf dem Handy:</strong> Die Farbkarte lässt sich seitlich verschieben, und die Spalte mit den Tonhöhen bleibt stehen.',
       '<strong>Zusammen mit den anderen Bestellwegen:</strong> LETZTE BESTELLUNG WIEDERHOLEN für die üblichen Produkte, BESTELLUNG SCHREIBEN, wenn Sie die Liste schon im Kopf haben («3 vibrant 7.0»), die Farbkarte, wenn Sie die Nuancen sehen möchten.'],
 h_story='Geschichten aus Salons',
 story=('Stories: Giulia und die Zahlen ihres Salons', 'wie eine Salonbesitzerin herausfand, was sie ihre Farbbehandlungen kosten, und Grace Color über die Farbkarte nachbestellte'),
 h_tools='Die anderen Werkzeuge in Ihrem PRO-Bereich',
 tools=[('qo', 'Schnellbestellung', 'das ganze Sortiment auf einer Seite, mit Ihren letzten Bestellungen'),
        ('tyo', 'Bestellung schreiben', 'schreiben oder fügen Sie die Bestellung wie eine Nachricht ein, und die Schnellbestellung erkennt die Produkte'),
        ('fx', 'Rezepturfinder Farbe', 'vom Ausgangshaar zur gewünschten Farbe, mit Mischung, Dosierung, Ablauf und den Produkten zum Bestellen'),
        ('kit', 'Kits, die sich rechnen', 'was Ihnen jedes Behandlungskit einbringt'),
        ('rs', 'Verdienen Sie am Weiterverkauf', 'Ihre Marge auf jedem Produkt, das Sie im Salon verkaufen')],
 faq=[('Welche Linien haben die Farbkarte?', 'Grace Color von NIKA und Vibrant Color von Code Zero. Die anderen Produkte bleiben in der Liste der Schnellbestellung.'),
      ('Legt ein Antippen die Tube in den Warenkorb?', 'Nein. Es fügt der Bestellung in der Schnellbestellung eine Tube hinzu; die Tuben kommen in den Warenkorb, wenn Sie auf IN DEN WARENKORB tippen.'),
      ('Was bedeutet der ★?', 'Sie haben diese Nuance schon bestellt: Er stammt aus Ihren bisherigen Bestellungen.'),
      ('Wird der Oxidant automatisch hinzugefügt?', 'Nein. Die Schnellbestellung berechnet, wie viel Sie brauchen, und Sie wählen die Volumen mit den Schaltflächen +, oder lassen sie weg, wenn Sie im Salon genug haben.'),
      ('Ich sehe die Schaltfläche FARBKARTE nicht.', 'Sie brauchen ein verifiziertes PRO-Konto und müssen angemeldet sein. Der Schalter ist oben in der Schnellbestellung, auf der Startseite.')],
 cta1=('Noch kein PRO-Konto? Die Registrierung ist kostenlos und ohne Kaufverpflichtung:', 'Aktivieren Sie Ihr PRO-Konto'),
 cta2=('Sie haben schon ein Konto?', 'Anmelden und die Farbkarte öffnen'),
)
T['fr'] = dict(
 title='Commander la coloration du salon depuis le nuancier',
 handle='nuancier-commander-coloration-salon',
 meta_title='Commander la coloration depuis le nuancier | cliCHair PRO',
 meta_desc='Dans la Commande rapide, Grace Color et Vibrant Color ont un nuancier~: touchez une nuance pour ajouter un tube, ★ pour vos nuances, oxydant calculé.',
 summary="Dans la Commande rapide, Grace Color et Vibrant Color sont présentées comme un nuancier~: touchez une nuance pour ajouter un tube et voyez la quantité d'oxydant.",
 alt="Commande rapide de cliCHair, nuancier Vibrant Color : hauteurs de ton 6 à 8 par reflet, trois nuances choisies avec le nombre de tubes, étoiles sur les nuances déjà commandées et l'encadré de l'oxydant en dessous",
 caption="Le nuancier Vibrant Color dans la Commande rapide, avec une commande d'exemple~: étoiles sur les nuances déjà commandées, trois nuances choisies et l'encadré de l'oxydant. Une fois connecté, vous voyez vos étoiles et vos prix.",
 caption2='Pour Grace Color, les colonnes affichent aussi le nom du reflet, et les tubes de 60 ml et de 100 ml sont des cases séparées. Sur les petits écrans, le nuancier défile sur le côté.',
 intro=["Un coloriste pense en hauteurs de ton et en reflets, pas en listes alphabétiques. C'est pourquoi, dans la <strong>Commande rapide</strong>, Grace Color de NIKA et Vibrant Color de Code Zero ont aussi un <strong>nuancier</strong>~: les nuances sont disposées comme sur le nuancier imprimé, une ligne par hauteur de ton et une colonne par reflet. Vous touchez une nuance et un tube entre dans la commande.",
        "L'étoile ★ indique les nuances que vous avez déjà commandées et, sous le nuancier, la Commande rapide vous dit combien d'oxydant il faut pour les tubes, avant de passer au panier."],
 h_where='Où le trouver',
 where="Connectez-vous avec votre compte PRO~: sur la page d'accueil, vous trouvez la <strong>Commande rapide</strong>. En haut, le sélecteur <strong>LISTE</strong> et <strong>NUANCIER</strong> change l'affichage. Choisissez NUANCIER, puis <strong>GRACE COLOR</strong> ou <strong>VIBRANT COLOR</strong>. Dans l'affichage en liste, les gammes Grace Color et Vibrant Color ont aussi le bouton «~Ouvrir le nuancier~».",
 h_read='Comment lire le nuancier',
 read=["<strong>Les lignes sont les hauteurs de ton.</strong> Le chiffre à gauche est la hauteur de ton, de la plus foncée à la plus claire, suivie des lignes spéciales de la gamme.",
       "<strong>Les colonnes sont les reflets.</strong> Chaque colonne regroupe les nuances selon le premier chiffre après le point~: .0, .1, .2 et ainsi de suite. Pour Grace Color, la colonne affiche aussi le nom du reflet, par exemple Naturel, Cendré ou Doré.",
       "<strong>Chaque case est un produit.</strong> Vous voyez la nuance et la taille du tube. Une case marquée «~épuisé~» ne peut pas être choisie pour le moment~; «~panier~: 2~» signifie que cette nuance est déjà dans votre panier.",
       "<strong>L'étoile ★ marque vos nuances.</strong> Elle vient de vos commandes passées~: d'un coup d'œil, vous voyez les nuances que vous utilisez et celles que vous n'avez jamais essayées."],
 read_after="Sous le nuancier, vous trouvez le nombre de nuances de la gamme au catalogue, les <strong>Spéciales</strong> (les produits de la gamme hors de la grille) et les flacons d'oxydant de la gamme, par volume.",
 h_how='Commander, en 3 étapes',
 how=["<strong>Touchez une nuance.</strong> Chaque pression ajoute un tube~: la case devient foncée et un chiffre rouge indique combien de tubes sont dans la commande. Le bouton − en retire un.",
      "<strong>Vérifiez l'oxydant.</strong> Sous le nuancier, un encadré vous indique combien d'oxydant il faut pour les tubes de la commande, combien il y en a déjà dans la commande et combien de flacons de 1000 ml manquent. Avec les boutons + 10 vol, + 20 vol et ainsi de suite, vous ajoutez les volumes que vous utilisez.",
      "<strong>Appuyez sur AJOUTER AU PANIER.</strong> Les tubes choisis dans le nuancier sont dans la commande avec les produits choisis dans la liste~: rien n'entre dans le panier avant."],
 h_dev="Comment l'oxydant est calculé",
 dev="La Commande rapide multiplie les tubes de la commande par le rapport de mélange de la gamme, tiré des protocoles des produits, avec un rapport différent pour les nuances dont le protocole l'exige, puis soustrait l'oxydant déjà présent dans la commande. C'est une estimation pour les tubes que vous achetez~: si vous avez déjà des flacons au salon, c'est vous qui décidez d'en ajouter ou non. Les rapports et les volumes sont expliqués gamme par gamme dans les guides~:",
 dev_links=[('gr', "NIKA Grace Color~: choisir la nuance, l'Activator et la bonne quantité"),
            ('vb', "Code Zero Vibrant Color~: lire le nuancier, choisir la nuance et le volume d'Oxidizer")],
 h_when='Quand il vous aide',
 when=["<strong>Le stock de coloration du mois~:</strong> ouvrez le nuancier, regardez vos nuances avec l'étoile ★ et touchez celles qui s'épuisent.",
       "<strong>Une nouvelle gamme ou une nouvelle coloriste~:</strong> toute la gamme sur un seul écran, dans l'ordre que tout le monde connaît grâce au nuancier imprimé.",
       "<strong>Sur le téléphone~:</strong> le nuancier défile sur le côté et la colonne des hauteurs de ton reste en place.",
       "<strong>Avec les autres façons de commander~:</strong> RÉPÉTER LA DERNIÈRE COMMANDE pour les produits habituels, ÉCRIRE LA COMMANDE quand vous avez déjà la liste en tête («~3 vibrant 7.0~»), le nuancier quand vous voulez voir les nuances."],
 h_story='Histoires de salons',
 story=('Stories~: Giulia et les chiffres de son salon', "comment une propriétaire de salon a découvert ce que lui coûtent ses prestations couleur et a refait son stock de Grace Color depuis le nuancier"),
 h_tools='Les autres outils de votre espace PRO',
 tools=[('qo', 'Commande rapide', 'tout le catalogue sur une page, avec vos dernières commandes'),
        ('tyo', 'Écrire la commande', 'écrivez ou collez la commande comme un message et la Commande rapide reconnaît les produits'),
        ('fx', 'Formulateur couleur', 'des cheveux de départ à la couleur souhaitée, avec mélange, doses, protocole et produits à commander'),
        ('kit', 'Des kits qui rapportent', 'ce que vous rapporte chaque kit de prestation'),
        ('rs', 'Gagnez sur la revente', 'votre marge sur chaque produit vendu au comptoir')],
 faq=[('Quelles gammes ont le nuancier~?', 'Grace Color de NIKA et Vibrant Color de Code Zero. Les autres produits restent dans la liste de la Commande rapide.'),
      ('Une pression met-elle le tube dans le panier~?', 'Non. Elle ajoute un tube à la commande dans la Commande rapide~; les tubes entrent dans le panier quand vous appuyez sur AJOUTER AU PANIER.'),
      ("Que signifie l'étoile ★~?", 'Vous avez déjà commandé cette nuance~: elle vient de vos commandes passées.'),
      ("L'oxydant est-il ajouté automatiquement~?", "Non. La Commande rapide calcule la quantité nécessaire et vous choisissez les volumes avec les boutons +, ou vous ne les ajoutez pas si vous en avez assez au salon."),
      ('Je ne vois pas le bouton NUANCIER.', "Il faut un compte PRO vérifié et être connecté. Le sélecteur se trouve en haut de la Commande rapide, sur la page d'accueil.")],
 cta1=("Vous n'avez pas encore de compte PRO~? L'inscription est gratuite et sans obligation d'achat~:", 'Activez votre compte PRO'),
 cta2=('Vous avez déjà un compte~?', 'Connectez-vous et ouvrez le nuancier'),
)

def ent(s):  # accenti come entità HTML nel body (tranne simboli grafici)
    out = []
    for ch in s:
        o = ord(ch)
        if o < 128: out.append(ch)
        elif ch == ' ': out.append('&nbsp;')
        elif o in codepoint2name: out.append('&%s;' % codepoint2name[o])
        else: out.append(ch)  # ★ − ’ restano carattere
    return ''.join(out)

ALTS = json.load(open('alts.json'))
def img(fam, l, hgt):
    return (f'<p><img src="https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2611301640_clichair-colour-chart-{fam}-{l}.webp" '
            f'alt="{html.escape(ALTS[fam][l], quote=True)}" width="2200" height="{hgt}" loading="lazy"></p>')

def body(l):
    t = T[l]
    nb = lambda s: s.replace('~', ' ')
    p = lambda s: f'<p>{nb(s)}</p>'
    h = ''.join(p(x) for x in t['intro'])
    h += img('vibrant', l, 2498) + f'<p><em>{nb(t["caption"])}</em></p>\n'
    h += f'<h2>{t["h_where"]}</h2>' + p(t['where'])
    h += f'<h2>{t["h_read"]}</h2><ol>' + ''.join(f'<li>{nb(x)}</li>' for x in t['read']) + '</ol>' + p(t['read_after']) + img('grace', l, 2092) + f'<p><em>{nb(t["caption2"])}</em></p>\n'
    h += f'<h2>{t["h_how"]}</h2><ol>' + ''.join(f'<li>{nb(x)}</li>' for x in t['how']) + '</ol>'
    h += f'<h2>{t["h_dev"]}</h2>' + p(t['dev']) + '<ul>' + ''.join(f'<li><a href="{news(k, l)}"><strong>{nb(x)}</strong></a></li>' for k, x in t['dev_links']) + '</ul>'
    h += f'<h2>{t["h_when"]}</h2><ul>' + ''.join(f'<li>{nb(x)}</li>' for x in t['when']) + '</ul>'
    h += f'<h2>{t["h_story"]}</h2><ul><li><a href="{story(l)}"><strong>{nb(t["story"][0])}</strong></a>: {nb(t["story"][1])}</li></ul>'.replace('</a>: ', '</a>' + ('&nbsp;: ' if l == 'fr' else ': '))
    h += f'<h2>{t["h_tools"]}</h2><ul>' + ''.join(f'<li><a href="{news(k, l)}"><strong>{a}</strong></a>{"&nbsp;: " if l == "fr" else ": "}{nb(b)}</li>' for k, a, b in t['tools']) + '</ul>'
    h += '<h2>FAQ</h2>' + ''.join(f'<p><strong>{nb(q)}</strong> {nb(a)}</p>' for q, a in t['faq'])
    h += f'\n<p>{nb(t["cta1"][0])} <a href="{PFX[l]}/pages/professionals" title="cliCHair PRO"><strong>{t["cta1"][1]}</strong></a></p>'
    h += f'\n<p>{nb(t["cta2"][0])} <a href="{PFX[l]}/pages/pro-login" title="cliCHair PRO login"><strong>{t["cta2"][1]}</strong></a></p>'
    h = ent(h)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": nb(q), "acceptedAnswer": {"@type": "Answer", "text": nb(a)}} for q, a in t['faq']]}
    h += '\n<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>'
    return h

def check(l, d):
    errs = []
    allt = json.dumps(T[l], ensure_ascii=False)
    if '—' in allt or '–' in allt: errs.append('trattino lungo')
    if l == 'de' and 'ß' in allt: errs.append('ß')
    if l == 'fr':
        for m in re.finditer(r'[^\s~ >]([:;?!])(\s|$|<)', d['body_plain']):
            ctx = d['body_plain'][max(0, m.start() - 20):m.end() + 5]
            if 'http' not in ctx and '.0' not in ctx: errs.append('FR spazio prima di ' + m.group(1) + ' :: ' + ctx)
    if len(T[l]['meta_title']) > 62: errs.append('meta_title %d' % len(T[l]['meta_title']))
    if len(T[l]['meta_desc']) > 160: errs.append('meta_desc %d' % len(T[l]['meta_desc']))
    if len(T[l]['summary']) > 170: errs.append('summary %d' % len(T[l]['summary']))
    return errs

os.makedirs('out', exist_ok=True)
for l in L:
    t = T[l]; nbt = lambda s: s.replace('~', ' ')
    b = body(l)
    plain = re.sub(r'<script.*?</script>', '', b, flags=re.S)
    d = dict(title=nbt(t['title']), handle=t['handle'], meta_title=nbt(t['meta_title']), meta_desc=nbt(t['meta_desc']),
             summary='<p>' + ent(nbt(t['summary'])) + '</p>', body=b, body_plain=html.unescape(re.sub(r'<[^>]+>', ' ', plain)))
    e = check(l, d)
    words = len(d['body_plain'].split())
    json.dump(d, open(f'out/{l}.json', 'w'), ensure_ascii=False)
    print(l, 'body', len(b), 'parole', words, 'title', len(d['title']), 'mt', len(d['meta_title']), 'md', len(d['meta_desc']), 'sum', len(t['summary']), e)
    open(f'out/{l}.html', 'w').write(f'<!doctype html><meta charset=utf-8><body style="font-family:Inter,sans-serif;max-width:760px;margin:20px auto;color:#333">{b}</body>')
