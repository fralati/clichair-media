# Archivio degli articoli pubblicati (Stories e News)

Copia di sicurezza dei testi pubblicati su Shopify (Shopify non tiene la cronologia delle versioni degli articoli). Prima copia: `archive/articoli/2612191050/` (19.12.2026).

## Come rifarla
1. Admin API, risultato su file: `articles(first:100){ nodes { id handle title isPublished publishedAt updatedAt tags author{name} blog{handle} summary body image{url altText} seoTitle: metafield(namespace:"global",key:"title_tag"){value} seoDesc: metafield(namespace:"global",key:"description_tag"){value} } }`. Dal file estrarre `data.articles.nodes` in un JSON (lista).
2. Traduzioni a lotti di max 31 ID pubblicati, risultato su file: `translatableResourcesByIds(first:31, resourceIds:$ids){ nodes { resourceId it: translations(locale:"it"){key value outdated} de: translations(locale:"de"){key value outdated} fr: translations(locale:"fr"){key value outdated} } }`.
3. `python3 -I tools/archive_articles/build_archive.py <cartella repo> <AAMMGGhhmm> <articoli.json> <traduzioni_1.txt> <traduzioni_2.txt> ...` (i file di traduzione sono i risultati salvati dallo strumento, con il JSON dentro).
4. Controllare che ogni articolo abbia body EN e IT/DE/FR, commit e push.

Solo articoli pubblicati: il repository è pubblico, gli articoli nascosti non si archiviano qui.
