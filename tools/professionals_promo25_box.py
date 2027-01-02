#!/usr/bin/env python3
"""Riquadro promo PRO 25% per la pagina Professionals. Uso: box.py <cartella con en/it/de/fr.html dal live> add|remove -> out/<lingua>.html e out/<lingua>.json (json.dumps del corpo)."""
import sys,re,os,json
src,mode=sys.argv[1:3]
D="/mnt/project-files/knowledge/claude/2701021135_clichair-promo-pro-25-riquadro-professionals.md"
md=open(D).read(); EYE={"en":"PRO promo","it":"Promo PRO","de":"PRO-Promo","fr":"Promo PRO"}
A="<section class='cca-s' id='pro-steps'>"
os.makedirs(src+"/out",exist_ok=True)
for l in("en","it","de","fr"):
    b=open(f"{src}/{l}.html").read()
    if mode=="remove":
        n,c=re.subn(r"<section class='cca-s' id='pro-promo25'>.*?</section>","",b); assert c==1
    else:
        s=re.search(rf"^## {l.upper()}\n(.*?)(?=^## |\Z)",md,re.S|re.M).group(1)
        t,p,k,c=[x for x in s.strip().split("\n") if x]
        k,u=re.match(r"Link: (.*) > https://clichair.ch(\S+)",k).groups(); c=c.replace("In piccolo: ","")
        f=lambda x:re.sub(r" ([:;!?])","\u00a0\\1",x) if l=="fr" else x
        box=(f"<section class='cca-s' id='pro-promo25'><div class='cca-card cca-card-panel'><p class='cca-eye'>{EYE[l]}</p><h2 class='cca-t'>{f(t.strip('*'))}</h2>"
             f"<p class='cca-lead'>{f(p)}</p><p class='cca-btns'><a class='cca-link' href='{u}'>{f(k)}</a></p><p class='cca-small'>{f(c)}</p></div></section>")
        assert b.count(A)==1 and "pro-promo25" not in b and "ß" not in box and "—" not in box
        n=b.replace(A,box+A)
    open(f"{src}/out/{l}.html","w").write(n); open(f"{src}/out/{l}.json","w").write(json.dumps(n))
    print(l,len(b),"->",len(n))
