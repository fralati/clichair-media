# Generatore articolo News "Credito negozio" (5.12.2026, v4 del 5.12.2026 ore 10:40: sezione PRO/privati, esempio 340 CHF, saldo e scadenze visibili nell'account; v5 ore 10:45: casella nel Pagamento e due casi di checkout dalle schermate di Francesco; v6 ore 11:05: 3 schermate dimostrative per lingua da tools/news_store_credit_render.py).
# v2 su richiesta di Francesco: nessun riferimento a chi lo usa (salone o privato) ne' a quando lo diamo;
# la scadenza e' possibile (non "senza scadenza"); etichette del checkout copiate dalle pagine di aiuto Shopify nelle 4 lingue.
# Scrive out/<lingua>.json con title, summary_html, body_html, meta_title, meta_description, handle (handle invariati dalla v1).
import json, os, re
from html.entities import codepoint2name

NB = " "

def ent(s):  # caratteri non ASCII -> entita' HTML (fuori dagli script JSON-LD)
    out = []
    for ch in s:
        o = ord(ch)
        if o < 128: out.append(ch)
        elif o == 0xA0: out.append("&nbsp;")
        elif o in codepoint2name: out.append("&%s;" % codepoint2name[o])
        else: out.append("&#%d;" % o)
    return "".join(out)

T = {}
T["en"] = dict(
 pre="", handle="store-credit-clichair-pro",
 title="Store credit on cliCHair: what it is and how to use it",
 summary="Store credit is an amount we add to your cliCHair account. At checkout you apply it and it is deducted from the order total.",
 meta_title="Store credit on cliCHair: how to use it at checkout",
 meta_desc="What store credit on your cliCHair account is and how to apply it at checkout in a few steps. No code to enter, nothing to request.",
 intro="Store credit is an amount in Swiss francs that we add to your cliCHair account. You use it like money when you order on clichair.ch: at checkout you apply it and it is deducted from the order total. There is no code to enter and nothing to request.",
 h_what="What is store credit?",
 what=[("It is a means of payment, not a discount.", "The credit pays for all or part of your order, shipping included. Product prices stay the same."),
       ("It is linked to your account.", "You don't type any code: when you are logged in, the credit is already there."),
       ("It is used for purchases on clichair.ch.", "It is not paid out in cash."),
       ("We let you know.", "When we add credit to your account, we tell you by email how much and whether it has an expiry date.")],
 h_who='PRO accounts and private accounts',
 who=[('With a PRO account,', 'the credit belongs to the salon, not to one person: everyone who orders for that salon with their own PRO access sees it at checkout and can use it. It stays with that salon and cannot be moved to another one.'), ('With a private account,', 'the credit is on your personal account, and you can also use it with Shop Pay.'), ('The two do not mix.', 'Credit on a private account cannot be used for orders placed with a PRO account, and vice versa.')],
 h_exp="Can store credit expire?",
 exp=["Yes, it can. Each credit may or may not have an expiry date: if it has one, we state it in the message telling you about the credit, and you also find it in your account. The credit expires at the end of the day indicated.",
      "If you have several credits with different expiry dates, the one that expires first is used first."],
 bal=('Where can I see my credit?', 'In your cliCHair account, after logging in, the available credit is shown at the top of the page, next to your profile picture. Select it to open the details:', ['the total credit available and how much of it will expire;', 'the history: each credit added and each amount spent, with the related order;', 'the expiring amounts: each part of the credit with its own expiry date, if it has one.'], 'At checkout, the amounts that expire soonest are used first.'),
 cases=('At that point there are two cases:', [('The credit covers the whole order.', 'A message tells you that the order is covered by store credit, the amount due is 0 CHF and you just complete the order.'), ('The credit covers part of the order.', 'All the available credit is used and the summary shows the amount still due: choose another payment method, for example card or TWINT, for the rest and complete the order.')]),
 h_how="How to use it, in 4 steps",
 how=[("Log in to your cliCHair account.", "Without logging in, the credit does not appear at checkout."),
      ("Fill your cart as usual", "and go to checkout."),
      ("Apply the credit.", "In the <strong>Payment</strong> section, below the payment methods, tick <strong>Apply store credit</strong>: next to it you see the amount available."),
      ("Check the total and complete the order.", "The credit is deducted from the order total, shipping included. If the credit is higher than the order, what is left stays on your account for your next orders.")],
 example="An example: with 340 CHF of credit, an order of 500 CHF leaves 160 CHF to pay with another method; an order of 250 CHF is fully paid and 90 CHF of credit remains for next time.",
 h_good="Good to know",
 good=[("You can't choose a partial amount.", "When you apply the credit, the maximum possible is used, up to the order total."),
       ("It applies to the orders you complete yourself at checkout.", "It cannot be added afterwards to an order that has already been placed."),
       ("Subscriptions:", "the credit can pay for the first order of a subscription, not the automatic orders that follow.")],
 h_faq="Frequently asked questions",
 faq=[("Do I have to enter a code?", "No. The credit is linked to your account: when you are logged in, you find it at checkout."),
      ("Can I use it over several orders?", "Yes. What you don't use in one order stays available for the next ones, until any expiry date."),
      ("How do I know how much credit I have?", "In your account: after logging in, the available credit is shown at the top of the page; select it to see the details and any expiry dates. You also see it at checkout, before you confirm the order."),
      ("I don't see the credit at checkout.", "Check that you are logged in with the account that received the credit. If the problem persists, ask clichAIr or write to the team from the {contact}.")],
 contact_txt="Contact page",
)
T["it"] = dict(
 pre="/it", handle="credito-negozio-clichair-pro",
 title="Credito negozio su cliCHair: cos'è e come si usa",
 summary="Il credito negozio è un importo che carichiamo sul tuo account cliCHair. Al checkout lo applichi e viene scalato dal totale dell'ordine.",
 meta_title="Credito negozio cliCHair: come usarlo al checkout",
 meta_desc="Cos'è il credito negozio sul tuo account cliCHair e come applicarlo al checkout in pochi passi. Nessun codice da inserire, niente da chiedere.",
 intro="Il credito negozio è un importo in franchi che carichiamo sul tuo account cliCHair. Lo usi come denaro quando ordini su clichair.ch: al checkout lo applichi e viene scalato dal totale dell'ordine. Non c'è nessun codice da inserire e niente da chiedere.",
 h_what="Che cos'è il credito negozio?",
 what=[("È un mezzo di pagamento, non uno sconto.", "Il credito paga tutto o una parte dell'ordine, spedizione compresa. I prezzi dei prodotti restano gli stessi."),
       ("È collegato al tuo account.", "Non devi inserire nessun codice: quando hai fatto l'accesso, il credito è già lì."),
       ("Si usa per gli acquisti su clichair.ch.", "Non viene pagato in contanti."),
       ("Ti avvisiamo noi.", "Quando carichiamo del credito sul tuo account, ti scriviamo per email l'importo e se ha una scadenza.")],
 h_who='Account PRO e account privati',
 who=[('Con un account PRO', 'il credito appartiene al salone, non a una singola persona: chiunque ordini per quel salone con il proprio accesso PRO lo vede al checkout e lo può usare. Resta legato a quel salone e non si può spostare su un altro.'), ('Con un account privato', "il credito è sul tuo account personale e puoi usarlo anche con Shop Pay."), ('I due crediti non si mescolano.', 'Il credito di un account privato non vale per gli ordini fatti con un account PRO, e viceversa.')],
 h_exp="Il credito può scadere?",
 exp=["Sì, può succedere. Ogni credito può avere o non avere una data di scadenza: se ce l'ha, la trovi nel messaggio con cui ti comunichiamo il credito e anche nel tuo account. Il credito scade alla fine del giorno indicato.",
      "Se hai più crediti con scadenze diverse, viene usato prima quello che scade prima."],
 bal=('Dove vedo il mio credito?', "Nel tuo account cliCHair, dopo l'accesso, il credito disponibile compare in alto nella pagina, accanto all'immagine del profilo. Selezionalo per aprire il dettaglio:", ['il credito totale disponibile e quanta parte scadrà;', "lo storico: ogni credito aggiunto e ogni importo speso, con l'ordine collegato;", "gli importi in scadenza: ogni parte del credito con la sua data di scadenza, se ce l'ha."], 'Al checkout vengono usati per primi gli importi che scadono prima.'),
 cases=('A quel punto ci sono due casi:', [("Il credito copre tutto l'ordine.", 'Compare il messaggio «Il tuo ordine è coperto dal credito in negozio», il totale dovuto è 0 CHF e ti basta selezionare Completa ordine.'), ("Il credito copre una parte dell'ordine.", "Viene usato tutto il credito disponibile e nel riepilogo vedi il totale dovuto che resta: scegli un altro metodo di pagamento, per esempio carta o TWINT, per la differenza e completa l'ordine.")]),
 h_how="Come si usa, in 4 passi",
 how=[("Accedi al tuo account cliCHair.", "Senza accesso il credito non compare al checkout."),
      ("Riempi il carrello come sempre", "e vai al checkout."),
      ("Applica il credito.", "Nella sezione <strong>Pagamento</strong>, sotto i metodi di pagamento, seleziona la casella <strong>Applica credito in negozio</strong>: accanto vedi l'importo disponibile."),
      ("Controlla il totale e completa l'ordine.", "Il credito viene scalato dal totale dell'ordine, spedizione compresa. Se il credito è più alto dell'ordine, quello che avanza resta sul tuo account per i prossimi ordini.")],
 example="Un esempio: con 340 CHF di credito, un ordine da 500 CHF lascia 160 CHF da pagare con un altro metodo; un ordine da 250 CHF è pagato per intero e restano 90 CHF di credito per la prossima volta.",
 h_good="Da sapere",
 good=[("Non puoi scegliere un importo parziale.", "Quando applichi il credito, viene usato il massimo possibile, fino al totale dell'ordine."),
       ("Vale per gli ordini che completi tu al checkout.", "Non si può aggiungere dopo a un ordine già effettuato."),
       ("Abbonamenti:", "il credito può pagare il primo ordine di un abbonamento, non gli ordini automatici successivi.")],
 h_faq="Domande frequenti",
 faq=[("Devo inserire un codice?", "No. Il credito è collegato al tuo account: quando hai fatto l'accesso, lo trovi al checkout."),
      ("Posso usarlo in più ordini?", "Sì. Quello che non usi in un ordine resta disponibile per i successivi, fino all'eventuale scadenza."),
      ("Come faccio a sapere quanto credito ho?", "Nel tuo account: dopo l'accesso, il credito disponibile compare in alto nella pagina; selezionalo per vedere il dettaglio e le eventuali scadenze. Lo vedi anche al checkout, prima di confermare l'ordine."),
      ("Non vedo il credito al checkout.", "Controlla di aver fatto l'accesso con l'account che ha ricevuto il credito. Se il problema resta, chiedi a clichAIr oppure scrivi al team dalla {contact}.")],
 contact_txt="pagina Contattaci",
)
T["de"] = dict(
 pre="/de", handle="shop-guthaben-clichair-pro",
 title="Shop-Guthaben bei cliCHair: was es ist und wie Sie es nutzen",
 summary="Das Shop-Guthaben ist ein Betrag, den wir Ihrem cliCHair Konto gutschreiben. Im Checkout lösen Sie es ein, und es wird vom Total abgezogen.",
 meta_title="Shop-Guthaben bei cliCHair: so lösen Sie es ein",
 meta_desc="Was das Shop-Guthaben auf Ihrem cliCHair Konto ist und wie Sie es im Checkout in wenigen Schritten einlösen. Ohne Code, ohne Antrag.",
 intro="Das Shop-Guthaben ist ein Betrag in Franken, den wir Ihrem cliCHair Konto gutschreiben. Sie nutzen es wie Geld, wenn Sie auf clichair.ch bestellen: Im Checkout lösen Sie es ein, und es wird vom Total der Bestellung abgezogen. Sie müssen keinen Code eingeben und nichts beantragen.",
 h_what="Was ist das Shop-Guthaben?",
 what=[("Es ist ein Zahlungsmittel, kein Rabatt.", "Das Guthaben bezahlt die ganze Bestellung oder einen Teil davon, Versand inbegriffen. Die Produktpreise bleiben gleich."),
       ("Es ist mit Ihrem Konto verbunden.", "Sie geben keinen Code ein: Wenn Sie angemeldet sind, ist das Guthaben schon da."),
       ("Es gilt für Einkäufe auf clichair.ch.", "Es wird nicht bar ausbezahlt."),
       ("Wir informieren Sie.", "Wenn wir Ihrem Konto Guthaben gutschreiben, teilen wir Ihnen per E-Mail den Betrag mit und ob es ein Ablaufdatum hat.")],
 h_who='PRO-Konto und Privatkonto',
 who=[('Mit einem PRO-Konto', 'gehört das Guthaben dem Salon, nicht einer einzelnen Person: Alle, die mit ihrem eigenen PRO-Zugang für diesen Salon bestellen, sehen es im Checkout und können es einlösen. Es bleibt bei diesem Salon und kann nicht auf einen anderen übertragen werden.'), ('Mit einem Privatkonto', 'liegt das Guthaben auf Ihrem persönlichen Konto, und Sie können es auch mit Shop Pay einlösen.'), ('Die beiden Guthaben werden nicht vermischt.', 'Guthaben auf einem Privatkonto gilt nicht für Bestellungen mit einem PRO-Konto und umgekehrt.')],
 h_exp="Kann das Guthaben verfallen?",
 exp=["Ja, das ist möglich. Jedes Guthaben kann ein Ablaufdatum haben oder nicht: Wenn ja, steht es in der Nachricht, mit der wir Sie über das Guthaben informieren, und auch in Ihrem Konto. Das Guthaben verfällt am Ende des angegebenen Tages.",
      "Wenn Sie mehrere Guthaben mit unterschiedlichen Ablaufdaten haben, wird zuerst das verwendet, das zuerst abläuft."],
 bal=('Wo sehe ich mein Guthaben?', 'In Ihrem cliCHair Konto erscheint das verfügbare Guthaben nach der Anmeldung oben auf der Seite, neben Ihrem Profilbild. Wählen Sie es aus, um die Details zu öffnen:', ['das gesamte verfügbare Guthaben und wie viel davon verfällt;', 'den Verlauf: jede Gutschrift und jeden ausgegebenen Betrag, mit der zugehörigen Bestellung;', 'die ablaufenden Beträge: jeden Teil des Guthabens mit seinem eigenen Ablaufdatum, falls vorhanden.'], 'Im Checkout werden die Beträge, die zuerst ablaufen, zuerst verwendet.'),
 cases=('Dann gibt es zwei Fälle:', [('Das Guthaben deckt die ganze Bestellung.', 'Eine Meldung zeigt, dass die Bestellung durch das Shop-Guthaben gedeckt ist, der fällige Betrag ist 0 CHF, und Sie schliessen die Bestellung einfach ab.'), ('Das Guthaben deckt einen Teil der Bestellung.', 'Das ganze verfügbare Guthaben wird verwendet, und in der Übersicht sehen Sie den noch fälligen Betrag: Wählen Sie für den Rest eine andere Zahlungsart, zum Beispiel Karte oder TWINT, und schliessen Sie die Bestellung ab.')]),
 h_how="So lösen Sie es ein, in 4 Schritten",
 how=[("Melden Sie sich bei Ihrem cliCHair Konto an.", "Ohne Anmeldung erscheint das Guthaben im Checkout nicht."),
      ("Füllen Sie den Warenkorb wie gewohnt", "und gehen Sie zum Checkout."),
      ("Lösen Sie das Guthaben ein.", "Aktivieren Sie im Zahlungsbereich, unter den Zahlungsarten, das Feld <strong>Shop-Guthaben anwenden</strong>: Daneben sehen Sie den verfügbaren Betrag."),
      ("Prüfen Sie das Total und schliessen Sie die Bestellung ab.", "Das Guthaben wird vom Total der Bestellung abgezogen, Versand inbegriffen. Ist das Guthaben höher als die Bestellung, bleibt der Rest für Ihre nächsten Bestellungen auf Ihrem Konto.")],
 example="Ein Beispiel: Mit 340 CHF Guthaben bleiben bei einer Bestellung von 500 CHF noch 160 CHF mit einer anderen Zahlungsart zu bezahlen; eine Bestellung von 250 CHF ist ganz bezahlt, und 90 CHF Guthaben bleiben für das nächste Mal.",
 h_good="Gut zu wissen",
 good=[("Einen Teilbetrag können Sie nicht wählen.", "Wenn Sie das Guthaben einlösen, wird so viel wie möglich verwendet, bis zum Total der Bestellung."),
       ("Es gilt für Bestellungen, die Sie selbst im Checkout abschliessen.", "Es kann nicht nachträglich auf eine bereits aufgegebene Bestellung angerechnet werden."),
       ("Abos:", "Das Guthaben kann die erste Bestellung eines Abos bezahlen, nicht die folgenden automatischen Bestellungen.")],
 h_faq="Häufige Fragen",
 faq=[("Muss ich einen Code eingeben?", "Nein. Das Guthaben ist mit Ihrem Konto verbunden: Wenn Sie angemeldet sind, finden Sie es im Checkout."),
      ("Kann ich es auf mehrere Bestellungen verteilen?", "Ja. Was Sie bei einer Bestellung nicht verwenden, bleibt für die nächsten verfügbar, bis zu einem allfälligen Ablaufdatum."),
      ("Wie sehe ich, wie viel Guthaben ich habe?", "In Ihrem Konto: Nach der Anmeldung erscheint das verfügbare Guthaben oben auf der Seite; wählen Sie es aus, um die Details und allfällige Ablaufdaten zu sehen. Sie sehen es auch im Checkout, bevor Sie die Bestellung bestätigen."),
      ("Ich sehe das Guthaben im Checkout nicht.", "Prüfen Sie, ob Sie mit dem Konto angemeldet sind, das das Guthaben erhalten hat. Besteht das Problem weiter, fragen Sie clichAIr oder schreiben Sie dem Team über die {contact}.")],
 contact_txt="Kontaktseite",
)
T["fr"] = dict(
 pre="/fr", handle="credit-boutique-clichair-pro",
 title="Crédit en magasin sur cliCHair~: comment l'utiliser",
 summary="Le crédit en magasin est un montant que nous ajoutons à votre compte cliCHair. Au paiement, vous l'appliquez et il est déduit du total.",
 meta_title="Crédit en magasin cliCHair~: comment l'utiliser",
 meta_desc="Ce qu'est le crédit en magasin sur votre compte cliCHair et comment l'utiliser au paiement en quelques étapes. Sans code, sans demande.",
 intro="Le crédit en magasin est un montant en francs que nous ajoutons à votre compte cliCHair. Vous l'utilisez comme de l'argent lorsque vous commandez sur clichair.ch~: au moment du paiement, vous l'appliquez et il est déduit du total de la commande. Aucun code à saisir, rien à demander.",
 h_what="Qu'est-ce que le crédit en magasin~?",
 what=[("C'est un moyen de paiement, pas une réduction.", "Le crédit paie tout ou partie de la commande, livraison comprise. Les prix des produits restent les mêmes."),
       ("Il est lié à votre compte.", "Vous ne saisissez aucun code~: une fois connecté, le crédit est déjà là."),
       ("Il s'utilise pour les achats sur clichair.ch.", "Il n'est pas versé en espèces."),
       ("Nous vous prévenons.", "Lorsque nous ajoutons du crédit à votre compte, nous vous indiquons par e-mail le montant et s'il a une date d'expiration.")],
 h_who='Compte PRO et compte privé',
 who=[('Avec un compte PRO,', "le crédit appartient au salon, pas à une seule personne~: toute personne qui commande pour ce salon avec son propre accès PRO le voit au paiement et peut l'utiliser. Il reste attaché à ce salon et ne peut pas être transféré à un autre."), ('Avec un compte privé,', "le crédit est sur votre compte personnel et vous pouvez aussi l'utiliser avec Shop Pay."), ('Les deux ne se mélangent pas.', "Le crédit d'un compte privé n'est pas valable pour les commandes passées avec un compte PRO, et inversement.")],
 h_exp="Le crédit peut-il expirer~?",
 exp=["Oui, c'est possible. Chaque crédit peut avoir ou non une date d'expiration~: si c'est le cas, elle figure dans le message qui vous informe du crédit et aussi dans votre compte. Le crédit expire à la fin du jour indiqué.",
      "Si vous avez plusieurs crédits avec des dates d'expiration différentes, celui qui expire en premier est utilisé en premier."],
 bal=('Où voir mon crédit~?', "Dans votre compte cliCHair, une fois connecté, le crédit disponible s'affiche en haut de la page, à côté de votre photo de profil. Sélectionnez-le pour ouvrir le détail~:", ['le crédit total disponible et la part qui va expirer~;', "l'historique~: chaque crédit ajouté et chaque montant dépensé, avec la commande correspondante~;", "les montants qui expirent~: chaque partie du crédit avec sa propre date d'expiration, s'il y en a une."], 'Au paiement, les montants qui expirent en premier sont utilisés en premier.'),
 cases=('Deux cas sont alors possibles~:', [('Le crédit couvre toute la commande.', 'Un message indique que la commande est couverte par le crédit en magasin, le montant dû est de 0 CHF et il vous suffit de finaliser la commande.'), ('Le crédit couvre une partie de la commande.', 'Tout le crédit disponible est utilisé et le récapitulatif affiche le montant qui reste dû~: choisissez un autre moyen de paiement, par exemple carte ou TWINT, pour la différence et finalisez la commande.')]),
 h_how="Comment l'utiliser, en 4 étapes",
 how=[("Connectez-vous à votre compte cliCHair.", "Sans connexion, le crédit n'apparaît pas au paiement."),
      ("Remplissez votre panier comme d'habitude", "et passez au paiement."),
      ("Appliquez le crédit.", "Dans la partie paiement, sous les moyens de paiement, cochez <strong>Appliquer le crédit en magasin</strong>~: à côté, vous voyez le montant disponible."),
      ("Vérifiez le total et finalisez la commande.", "Le crédit est déduit du total de la commande, livraison comprise. Si le crédit dépasse le montant de la commande, le solde reste sur votre compte pour vos prochaines commandes.")],
 example="Un exemple~: avec 340 CHF de crédit, une commande de 500 CHF laisse 160 CHF à payer avec un autre moyen~; une commande de 250 CHF est entièrement payée et il vous reste 90 CHF de crédit pour la prochaine fois.",
 h_good="Bon à savoir",
 good=[("Vous ne pouvez pas choisir un montant partiel.", "Lorsque vous appliquez le crédit, le maximum possible est utilisé, jusqu'au total de la commande."),
       ("Il s'applique aux commandes que vous finalisez vous-même au paiement.", "Il ne peut pas être ajouté après coup à une commande déjà passée."),
       ("Abonnements~:", "le crédit peut payer la première commande d'un abonnement, pas les commandes automatiques suivantes.")],
 h_faq="Questions fréquentes",
 faq=[("Dois-je saisir un code~?", "Non. Le crédit est lié à votre compte~: une fois connecté, vous le trouvez au paiement."),
      ("Puis-je l'utiliser sur plusieurs commandes~?", "Oui. Ce que vous n'utilisez pas lors d'une commande reste disponible pour les suivantes, jusqu'à une éventuelle date d'expiration."),
      ("Comment savoir combien de crédit il me reste~?", "Dans votre compte~: une fois connecté, le crédit disponible s'affiche en haut de la page~; sélectionnez-le pour voir le détail et les éventuelles dates d'expiration. Vous le voyez aussi au paiement, avant de confirmer la commande."),
      ("Je ne vois pas le crédit au paiement.", "Vérifiez que vous êtes connecté avec le compte qui a reçu le crédit. Si le problème persiste, demandez à clichAIr ou écrivez à l'équipe depuis la {contact}.")],
 contact_txt="page Contact",
)


CDN = "https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2612051100_clichair-store-credit-%s-%s.webp"
DIMS = {"account": {"en": 1246, "it": 1246, "de": 1246, "fr": 1280}, "checkout-full": 1132, "checkout-partial": 1392}
IMGTXT = {
 "en": {"account": ("Store credit in the cliCHair account: available amount at the top of the page, details with history and expiring amounts (demo data)",
                    "Demo data. 1 The credit available, at the top of the page. 2 Details and history. 3 Expiring amounts, each with its own date."),
        "checkout-full": ("Checkout with store credit covering the whole order: box ticked, message and 0 CHF due (demo data)",
                    "Demo data. 1 Tick the box. 2 The order is covered by store credit. 3 Credit deducted, 0 CHF due."),
        "checkout-partial": ("Checkout with store credit covering part of the order: box ticked, amount still due paid with TWINT (demo data)",
                    "Demo data. 1 Tick the box. 2 Credit deducted and amount still due. 3 Choose another payment method for the rest.")},
 "it": {"account": ("Credito negozio nell'account cliCHair: importo disponibile in alto, dettaglio con storico e importi in scadenza (dati di prova)",
                    "Dati di prova. 1 Il credito disponibile, in alto nella pagina. 2 Dettaglio e storico. 3 Importi in scadenza, ognuno con la sua data."),
        "checkout-full": ("Checkout con il credito che copre tutto l'ordine: casella selezionata, messaggio e totale dovuto 0 CHF (dati di prova)",
                    "Dati di prova. 1 Seleziona la casella. 2 L'ordine è coperto dal credito. 3 Credito scalato, totale dovuto 0 CHF."),
        "checkout-partial": ("Checkout con il credito che copre una parte dell'ordine: casella selezionata, resto pagato con TWINT (dati di prova)",
                    "Dati di prova. 1 Seleziona la casella. 2 Credito scalato e totale dovuto che resta. 3 Scegli un altro metodo di pagamento per la differenza.")},
 "de": {"account": ("Shop-Guthaben im cliCHair Konto: verfügbarer Betrag oben auf der Seite, Details mit Verlauf und ablaufenden Beträgen (Beispieldaten)",
                    "Beispieldaten. 1 Das verfügbare Guthaben, oben auf der Seite. 2 Details und Verlauf. 3 Ablaufende Beträge, jeder mit eigenem Datum."),
        "checkout-full": ("Checkout, bei dem das Shop-Guthaben die ganze Bestellung deckt: Feld aktiviert, Meldung und fälliger Betrag 0 CHF (Beispieldaten)",
                    "Beispieldaten. 1 Feld aktivieren. 2 Die Bestellung ist durch das Guthaben gedeckt. 3 Guthaben abgezogen, fälliger Betrag 0 CHF."),
        "checkout-partial": ("Checkout, bei dem das Shop-Guthaben einen Teil der Bestellung deckt: Feld aktiviert, Rest mit TWINT bezahlt (Beispieldaten)",
                    "Beispieldaten. 1 Feld aktivieren. 2 Guthaben abgezogen und noch fälliger Betrag. 3 Für den Rest eine andere Zahlungsart wählen.")},
 "fr": {"account": ("Crédit en magasin dans le compte cliCHair~: montant disponible en haut de la page, détail avec historique et montants qui expirent (données de démonstration)",
                    "Données de démonstration. 1 Le crédit disponible, en haut de la page. 2 Détail et historique. 3 Montants qui expirent, chacun avec sa date."),
        "checkout-full": ("Paiement avec un crédit qui couvre toute la commande~: case cochée, message et montant dû de 0 CHF (données de démonstration)",
                    "Données de démonstration. 1 Cochez la case. 2 La commande est couverte par le crédit. 3 Crédit déduit, montant dû de 0 CHF."),
        "checkout-partial": ("Paiement avec un crédit qui couvre une partie de la commande~: case cochée, reste payé avec TWINT (données de démonstration)",
                    "Données de démonstration. 1 Cochez la case. 2 Crédit déduit et montant qui reste dû. 3 Choisissez un autre moyen de paiement pour la différence.")},
}

def build(lang):
    t = T[lang]; pre = t["pre"]
    B = lambda s: ent(s.replace("~", NB))
    P = lambda s: s.replace("~", NB)
    contact = '<a href="%s/pages/contact">%s</a>' % (pre, B(t["contact_txt"]))
    li = lambda pairs: "".join("<li><strong>%s</strong> %s</li>" % (B(x), B(y)) for x, y in pairs)
    h = ["<p>%s</p>" % B(t["intro"]),
         "<h2>%s</h2>" % B(t["h_what"]), "<ul>%s</ul>" % li(t["what"]),
         "<h2>%s</h2>" % B(t["h_who"]), "<ul>%s</ul>" % li(t["who"]),
         "<h2>%s</h2>" % B(t["h_exp"])] + ["<p>%s</p>" % B(p) for p in t["exp"][:1]]  # la regola "prima quello che scade prima" sta nella sezione del saldo
    def img(kind):
        alt, cap = IMGTXT[lang][kind]
        cap = cap.replace(". 1 ", ". \u2460 ").replace(". 2 ", ". \u2461 ").replace(". 3 ", ". \u2462 ")
        hgt = DIMS[kind][lang] if isinstance(DIMS[kind], dict) else DIMS[kind]
        return ('<p><img src="%s" alt="%s" width="2560" height="%d" loading="lazy" style="width:100%%;height:auto;display:block;border-radius:8px"></p>' % (CDN % (kind, lang), B(alt), hgt)
                + "\n\n<p><em>%s</em></p>" % B(cap))
    bh, bp, bl, bn = t["bal"]
    h += ["<h2>%s</h2>" % B(bh), "<p>%s</p>" % B(bp), "<ul>%s</ul>" % "".join("<li>%s</li>" % B(x) for x in bl), "<p>%s</p>" % B(bn), img("account")]
    h.append("<h2>%s</h2>" % B(t["h_how"]))
    h.append("<ol>%s</ol>" % li(t["how"]).replace("&lt;", "<").replace("&gt;", ">"))
    ci, cl = t["cases"]
    h += ["<p>%s</p>" % B(ci), "<ul>%s</ul>" % li(cl), img("checkout-full"), img("checkout-partial")]
    h.append("<p><em>%s</em></p>" % B(t["example"]))
    h += ["<h2>%s</h2>" % B(t["h_good"]), "<ul>%s</ul>" % li(t["good"]), "<h2>%s</h2>" % B(t["h_faq"])]
    for q, r in t["faq"]:
        h.append("<p><strong>%s</strong> %s</p>" % (B(q), B(r).replace("{contact}", contact)))
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": P(q), "acceptedAnswer": {"@type": "Answer", "text": P(r).replace("{contact}", P(t["contact_txt"]))}} for q, r in t["faq"]]}
    h.append('<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + "\n</script>")
    body = "\n\n".join(h)
    d = dict(title=P(t["title"]), summary_html="<p>%s</p>" % B(t["summary"]), body_html=body,
             meta_title=P(t["meta_title"]), meta_description=P(t["meta_desc"]), handle=t["handle"])
    txt = json.dumps(d, ensure_ascii=False)
    assert "—" not in txt and "–" not in txt
    for w in ("risarc", "Kulanz", "dommag", "goodwill", "senza scadenza", "kein Ablaufdatum", "pas de date", "no expiry"):
        assert w not in body.split("<script")[0], (lang, w)
    if lang == "de": assert "ß" not in txt
    if lang == "fr":
        assert not re.search(r"[^ ;] [:;?!]", re.sub(r"<[^>]+>", "", body.replace("&nbsp;", NB))), "spazio FR"
    print(lang, "title", len(d["title"]), "mt", len(d["meta_title"]), "md", len(d["meta_description"]), "sum", len(t["summary"]),
          "parole", len(re.sub(r"<[^>]+>", " ", body.split("<script")[0]).split()))
    return d

os.makedirs("out", exist_ok=True)
for L in T:
    json.dump(build(L), open("out/%s.json" % L, "w"), ensure_ascii=False, indent=1)
