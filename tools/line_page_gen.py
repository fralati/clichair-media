# Generatore delle pagine linea cliCHair (modello: pagina Liss Komplex, 8-10.12.2026).
# Stesso markup e stesso CSS delle pagine marchio (classi .cca, foglio About us su Shopify Files + <style> della pagina).
# Uso: python3 tools/line_page_gen.py <modulo_dati> <cartella_out>
#   es. python3 tools/line_page_gen.py tools/line_page_age_restore.py out/
# Il modulo dati definisce: PREFIX (classe e ancore, es. "agr"), COLL (handle collezione), EXTRA_CSS, T = {lang: {...}}.
# Scrive <out>/<lang>.html e <out>/meta.json ({lang: {title, meta_title, meta_description}}).
# Regole: nessun prezzo, nessun tempo di risposta, nessun claim non presente nelle schede; dati d'uso copiati dalle schede.
import importlib.util, json, os, re, sys

CSS_LINK = '<link rel="stylesheet" href="https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2611111452_clichair-about-us-v3.css?v=1794405203">'


def base_css(p):
    c = (".cca.cca-P{margin-top:8px!important}.cca.cca-P .cca-facts{grid-template-columns:repeat(4,minmax(0,1fr))!important;margin-top:0!important}"
         "@media (min-width:1001px){.cca.cca-P .cca-pillars{grid-template-columns:repeat(3,minmax(0,1fr))!important}}"
         ".cca.cca-P .cca-card .cca-eco{margin-top:10px!important}.cca.cca-P .cca-faq .cca-eco h3{font-size:1.02rem!important}"
         ".cca.cca-P .cca-intro .cca-btns{margin-top:18px!important}.cca.cca-P .cca-intro .cca-head{align-items:center!important}"
         ".cca.cca-P .cca-intro .cca-p+.cca-p{margin-top:14px!important}"
         ".cca.cca-P .cca-thumb{display:block!important;aspect-ratio:4/3!important;margin:0 0 16px!important;border-radius:16px!important;overflow:hidden!important;background:#fff!important;border:1px solid var(--line)!important}"
         ".cca.cca-P .cca-thumb img{display:block!important;width:100%!important;height:100%!important;object-fit:contain!important;margin:0!important}"
         ".cca.cca-P .cca-thumb.cca-cover img{object-fit:cover!important}.cca.cca-P .cca-pillar-dark .cca-thumb{border-color:transparent!important}"
         ".cca.cca-P .cca-band-img{margin:0!important;border-radius:var(--r)!important;overflow:hidden!important;aspect-ratio:21/8!important;background:var(--panel)!important}"
         ".cca.cca-P .cca-band-img img{display:block!important;width:100%!important;height:100%!important;object-fit:cover!important;margin:0!important}"
         "@media (max-width:640px){.cca.cca-P .cca-band-img{aspect-ratio:4/3!important;border-radius:20px!important}.cca.cca-P .cca-facts{grid-template-columns:repeat(2,minmax(0,1fr))!important}}"
         ".cca.cca-P .cca-note{color:#5f5f5f!important;opacity:1!important}")
    return c.replace("cca-P", "cca-" + p)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(D, lang):
    t = D.T[lang]; P = D.PREFIX; pre = t["pre"]
    L = lambda path: pre + path
    fill = lambda s: s.format(**{k: L(v) for k, v in D.LINKS.items()})
    h = []
    h.append("<!-- cliCHair | %s page body v1 (%s). Language: %s. Sits below the theme hero (template page.%s). Edit via API only, never from the visual editor. Generator: clichair-media tools/line_page_gen.py + %s. -->"
             % (D.NAME.upper(), D.VERSION_DATE, lang.upper(), D.TEMPLATE, D.DATAFILE))
    h.append(CSS_LINK)
    h.append("<style>%s%s</style>" % (base_css(P), D.EXTRA_CSS.replace("cca-P", "cca-" + P)))
    h.append('<div class="cca cca-%s">' % P)
    h.append('<ul class="cca-facts">' + "".join('<li><b>%s</b><span>%s</span></li>' % (esc(b), esc(s)) for b, s in t["facts"]) + "</ul>")
    nav = t["nav"]
    ids = ["%s-line" % P, "%s-proto" % P, "%s-products" % P, "%s-faq" % P]
    h.append('<nav class="cca-idx" aria-label="%s"><span class="cca-idx-l">%s</span>' % (esc(nav[0]), esc(nav[0])) +
             "".join('<a href="#%s"><b>0%d</b>%s</a>' % (ids[i], i + 1, esc(nav[i + 1])) for i in range(4)) + "</nav>")
    # 01
    h.append('<section class="cca-s cca-intro" id="%s"><div class="cca-head"><div><p class="cca-eye"><b>01</b> %s</p><h2 class="cca-t">%s</h2></div><div>'
             % (ids[0], esc(nav[1]), esc(t["h1"])))
    for p in t["intro"]:
        h.append('<p class="cca-p">%s</p>' % fill(p))
    h.append('<p class="cca-btns"><a class="cca-btn cca-btn-dark" href="%s">%s</a></p></div></div></section>' % (L("/collections/" + D.COLL), esc(t["shop"])))
    # 02
    h.append('<section class="cca-s" id="%s"><div class="cca-2col"><div class="cca-sticky"><p class="cca-eye"><b>02</b> %s</p><h2 class="cca-t">%s</h2><p class="cca-lead">%s</p><p class="cca-note">%s</p></div><div><ul class="cca-tl">'
             % (ids[1], esc(nav[2]), esc(t["h2"]), esc(t["lead2"]), esc(t["note"])))
    for k, title, txt in t["steps"]:
        h.append('<li><span class="cca-tl-k">%s</span><h3>%s</h3><p>%s</p></li>' % (esc(k), esc(title), fill(txt)))
    h.append("</ul></div></div></section>")
    # fascia immagine
    b = D.BAND
    h.append('<section class="cca-s"><figure class="cca-band-img"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy"></figure></section>'
             % (b["url"], esc(t["band_alt"]).replace('"', "&quot;"), b["w"], b["h"]))
    # 03
    h.append('<section class="cca-s" id="%s"><div class="cca-head"><div><p class="cca-eye"><b>03</b> %s</p><h2 class="cca-t">%s</h2></div><p class="cca-lead">%s</p></div><div class="cca-pillars" aria-label="%s">'
             % (ids[2], esc(nav[3]), esc(t["h3"]), esc(t["lead3"]), esc(t["pillars_label"])))
    for i, c in enumerate(t["cards"]):
        img = D.CARDS[i]
        dark = " cca-pillar-dark" if img.get("dark") else ""
        cover = " cca-cover" if img.get("cover") else ""
        href = L(img["href"])
        h.append('<div class="cca-pillar%s"><a class="cca-thumb%s" href="%s" tabindex="-1" aria-hidden="true"><img src="%s" alt="%s" width="480" height="480" loading="lazy"></a><h3>%s</h3><p class="cca-sub">%s</p><ul>%s</ul><a class="cca-link%s" href="%s">%s</a></div>'
                 % (dark, cover, href, img["url"], esc(c["alt"]).replace('"', "&quot;"), esc(c["title"]), esc(c["sub"]),
                    "".join("<li>%s</li>" % fill(x) for x in c["li"]), " cca-link-w" if img.get("dark") else "", href, esc(c["link"])))
    h.append("</div></section>")
    # 04
    h.append('<section class="cca-s cca-faq" id="%s"><div class="cca-2col"><div class="cca-sticky"><p class="cca-eye"><b>04</b> %s</p><h2 class="cca-t">%s</h2><p class="cca-lead">%s</p></div><div><ul class="cca-eco">'
             % (ids[3], esc(nav[4]), esc(t["h4"]), esc(t["lead4"])))
    for i, (q, a) in enumerate(t["faq"]):
        h.append('<li><details%s><summary><h3>%s</h3></summary><div class="cca-dd"><p>%s</p></div></details></li>' % (" open" if i == 0 else "", esc(q), esc(a)))
    h.append("</ul></div></div></section>")
    # chiusura
    f = t["final"]
    h.append('<section class="cca-s" id="%s-access"><div class="cca-band cca-band-dark cca-final"><div><h2 class="cca-t">%s</h2><p class="cca-p">%s</p><p class="cca-final-links">%s</p></div><p class="cca-btns"><a class="cca-btn cca-btn-light" href="%s">%s</a><a class="cca-btn cca-btn-ghost" href="%s">%s</a></p></div></section>'
             % (P, esc(f["h"]), esc(f["p"]), fill(f["links"]), L("/pages/pro-login"), esc(f["pro"]), L("/collections/" + D.COLL), esc(t["shop"])))
    h.append("</div>")
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    h.append('<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False, separators=(",", ":")))
    return "\n".join(h)


def check(lang, html_s, meta):
    errs = []
    vis = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", "", html_s, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", vis)
    for bad in ("—", "–", "CHF", "%", "1-24", "24 h", "Liechtenstein", "exclusive", "esclusiv", "exklusiv", "exclusif"):
        if bad in txt or any(bad in v for v in meta.values()):
            errs.append("vietato: " + bad)
    if lang == "de" and ("ß" in html_s or any("ß" in v for v in meta.values())):
        errs.append("eszett")
    if lang == "fr":
        for m in re.finditer(r".{10}[^ ][:;?!](\s|<|$)", txt):
            if "http" not in m.group(0):
                errs.append("FR spazio: " + m.group(0))
        for k, v in meta.items():
            if re.search(r" [:;?!]", v):
                errs.append("FR spazio in " + k)
    if "{" in txt:
        errs.append("segnaposto")
    if len(meta["meta_title"]) > 62: errs.append("meta_title %d" % len(meta["meta_title"]))
    if len(meta["meta_description"]) > 158: errs.append("meta_description %d" % len(meta["meta_description"]))
    return errs


if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("data", sys.argv[1])
    D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    metas = {}
    ok = True
    for lang in ("en", "it", "de", "fr"):
        s = build(D, lang)
        t = D.T[lang]
        meta = {"title": t["page_title"], "meta_title": t["meta_title"], "meta_description": t["meta_description"]}
        e = check(lang, s, meta)
        words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", "", s, flags=re.S)).split())
        print(lang, "len", len(s), "parole", words, "meta", len(meta["meta_title"]), len(meta["meta_description"]), "errori", e)
        ok = ok and not e
        open(os.path.join(out, lang + ".html"), "w").write(s)
        metas[lang] = meta
    json.dump(metas, open(os.path.join(out, "meta.json"), "w"), ensure_ascii=False, indent=1)
    sys.exit(0 if ok else 1)
