# Compito: aggiornare un articolo del blog Shopify (EN + traduzioni IT/DE/FR) con testi già pronti

Cartella: <cartella di lavoro con i file ART_{en,it,de,fr}.html e prep.py> (sigla articolo ART indicata nel messaggio).
Prima carica gli strumenti: ToolSearch con query "select:mcp__Shopify__graphql_query,mcp__Shopify__graphql_mutation".
Il negozio collegato deve essere cliCHair.ch: NON usare mai switch-shop.

REGOLA FONDAMENTALE: i valori da inviare sono nei file JSON già pronti (stringhe con escape ASCII, es.   per gli spazi non separabili). Leggi il file con Bash `cat` e passa il suo contenuto ESATTAMENTE come oggetto `variables` della chiamata, carattere per carattere, senza correggere, riformulare, tradurre o "sistemare" nulla (le sequenze  , è, 👉 ecc. vanno copiate così come sono). Non modificare i file .html né prep.py.

Passi:
1. `cd` nella cartella; `python3 prep.py en ART` (crea en_ART.json). `cat en_ART.json`.
2. graphql_mutation:
   mutation($id: ID!, $article: ArticleUpdateInput!){ articleUpdate(id:$id, article:$article){ article{ id } userErrors{ field message } } }
   variables = contenuto di en_ART.json. Se userErrors non è vuoto, fermati e riporta l'errore.
3. graphql_query (digest freschi, solo chiavi e digest):
   query($id:ID!){ translatableResource(resourceId:$id){ translatableContent{ key digest } } }
   Salva con Bash in digests_ART.json un oggetto {"body_html":"…","meta_title":"…","meta_description":"…"} con i digest restituiti (64 caratteri esadecimali, copiati interi).
4. `python3 prep.py tr ART digests_ART.json` (crea tr_ART_it.json, tr_ART_de.json, tr_ART_fr.json).
5. Per ogni lingua, una chiamata separata (it, poi de, poi fr), variables = contenuto del file:
   mutation($resourceId: ID!, $translations: [TranslationInput!]!){ translationsRegister(resourceId:$resourceId, translations:$translations){ translations{ key locale } userErrors{ field message } } }
6. Verifica: graphql_query (il campo products serve solo a far salvare il risultato su file):
   query($id:ID!){ article(id:$id){ body } translatableResource(resourceId:$id){ it: translations(locale:"it"){ key value outdated } de: translations(locale:"de"){ key value outdated } fr: translations(locale:"fr"){ key value outdated } } products(first:80){ nodes{ descriptionHtml } } }
   Il risultato finisce in un file: lancia `python3 prep.py verify ART <percorso del file>`.
   L'EN può risultare "non identico" per la normalizzazione di Shopify: in quel caso mostra con python le differenze (difflib, solo le righe diverse) e riportale. Le traduzioni devono essere IDENTICHE e outdated=False. Se una lingua è DIVERSA, ripeti una sola volta la sua registrazione (passi 5-6) copiando di nuovo il file con più attenzione.
7. Rispondi in italiano, brevissimo: esito di ogni passo, digest body_html nuovo, output di verify, eventuali differenze EN.

## Note d'uso (giro News del 3.12.2026)
- Preparare per ogni articolo i file `ART_en.html`, `ART_it.html`, `ART_de.html`, `ART_fr.html` (body completi già modificati, partendo dai valori letti da Shopify) e aggiungere la sigla con l'ID in `IDS` dentro prep.py; per i meta, un file `planb_meta.json`-like ({lingua: [meta title, meta description]}) e la sigla nel controllo `meta`.
- Un agente per articolo, in parallelo, con questo file come istruzioni. I JSON con escape ASCII evitano errori su spazi non separabili, emoji e caratteri invisibili.
