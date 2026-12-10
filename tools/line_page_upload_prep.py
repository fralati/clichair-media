# Prepara le variabili per pageCreate / translationsRegister / verifica di una pagina linea (uso nella cartella di output di line_page_gen.py; handle e template sono quelli di Age Restore: adattarli per una nuova linea).
import json, sys, hashlib
M = json.load(open("meta.json"))
mode = sys.argv[1]
if mode == "create":
    en = open("en.html").read()
    v = {"page": {"title": M["en"]["title"], "handle": "nika-age-restore", "body": en, "isPublished": False,
                  "templateSuffix": "age-restore",
                  "metafields": [{"namespace": "global", "key": "title_tag", "type": "single_line_text_field", "value": M["en"]["meta_title"]},
                                 {"namespace": "global", "key": "description_tag", "type": "multi_line_text_field", "value": M["en"]["meta_description"]}]}}
    open("create.json", "w").write(json.dumps(v, ensure_ascii=True)); print("create.json", len(json.dumps(v, ensure_ascii=True)))
elif mode == "tr":
    page = sys.argv[2]; dg = json.load(open(sys.argv[3]))
    for l in ("it", "de", "fr"):
        vals = {"title": M[l]["title"], "body_html": open(f"{l}.html").read(), "meta_title": M[l]["meta_title"], "meta_description": M[l]["meta_description"]}
        tr = [{"locale": l, "key": k, "value": vals[k], "translatableContentDigest": dg[k]} for k in vals if k in dg]
        v = {"resourceId": page, "translations": tr}
        s = json.dumps(v, ensure_ascii=True); open(f"tr_{l}.json", "w").write(s); print(l, len(s), [t["key"] for t in tr])
elif mode == "verify":
    r = json.load(open(sys.argv[2]))["data"]
    en = r["page"]["body"]
    print("page", r["page"]["handle"], r["page"]["isPublished"], r["page"]["templateSuffix"])
    dig = {t["key"]: t["digest"] for t in r["translatableResource"]["translatableContent"]}
    print("EN sha == digest:", hashlib.sha256(en.encode()).hexdigest() == dig["body_html"], "keys", list(dig))
    for l in ("it", "de", "fr"):
        d = {t["key"]: t for t in r["translatableResource"][l]}
        exp = {"title": M[l]["title"], "body_html": open(f"{l}.html").read(), "meta_title": M[l]["meta_title"], "meta_description": M[l]["meta_description"]}
        print(l, {k: ("OK" if d.get(k, {}).get("value") == exp[k] else "DIFF") for k in exp}, {k: v["outdated"] for k, v in d.items()})
