# Generatore delle pagine linea cliCHair (modello: pagina Liss Komplex, 8-10.12.2026).
# Stesso markup e stesso CSS delle pagine marchio (classi .cca, foglio About us su Shopify Files + <style> della pagina).
# Uso: python3 tools/line_page_gen.py <modulo_dati> <cartella_out>
#   es. python3 tools/line_page_gen.py tools/line_page_age_restore.py out/
# Il modulo dati definisce: PREFIX (classe e ancore, es. "agr"), COLL (handle collezione), EXTRA_CSS, T = {lang: {...}}.
# Scrive <out>/<lang>.html e <out>/meta.json ({lang: {title, meta_title, meta_description}}).
# Regole: nessun prezzo, nessun tempo di risposta, nessun claim non presente nelle schede; dati d'uso copiati dalle schede.
import importlib.util, json, os, re, sys

CSS_LINK = '<link rel="stylesheet" href="https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2611111452_clichair-about-us-v3.css?v=1794405203">'
# CSS comune delle pagine gamma (corpo + pseudo hero), generato con:  python3 tools/line_page_gen.py --css <file>
# Ogni modifica = file nuovo con nome AAMMGGhhmm (repository assets/ -> fileCreate dall'URL raw) e URL nuovo qui sotto.
RANGE_CSS_LINK = '<link rel="stylesheet" href="https://cdn.shopify.com/s/files/1/0275/5326/7850/files/2612101600_clichair-range-pages-v1.css?v=1796914322">'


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


def hero_css(p):
    c = (".cca.cca-P .cca-hero{position:relative!important;display:flex!important;align-items:center!important;justify-content:flex-end!important;min-height:clamp(440px,44vw,620px)!important;margin:0 0 28px!important;border-radius:var(--r,28px)!important;overflow:hidden!important;background:#1b1b1b!important;color:#fff!important}"
         ".cca.cca-P .cca-hero-media{position:absolute!important;inset:0!important;margin:0!important}"
         ".cca.cca-P .cca-hero-media img{display:block!important;width:100%!important;height:100%!important;object-fit:cover!important;object-position:var(--hero-pos,30% center)!important;margin:0!important;max-width:none!important}"
         ".cca.cca-P .cca-hero-media:after{content:''!important;position:absolute!important;inset:0!important;background:linear-gradient(270deg,rgba(0,0,0,.72) 0%,rgba(0,0,0,.55) 38%,rgba(0,0,0,.08) 72%,rgba(0,0,0,0) 100%)!important}"
         ".cca.cca-P .cca-hero-in{position:relative!important;z-index:1!important;width:min(560px,48%)!important;padding:48px 56px 48px 0!important}"
         ".cca.cca-P .cca-hero-eye{margin:0 0 14px!important;font-size:.78rem!important;font-weight:700!important;letter-spacing:.16em!important;text-transform:uppercase!important;color:rgba(255,255,255,.8)!important}"
         ".cca.cca-P .cca-hero h1{margin:0!important;color:#fff!important;font-family:var(--font-accent--family,inherit)!important;font-weight:900!important;font-size:clamp(3rem,6.2vw,6.2rem)!important;line-height:.86!important;letter-spacing:-.035em!important;text-transform:uppercase!important}"
         ".cca.cca-P .cca-hero h1 span{display:block!important;margin-top:12px!important;font-family:var(--font-body--family,inherit)!important;font-weight:400!important;font-size:clamp(1.25rem,2.3vw,2.2rem)!important;line-height:1.05!important;letter-spacing:-.01em!important}"
         ".cca.cca-P .cca-hero-pts{list-style:none!important;margin:24px 0 0!important;padding:0!important}"
         ".cca.cca-P .cca-hero-pts li{margin:0 0 6px!important;padding:0 0 0 26px!important;position:relative!important;font-weight:800!important;font-size:.98rem!important;line-height:1.25!important;text-transform:uppercase!important;letter-spacing:-.005em!important;color:#fff!important}"
         ".cca.cca-P .cca-hero-pts li:before{content:'\\2713'!important;position:absolute!important;left:0!important;top:0!important;color:#fff!important}"
         ".cca.cca-P .cca-hero-btns{display:flex!important;flex-wrap:wrap!important;gap:10px!important;margin:26px 0 0!important}"
         ".cca.cca-P .cca-hero-btns a{display:inline-flex!important;align-items:center!important;padding:13px 22px!important;border-radius:999px!important;font-size:.8rem!important;font-weight:700!important;letter-spacing:.04em!important;text-transform:uppercase!important;text-decoration:none!important}"
         ".cca.cca-P .cca-hero-btns .cca-h-shop{background:#fff!important;color:#333!important}"
         ".cca.cca-P .cca-hero-btns .cca-h-pro{background:#a02222!important;color:#fff!important}"
         ".cca.cca-P .cca-hero-note{margin:12px 0 0!important;font-size:.74rem!important;letter-spacing:.06em!important;text-transform:uppercase!important;color:rgba(255,255,255,.82)!important}"
         ".cca.cca-P .cca-hero-note a{color:#fff!important;text-decoration:underline!important;text-transform:none!important;letter-spacing:0!important;font-size:.82rem!important}"
         "@media (max-width:749px){.cca.cca-P .cca-hero{display:block!important;min-height:0!important;border-radius:20px!important}"
         ".cca.cca-P .cca-hero-media{position:relative!important;height:62vw!important;max-height:360px!important}"
         ".cca.cca-P .cca-hero-media:after{background:linear-gradient(0deg,rgba(27,27,27,1) 0%,rgba(27,27,27,0) 45%)!important}"
         ".cca.cca-P .cca-hero-in{width:auto!important;padding:4px 22px 26px!important;margin-top:-28px!important}"
         ".cca.cca-P .cca-hero-btns a{width:100%!important;justify-content:center!important}}")
    return c.replace("cca-P", "cca-" + p)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render_hero(D, t, L):
    """Pseudo hero delle pagine gamma (markup comune; stile nel CSS comune .cca-range)."""
    H = D.HERO; hh = t["hero"]
    srcset = ", ".join("%s&width=%d %dw" % (H["url"], w, w) for w in (800, 1200, 1600, 2048) if w <= H["w"])
    return ('<section class="cca-hero" style="--hero-pos:%s" aria-label="%s"><figure class="cca-hero-media"><img src="%s&width=1600" srcset="%s" sizes="(max-width: 749px) 100vw, 1300px" alt="%s" width="%d" height="%d" fetchpriority="high"></figure><div class="cca-hero-in"><p class="cca-hero-eye">%s</p><h1>%s<span>%s</span></h1><ul class="cca-hero-pts">%s</ul><p class="cca-hero-btns"><a class="cca-h-shop" href="%s">%s</a><a class="cca-h-pro" href="%s">%s</a></p><p class="cca-hero-note">%s · <a href="https://account.clichair.com">%s</a></p></div></section>'
            % (H.get("pos", "30% center"), esc(hh["title"]), H["url"], srcset, esc(hh["alt"]).replace('"', "&quot;"), H["w"], H["h"],
               esc(hh["eye"]), esc(hh["title"]), esc(hh["sub"]), "".join("<li>%s</li>" % esc(x) for x in hh["points"]),
               L("/collections/" + D.COLL), esc(hh["shop"]), L("/pages/pro-login"), esc(hh["pro"]), esc(hh["note"]), esc(hh["login"])))


def build(D, lang):
    t = D.T[lang]; P = D.PREFIX; pre = t["pre"]
    L = lambda path: pre + path
    fill = lambda s: s.format(**{k: L(v) for k, v in D.LINKS.items()})
    h = []
    h.append("<!-- cliCHair | %s page body v1 (%s). Language: %s. Sits below the theme hero (template page.%s). Edit via API only, never from the visual editor. Generator: clichair-media tools/line_page_gen.py + %s. -->"
             % (D.NAME.upper(), D.VERSION_DATE, lang.upper(), D.TEMPLATE, D.DATAFILE))
    h.append(CSS_LINK + RANGE_CSS_LINK)
    h.append("<style>%s</style>" % D.EXTRA_CSS.replace("cca-P", "cca-" + P))
    h.append('<div class="cca cca-range cca-%s">' % P)
    if getattr(D, "HERO", None):
        h.append(render_hero(D, t, L))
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
            if "http" not in m.group(0) and "&amp;" not in m.group(0):  # "&amp;" (es. Blonde & Silver) non e' punteggiatura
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
    if sys.argv[1] == "--css":
        open(sys.argv[2], "w").write("/* cliCHair | pagine gamma: regole comuni (corpo + pseudo hero). Generato da tools/line_page_gen.py --css. Usato con il CSS About us v3. */\n" + base_css("range") + hero_css("range") + "\n")
        sys.exit(0)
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
