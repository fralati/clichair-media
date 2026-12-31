# Generatore articolo News "15 domande in homepage" (giro automatico del 31.12.2026, formato 4 Piattaforma,
# precedenza al rilascio v3 r4.5.1.02 del 29.12.2026: homepage nuova con le domande che aprono clichAIr).
# Fatti: homepage live letta da Shopify il 31.12.2026 (templates/index.json, sezioni HOME: DOMANDE v2.2 e HOME: MARCHI v2.1),
# 15 schede attive "Domanda home" (metaoggetti, testi esatti nelle 4 lingue), risposte approvate da Francesco il 29.12.2026
# (claude/clichair-domande-home-registro.md) e schede prodotto. Nessun protocollo, dose, rapporto, tempo di posa, volume, INCI,
# prezzo o percentuale. "~" = spazio non separabile (FR).
# Uso: python3 tools/news_home_questions_article_gen.py <cartella_out>
import json, os, re, sys, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_brand_pages_article_gen import ent, check, NB

IMG = "https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2612310840_clichair-news-home-questions-passi.webp"
IMG_W, IMG_H = 1520, 1240
ART = {
    "cl": {"en": "clichair-ai-consultant", "it": "clichair-consulente-ai", "de": "clichair-ai-berater", "fr": "clichair-conseiller-ai"},
    "rg": {"en": "which-hair-care-range-fits-your-hair", "it": "quale-linea-scegliere-per-i-tuoi-capelli", "de": "welche-haarpflege-passt-zu-mir", "fr": "quel-soin-choisir-pour-vos-cheveux"},
    "gg": {"en": "grace-color-guide-shades-activators", "it": "grace-color-guida-nuance-activator", "de": "grace-color-anleitung-nuancen-activator", "fr": "grace-color-guide-nuances-activator"},
    "dh": {"en": "dhl-express-delivery-change-date-address", "it": "spedizione-dhl-express-cambiare-data-indirizzo", "de": "dhl-express-zustellung-datum-adresse-aendern", "fr": "livraison-dhl-express-changer-date-adresse"},
}
PR = {"fbs": ("nika-frozen-blonde-shampoo-250", "Nika Frozen Blonde Shampoo"), "fss": ("nika-fairy-silk-shampoo-250", "Nika Fairy Silk Shampoo"),
      "ext": ("extender", "Extender Frizz Free"), "ars": ("nika-age-restore-shampoo-250", "Nika Age Restore Shampoo"),
      "hya": ("nika-hyalu", "Hyalu"), "pks": ("pure-keratin-shampoo-250", "Pure Keratin Shampoo")}
PG = {"p_fb": ("nika-frozen-blonde", "Frozen Blonde"), "p_fs": ("nika-fairy-silk", "Fairy Silk"), "p_ar": ("nika-age-restore", "Age Restore"),
      "p_kp": ("nika-k-perfection", "K-Perfection"), "p_gc": ("nika-grace-color", "NIKA Grace Color"), "p_vc": ("code-zero-vibrant-color", "Code Zero Vibrant Color")}

T = {}
T["en"] = dict(
    pre="", handle="online-hair-advice-questions-clichair",
    title="Online hair advice: 15 questions, answered in one tap",
    summary="On the new cliCHair homepage you tap a hair question and clichAIr answers in the chat: yellow tones, frizz, colour, delivery. Free, in 4 languages.",
    meta_title="Online hair advice: ask clichAIr for free",
    meta_desc="Yellow tones, frizz, dull hair, ammonia-free colour: tap a question on the cliCHair homepage and clichAIr, our AI, answers. The short answers are here.",
    img_alt="Four numbered steps: the homepage with questions among strands of hair, one question highlighted with the cursor on it, the chat with the question already sent and the answer, the conversation continuing with a new message.",
    intro="On the cliCHair homepage you can now get hair advice by tapping a ready-made question. The chat opens, your question is already sent and clichAIr, our AI consultant, answers straight away. It is free, for private customers and for salons, in English, Italian, German and French.",
    intro2="The new homepage has been online since 29 December 2026 with 15 questions that customers and hairdressers really ask. Below you find how it works and the short answers to eight of them.",
    h1="How do you ask a question on the homepage?",
    steps=[("Open the homepage.", "Just below the large image, the questions move slowly among strands of hair."),
           ("Tap the question that is yours.", "On a computer, a click does the same. The questions stop while the cursor is on one of them."),
           ("Read the answer in the chat.", "The question is already sent. The answer comes in the language of the site, with links to the products it names."),
           ("Carry on with your details.", "Say how your hair is, what you use today or, if you are a hairdresser, the starting base and the result you want. The more clichAIr knows, the more precise the advice.")],
    p1b="Would you rather have no movement? The small pause icon at the bottom right of the section stops it. If your device is set to reduce motion, the questions stand still from the start.",
    h2="Eight hair questions and their short answers",
    qa=[("How do I remove yellow tones?", "With violet, which helps neutralise yellow. At home, {fbs} is a toning shampoo for blonde, grey and white hair, to alternate with your usual shampoo. If the tone is more orange than yellow, blue is the right pigment, not violet. The whole range: {p_fb}."),
        ("Frizzy hair, what should I use?", "Start with two products: {fss}, which leaves hair soft and easy to comb, and {ext}, a leave-in cream for damp hair before styling, for less visible frizz. The whole range: {p_fs}."),
        ("Dull hair, what do you recommend?", "{ars} for washing, then {hya}, a leave-in spray that makes dry, dull hair easier to detangle, softer and shinier. If the hair is bleached and has turned yellow, start with the yellow tones instead. The whole range: {p_ar}."),
        ("Do you have keratin?", "Yes, and it helps to know that the word covers two different things. One is care for weakened hair: it is rinsed out and the hair keeps its shape. The other is smoothing, a salon service with a flat iron. For home there is {pks}, for hair weakened by colour, bleaching or frequent heat styling. The whole range: {p_kp}."),
        ("Do you have an ammonia-free colour?", "Yes: {p_gc}, a permanent colour for professional use that also covers grey hair. The natural shades, the ones ending in .0, are the reference for grey coverage. How to read the shades: {gg}."),
        ("Switching colour brand: what about my formulas?", "You do not throw them away. Write clichAIr the formula you use most: brand, shade, starting base and how much grey hair the client has. You receive a starting formula in Grace Color or {p_vc}, to test on a strand. Begin with one formula and keep everything else as it is."),
        ("I am a hairdresser, what are my prices?", "Net salon prices, which you see on the site after logging in with a verified PRO account. There is no minimum order and no contract. {pro}."),
        ("If I order today, when will it arrive?", "Orders placed by 12 noon, Monday to Friday, leave the same day with DHL Express. They usually arrive the next working day, but the exact day is up to DHL and we cannot guarantee it. You can change the day or address yourself: {dh}.")],
    gg_txt="the Grace Color guide", pro_txt="How the PRO account works", dh_txt="how to manage your DHL parcel",
    p2b="The other seven questions are about NIKA, wholesalers, what other salons say, lighteners, shade 7.0, grey coverage and nanoplastia. Tap them on the homepage to read the answer.",
    h3="What can clichAIr not do?",
    lim=[("It is not a person.", "clichAIr is an AI and says so openly. When a person is needed, for example for a problem with an order, it passes the request on to our team, which replies by email."),
         ("It does not make diagnoses.", "For a scalp problem that does not go away, or for hair loss, ask a doctor or a pharmacist."),
         ("It does not replace your hairdresser.", "Bleaching and smoothing are salon services. A converted colour formula is a starting point: the product page, the technical sheet and the strand test decide.")],
    p3="How it works and how professionals help it improve: {cl}.",
    cl_txt="clichAIr, the AI consultant that learns from professionals",
    h4="What else is new?",
    new=[("The brands on the homepage.", "Below the questions you find NIKA, Code Zero and Edelstein, plus the <strong>All brands</strong> button."),
         ("Free shipping bar for PRO customers too.", "In the cart it shows how much is missing to reach free shipping, now also when you are logged in with a PRO account.")],
    p4="Not sure which products suit you? {rg}. All changes to the platform are on the {up} page.",
    rg_txt="Which hair care range fits your hair", up_txt="Updates",
    box_t="Key facts",
    box=["What: ready-made hair questions on the cliCHair homepage that open the chat with clichAIr.",
         "Since: 29 December 2026.",
         "For whom: private customers and salons, free of charge, no registration.",
         "Languages: English, Italian, German, French.",
         "Who answers: clichAIr, the AI of cliCHair, an online platform for professional hair products in Switzerland."],
    h_faq="Frequently asked questions",
    faq=[("Can I ask something that is not on the list?", "Yes. Write your question in the clichAIr bar on the homepage or in the chat at the bottom of every page."),
         ("Does online hair advice with clichAIr cost anything?", "No. It is free for private customers and salons, and you do not have to buy anything."),
         ("Will the questions always be the same?", "No. We change them from time to time, depending on what customers and salons ask."),
         ("Can I also ask questions as a salon?", "Yes. Several questions are written for hairdressers: prices, lighteners, shades and formulas from other brands. In the chat, say that you are a hairdresser.")],
    end="Do you have a question about your hair right now? {home}.",
    home_txt="Open the homepage and tap it",
)

T["it"] = dict(
    pre="/it", handle="consulenza-capelli-online-domande",
    title="Consulenza capelli online: 15 domande, basta un tocco",
    summary="Nella nuova homepage di cliCHair tocchi una domanda sui capelli e clichAIr risponde in chat: giallo, crespo, colore, consegna. Gratis, in 4 lingue.",
    meta_title="Consulenza capelli online gratis: chiedi a clichAIr",
    meta_desc="Capelli gialli, crespi o spenti, tinta senza ammoniaca: tocchi una domanda nella homepage di cliCHair e la nostra AI risponde. Qui le risposte in breve.",
    img_alt="Quattro passi numerati: la homepage con le domande tra le ciocche di capelli, una domanda accesa con il cursore sopra, la chat con la domanda già inviata e la risposta, la conversazione che continua con un nuovo messaggio.",
    intro="Nella homepage di cliCHair ora puoi avere un consiglio sui capelli toccando una domanda già pronta. Si apre la chat, la domanda è già inviata e clichAIr, il nostro consulente AI, risponde subito. È gratis, per i privati e per i saloni, in italiano, tedesco, francese e inglese.",
    intro2="La nuova homepage è online dal 29 dicembre 2026 con 15 domande che clienti e parrucchieri fanno davvero. Qui sotto trovi come funziona e la risposta breve a otto di queste.",
    h1="Come si fa una domanda dalla homepage?",
    steps=[("Apri la homepage.", "Subito sotto l'immagine grande, le domande scorrono piano tra ciocche di capelli."),
           ("Tocca la domanda che fa per te.", "Al computer basta un clic. Quando il cursore è su una domanda, le domande si fermano."),
           ("Leggi la risposta in chat.", "La domanda è già inviata. La risposta arriva nella lingua del sito, con i link ai prodotti che nomina."),
           ("Continua con i tuoi dettagli.", "Racconta come sono i tuoi capelli, che cosa usi oggi oppure, se sei un parrucchiere, la base di partenza e il risultato che vuoi. Più clichAIr sa, più il consiglio è preciso.")],
    p1b="Preferisci che niente si muova? La piccola icona di pausa in basso a destra nella sezione ferma tutto. Se il tuo dispositivo è impostato per ridurre il movimento, le domande sono ferme già all'inizio.",
    h2="Otto domande sui capelli e la risposta in breve",
    qa=[("Come tolgo il giallo?", "Con il viola, che aiuta a neutralizzare il giallo. A casa, {fbs} è uno shampoo tonalizzante per capelli biondi, grigi e bianchi, da alternare al tuo shampoo abituale. Se il riflesso è più arancio che giallo, serve il blu, non il viola. Tutta la linea: {p_fb}."),
        ("Capelli crespi, cosa uso?", "Parti da due prodotti: {fss}, che lascia i capelli morbidi e facili da pettinare, e {ext}, una crema senza risciacquo per i capelli umidi prima della piega, per un crespo meno visibile. Tutta la linea: {p_fs}."),
        ("Capelli spenti, cosa mi consigliate?", "{ars} per il lavaggio, poi {hya}, uno spray senza risciacquo che rende i capelli secchi e spenti più facili da districare, più morbidi e più lucidi. Se i capelli sono decolorati e ingialliti, parti invece dal giallo. Tutta la linea: {p_ar}."),
        ("Avete la cheratina?", "Sì, ed è utile sapere che la parola indica due cose diverse. Una è la cura per i capelli indeboliti: si risciacqua e il capello tiene la sua forma. L'altra è la lisciatura, un servizio di salone con la piastra. Per casa c'è {pks}, per capelli indeboliti da colore, decolorazione o calore frequente. Tutta la linea: {p_kp}."),
        ("Avete un colore senza ammoniaca?", "Sì: {p_gc}, un colore permanente per uso professionale che copre anche i capelli bianchi. Le nuance naturali, quelle che finiscono in .0, sono il riferimento per la copertura dei bianchi. Come leggere le nuance: {gg}."),
        ("Cambio marca di colore: e le mie ricette?", "Non le butti. Scrivi a clichAIr la ricetta che usi di più: marca, nuance, base di partenza e quanti capelli bianchi ha la cliente. Ricevi una formula di partenza in Grace Color o {p_vc}, da provare su una ciocca. Comincia da una ricetta sola e tieni il resto com'è."),
        ("Sono un parrucchiere, che prezzi ho?", "Prezzi netti da salone, che vedi sul sito dopo l'accesso con un account PRO verificato. Nessun ordine minimo e nessun contratto. {pro}."),
        ("Se ordino oggi, quando arriva?", "Gli ordini fatti entro le 12, da lunedì a venerdì, partono in giornata con DHL Express. Di solito arrivano il giorno lavorativo dopo, ma il giorno esatto lo decide DHL e non possiamo garantirlo. Giorno e indirizzo li cambi da solo: {dh}.")],
    gg_txt="la guida Grace Color", pro_txt="Come funziona l'account PRO", dh_txt="come gestire il tuo pacco DHL",
    p2b="Le altre sette domande riguardano NIKA, il grossista, che cosa dicono gli altri saloni, i decoloranti, il 7.0, la copertura dei bianchi e la nanoplastia. Toccale nella homepage per leggere la risposta.",
    h3="Che cosa non può fare clichAIr?",
    lim=[("Non è una persona.", "clichAIr è un'AI e lo dice apertamente. Quando serve una persona, per esempio per un problema con un ordine, passa la richiesta al nostro team, che risponde via email."),
         ("Non fa diagnosi.", "Per un problema della cute che non passa, o per la caduta dei capelli, chiedi a un medico o in farmacia."),
         ("Non sostituisce il tuo parrucchiere.", "Decolorazione e lisciatura sono servizi di salone. Una ricetta colore convertita è un punto di partenza: decidono la scheda del prodotto, la scheda tecnica e la prova su una ciocca.")],
    p3="Come funziona e come i professionisti lo aiutano a migliorare: {cl}.",
    cl_txt="clichAIr, il consulente AI che impara dai professionisti",
    h4="Che cos'altro c'è di nuovo?",
    new=[("I marchi in homepage.", "Sotto le domande trovi NIKA, Code Zero ed Edelstein, e il pulsante <strong>Tutti i marchi</strong>."),
         ("Barra della spedizione gratuita anche per i clienti PRO.", "Nel carrello mostra quanto manca alla spedizione gratuita, ora anche quando hai fatto l'accesso con un account PRO.")],
    p4="Non sai quali prodotti fanno per te? {rg}. Tutte le novità della piattaforma sono nella pagina {up}.",
    rg_txt="Quale linea scegliere per i tuoi capelli", up_txt="Aggiornamenti",
    box_t="In breve",
    box=["Che cosa: domande sui capelli già pronte nella homepage di cliCHair, che aprono la chat con clichAIr.",
         "Da quando: 29 dicembre 2026.",
         "Per chi: privati e saloni, gratis e senza registrazione.",
         "Lingue: italiano, tedesco, francese, inglese.",
         "Chi risponde: clichAIr, l'AI di cliCHair, piattaforma online di prodotti professionali per capelli in Svizzera."],
    h_faq="Domande frequenti",
    faq=[("Posso chiedere qualcosa che non è nell'elenco?", "Sì. Scrivi la tua domanda nella barra clichAIr della homepage o nella chat in basso in ogni pagina."),
         ("La consulenza capelli online con clichAIr costa qualcosa?", "No. È gratis per privati e saloni, e non devi comprare niente."),
         ("Le domande saranno sempre le stesse?", "No. Le cambiamo ogni tanto, in base a quello che chiedono clienti e saloni."),
         ("Posso fare domande anche come salone?", "Sì. Diverse domande sono scritte per i parrucchieri: prezzi, decoloranti, nuance e ricette di altre marche. In chat, di' che sei un parrucchiere.")],
    end="Hai una domanda sui tuoi capelli proprio adesso? {home}.",
    home_txt="Apri la homepage e toccala",
)

T["de"] = dict(
    pre="/de", handle="haarberatung-online-fragen",
    title="Haarberatung online: 15 Fragen, ein Antippen genügt",
    summary="Auf der neuen Startseite von cliCHair tippen Sie eine Haarfrage an, clichAIr antwortet im Chat: Gelbstich, Frizz, Farbe, Lieferung. Kostenlos.",
    meta_title="Haarberatung online: kostenlos clichAIr fragen",
    meta_desc="Gelbstich, Frizz, glanzloses Haar, Farbe ohne Ammoniak: Frage auf der cliCHair-Startseite antippen, unsere AI antwortet. Hier die kurzen Antworten.",
    img_alt="Vier nummerierte Schritte: die Startseite mit Fragen zwischen Haarsträhnen, eine hervorgehobene Frage mit dem Mauszeiger, der Chat mit der bereits gesendeten Frage und der Antwort, das Gespräch geht mit einer neuen Nachricht weiter.",
    intro="Auf der Startseite von cliCHair erhalten Sie jetzt eine Haarberatung, indem Sie eine fertige Frage antippen. Der Chat öffnet sich, Ihre Frage ist bereits gesendet und clichAIr, unser AI-Berater, antwortet sofort. Das ist kostenlos, für Privatkunden und für Salons, auf Deutsch, Französisch, Italienisch und Englisch.",
    intro2="Die neue Startseite ist seit dem 29. Dezember 2026 online, mit 15 Fragen, die Kundinnen, Kunden und Coiffeure wirklich stellen. Hier lesen Sie, wie es funktioniert, und die kurze Antwort auf acht davon.",
    h1="Wie stellen Sie eine Frage auf der Startseite?",
    steps=[("Öffnen Sie die Startseite.", "Direkt unter dem grossen Bild bewegen sich die Fragen langsam zwischen Haarsträhnen."),
           ("Tippen Sie Ihre Frage an.", "Am Computer genügt ein Klick. Solange der Mauszeiger auf einer Frage liegt, stehen die Fragen still."),
           ("Lesen Sie die Antwort im Chat.", "Die Frage ist bereits gesendet. Die Antwort kommt in der Sprache der Website, mit Links zu den genannten Produkten."),
           ("Ergänzen Sie Ihre Angaben.", "Beschreiben Sie Ihr Haar, was Sie heute verwenden oder, wenn Sie Coiffeur sind, die Ausgangsbasis und das gewünschte Ergebnis. Je mehr clichAIr weiss, desto genauer ist der Rat.")],
    p1b="Sie möchten keine Bewegung? Das kleine Pause-Symbol unten rechts im Bereich hält sie an. Ist Ihr Gerät auf reduzierte Bewegung eingestellt, stehen die Fragen von Anfang an still.",
    h2="Acht Haarfragen und die kurzen Antworten",
    qa=[("Wie entferne ich den Gelbstich?", "Mit Violett, das hilft, Gelb zu neutralisieren. Für zu Hause ist {fbs} ein Silbershampoo für blondes, graues und weisses Haar, im Wechsel mit Ihrem gewohnten Shampoo. Ist der Ton eher orange als gelb, braucht es Blau, nicht Violett. Die ganze Linie: {p_fb}."),
        ("Frizz im Haar, was hilft?", "Beginnen Sie mit zwei Produkten: {fss}, das das Haar weich und leicht kämmbar macht, und {ext}, einer Creme ohne Ausspülen für das feuchte Haar vor dem Styling, für weniger sichtbaren Frizz. Die ganze Linie: {p_fs}."),
        ("Glanzloses Haar, was empfehlen Sie?", "{ars} zum Waschen, danach {hya}, ein Spray ohne Ausspülen, mit dem trockenes, glanzloses Haar leichter zu entwirren, weicher und glänzender wird. Ist das Haar blondiert und gelblich, beginnen Sie beim Gelbstich. Die ganze Linie: {p_ar}."),
        ("Haben Sie Keratin?", "Ja, und gut zu wissen: Das Wort steht für zwei verschiedene Dinge. Das eine ist Pflege für geschwächtes Haar: Sie wird ausgespült und das Haar behält seine Form. Das andere ist die Glättung, eine Dienstleistung im Salon mit dem Glätteisen. Für zu Hause gibt es {pks}, für Haar, das durch Farbe, Blondierung oder häufige Hitze geschwächt ist. Die ganze Linie: {p_kp}."),
        ("Haben Sie eine Farbe ohne Ammoniak?", "Ja: {p_gc}, eine permanente Farbe für den professionellen Gebrauch, die auch graues Haar deckt. Die Naturnuancen, die auf .0 enden, sind die Referenz für die Grauabdeckung. So lesen Sie die Nuancen: {gg}."),
        ("Farbmarke wechseln: und meine Rezepturen?", "Sie werfen sie nicht weg. Schreiben Sie clichAIr die Rezeptur, die Sie am häufigsten verwenden: Marke, Nuance, Ausgangsbasis und wie viel graues Haar die Kundin hat. Sie erhalten eine Ausgangsrezeptur mit Grace Color oder {p_vc}, die Sie an einer Strähne testen. Beginnen Sie mit einer einzigen Rezeptur und lassen Sie den Rest, wie er ist."),
        ("Ich bin Coiffeur, welche Preise habe ich?", "Netto-Salonpreise, die Sie nach der Anmeldung mit einem verifizierten PRO-Konto auf der Website sehen. Es gibt keine Mindestbestellung und keinen Vertrag. {pro}."),
        ("Heute bestellt, wann kommt es an?", "Bestellungen bis 12 Uhr, Montag bis Freitag, gehen am selben Tag mit DHL Express weg. Meist kommen sie am nächsten Arbeitstag an, den genauen Tag bestimmt aber DHL und wir können ihn nicht garantieren. Tag und Adresse ändern Sie selbst: {dh}.")],
    gg_txt="die Anleitung zu Grace Color", pro_txt="So funktioniert das PRO-Konto", dh_txt="so steuern Sie Ihr DHL-Paket",
    p2b="Die anderen sieben Fragen betreffen NIKA, den Grosshändler, was andere Salons sagen, Blondierungen, die 7.0, die Grauabdeckung und Nanoplastia. Tippen Sie sie auf der Startseite an, um die Antwort zu lesen.",
    h3="Was kann clichAIr nicht?",
    lim=[("Er ist kein Mensch.", "clichAIr ist eine AI und sagt das offen. Braucht es einen Menschen, zum Beispiel bei einem Problem mit einer Bestellung, leitet er die Anfrage an unser Team weiter, das per E-Mail antwortet."),
         ("Er stellt keine Diagnosen.", "Bei einem Problem der Kopfhaut, das nicht verschwindet, oder bei Haarausfall fragen Sie in einer Arztpraxis oder Apotheke nach."),
         ("Er ersetzt Ihren Coiffeur nicht.", "Blondieren und Glätten sind Dienstleistungen im Salon. Eine umgerechnete Farbrezeptur ist ein Ausgangspunkt: Es zählen die Produktseite, das technische Merkblatt und der Test an einer Strähne.")],
    p3="Wie er arbeitet und wie Profis ihn besser machen: {cl}.",
    cl_txt="clichAIr, der AI-Berater, der von Profis lernt",
    h4="Was ist sonst noch neu?",
    new=[("Die Marken auf der Startseite.", "Unter den Fragen finden Sie NIKA, Code Zero und Edelstein sowie die Schaltfläche <strong>Alle Marken</strong>."),
         ("Balken für den Gratisversand auch für PRO-Kunden.", "Im Warenkorb zeigt er, wie viel bis zum kostenlosen Versand fehlt, neu auch, wenn Sie mit einem PRO-Konto angemeldet sind.")],
    p4="Sie wissen nicht, welche Produkte zu Ihnen passen? {rg}. Alle Neuerungen der Plattform stehen auf der Seite {up}.",
    rg_txt="Welche Haarpflege zu Ihnen passt", up_txt="Neuigkeiten",
    box_t="Auf einen Blick",
    box=["Was: fertige Haarfragen auf der Startseite von cliCHair, die den Chat mit clichAIr öffnen.",
         "Seit wann: 29. Dezember 2026.",
         "Für wen: Privatkunden und Salons, kostenlos und ohne Registrierung.",
         "Sprachen: Deutsch, Französisch, Italienisch, Englisch.",
         "Wer antwortet: clichAIr, die AI von cliCHair, der Online-Plattform für professionelle Haarprodukte in der Schweiz."],
    h_faq="Häufige Fragen",
    faq=[("Kann ich etwas fragen, das nicht auf der Liste steht?", "Ja. Schreiben Sie Ihre Frage in die clichAIr-Leiste auf der Startseite oder in den Chat unten auf jeder Seite."),
         ("Kostet die Haarberatung online mit clichAIr etwas?", "Nein. Sie ist für Privatkunden und Salons kostenlos, und Sie müssen nichts kaufen."),
         ("Bleiben die Fragen immer gleich?", "Nein. Wir tauschen sie von Zeit zu Zeit aus, je nachdem, was Kundschaft und Salons fragen."),
         ("Kann ich auch als Salon Fragen stellen?", "Ja. Mehrere Fragen sind für Coiffeure geschrieben: Preise, Blondierungen, Nuancen und Rezepturen anderer Marken. Sagen Sie im Chat, dass Sie Coiffeur sind.")],
    end="Haben Sie gerade jetzt eine Frage zu Ihrem Haar? {home}.",
    home_txt="Öffnen Sie die Startseite und tippen Sie sie an",
)

T["fr"] = dict(
    pre="/fr", handle="conseil-cheveux-en-ligne-questions",
    title="Conseil cheveux en ligne~: 15 questions, un seul geste",
    summary="Sur la nouvelle page d'accueil de cliCHair, touchez une question et clichAIr répond dans le chat~: jaune, frisottis, couleur, livraison. Gratuit.",
    meta_title="Conseil cheveux en ligne gratuit~: demandez à clichAIr",
    meta_desc="Reflets jaunes, frisottis, cheveux ternes, couleur sans ammoniaque~: touchez une question sur cliCHair et notre AI répond. Ici, les réponses en bref.",
    img_alt="Quatre étapes numérotées~: la page d'accueil avec les questions entre des mèches de cheveux, une question mise en évidence avec le curseur, le chat avec la question déjà envoyée et la réponse, la conversation qui continue avec un nouveau message.",
    intro="Sur la page d'accueil de cliCHair, vous pouvez désormais obtenir un conseil pour vos cheveux en touchant une question toute prête. Le chat s'ouvre, votre question est déjà envoyée et clichAIr, notre conseiller AI, répond aussitôt. C'est gratuit, pour les particuliers et pour les salons, en français, allemand, italien et anglais.",
    intro2="La nouvelle page d'accueil est en ligne depuis le 29 décembre 2026, avec 15 questions que les clients et les coiffeurs posent vraiment. Voici comment cela fonctionne et la réponse courte à huit d'entre elles.",
    h1="Comment poser une question depuis la page d'accueil~?",
    steps=[("Ouvrez la page d'accueil.", "Juste sous la grande image, les questions défilent lentement entre des mèches de cheveux."),
           ("Touchez la question qui vous concerne.", "Sur ordinateur, un clic suffit. Quand le curseur est sur une question, le défilement s'arrête."),
           ("Lisez la réponse dans le chat.", "La question est déjà envoyée. La réponse arrive dans la langue du site, avec les liens vers les produits cités."),
           ("Continuez avec vos précisions.", "Dites comment sont vos cheveux, ce que vous utilisez aujourd'hui ou, si vous êtes coiffeur, la base de départ et le résultat souhaité. Plus clichAIr en sait, plus le conseil est précis.")],
    p1b="Vous préférez sans mouvement~? La petite icône de pause en bas à droite de la section arrête tout. Si votre appareil est réglé pour réduire les animations, les questions sont immobiles dès le départ.",
    h2="Huit questions sur les cheveux et la réponse en bref",
    qa=[("Comment enlever le jaune~?", "Avec le violet, qui aide à neutraliser le jaune. À la maison, {fbs} est un shampooing déjaunissant pour cheveux blonds, gris et blancs, à alterner avec votre shampooing habituel. Si le reflet est plus orange que jaune, il faut du bleu, pas du violet. Toute la gamme~: {p_fb}."),
        ("Frisottis, que faire~?", "Commencez par deux produits~: {fss}, qui laisse les cheveux doux et faciles à démêler, et {ext}, une crème sans rinçage pour cheveux humides avant le coiffage, pour des frisottis moins visibles. Toute la gamme~: {p_fs}."),
        ("Cheveux ternes, que conseillez-vous~?", "{ars} pour le lavage, puis {hya}, un spray sans rinçage qui rend les cheveux secs et ternes plus faciles à démêler, plus doux et plus brillants. Si les cheveux sont décolorés et jaunis, commencez plutôt par le jaune. Toute la gamme~: {p_ar}."),
        ("Avez-vous de la kératine~?", "Oui, et il est utile de savoir que le mot désigne deux choses différentes. L'une est le soin pour cheveux affaiblis~: il se rince et le cheveu garde sa forme. L'autre est le lissage, un service en salon avec le fer à lisser. Pour la maison, il y a {pks}, pour les cheveux affaiblis par la couleur, la décoloration ou la chaleur fréquente. Toute la gamme~: {p_kp}."),
        ("Avez-vous une couleur sans ammoniaque~?", "Oui~: {p_gc}, une couleur permanente à usage professionnel qui couvre aussi les cheveux blancs. Les nuances naturelles, celles qui finissent en .0, sont la référence pour la couverture des blancs. Comment lire les nuances~: {gg}."),
        ("Changer de marque de couleur~: et mes formules~?", "Vous ne les jetez pas. Écrivez à clichAIr la formule que vous utilisez le plus~: marque, nuance, base de départ et proportion de cheveux blancs de la cliente. Vous recevez une formule de départ en Grace Color ou {p_vc}, à tester sur une mèche. Commencez par une seule formule et gardez le reste tel quel."),
        ("Je suis coiffeur, quels sont mes prix~?", "Des prix nets pour salon, visibles sur le site après la connexion avec un compte PRO vérifié. Pas de commande minimum et pas de contrat. {pro}."),
        ("Si je commande aujourd'hui, livraison quand~?", "Les commandes passées avant 12 h, du lundi au vendredi, partent le jour même avec DHL Express. Elles arrivent en général le jour ouvrable suivant, mais c'est DHL qui décide du jour exact et nous ne pouvons pas le garantir. Vous changez vous-même le jour ou l'adresse~: {dh}.")],
    gg_txt="le guide Grace Color", pro_txt="Comment fonctionne le compte PRO", dh_txt="comment gérer votre colis DHL",
    p2b="Les sept autres questions portent sur NIKA, le grossiste, ce que disent les autres salons, la décoloration, le 7.0, la couverture des blancs et la nanoplastie. Touchez-les sur la page d'accueil pour lire la réponse.",
    h3="Que ne peut pas faire clichAIr~?",
    lim=[("Ce n'est pas une personne.", "clichAIr est une AI et le dit ouvertement. Quand il faut une personne, par exemple pour un problème de commande, il transmet la demande à notre équipe, qui répond par e-mail."),
         ("Il ne pose pas de diagnostic.", "Pour un problème de cuir chevelu qui ne passe pas, ou pour une chute de cheveux, demandez à un médecin ou en pharmacie."),
         ("Il ne remplace pas votre coiffeur.", "La décoloration et le lissage sont des services de salon. Une formule de couleur convertie est un point de départ~: la fiche du produit, la fiche technique et le test sur une mèche ont le dernier mot.")],
    p3="Comment il travaille et comment les professionnels l'aident à progresser~: {cl}.",
    cl_txt="clichAIr, le conseiller AI qui apprend des professionnels",
    h4="Quoi d'autre de nouveau~?",
    new=[("Les marques sur la page d'accueil.", "Sous les questions, vous trouvez NIKA, Code Zero et Edelstein, ainsi que le bouton <strong>Toutes les marques</strong>."),
         ("Barre de livraison gratuite aussi pour les clients PRO.", "Dans le panier, elle montre ce qu'il manque pour la livraison gratuite, désormais aussi quand vous êtes connecté avec un compte PRO.")],
    p4="Vous ne savez pas quels produits vous conviennent~? {rg}. Toutes les nouveautés de la plateforme sont sur la page {up}.",
    rg_txt="Quel soin choisir pour vos cheveux", up_txt="Mises à jour",
    box_t="En bref",
    box=["Quoi~: des questions toutes prêtes sur la page d'accueil de cliCHair, qui ouvrent le chat avec clichAIr.",
         "Depuis quand~: 29 décembre 2026.",
         "Pour qui~: particuliers et salons, gratuitement et sans inscription.",
         "Langues~: français, allemand, italien, anglais.",
         "Qui répond~: clichAIr, l'AI de cliCHair, plateforme en ligne de produits capillaires professionnels en Suisse."],
    h_faq="Questions fréquentes",
    faq=[("Puis-je poser une question qui n'est pas dans la liste~?", "Oui. Écrivez votre question dans la barre clichAIr de la page d'accueil ou dans le chat en bas de chaque page."),
         ("Le conseil cheveux en ligne avec clichAIr est-il payant~?", "Non. Il est gratuit pour les particuliers et les salons, et vous n'êtes pas obligé d'acheter."),
         ("Les questions seront-elles toujours les mêmes~?", "Non. Nous les changeons de temps en temps, selon ce que demandent les clients et les salons."),
         ("Puis-je aussi poser des questions en tant que salon~?", "Oui. Plusieurs questions sont écrites pour les coiffeurs~: prix, décoloration, nuances et formules d'autres marques. Dans le chat, précisez que vous êtes coiffeur.")],
    end="Vous avez une question sur vos cheveux en ce moment~? {home}.",
    home_txt="Ouvrez la page d'accueil et touchez-la",
)


def build(lang):
    t = T[lang]; pre = t["pre"]
    nb = lambda s: s.replace("~", NB)
    hb = lambda s: ent(s.replace("~", NB))
    a = lambda href, txt: '<a href="%s%s">%s</a>' % (pre, href, hb(txt))
    links = {k: a("/products/" + h, n) for k, (h, n) in PR.items()}
    links.update({k: a("/pages/" + h, n) for k, (h, n) in PG.items()})
    links.update({k: a("/blogs/news/" + ART[k][lang], t[k + "_txt"]) for k in ART})
    links.update(pro=a("/pages/professionals", t["pro_txt"]), up=a("/pages/updates", t["up_txt"]),
                 home='<a href="%s">%s</a>' % (pre or "/", hb(t["home_txt"])))
    fill = lambda s: hb(s).format(**links)
    li = lambda rows: "".join("<li><strong>%s</strong> %s</li>" % (hb(k), fill(v)) for k, v in rows)
    h2 = lambda k: "<h2>%s</h2>" % hb(t[k])
    p = lambda k: "<p>%s</p>" % fill(t[k])
    h = [p("intro"), p("intro2"), h2("h1"), "<ol>%s</ol>" % li(t["steps"]),
         '<p><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" style="width:100%%;max-width:640px;height:auto;display:block;margin:0 auto;border-radius:8px"></p>'
         % (IMG, hb(t["img_alt"]), IMG_W, IMG_H), p("p1b"), h2("h2")]
    h += ["<h3>%s</h3>\n<p>%s</p>" % (hb(q), fill(r)) for q, r in t["qa"]]
    h += [p("p2b"), h2("h3"), "<ul>%s</ul>" % li(t["lim"]), p("p3"), h2("h4"), "<ul>%s</ul>" % li(t["new"]), p("p4"),
          '<div style="border:1px solid #e2dfd8;background:#f7f6f4;border-radius:12px;padding:18px 22px;margin:28px 0">'
          '<p><strong>%s</strong></p><ul>%s</ul></div>' % (hb(t["box_t"]), "".join("<li>%s</li>" % hb(x) for x in t["box"])),
          h2("h_faq")]
    h += ["<h3>%s</h3><p>%s</p>" % (hb(q), hb(r)) for q, r in t["faq"]]
    h.append(p("end"))
    plain = lambda s: nb(H.unescape(re.sub(r"<[^>]+>", "", fill(s))))
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": nb(q), "acceptedAnswer": {"@type": "Answer", "text": plain(r)}} for q, r in t["qa"] + t["faq"]]}
    h.append('<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))
    return dict(title=nb(t["title"]), summary_html="<p>%s</p>" % hb(t["summary"]), body_html="\n".join(h),
                meta_title=nb(t["meta_title"]), meta_description=nb(t["meta_desc"]), handle=t["handle"])


if __name__ == "__main__":
    import hashlib
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    nlink = None
    for lang in ("en", "it", "de", "fr"):
        d = build(lang); e = check(lang, d)
        if lang == "fr":
            e += re.findall(r".{10} [:;?!»]", H.unescape(json.dumps(d, ensure_ascii=False)))
            e += re.findall(r"\w[:;?!](?=[\s<])", H.unescape(re.sub(r"<script.*?</script>|style=\"[^\"]*\"", "", d["body_html"], flags=re.S)))
        if len(d["meta_title"]) > 60 or len(d["meta_description"]) > 155 or len(d["title"]) > 60: e.append("lunghezze")
        if len(H.unescape(re.sub(r"<[^>]+>", "", d["summary_html"]))) > 150: e.append("summary")
        hr = len(re.findall("<a href", d["body_html"])); nlink = nlink or hr
        if hr != nlink: e.append("link")
        plain = re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", "", d["body_html"], flags=re.S))
        print(lang, "titolo", len(d["title"]), "meta", len(d["meta_title"]), len(d["meta_description"]), "summary",
              len(H.unescape(re.sub(r"<[^>]+>", "", d["summary_html"]))), "parole", len(plain.split()), "link", hr, "errori", e)
        json.dump(d, open(os.path.join(out, lang + ".json"), "w"), ensure_ascii=False, indent=1)
        f = os.path.join(out, "body_%s.html" % lang); open(f, "w").write(d["body_html"])
        print("  sha256:%s:%s" % (hashlib.sha256(d["body_html"].encode()).hexdigest(), os.path.abspath(f)))
