import json, sys, os, hashlib
D=''
def load(p):
    t=open(D+p).read(); s=t[t.index('{"data"'):]; s=s[:s.rindex('}')+1]
    d=json.loads(s)
    assert not d.get('errors'), d.get('errors')
    return d['data']
en=[n for n in json.load(open(sys.argv[3])) if n['isPublished']]
tr={}
for p in sys.argv[4:]:
    for n in load(p)['translatableResourcesByIds']['nodes']: tr[n['resourceId']]=n
out=sys.argv[1]; stamp=sys.argv[2]
base=os.path.join(out,'archive','articoli',stamp)
idx=[]
for n in en:
    t=tr[n['id']]
    rec={'id':n['id'],'blog':n['blog']['handle'],'exported':'2026-12-19 (Europe/Zurich)','en':n,
         'translations':{l:{x['key']:{'value':x['value'],'outdated':x['outdated']} for x in t[l]} for l in ('it','de','fr')}}
    sub='stories' if n['blog']['handle']=='blog' else 'news'
    num=n['id'].rsplit('/',1)[1]
    fn=f"{num}_{n['handle']}.json"
    os.makedirs(os.path.join(base,sub),exist_ok=True)
    open(os.path.join(base,sub,fn),'w').write(json.dumps(rec,ensure_ascii=False,indent=1))
    missing=[l for l in ('it','de','fr') if 'body_html' not in rec['translations'][l]]
    outd=[l for l in ('it','de','fr') if any(v['outdated'] for v in rec['translations'][l].values())]
    idx.append((sub,n['publishedAt'][:10],n['title'],num,fn,missing,outd))
idx.sort(key=lambda x:(x[0],x[1]))
L=[f"# Archivio articoli cliCHair ({stamp})","",
"Copia di tutti gli articoli **pubblicati** dei blog Hair Inside (Stories, handle `blog`) e News (handle `news`), letti da Shopify il 19.12.2026 con l'Admin API.",
"Ogni file JSON contiene: dati EN (titolo, handle, autore, tag, data, summary, body HTML, immagine, meta title e meta description) e traduzioni IT/DE/FR (chiavi Shopify `title`, `body_html`, `summary_html`, `handle`, `meta_title`, `meta_description` con il flag `outdated`).",
"Gli articoli nascosti non sono archiviati qui (repository pubblico). Per ripristinare un testo: `articleUpdate` per l'EN e `translationsRegister` con i digest attuali per IT/DE/FR.","",
"| Blog | Pubblicato | Titolo EN | Article ID | File | Note |","|---|---|---|---|---|---|"]
for sub,d,ti,num,fn,mi,od in idx:
    note=[]
    if mi: note.append('senza body tradotto: '+','.join(mi))
    if od: note.append('traduzione outdated: '+','.join(od))
    L.append(f"| {sub} | {d} | {ti.replace('|','/')} | {num} | `{sub}/{fn}` | {'; '.join(note)} |")
open(os.path.join(base,'README.md'),'w').write('\n'.join(L)+'\n')
print(len(idx),'articoli'); 
for r in idx:
    if r[5] or r[6]: print(r[0],r[3],r[2][:50],r[5],r[6])
