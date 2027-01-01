# Stories: Esther (Schwyz) - generatore dei testi nelle 4 lingue (UTF-8, entita' HTML automatiche). 01.01.2027
# Modello: generatore di Bettina. Storia B2B: la cliente chiede il "botox capelli", il salone risponde con onesta'
# e propone NIKA Radiance Treatment (linea Age Restore).
import json, re, sys, html.entities

BOX = '<div style="border:1px solid #dcdcdc;border-radius:8px;padding:4px 20px 12px;margin:1.6em 0;background:#f7f6f4">'


def L(lang, path):
    return path if lang == "en" else "/" + lang + path


def link(lang, path, text, title=None):
    return '<a href="%s" title="%s">%s</a>' % (L(lang, path), title or text, text)


def ent(s):
    out = []
    for ch in s:
        cp = ord(ch)
        if cp < 128:
            out.append(ch)
        elif cp == 0xA0:
            out.append("&nbsp;")
        elif cp in html.entities.codepoint2name:
            out.append("&%s;" % html.entities.codepoint2name[cp])
        else:
            out.append("&#%d;" % cp)
    return "".join(out)


def nbfr(t):
    t = re.sub(r" ([:;?!%»])", "\u00a0\\1", t)
    return t.replace("« ", "«\u00a0")


def build(lang, T):
    H = lambda p, t, ti=None: link(lang, p, t, ti)
    GU = {"en": "/blogs/news/winter-hair-scalp-beard-care", "it": "/blogs/news/capelli-secchi-inverno-forfora-barba", "de": "/blogs/news/haarpflege-im-winter-trockene-haare-schuppen-bart", "fr": "/blogs/news/cheveux-secs-hiver-pellicules-barbe"}
    ctx = dict(
        img="https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2701010835_clichair-stories-esther-servizio.webp",
        ra=lambda t: H("/products/nika-radiance", t, "NIKA Radiance Treatment"),
        s1=lambda t: H("/products/nika-age-restore-shampoo-1000", t, "Nika Age Restore Shampoo 1000"),
        s2=lambda t: H("/products/nika-age-restore-shampoo-250", t, "Nika Age Restore Shampoo 250"),
        d5=lambda t: H("/products/nika-age-restore-deep-conditioner-500", t, "Nika Age Restore Deep Conditioner 500"),
        d2=lambda t: H("/products/nika-age-restore-deep-conditioner-250", t, "Nika Age Restore Deep Conditioner 250"),
        hy=lambda t: H("/products/nika-hyalu", t, "NIKA Hyalu"),
        fl=lambda t: H("/products/flexion-l-brush", t, "Flexion (L)"),
        co=lambda t: H("/collections/age-restore", t, "Nika Age Restore"),
        pg=lambda t: H("/pages/nika-age-restore", t, "NIKA Age Restore"),
        gu=lambda t: H(GU[lang], t, t),
        pro=lambda t: H("/pages/professionals", t, "cliCHair PRO"),
    )
    body = T["body"](ctx)
    body = "\n".join(x.strip() for x in body.strip().split("\n") if x.strip())
    if lang == "fr":
        parts = re.split(r"(<[^>]+>)", body)
        for i, p in enumerate(parts):
            if not p.startswith("<"):
                parts[i] = nbfr(p)
        body = "".join(parts)
    return ent(body)


EN = {}
EN["title"] = "Stories: Esther and the Client Who Asked for Hair Botox"
EN["handle"] = "stories-esther-hair-botox-salon"
EN["summary"] = "What is hair botox? Esther's salon in Schwyz explains the nickname honestly and offers a 15-minute intensive treatment for dry, dull hair."
EN["meta_title"] = "Hair botox at the salon: what is it, really?"
EN["meta_desc"] = "Hair botox is a nickname for intensive salon care, not an injection. What Esther's salon answers, and the 15-minute treatment it offers, with exact doses."
EN["body"] = lambda c: f"""
<p>What is hair botox, really? It is a nickname, not a product: salons use it for intensive conditioning treatments applied to the hair. Nothing is injected, and what is inside changes from salon to salon. In Esther's salon in Schwyz the honest answer now takes three sentences, and after it comes an intensive treatment for dry, dull hair: one vial mixed with water, 15 minutes under a cap, once a month. But it took her three clients to find those three sentences.</p>
<h3>Three times the same question</h3>
<p>Esther is 48 and has a salon with three chairs in a side street behind the Hauptplatz in Schwyz. From the window by the basin you see the Mythen, when they feel like being seen. People come to her for a cut, for colour, and to hear who is building what, and where.</p>
<p>So when the phone rang one morning in December and a voice asked, "Do you do hair botox?", Esther said, "No, we don't do that here." The voice said thank you and was gone. Esther had the feeling of having closed a door without looking who was standing there.</p>
<p>A week later the question came again, and she said, "Well, something like that, yes." Then she spent the whole appointment feeling like somebody who has sold a cat in a bag.</p>
<p>The third was Priska. Priska is 56, sells cheese at the village dairy and asks questions the way she cuts a wheel of cheese: straight down the middle. "My niece in Zurich gets hair botox," she said. "What is that? And do you have it?"</p>
<p>"Priska," said Esther, "give me until January. Then you'll get a proper answer."</p>
<h3>An evening with the search page</h3>
<p>That evening she stayed on with Heidi, who is 61 and distrusts every word that ends in x. Esther typed: what is hair botox. They read for an hour, with two cups of tea and one packet of biscuits.</p>
<p>The first thing was quickly clear. Botox is the name of a medicine with botulinum toxin, which doctors inject. In the hair world the word is borrowed: it stands for intensive care, applied like a mask. Some pages explained that openly. Others promised that hair would be filled, rejuvenated and smooth for months.</p>
<p>"Rejuvenated," Heidi read aloud. "I've been washing hair for forty-four years. I have never seen one get younger."</p>
<p>By the last biscuit, Esther had two rules. The word would not go on her price list, because it belongs to something else. And whatever she offered instead, she wanted to know what was in it, down to the last line.</p>
<h3>Down to the last line</h3>
<p>She already ordered on cliCHair with her PRO account, and she knew the {c['pg']('NIKA Age Restore line')}. There she found {c['ra']('Radiance Treatment')}: an intensive rinse-out treatment in single-dose vials, for dry, dull or weakened hair.</p>
<ul>
<li><strong>What is in it.</strong> Sodium Hyaluronate, the salt of hyaluronic acid, which helps keep the hair hydrated and supple. Grape seed oil and grape extract for softer, smoother lengths. Cetrimonium Chloride and Behentrimonium Chloride, which make the hair soft and easy to comb after rinsing. Pearlescent mineral pigments that reflect the light.</li>
<li><strong>What is not in it.</strong> No botulinum toxin in the INCI list, and no keratin either.</li>
<li><strong>What it promises.</strong> Dry, dull hair that feels softer, more elastic and silky, combs through easily, shows less visible frizz and catches the light. Nothing about filled hair, straight hair or younger hair.</li>
</ul>
<p>"Age Restore," said Heidi, tapping the name of the line with a biscuit.</p>
<p>"That's only the name," said Esther. "What counts is underneath, and it promises less than the others. That's the one I want."</p>
<p>The sums were quick: one vial of 13 ml per service, six vials in a box: six clients, or one client once a month for half a year.</p>
<p>When the parcel came, Heidi put it by the back window, where in January it is almost as cold as outside. The next morning the liquid in one vial had crystallised. The page had that covered too: do not store it in a cold place, and if it happens, warm the vial briefly between your hands. Heidi held it like a young bird until it was clear again.</p>
<h3>The day before the whips</h3>
<p>Priska's appointment was on 5 January. Outside, boys with long whips were crossing the square: on the morning of Epiphany, the best whip crackers in the canton compete on the Hauptplatz, and the evening before, all of Schwyz sounds like popcorn.</p>
<p>"So," said Priska, and sat down. "Do I get my botox?"</p>
<p>"No," said Esther. "You get three sentences. Hair botox is a nickname, not a product. Nothing is injected, and there is no botulinum toxin in what I use. What I can offer you is an intensive treatment for dry, dull hair, and I'll show you what's on the box."</p>
<p>"If my label says Alpkäse," said Priska slowly, "then it has to be Alpkäse."</p>
<p>"Exactly."</p>
<p>Then Esther asked what she now asks everybody who says the word: "What do you wish your hair would do?"</p>
<p>"That I can run my fingers through it without getting stuck," said Priska. "And that it shines a bit. Under the neon light in the shop I look like a broom."</p>
<p>A wish that matched the page. This is how they did it:</p>
<ol>
<li>First a look at the scalp, because the treatment is not applied to an irritated scalp. And the candle on the counter goes out: the product is flammable.</li>
<li>Wash with {c['s1']('Nika Age Restore Shampoo 1000')}, about 15 ml, leave on for 1-2 minutes, rinse and gently towel-dry.</li>
<li>Mix one 13 ml vial of Radiance Treatment with 25 ml of water into a smooth cream.</li>
<li>Apply along the entire length, from roots to ends, with the {c['fl']('Flexion (L)')} brush.</li>
<li>Divide the hair into sections, cover it with a cap and leave on for 15 minutes, without added heat.</li>
<li>Rinse thoroughly with lukewarm water. Then {c['d5']('Nika Age Restore Deep Conditioner 500')}, 20-25 ml on lengths and ends, for 10-15 minutes, and rinse.</li>
<li>Blow-dry, again with the Flexion (L) brush.</li>
</ol>
<p><img src="{c['img']}" alt="The service in four steps: mix one vial with water, apply from roots to ends with a brush, leave on for 15 minutes, rinse" width="1520" height="1240" loading="lazy" style="width:100%;max-width:640px;height:auto;display:block;margin:0 auto;border-radius:8px"></p>
<h3>What is on the box</h3>
<p>Priska put her glasses back on and ran her fingers through her hair. They did not get stuck. Then she turned her head under the lamp, to the left, to the right, and said nothing for quite a while, which Heidi later noted in the appointment book as an event.</p>
<p>"I look like me," she said at last. "On a good day."</p>
<p>"And it's care, not magic," said Esther. "We do it once a month. In between, you look after it at home." She wrote it down for her: {c['s2']('Age Restore Shampoo 250')} two to three times a week, then the {c['d2']('Deep Conditioner 250')}, and {c['hy']('Hyalu')}, a spray for towel-dried hair that is not rinsed out.</p>
<p>The next morning the whips cracked so loudly that the pigeons moved to the church roof. Priska stood in the second row, hat in hand. Her neighbour asked whether she had been to the hairdresser's. "At Esther's," said Priska, loud enough for three rows. "They don't do botox there. They do what's on the box."</p>
<p>On Thursday the phone rang. "Good morning," said a voice. "Are you the ones who don't do hair botox? I'd like an appointment."</p>
<hr>
<p>All the care products of this story are in the {c['pg']('NIKA Age Restore line')} and in the {c['co']('Nika Age Restore collection')}.</p>
<p>More winter care tips: {c['gu']('Hair, scalp and beard in winter')}.</p>
{BOX}
<h3>Esther's tools</h3>
<ul>
<li><strong>The treatment:</strong> {c['ra']('NIKA Radiance Treatment')}, Age Restore line, box of 6 single-dose vials of 13 ml. Intensive rinse-out treatment for dry, dull or weakened hair. 1 vial + 25 ml of water, from roots to ends, 15 minutes under a cap; 6 services per box. Once a month, or twice a month for the first three months on very dry hair.</li>
<li><strong>At the basin:</strong> {c['s1']('Nika Age Restore Shampoo 1000')}, about 15 ml per wash, before the treatment; {c['d5']('Nika Age Restore Deep Conditioner 500')}, 20-25 ml for 10-15 minutes, after it. {c['fl']('Flexion (L)')} brush for applying and for the blow-dry.</li>
<li><strong>To recommend for home:</strong> {c['s2']('Nika Age Restore Shampoo 250')}, {c['d2']('Nika Age Restore Deep Conditioner 250')} and {c['hy']('Hyalu')}, 100 ml leave-in spray. All three are also available on subscription; frequency, price and discount are on each product page.</li>
<li><strong>Good to know:</strong> Radiance Treatment is flammable: keep away from heat sources and open flames. Do not apply to irritated scalp. Do not store in a cold place; if the liquid crystallises, warm the vial briefly between your hands. Use within 6 months of opening. Keep out of the reach of children. The full INCI list is on the product page.</li>
<li><strong>Where to buy:</strong> on clichair.ch, with delivery in Switzerland. PRO prices are visible after logging in with a verified PRO account; registration is free and with no obligation to buy, on the {c['pro']('PRO access page')}.</li>
</ul>
</div>
<h3>Quick questions</h3>
<p><strong>Is there botulinum toxin in hair botox?</strong><br>Botox is the name of an injected medicine; in hairdressing the word is only a nickname for intensive care applied to the hair. What is inside depends on the product, so it is worth asking for the INCI list. NIKA Radiance Treatment contains no botulinum toxin and does not act like the medicine.</p>
<p><strong>Is it the same as a keratin smoothing?</strong><br>No. Radiance Treatment is a rinse-out care treatment without keratin, for softness, elasticity and shine; it does not promise straight hair. A smoothing is a separate service with its own products and protocol.</p>
<p><strong>How often is the treatment done, and how long does it take?</strong><br>Once a month, or twice a month for the first three months on very dry hair. Processing takes 15 minutes under a cap, plus the wash, the conditioner and the blow-dry.</p>
<p><strong>Are you a salon? {c['pro']('Discover cliCHair PRO access')}.</strong></p>
<hr>
<p><em>The characters and situations in this story are fictional. The experiences described are an example and may vary from salon to salon. The quantities are calculated from the product pages and are an example.</em></p>
"""

IT = {}
IT["title"] = "Stories: Esther e la cliente che chiede il botox capelli"
IT["handle"] = "stories-esther-botox-capelli-parrucchiere"
IT["summary"] = "Cos'è il botox capelli? Nel salone di Esther a Svitto si spiega con onestà e si propone un trattamento intensivo di 15 minuti per capelli spenti."
IT["meta_title"] = "Botox capelli dal parrucchiere: cos'è davvero?"
IT["meta_desc"] = "Il botox capelli è un soprannome per una cura intensiva, non un'iniezione. Cosa risponde il salone di Esther e il trattamento di 15 minuti, con le dosi."
IT["body"] = lambda c: f"""
<p>Cos'è davvero il botox per capelli? È un soprannome, non un prodotto: nei saloni indica trattamenti intensivi che si applicano sui capelli. Non si inietta niente, e quello che c'è dentro cambia da salone a salone. Nel salone di Esther, a Svitto (Schwyz), la risposta onesta oggi dura tre frasi, e dopo arriva un trattamento intensivo per capelli secchi e spenti: una fiala miscelata con acqua, 15 minuti sotto una cuffia, una volta al mese. Ma per trovare quelle tre frasi le sono servite tre clienti.</p>
<h3>Tre volte la stessa domanda</h3>
<p>Esther ha 48 anni e un salone di tre poltrone in una via laterale dietro la Hauptplatz di Svitto. Dalla finestra accanto al lavatesta si vedono i Mythen, quando hanno voglia di farsi vedere. Da lei si va per un taglio, per il colore e per sapere chi sta costruendo che cosa, e dove.</p>
<p>Così, quando una mattina di dicembre squillò il telefono e una voce chiese: «Fate il botox ai capelli?», Esther disse: «No, qui non lo facciamo.» La voce ringraziò e sparì. Esther aveva la sensazione di aver chiuso una porta senza guardare chi c'era davanti.</p>
<p>Una settimana dopo la domanda tornò, e lei disse: «Be', qualcosa del genere, sì.» E passò tutto l'appuntamento a sentirsi come chi ha venduto una gatta nel sacco.</p>
<p>La terza fu Priska. Priska ha 56 anni, vende formaggio al caseificio del paese e fa le domande come taglia le forme: dritto nel mezzo. «Mia nipote a Zurigo fa il botox ai capelli», disse. «Che cos'è? E tu ce l'hai?»</p>
<p>«Priska», disse Esther, «dammi tempo fino a gennaio. Poi avrai una risposta come si deve.»</p>
<h3>Una sera con la pagina di ricerca</h3>
<p>Quella sera si fermò con Heidi, che ha 61 anni e diffida di ogni parola che finisce in x. Esther scrisse: botox capelli cos'è. Lessero per un'ora, con due tazze di tè e un pacchetto di biscotti.</p>
<p>La prima cosa fu presto chiara. Botox è il nome di un medicinale con la tossina botulinica, che iniettano i medici. Nel mondo dei capelli la parola è presa in prestito: indica una cura intensiva che si applica come una maschera. Alcune pagine lo spiegavano apertamente. Altre promettevano capelli riempiti, ringiovaniti e lisci per mesi.</p>
<p>«Ringiovaniti», lesse Heidi ad alta voce. «Lavo capelli da quarantaquattro anni. Non ne ho mai visto uno ringiovanire.»</p>
<p>All'ultimo biscotto Esther aveva due regole. Quella parola non sarebbe finita sul suo listino, perché appartiene a un'altra cosa. E qualunque cosa avesse proposto al suo posto, voleva sapere che cosa c'era dentro, fino all'ultima riga.</p>
<h3>Fino all'ultima riga</h3>
<p>Ordinava già su cliCHair con il suo account PRO e conosceva la {c['pg']('linea NIKA Age Restore')}. Lì trovò {c['ra']('Radiance Treatment')}: un trattamento intensivo a risciacquo in fiale monodose, per capelli secchi, spenti o indeboliti.</p>
<ul>
<li><strong>Che cosa c'è dentro.</strong> Sodium Hyaluronate, il sale dell'acido ialuronico, che aiuta i capelli a restare idratati ed elastici. Olio di vinaccioli ed estratto di uva per lunghezze più morbide e lisce. Cetrimonium Chloride e Behentrimonium Chloride, che rendono i capelli morbidi e facili da pettinare dopo il risciacquo. Pigmenti minerali perlescenti che riflettono la luce.</li>
<li><strong>Che cosa non c'è.</strong> Nessuna tossina botulinica nella lista INCI, e nemmeno cheratina.</li>
<li><strong>Che cosa promette.</strong> Capelli secchi e spenti più morbidi, elastici e setosi, che si pettinano facilmente, con il crespo meno visibile e le lunghezze che catturano la luce. Niente capelli riempiti, lisci o più giovani.</li>
</ul>
<p>«Age Restore», disse Heidi, e batté con un biscotto sul nome della linea.</p>
<p>«Quello è solo il nome», disse Esther. «Conta quello che c'è scritto sotto, e promette meno degli altri. È quello che voglio.»</p>
<p>Il conto era presto fatto: una fiala da 13 ml per servizio, sei fiale per scatola: sei clienti, oppure una cliente una volta al mese per mezzo anno.</p>
<p>Quando arrivò il pacco, Heidi lo mise vicino alla finestra sul retro, dove a gennaio fa freddo quasi come fuori. La mattina dopo il liquido di una fiala si era cristallizzato. La pagina aveva pensato anche a questo: non conservare al freddo e, se succede, scaldare brevemente la fiala fra le mani. Heidi la tenne come un uccellino finché non tornò limpida.</p>
<h3>Il giorno prima delle fruste</h3>
<p>L'appuntamento di Priska era il 5 gennaio. Fuori, ragazzi con lunghe fruste attraversavano la piazza: la mattina dell'Epifania i migliori schioccatori di frusta del cantone si sfidano sulla Hauptplatz, e la sera prima tutta Svitto fa il rumore dei popcorn.</p>
<p>«Allora», disse Priska sedendosi. «Me lo fai, il botox?»</p>
<p>«No», disse Esther. «Ti do tre frasi. Il botox per capelli è un soprannome, non un prodotto. Non si inietta niente, e in quello che uso io non c'è tossina botulinica. Quello che posso proporti è un trattamento intensivo per capelli secchi e spenti, e ti faccio vedere che cosa c'è scritto sulla scatola.»</p>
<p>«Se sulla mia etichetta c'è scritto formaggio d'alpe», disse Priska piano, «dev'essere formaggio d'alpe.»</p>
<p>«Esatto.»</p>
<p>Poi Esther fece la domanda che oggi fa a chiunque pronunci quella parola: «Che cosa vorresti che facessero i tuoi capelli?»</p>
<p>«Vorrei passarci le dita senza restare incastrata», disse Priska. «E che fossero un po' più lucidi. Sotto il neon del negozio sembro una scopa.»</p>
<p>Un desiderio che andava d'accordo con la pagina. Ecco come fecero:</p>
<ol>
<li>Prima uno sguardo alla cute, perché il trattamento non si applica sulla cute irritata. E la candela sul banco si spegne: il prodotto è infiammabile.</li>
<li>Lavare con {c['s1']('Nika Age Restore Shampoo 1000')}, circa 15 ml, lasciare agire 1-2 minuti, risciacquare e tamponare delicatamente con l'asciugamano.</li>
<li>Miscelare una fiala da 13 ml di Radiance Treatment con 25 ml d'acqua fino a ottenere una crema liscia.</li>
<li>Applicare su tutta la lunghezza, dalle radici alle punte, con la spazzola {c['fl']('Flexion (L)')}.</li>
<li>Dividere i capelli in sezioni, coprirli con una cuffia e lasciare in posa 15 minuti, senza aggiungere calore.</li>
<li>Risciacquare con cura con acqua tiepida. Poi {c['d5']('Nika Age Restore Deep Conditioner 500')}, 20-25 ml su lunghezze e punte, per 10-15 minuti, e risciacquare.</li>
<li>Piega, di nuovo con la spazzola Flexion (L).</li>
</ol>
<p><img src="{c['img']}" alt="Il servizio in quattro passi: miscelare una fiala con acqua, applicare dalle radici alle punte con la spazzola, lasciare in posa 15 minuti, risciacquare" width="1520" height="1240" loading="lazy" style="width:100%;max-width:640px;height:auto;display:block;margin:0 auto;border-radius:8px"></p>
<h3>Quello che c'è scritto sulla scatola</h3>
<p>Priska si rimise gli occhiali e si passò le dita fra i capelli. Non si incastrarono. Poi girò la testa sotto la lampada, a sinistra, a destra, e per un bel po' non disse niente, cosa che Heidi più tardi annotò in agenda come un avvenimento.</p>
<p>«Sembro io», disse alla fine. «In una giornata buona.»</p>
<p>«Ed è cura, non magia», disse Esther. «Lo facciamo una volta al mese. In mezzo ci pensi tu, a casa.» Glielo scrisse su un foglietto: {c['s2']('Age Restore Shampoo 250')} due o tre volte a settimana, poi il {c['d2']('Deep Conditioner 250')}, e {c['hy']('Hyalu')}, uno spray per capelli tamponati che non si risciacqua.</p>
<p>La mattina dopo le fruste schioccavano così forte che i piccioni si trasferirono sul tetto della chiesa. Priska era in seconda fila, con il berretto in mano. La vicina le chiese se fosse stata dalla parrucchiera. «Da Esther», disse Priska, abbastanza forte per tre file. «Lì non fanno il botox. Fanno quello che c'è scritto sulla scatola.»</p>
<p>Il giovedì squillò il telefono. «Buongiorno», disse una voce. «Siete voi quelli che non fanno il botox ai capelli? Vorrei un appuntamento.»</p>
<hr>
<p>Tutti i prodotti per la cura di questa storia sono nella {c['pg']('linea NIKA Age Restore')} e nella {c['co']('collezione Nika Age Restore')}.</p>
<p>Altri consigli per l'inverno: {c['gu']('Capelli, cute e barba in inverno')}.</p>
{BOX}
<h3>Gli strumenti di Esther</h3>
<ul>
<li><strong>Il trattamento:</strong> {c['ra']('NIKA Radiance Treatment')}, linea Age Restore, scatola da 6 fiale monodose da 13 ml. Trattamento intensivo a risciacquo per capelli secchi, spenti o indeboliti. 1 fiala + 25 ml d'acqua, dalle radici alle punte, 15 minuti sotto una cuffia; 6 servizi per scatola. Una volta al mese, o due volte al mese nei primi tre mesi sui capelli molto secchi.</li>
<li><strong>Al lavatesta:</strong> {c['s1']('Nika Age Restore Shampoo 1000')}, circa 15 ml per lavaggio, prima del trattamento; {c['d5']('Nika Age Restore Deep Conditioner 500')}, 20-25 ml per 10-15 minuti, dopo. Spazzola {c['fl']('Flexion (L)')} per l'applicazione e per la piega.</li>
<li><strong>Da consigliare per casa:</strong> {c['s2']('Nika Age Restore Shampoo 250')}, {c['d2']('Nika Age Restore Deep Conditioner 250')} e {c['hy']('Hyalu')}, spray senza risciacquo da 100 ml. Tutti e tre si possono avere anche in abbonamento; frequenza, prezzo e sconto sono sulla pagina di ogni prodotto.</li>
<li><strong>Da sapere:</strong> Radiance Treatment è infiammabile: tenere lontano da fonti di calore e da fiamme libere. Non applicare sulla cute irritata. Non conservare al freddo; se il liquido si cristallizza, scaldare brevemente la fiala fra le mani. Usare entro 6 mesi dall'apertura. Tenere fuori dalla portata dei bambini. La lista INCI completa è sulla pagina del prodotto.</li>
<li><strong>Dove si compra:</strong> su clichair.ch, con consegna in Svizzera. I prezzi PRO sono visibili dopo l'accesso con un account PRO verificato; la registrazione è gratuita e senza obbligo di acquisto, sulla {c['pro']("pagina dell'accesso PRO")}.</li>
</ul>
</div>
<h3>Domande veloci</h3>
<p><strong>Nel botox per capelli c'è la tossina botulinica?</strong><br>Botox è il nome di un medicinale che si inietta; dal parrucchiere la parola è solo un soprannome per una cura intensiva che si applica sui capelli. Che cosa c'è dentro dipende dal prodotto, quindi conviene chiedere la lista INCI. NIKA Radiance Treatment non contiene tossina botulinica e non agisce come il medicinale.</p>
<p><strong>È la stessa cosa della stiratura alla cheratina?</strong><br>No. Radiance Treatment è un trattamento di cura a risciacquo senza cheratina, per morbidezza, elasticità e luce; non promette capelli lisci. La stiratura è un servizio a parte, con prodotti e protocollo propri.</p>
<p><strong>Ogni quanto si fa il trattamento e quanto dura?</strong><br>Una volta al mese, o due volte al mese nei primi tre mesi sui capelli molto secchi. La posa è di 15 minuti sotto una cuffia, più il lavaggio, il balsamo e la piega.</p>
<p><strong>Hai un salone? {c['pro']("Scopri l'accesso PRO di cliCHair")}.</strong></p>
<hr>
<p><em>I personaggi e le situazioni di questa storia sono immaginari. Le esperienze descritte sono un esempio e possono variare da salone a salone. Le quantità sono calcolate dalle pagine prodotto e sono un esempio.</em></p>
"""

DE = {}
DE["title"] = "Stories: Esther und die Frage nach Haarbotox"
DE["handle"] = "stories-esther-haarbotox-beim-coiffeur"
DE["summary"] = "Was ist Haarbotox? Esthers Salon in Schwyz erklärt den Spitznamen ehrlich und bietet eine 15-minütige Intensivbehandlung für glanzloses Haar."
DE["meta_title"] = "Haarbotox beim Coiffeur: Was ist das wirklich?"
DE["meta_desc"] = "Haarbotox ist ein Spitzname für intensive Haarpflege, keine Spritze. Was Esthers Salon antwortet und wie die 15-Minuten-Behandlung abläuft, mit Dosierung."
DE["body"] = lambda c: f"""
<p>Was ist Haarbotox wirklich? Ein Spitzname, kein Produkt: Salons meinen damit intensive Pflegebehandlungen, die auf das Haar aufgetragen werden. Gespritzt wird nichts, und was drin ist, ist von Salon zu Salon verschieden. In Esthers Salon in Schwyz besteht die ehrliche Antwort heute aus drei Sätzen, und danach kommt eine Intensivbehandlung für trockenes, glanzloses Haar: eine Ampulle mit Wasser gemischt, 15 Minuten unter einer Haube, einmal pro Monat. Aber es brauchte drei Kundinnen, bis sie diese drei Sätze gefunden hatte.</p>
<h3>Dreimal dieselbe Frage</h3>
<p>Esther ist 48 und hat einen Salon mit drei Plätzen in einer Seitengasse hinter dem Hauptplatz in Schwyz. Vom Fenster beim Waschplatz sieht man die Mythen, wenn sie sich gerade zeigen mögen. Zu ihr kommt man für einen Schnitt, für Farbe und um zu erfahren, wer wo was baut.</p>
<p>Als an einem Dezembermorgen das Telefon klingelte und eine Stimme fragte: «Machen Sie Haarbotox?», sagte Esther deshalb: «Nein, das machen wir hier nicht.» Die Stimme bedankte sich und war weg. Esther hatte das Gefühl, eine Tür geschlossen zu haben, ohne zu schauen, wer davorstand.</p>
<p>Eine Woche später kam die Frage wieder, und sie sagte: «Ja, so etwas Ähnliches.» Sie fühlte sich den ganzen Termin lang wie jemand, der die Katze im Sack verkauft hat.</p>
<p>Die dritte war Priska. Priska ist 56, verkauft Käse in der Dorfkäserei und stellt Fragen so, wie sie einen Laib anschneidet: gerade durch die Mitte. «Meine Nichte in Zürich macht Haarbotox», sagte sie. «Was ist das? Und hast du das?»</p>
<p>«Priska», sagte Esther, «gib mir Zeit bis Januar. Dann bekommst du eine richtige Antwort.»</p>
<h3>Ein Abend mit der Suchseite</h3>
<p>An diesem Abend blieb sie mit Heidi im Salon. Heidi ist 61 und misstraut jedem Wort, das mit x aufhört. Esther tippte: Was ist Haarbotox. Sie lasen eine Stunde lang, mit zwei Tassen Tee und einer Packung Guetzli.</p>
<p>Das Erste war schnell klar. Botox ist der Name eines Arzneimittels mit Botulinumtoxin, das Ärztinnen und Ärzte spritzen. In der Haarwelt ist das Wort ausgeliehen: Es steht für intensive Pflege, die wie eine Maske aufgetragen wird. Manche Seiten erklärten das offen. Andere versprachen Haar, das aufgefüllt, verjüngt und monatelang glatt sein sollte.</p>
<p>«Verjüngt», las Heidi laut vor. «Ich wasche seit vierundvierzig Jahren Haare. Ich habe noch keines jünger werden sehen.»</p>
<p>Beim letzten Guetzli hatte Esther zwei Regeln. Das Wort kommt nicht auf ihre Preisliste, denn es gehört zu etwas anderem. Und was auch immer sie stattdessen anbietet: Sie will wissen, was drin ist, bis zur letzten Zeile.</p>
<h3>Bis zur letzten Zeile</h3>
<p>Sie bestellte schon mit ihrem PRO-Konto auf cliCHair und kannte die {c['pg']('Linie NIKA Age Restore')}. Dort fand sie {c['ra']('Radiance Treatment')}: eine ausspülbare Intensivbehandlung in Einzeldosis-Ampullen, für trockenes, glanzloses oder geschwächtes Haar.</p>
<ul>
<li><strong>Was drin ist.</strong> Sodium Hyaluronate, das Salz der Hyaluronsäure, das hilft, das Haar durchfeuchtet und geschmeidig zu halten. Traubenkernöl und Traubenextrakt für weichere, glattere Längen. Cetrimonium Chloride und Behentrimonium Chloride, die das Haar nach dem Ausspülen weich und leicht kämmbar machen. Perlmuttartige Mineralpigmente, die das Licht reflektieren.</li>
<li><strong>Was nicht drin ist.</strong> Kein Botulinumtoxin in der INCI-Liste und auch kein Keratin.</li>
<li><strong>Was versprochen wird.</strong> Trockenes, glanzloses Haar, das sich weicher, elastischer und seidiger anfühlt, sich leicht kämmen lässt, weniger sichtbare Kräusel zeigt und das Licht einfängt. Nichts von aufgefülltem, geglättetem oder jüngerem Haar.</li>
</ul>
<p>«Age Restore», sagte Heidi und tippte mit einem Guetzli auf den Namen der Linie.</p>
<p>«Das ist nur der Name», sagte Esther. «Es zählt, was darunter steht, und das verspricht weniger als die anderen. Genau das will ich.»</p>
<p>Die Rechnung war schnell gemacht: eine Ampulle à 13 ml pro Service, sechs Ampullen pro Packung: sechs Kundinnen, oder eine Kundin einmal pro Monat während eines halben Jahres.</p>
<p>Als das Paket kam, stellte Heidi es ans hintere Fenster, wo es im Januar fast so kalt ist wie draussen. Am nächsten Morgen war die Flüssigkeit in einer Ampulle kristallisiert. Auch daran hatte die Seite gedacht: nicht an einem kalten Ort lagern, und wenn es passiert, die Ampulle kurz zwischen den Händen erwärmen. Heidi hielt sie wie einen jungen Vogel, bis sie wieder klar war.</p>
<h3>Der Tag vor den Geisseln</h3>
<p>Priskas Termin war am 5. Januar. Draussen gingen Buben mit langen Geisseln über den Platz: Am Morgen des Dreikönigstags messen sich die besten Geisselchlepfer des Kantons auf dem Hauptplatz, und am Abend davor klingt ganz Schwyz wie Popcorn.</p>
<p>«Also», sagte Priska und setzte sich. «Bekomme ich mein Botox?»</p>
<p>«Nein», sagte Esther. «Du bekommst drei Sätze. Haarbotox ist ein Spitzname, kein Produkt. Gespritzt wird nichts, und in dem, was ich verwende, ist kein Botulinumtoxin. Was ich dir anbieten kann, ist eine Intensivbehandlung für trockenes, glanzloses Haar, und ich zeige dir, was auf der Packung steht.»</p>
<p>«Wenn auf meinem Schild Alpkäse steht», sagte Priska langsam, «dann muss es Alpkäse sein.»</p>
<p>«Genau.»</p>
<p>Und dann stellte Esther die Frage, die sie heute allen stellt, die das Wort aussprechen: «Was wünschst du dir von deinem Haar?»</p>
<p>«Dass ich mit den Fingern durchkomme, ohne hängen zu bleiben», sagte Priska. «Und dass es etwas glänzt. Unter dem Neonlicht im Laden sehe ich aus wie ein Besen.»</p>
<p>Ein Wunsch, der zur Seite passte. So gingen sie vor:</p>
<ol>
<li>Zuerst ein Blick auf die Kopfhaut, denn auf gereizter Kopfhaut wird die Behandlung nicht angewendet. Und die Kerze auf der Theke geht aus: Das Produkt ist entzündbar.</li>
<li>Mit {c['s1']('Nika Age Restore Shampoo 1000')} waschen, etwa 15 ml, 1-2 Minuten einwirken lassen, ausspülen und sanft mit dem Handtuch trocknen.</li>
<li>Eine Ampulle Radiance Treatment à 13 ml mit 25 ml Wasser zu einer glatten Creme mischen.</li>
<li>In der ganzen Länge vom Ansatz bis in die Spitzen auftragen, mit der Bürste {c['fl']('Flexion (L)')}.</li>
<li>Das Haar in Partien teilen, mit einer Haube abdecken und 15 Minuten einwirken lassen, ohne zusätzliche Wärme.</li>
<li>Gründlich mit lauwarmem Wasser ausspülen. Dann {c['d5']('Nika Age Restore Deep Conditioner 500')}, 20-25 ml in Längen und Spitzen, 10-15 Minuten, und ausspülen.</li>
<li>Föhnen, wieder mit der Bürste Flexion (L).</li>
</ol>
<p><img src="{c['img']}" alt="Der Service in vier Schritten: eine Ampulle mit Wasser mischen, mit der Bürste vom Ansatz bis in die Spitzen auftragen, 15 Minuten einwirken lassen, ausspülen" width="1520" height="1240" loading="lazy" style="width:100%;max-width:640px;height:auto;display:block;margin:0 auto;border-radius:8px"></p>
<h3>Was auf der Packung steht</h3>
<p>Priska setzte die Brille wieder auf und fuhr sich mit den Fingern durchs Haar. Sie blieben nicht hängen. Dann drehte sie den Kopf unter der Lampe, nach links, nach rechts, und sagte eine ganze Weile nichts, was Heidi später als Ereignis in die Agenda eintrug.</p>
<p>«Ich sehe aus wie ich», sagte sie schliesslich. «An einem guten Tag.»</p>
<p>«Und es ist Pflege, keine Zauberei», sagte Esther. «Wir machen das einmal pro Monat. Dazwischen schaust du zu Hause dazu.» Sie schrieb es ihr auf einen Zettel: {c['s2']('Age Restore Shampoo 250')} zwei- bis dreimal pro Woche, dann der {c['d2']('Deep Conditioner 250')} und {c['hy']('Hyalu')}, ein Spray für handtuchtrockenes Haar, das nicht ausgespült wird.</p>
<p>Am nächsten Morgen knallten die Geisseln so laut, dass die Tauben aufs Kirchendach umzogen. Priska stand in der zweiten Reihe, die Mütze in der Hand. Ihre Nachbarin fragte, ob sie beim Coiffeur gewesen sei. «Bei Esther», sagte Priska, laut genug für drei Reihen. «Die machen dort kein Botox. Die machen, was auf der Packung steht.»</p>
<p>Am Donnerstag klingelte das Telefon. «Guten Morgen», sagte eine Stimme. «Sind Sie die, die kein Haarbotox machen? Ich hätte gern einen Termin.»</p>
<hr>
<p>Alle Pflegeprodukte dieser Geschichte finden Sie in der {c['pg']('Linie NIKA Age Restore')} und in der {c['co']('Kollektion Nika Age Restore')}.</p>
<p>Mehr Tipps für den Winter: {c['gu']('Haarpflege im Winter')}.</p>
{BOX}
<h3>Esthers Werkzeuge</h3>
<ul>
<li><strong>Die Behandlung:</strong> {c['ra']('NIKA Radiance Treatment')}, Linie Age Restore, Packung mit 6 Einzeldosis-Ampullen à 13 ml. Ausspülbare Intensivbehandlung für trockenes, glanzloses oder geschwächtes Haar. 1 Ampulle + 25 ml Wasser, vom Ansatz bis in die Spitzen, 15 Minuten unter einer Haube; 6 Services pro Packung. Einmal pro Monat, bei sehr trockenem Haar in den ersten drei Monaten zweimal pro Monat.</li>
<li><strong>Am Waschplatz:</strong> {c['s1']('Nika Age Restore Shampoo 1000')}, etwa 15 ml pro Wäsche, vor der Behandlung; {c['d5']('Nika Age Restore Deep Conditioner 500')}, 20-25 ml für 10-15 Minuten, danach. Bürste {c['fl']('Flexion (L)')} zum Auftragen und zum Föhnen.</li>
<li><strong>Für zu Hause empfehlen:</strong> {c['s2']('Nika Age Restore Shampoo 250')}, {c['d2']('Nika Age Restore Deep Conditioner 250')} und {c['hy']('Hyalu')}, Spray ohne Ausspülen, 100 ml. Alle drei gibt es auch im Abo; Rhythmus, Preis und Rabatt stehen auf jeder Produktseite.</li>
<li><strong>Gut zu wissen:</strong> Radiance Treatment ist entzündbar: von Hitzequellen und offenen Flammen fernhalten. Nicht auf gereizter Kopfhaut anwenden. Nicht an einem kalten Ort lagern; wenn die Flüssigkeit kristallisiert, die Ampulle kurz zwischen den Händen erwärmen. Nach dem Öffnen innerhalb von 6 Monaten verwenden. Ausserhalb der Reichweite von Kindern aufbewahren. Die vollständige INCI-Liste steht auf der Produktseite.</li>
<li><strong>Wo kaufen:</strong> auf clichair.ch, mit Lieferung in der Schweiz. Die PRO-Preise sind nach der Anmeldung mit einem verifizierten PRO-Konto sichtbar; die Registrierung ist kostenlos und ohne Kaufverpflichtung, auf der {c['pro']('Seite zum PRO-Zugang')}.</li>
</ul>
</div>
<h3>Kurze Fragen</h3>
<p><strong>Ist in Haarbotox Botulinumtoxin?</strong><br>Botox ist der Name eines Arzneimittels, das gespritzt wird; beim Coiffeur ist das Wort nur ein Spitzname für intensive Pflege, die auf das Haar aufgetragen wird. Was drin ist, hängt vom Produkt ab, darum lohnt sich die Frage nach der INCI-Liste. NIKA Radiance Treatment enthält kein Botulinumtoxin und wirkt nicht wie das Arzneimittel.</p>
<p><strong>Ist das dasselbe wie eine Keratin-Glättung?</strong><br>Nein. Radiance Treatment ist eine ausspülbare Pflegebehandlung ohne Keratin, für Weichheit, Elastizität und Glanz; glattes Haar verspricht sie nicht. Eine Glättung ist ein eigener Service mit eigenen Produkten und eigenem Ablauf.</p>
<p><strong>Wie oft wird die Behandlung gemacht und wie lange dauert sie?</strong><br>Einmal pro Monat, bei sehr trockenem Haar in den ersten drei Monaten zweimal pro Monat. Die Einwirkzeit beträgt 15 Minuten unter einer Haube, dazu kommen Wäsche, Conditioner und Föhnen.</p>
<p><strong>Sie führen einen Salon? {c['pro']('Entdecken Sie den PRO-Zugang von cliCHair')}.</strong></p>
<hr>
<p><em>Die Personen und Situationen in dieser Geschichte sind frei erfunden. Die beschriebenen Erfahrungen sind ein Beispiel und können von Salon zu Salon variieren. Die Mengen sind nach den Produktseiten berechnet und ein Beispiel.</em></p>
"""

FR = {}
FR["title"] = "Stories : Esther et la question du botox capillaire"
FR["handle"] = "stories-esther-botox-capillaire-salon"
FR["summary"] = "C'est quoi, le botox capillaire ? À Schwytz, Esther explique ce surnom avec franchise et propose un soin intensif de 15 minutes, cheveux ternes."
FR["meta_title"] = "Botox capillaire en salon : c'est quoi, vraiment ?"
FR["meta_desc"] = "Le botox capillaire est un surnom pour un soin intensif, pas une injection. La réponse du salon d'Esther et le soin de 15 minutes, avec les doses exactes."
FR["body"] = lambda c: f"""
<p>C'est quoi, vraiment, le botox capillaire ? Un surnom, pas un produit : les salons désignent ainsi des soins intensifs appliqués sur les cheveux. Rien n'est injecté, et ce qu'il y a dedans change d'un salon à l'autre. Au salon d'Esther, à Schwytz (Schwyz), la réponse honnête tient aujourd'hui en trois phrases, et ensuite vient un soin intensif pour cheveux secs et ternes : une ampoule mélangée à de l'eau, 15 minutes sous un bonnet, une fois par mois. Mais pour trouver ces trois phrases, il lui a fallu trois clientes.</p>
<h3>Trois fois la même question</h3>
<p>Esther a 48 ans et un salon de trois places dans une rue latérale, derrière la Hauptplatz de Schwytz. De la fenêtre près du bac, on voit les Mythen, quand ils ont envie de se montrer. On vient chez elle pour une coupe, pour une couleur et pour savoir qui construit quoi, et où.</p>
<p>Alors, quand le téléphone a sonné un matin de décembre et qu'une voix a demandé : « Vous faites le botox capillaire ? », Esther a répondu : « Non, on ne fait pas ça ici. » La voix a dit merci et a disparu. Esther avait l'impression d'avoir fermé une porte sans regarder qui se trouvait devant.</p>
<p>Une semaine plus tard, la question est revenue, et elle a dit : « Oui, quelque chose dans ce genre. » Et elle a passé tout le rendez-vous avec la sensation d'avoir vendu un chat en poche.</p>
<p>La troisième, c'était Priska. Priska a 56 ans, vend du fromage à la laiterie du village et pose ses questions comme elle coupe une meule : droit au milieu. « Ma nièce, à Zurich, fait du botox capillaire », a-t-elle dit. « C'est quoi ? Et toi, tu en as ? »</p>
<p>« Priska », a dit Esther, « laisse-moi jusqu'en janvier. Tu auras une vraie réponse. »</p>
<h3>Une soirée avec la page de recherche</h3>
<p>Ce soir-là, elle est restée au salon avec Heidi, qui a 61 ans et se méfie de tous les mots qui finissent par un x. Esther a tapé : botox capillaire c'est quoi. Elles ont lu pendant une heure, avec deux tasses de thé et un paquet de biscuits.</p>
<p>La première chose a vite été claire. Botox est le nom d'un médicament à base de toxine botulique, que les médecins injectent. Dans le monde des cheveux, le mot est emprunté : il désigne un soin intensif qui s'applique comme un masque. Certaines pages l'expliquaient franchement. D'autres promettaient des cheveux comblés, rajeunis et lisses pendant des mois.</p>
<p>« Rajeunis », a lu Heidi à voix haute. « Je lave des cheveux depuis quarante-quatre ans. Je n'en ai jamais vu un seul rajeunir. »</p>
<p>Au dernier biscuit, Esther avait deux règles. Ce mot n'irait pas sur sa liste de prix, parce qu'il appartient à autre chose. Et quoi qu'elle propose à la place, elle voulait savoir ce qu'il y avait dedans, jusqu'à la dernière ligne.</p>
<h3>Jusqu'à la dernière ligne</h3>
<p>Elle commandait déjà sur cliCHair avec son compte PRO et connaissait la {c['pg']('gamme NIKA Age Restore')}. Elle y a trouvé {c['ra']('Radiance Treatment')} : un soin intensif à rincer en ampoules monodoses, pour cheveux secs, ternes ou affaiblis.</p>
<ul>
<li><strong>Ce qu'il y a dedans.</strong> Du Sodium Hyaluronate, le sel de l'acide hyaluronique, qui aide les cheveux à rester hydratés et souples. De l'huile de pépins de raisin et de l'extrait de raisin pour des longueurs plus douces et plus lisses au toucher. Du Cetrimonium Chloride et du Behentrimonium Chloride, qui rendent les cheveux doux et faciles à peigner après le rinçage. Des pigments minéraux nacrés qui reflètent la lumière.</li>
<li><strong>Ce qu'il n'y a pas.</strong> Pas de toxine botulique dans la liste INCI, et pas de kératine non plus.</li>
<li><strong>Ce que la page promet.</strong> Des cheveux secs et ternes plus doux, plus élastiques et soyeux, faciles à peigner, avec des frisottis moins visibles et des longueurs qui captent la lumière. Rien sur des cheveux comblés, raides ou plus jeunes.</li>
</ul>
<p>« Age Restore », a dit Heidi en tapotant le nom de la gamme avec un biscuit.</p>
<p>« Ça, c'est juste le nom », a dit Esther. « Ce qui compte, c'est ce qui est écrit dessous, et ça promet moins que les autres. C'est ce que je veux. »</p>
<p>Le calcul était vite fait : une ampoule de 13 ml par prestation, six ampoules par boîte : six clientes, ou une cliente une fois par mois pendant six mois.</p>
<p>Quand le colis est arrivé, Heidi l'a posé près de la fenêtre du fond, où il fait en janvier presque aussi froid que dehors. Le lendemain matin, le liquide d'une ampoule avait cristallisé. La page y avait pensé aussi : ne pas conserver au froid et, si cela arrive, réchauffer brièvement l'ampoule entre les mains. Heidi l'a tenue comme un oisillon jusqu'à ce qu'elle redevienne limpide.</p>
<h3>La veille des fouets</h3>
<p>Le rendez-vous de Priska était le 5 janvier. Dehors, des garçons avec de longs fouets traversaient la place : le matin de l'Épiphanie, les meilleurs claqueurs de fouet du canton s'affrontent sur la Hauptplatz, et la veille au soir, tout Schwytz fait le bruit du pop-corn.</p>
<p>« Alors », a dit Priska en s'asseyant. « J'y ai droit, à mon botox ? »</p>
<p>« Non », a dit Esther. « Tu as droit à trois phrases. Le botox capillaire est un surnom, pas un produit. Rien n'est injecté, et dans ce que j'utilise, il n'y a pas de toxine botulique. Ce que je peux te proposer, c'est un soin intensif pour cheveux secs et ternes, et je te montre ce qui est écrit sur la boîte. »</p>
<p>« Si mon étiquette dit fromage d'alpage », a dit Priska lentement, « il faut que ce soit du fromage d'alpage. »</p>
<p>« Exactement. »</p>
<p>Et puis Esther a posé la question qu'elle pose maintenant à toutes celles qui prononcent ce mot : « Qu'est-ce que tu aimerais que tes cheveux fassent ? »</p>
<p>« J'aimerais y passer les doigts sans rester coincée », a dit Priska. « Et qu'ils brillent un peu. Sous le néon du magasin, j'ai l'air d'un balai. »</p>
<p>Un souhait qui allait avec la page. Voici comment elles ont fait :</p>
<ol>
<li>D'abord un regard sur le cuir chevelu, car le soin ne s'applique pas sur un cuir chevelu irrité. Et on éteint la bougie du comptoir : le produit est inflammable.</li>
<li>Laver avec {c['s1']('Nika Age Restore Shampoo 1000')}, environ 15 ml, laisser agir 1-2 minutes, rincer et essorer délicatement à la serviette.</li>
<li>Mélanger une ampoule de 13 ml de Radiance Treatment avec 25 ml d'eau pour obtenir une crème lisse.</li>
<li>Appliquer sur toute la longueur, des racines aux pointes, avec la brosse {c['fl']('Flexion (L)')}.</li>
<li>Diviser les cheveux en sections, les couvrir d'un bonnet et laisser poser 15 minutes, sans ajouter de chaleur.</li>
<li>Rincer soigneusement à l'eau tiède. Puis {c['d5']('Nika Age Restore Deep Conditioner 500')}, 20-25 ml sur les longueurs et les pointes, pendant 10-15 minutes, et rincer.</li>
<li>Brushing, de nouveau avec la brosse Flexion (L).</li>
</ol>
<p><img src="{c['img']}" alt="La prestation en quatre étapes&nbsp;: mélanger une ampoule avec de l'eau, appliquer à la brosse des racines aux pointes, laisser poser 15 minutes, rincer" width="1520" height="1240" loading="lazy" style="width:100%;max-width:640px;height:auto;display:block;margin:0 auto;border-radius:8px"></p>
<h3>Ce qui est écrit sur la boîte</h3>
<p>Priska a remis ses lunettes et s'est passé les doigts dans les cheveux. Ils ne sont pas restés coincés. Puis elle a tourné la tête sous la lampe, à gauche, à droite, et n'a rien dit pendant un bon moment, ce que Heidi a noté plus tard dans l'agenda comme un événement.</p>
<p>« Je me ressemble », a-t-elle dit enfin. « Un bon jour. »</p>
<p>« Et c'est du soin, pas de la magie », a dit Esther. « On le fait une fois par mois. Entre deux, tu t'en occupes à la maison. » Elle lui a tout noté sur un papier : {c['s2']('Age Restore Shampoo 250')} deux à trois fois par semaine, puis le {c['d2']('Deep Conditioner 250')}, et {c['hy']('Hyalu')}, un spray pour cheveux essorés qui ne se rince pas.</p>
<p>Le lendemain matin, les fouets claquaient si fort que les pigeons ont déménagé sur le toit de l'église. Priska était au deuxième rang, son bonnet à la main. Sa voisine lui a demandé si elle sortait de chez le coiffeur. « De chez Esther », a dit Priska, assez fort pour trois rangs. « Là-bas, on ne fait pas de botox. On fait ce qui est écrit sur la boîte. »</p>
<p>Le jeudi, le téléphone a sonné. « Bonjour », a dit une voix. « C'est bien vous qui ne faites pas de botox capillaire ? J'aimerais un rendez-vous. »</p>
<hr>
<p>Tous les produits de soin de cette histoire sont dans la {c['pg']('gamme NIKA Age Restore')} et dans la {c['co']('collection Nika Age Restore')}.</p>
<p>Plus de conseils pour l'hiver : {c['gu']('Cheveux, cuir chevelu et barbe en hiver')}.</p>
{BOX}
<h3>Les outils d'Esther</h3>
<ul>
<li><strong>Le soin :</strong> {c['ra']('NIKA Radiance Treatment')}, gamme Age Restore, boîte de 6 ampoules monodoses de 13 ml. Soin intensif à rincer pour cheveux secs, ternes ou affaiblis. 1 ampoule + 25 ml d'eau, des racines aux pointes, 15 minutes sous un bonnet ; 6 prestations par boîte. Une fois par mois, ou deux fois par mois les trois premiers mois sur cheveux très secs.</li>
<li><strong>Au bac :</strong> {c['s1']('Nika Age Restore Shampoo 1000')}, environ 15 ml par lavage, avant le soin ; {c['d5']('Nika Age Restore Deep Conditioner 500')}, 20-25 ml pendant 10-15 minutes, après. Brosse {c['fl']('Flexion (L)')} pour l'application et pour le brushing.</li>
<li><strong>À conseiller pour la maison :</strong> {c['s2']('Nika Age Restore Shampoo 250')}, {c['d2']('Nika Age Restore Deep Conditioner 250')} et {c['hy']('Hyalu')}, spray sans rinçage de 100 ml. Les trois existent aussi en abonnement ; fréquence, prix et remise figurent sur la page de chaque produit.</li>
<li><strong>Bon à savoir :</strong> Radiance Treatment est inflammable : tenir éloigné de toute source de chaleur et des flammes nues. Ne pas appliquer sur un cuir chevelu irrité. Ne pas conserver au froid ; si le liquide cristallise, réchauffer brièvement l'ampoule entre les mains. À utiliser dans les 6 mois après ouverture. Tenir hors de portée des enfants. La liste INCI complète figure sur la page du produit.</li>
<li><strong>Où l'acheter :</strong> sur clichair.ch, avec livraison en Suisse. Les prix PRO sont visibles après connexion avec un compte PRO vérifié ; l'inscription est gratuite et sans obligation d'achat, sur la {c['pro']("page de l'accès PRO")}.</li>
</ul>
</div>
<h3>Questions rapides</h3>
<p><strong>Y a-t-il de la toxine botulique dans le botox capillaire ?</strong><br>Botox est le nom d'un médicament injectable ; chez le coiffeur, le mot n'est qu'un surnom pour un soin intensif appliqué sur les cheveux. Ce qu'il y a dedans dépend du produit, il vaut donc la peine de demander la liste INCI. NIKA Radiance Treatment ne contient pas de toxine botulique et n'agit pas comme le médicament.</p>
<p><strong>Est-ce la même chose qu'un lissage à la kératine ?</strong><br>Non. Radiance Treatment est un soin à rincer sans kératine, pour la douceur, l'élasticité et la brillance ; il ne promet pas de cheveux raides. Un lissage est une prestation à part, avec ses propres produits et son propre protocole.</p>
<p><strong>À quelle fréquence fait-on le soin, et combien de temps dure-t-il ?</strong><br>Une fois par mois, ou deux fois par mois les trois premiers mois sur cheveux très secs. Le temps de pose est de 15 minutes sous un bonnet, plus le shampooing, l'après-shampooing et le brushing.</p>
<p><strong>Vous avez un salon ? {c['pro']("Découvrez l'accès PRO de cliCHair")}.</strong></p>
<hr>
<p><em>Les personnages et les situations de cette histoire sont fictifs. Les expériences décrites sont un exemple et peuvent varier d'un salon à l'autre. Les quantités sont calculées d'après les pages produit et sont un exemple.</em></p>
"""

ALL = {"en": EN, "it": IT, "de": DE, "fr": FR}
out = {}
for lang, T in ALL.items():
    o = {k: T[k] for k in ("title", "handle", "summary", "meta_title", "meta_desc")}
    if lang == "fr":
        for k in ("title", "summary", "meta_title", "meta_desc"):
            o[k] = nbfr(o[k])
    o["body"] = build(lang, T)
    o["summary_html"] = "<p>" + ent(o["summary"]) + "</p>"
    out[lang] = o
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
import html as H
for lang, o in out.items():
    txt = re.sub(r"<[^>]+>", " ", H.unescape(o["body"]))
    narr = re.sub(r"<[^>]+>", " ", H.unescape(o["body"].split("<hr>")[0]))
    print(lang, "words", len(txt.split()), "narr", len(narr.split()), "| chars", len(o["body"]), "| title", len(o["title"]), "| mt", len(o["meta_title"]), "| md", len(o["meta_desc"]), "| sum", len(o["summary"]))
    allt = H.unescape(o["body"]) + o["summary"] + o["meta_desc"] + o["title"] + o["meta_title"]
    if "—" in allt or "–" in allt or "ß" in allt:
        print("  !!! trattino lungo o ß")
    if lang == "fr":
        bad = re.findall(r".{12}[^\u00a0][:;?!»%]", re.sub(r"<[^>]+>", "", H.unescape(o["body"])) + o["summary"] + o["meta_title"] + o["meta_desc"] + o["title"])
        print("  fr senza nbsp ->", bad[:8])
