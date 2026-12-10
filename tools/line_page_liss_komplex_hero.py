# Pseudo hero della pagina gamma Liss Komplex (10.12.2026): inserito nel corpo esistente (generatore pagine marchio v1)
# senza rigenerare il resto. Uso: python3 tools/line_page_liss_komplex_hero.py <cartella con en.html it.html de.html fr.html> <cartella out>
# Il corpo di partenza deve essere quello salvato su Shopify (letto via API).
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("gen", os.path.join(HERE, "line_page_gen.py"))
G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
NB = " "


class D:
    COLL = "liss-komplex"
    HERO = {"url": "https://cdn.shopify.com/s/files/1/0275/5326/7850/files/clichair_liss-frizzy-hair_02.png?v=1777835266", "w": 2816, "h": 1536, "pos": "34% 28%"}


HERO = {
    "en": dict(eye="Edelstein · Smoothing system", title="Liss Komplex", sub="Smoothing treatment",
               points=["Glyoxylic acid, keratin and collagen", "pH-controlled salon protocol", "Hydra Shampoo and Mask for home"],
               shop="Shop the range", pro="Activate your PRO account", note="Free · online verification", login="Already registered? Log in",
               alt="A woman with smooth, straight, shoulder-length brown hair"),
    "it": dict(eye="Edelstein · Sistema lisciante", title="Liss Komplex", sub="Trattamento lisciante",
               points=["Acido gliossilico, cheratina e collagene", "Protocollo in salone a pH controllato", "Hydra Shampoo e Mask per casa"],
               shop="Acquista la gamma", pro="Attiva il tuo account PRO", note="Gratis · verifica online", login="Già registrato? Accedi",
               alt="Una donna con i capelli castani lisci all'altezza delle spalle"),
    "de": dict(eye="Edelstein · Glättungssystem", title="Liss Komplex", sub="Glättungsbehandlung",
               points=["Glyoxylsäure, Keratin und Kollagen", "pH-kontrolliertes Salonprotokoll", "Hydra Shampoo und Mask für zu Hause"],
               shop="Sortiment kaufen", pro="PRO-Konto aktivieren", note="Kostenlos · Online-Prüfung", login="Bereits registriert? Anmelden",
               alt="Eine Frau mit glatten, schulterlangen braunen Haaren"),
    "fr": dict(eye="Edelstein · Système de lissage", title="Liss Komplex", sub="Traitement lissant",
               points=["Acide glyoxylique, kératine et collagène", "Protocole salon à pH contrôlé", "Hydra Shampoo et Mask pour la maison"],
               shop="Acheter la gamme", pro="Activez votre compte PRO", note="Gratuit · vérification en ligne", login="Déjà inscrit" + NB + "? Se connecter",
               alt="Une femme aux cheveux châtains lisses, coupés aux épaules"),
}
PRE = {"en": "", "it": "/it", "de": "/de", "fr": "/fr"}

if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for lang in ("en", "it", "de", "fr"):
        s = open(os.path.join(src, lang + ".html")).read()
        assert "cca-hero" not in s, "hero già presente"
        pre = PRE[lang]
        hero = G.render_hero(D, {"hero": HERO[lang]}, lambda path: pre + path)
        q = '"' if lang == "en" else "'"
        div = "<div class=%scca cca-lkx%s>" % (q, q)
        assert s.count(div) == 1, (lang, "div")
        s = s.replace(div, "<div class=%scca cca-range cca-lkx%s>" % (q, q) + hero, 1)
        i = s.index("</style>")
        link_end = s.rfind(">", 0, s.index("<style>")) + 1
        s = s[:link_end] + G.RANGE_CSS_LINK + s[link_end:]
        open(os.path.join(out, lang + ".html"), "w").write(s)
        print(lang, len(s))
