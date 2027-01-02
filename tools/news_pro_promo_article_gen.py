# Articolo News "promo PRO 25% in credito" (2.1.2027). Legge i testi approvati dai due .md e scrive i corpi HTML.
# Uso: python3 tools/news_pro_promo_article_gen.py <bozza_it.md> <en_de_fr.md> <cartella_out>
import sys, re, json, html, os, hashlib
it_md, tr_md, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
NB = "\u00a0"


def ent(s):
    s = html.escape(s, quote=False)
    return "".join("&nbsp;" if c == NB else (c if ord(c) < 128 else "&%s;" % html.entities.codepoint2name[ord(c)] if ord(c) in html.entities.codepoint2name else "&#%d;" % ord(c)) for c in s)


def inline(s):
    s = ent(s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def table(rows):
    cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows if not re.match(r"^\|[-| ]+\|$", r)]
    tr = lambda r, t: "<tr>%s</tr>" % "".join("<%s>%s</%s>" % (t, inline(c), t) for c in r)
    return "<table><thead>%s</thead><tbody>%s</tbody></table>" % (tr(cells[0], "th"), "".join(tr(r, "td") for r in cells[1:]))


def body(md):
    o, faq, L, i = [], [], [x.rstrip() for x in md.strip().split("\n")], 0
    while i < len(L):
        l = L[i]
        grab = lambda rx: [L[j] for j in range(i, next((j for j in range(i, len(L)) if not re.match(rx, L[j])), len(L)))]
        if not l: i += 1; continue
        if l.startswith("## "): o.append("<h2>%s</h2>" % inline(l[3:])); i += 1
        elif l.startswith("|"): g = grab(r"\|"); o.append(table(g)); i += len(g)
        elif re.match(r"\d\. ", l): g = grab(r"\d\. "); o.append("<ol>%s</ol>" % "".join("<li>%s</li>" % inline(x[3:]) for x in g)); i += len(g)
        elif l.startswith("- "): g = grab("- "); o.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x[2:]) for x in g)); i += len(g)
        elif re.match(r"\[(Button|Pulsante): (.+?) → (\S+)\]", l):
            m = re.match(r"\[(Button|Pulsante): (.+?) → (\S+)\]", l)
            o.append('<p style="text-align:center;margin:28px 0"><a href="%s" style="display:inline-block;text-align:center;padding:14px 28px;border-radius:12px;font-weight:600;text-decoration:none;box-sizing:border-box;background:#1f1f1f;color:#fff;border:2px solid #1f1f1f;">%s</a></p>' % (m[3], ent(m[2]))); i += 1
        else:
            m = re.match(r"\*\*(.+?[?.])\*\* (.+)$", l)
            if m and not m[2].startswith("["):
                faq.append((m[1], re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m[2])))
                o.append("<h3>%s</h3><p>%s</p>" % (inline(m[1]), inline(m[2])))
            else: o.append("<p>%s</p>" % inline(l))
            i += 1
    assert len(faq) == 4, len(faq)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    js = json.dumps(ld, ensure_ascii=False).replace(NB, "\\u00a0")
    return "\n".join(o) + '\n<script type="application/ld+json">%s</script>' % js


def field(s, k): return re.search(r"\*\*%s%s?:\*\* (.+)" % (k, NB), s)[1].strip()


it = open(it_md).read(); tr = open(tr_md).read()
secs = {"it": it, **{k: re.search(r"(?ms)^# %s\n(.+?)(?=^---$|\Z)" % n, tr)[1] for k, n in (("en", "ENGLISH"), ("de", "DEUTSCH"), ("fr", "FRANÇAIS"))}}
SUM = {"en": "Until 28 February 2027, 25% of your PRO order comes back as store credit, to use on your next orders within 3 months.",
       "it": "Fino al 28 febbraio 2027 il 25% del tuo ordine PRO torna in credito negozio, da usare sugli ordini successivi entro 3 mesi.",
       "de": "Bis zum 28. Februar 2027 kommen 25% Ihrer PRO-Bestellung als Shop-Guthaben zurück, einlösbar innerhalb von 3 Monaten.",
       "fr": "Jusqu'au 28 février 2027, 25% de votre commande PRO reviennent en crédit en magasin, à utiliser dans les 3 mois."}
res = {}
for l, s in secs.items():
    if l == "it":
        b = s.split("\n---\n")[1]; h = "promo-pro-25-credito-negozio"; t = field(s, "Titolo")
    else:
        b = s.split(field(s, "Meta description"), 1)[1]; h = field(s, "Handle"); t = field(s, "Title")
    bd = body(b)
    d = dict(title=t, handle=h, summary_html="<p>%s</p>" % ent(SUM[l]), meta_title=field(s, "Meta title"), meta_description=field(s, "Meta description"), body_html=bd)
    pre = "" if l == "en" else "/" + l
    links = re.findall(r'href="([^"]+)"', bd)
    assert all(x.startswith(pre + "/") for x in links) and len(links) == 3, links
    assert "**" not in bd and "—" not in bd and "ß" not in bd and bd.count("<tr>") == 4 and bd.count("<li>") == 9
    open(f"{out}/body_{l}.html", "w").write(bd)
    json.dump(d, open(f"{out}/{l}.json", "w"), ensure_ascii=False, indent=1)
    print(l, len(t), len(d["meta_title"]), len(d["meta_description"]), links, "sha256:%s:%s/body_%s.html" % (hashlib.sha256(bd.encode()).hexdigest(), os.path.abspath(out), l))
