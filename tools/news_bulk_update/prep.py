"""Uso:
  python3 prep.py en ART            -> stampa le variables JSON (ASCII) per articleUpdate EN
  python3 prep.py tr ART DIGESTS    -> scrive tr_ART_{it,de,fr}.json (variables per translationsRegister), DIGESTS = file JSON {key: digest}
  python3 prep.py verify ART RESULTFILE -> confronta le traduzioni salvate da Shopify (file del risultato della query) con i file locali
"""
import json,sys,hashlib
IDS={'qo':1002279141757,'tyo':1006163820925,'grace':1002510844285,'vib':1002606133629,'planb':1000520712573}
mode,art=sys.argv[1],sys.argv[2]
gid=f'gid://shopify/Article/{IDS[art]}'
meta=json.load(open('planb_meta.json')) if art=='planb' else None
def body(l): return open(f'{art}_{l}.html').read()
if mode=='en':
    a={'body':body('en')}
    if meta:
        a['metafields']=[{'namespace':'global','key':'title_tag','type':'single_line_text_field','value':meta['en'][0]},
                         {'namespace':'global','key':'description_tag','type':'multi_line_text_field','value':meta['en'][1]}]
    s=json.dumps({'id':gid,'article':a},ensure_ascii=True)
    open(f'en_{art}.json','w').write(s); print('scritto',f'en_{art}.json',len(s),'caratteri; sha256 body EN',hashlib.sha256(body('en').encode()).hexdigest())
elif mode=='tr':
    dg=json.load(open(sys.argv[3]))
    for l in 'it','de','fr':
        t=[{'locale':l,'key':'body_html','value':body(l),'translatableContentDigest':dg['body_html']}]
        if meta:
            t+= [{'locale':l,'key':'meta_title','value':meta[l][0],'translatableContentDigest':dg['meta_title']},
                 {'locale':l,'key':'meta_description','value':meta[l][1],'translatableContentDigest':dg['meta_description']}]
        s=json.dumps({'resourceId':gid,'translations':t},ensure_ascii=True)
        open(f'tr_{art}_{l}.json','w').write(s); print('scritto',f'tr_{art}_{l}.json',len(s),'caratteri')
elif mode=='verify':
    d=json.load(open(sys.argv[3]))
    d=d.get('data',d); tr=d['translatableResource']
    ok=True
    for l in 'it','de','fr':
        got={x['key']:x for x in tr[l]}
        exp={'body_html':body(l)}
        if meta: exp.update(meta_title=meta[l][0],meta_description=meta[l][1])
        for k,v in exp.items():
            g=got.get(k); same = g and g['value']==v
            print(l,k,'IDENTICO' if same else 'DIVERSO','outdated=',g and g.get('outdated'))
            ok&=bool(same) and g.get('outdated') is False
        print(l,'altre chiavi outdated:',[k for k,x in got.items() if x.get('outdated')])
    if 'article' in d and d['article'] and 'body' in d['article']:
        print('EN body identico al file:', d['article']['body']==body('en'))
    print('ESITO','OK' if ok else 'ERRORE')
