# Render della cartella colori dell'Ordine rapido v2.0 (blocco ai_gen_block_d2f64aa, live v3 r4.5.0.11) per l'articolo News.
# Markup ricostruito 1:1 da chartHtml/chipHtml/devHtml del blocco, CSS copiato dal blocco (righe 745-911) con le impostazioni
# del modello index.context.b2b-zone-0 (colori), dati: prodotti ACTIVE delle collezioni vibrant-colors e grace-colors (30.11.2026).
# Stelle e quantita' = cliente di esempio. Nessun prezzo visibile nella cartella.
import json, re, html, asyncio, os
from playwright.async_api import async_playwright

VIB = """.COM19 Agate|01 Toner Ash|09 Toner Blue|1.0 Black|1.90 Blue Black|1.99 Cobalt Black|10.+ Intense Ultra Light Blond|10.0 x|10.1 x|10.11 x|10.13 x|10.28 x|10.3 x|10.38 x|10.43 x|2.0 x|3.0 x|3.20 x|3.6 x|4.+ x|4.0 x|4.1 x|4.20 x|4.27 x|4.3 x|4.52 x|4.56 x|4.6 x|4.71 x|4.84 x|5.+ x|5.0 x|5.1 x|5.11 x|5.20 x|5.3 x|5.32 x|5.4 x|5.43 x|5.56 x|5.6 x|5.64 x|5.7 x|5.74 x|5.85 x|6.+ x|6.0 x|6.1 x|6.29 x|6.3 x|6.38 x|6.4 x|6.43 x|6.45 x|6.57 x|6.6 x|6.62 x|6.64 x|6.7 x|6.80 x|7.+ x|7.0 x|7.1 x|7.11 x|7.13 x|7.23 x|7.25 x|7.3 x|7.38 x|7.4 x|7.43 x|7.45 x|7.6 x|7.62 x|7.64 x|7.67 x|7.7 x|7.86 x|8.+ x|8.0 x|8.1 x|8.13 x|8.23 x|8.3 x|8.38 x|8.4 x|8.43 x|8.45 x|8.6 x|8.64 x|8.7 x|8.72 x|8.74 x|9.+ x|9.0 x|9.1 x|9.11 x|9.23 x|9.3 x|9.38 x|9.43 x|90.0 x|90.1 x|90.2 x|90.3 x|90.4 x|90.82 x"""
VIB = [(s.split(' ', 1)[0], s.split(' ', 1)[1] if ' ' in s else '', 100) for s in VIB.split('|')]
GRA60 = "1.0 10.0 10.1 100 11.19 11.20 1B 3.0 4.0 4.5 4.7 5.1 5.22 5.3 5.53 5.6 5.64 5.7 5.82 6.0 6.1 6.22 6.3 6.33 6.44 6.53 6.6 6.62 6.7 6.71 6.82 7.1 7.3 7.33 7.4 7.44 7.6 7.7 7.71 8.0 8.1 8.3 8.33 8.7 8.71 9.0 9.1 9.71 Pearl Silver".split()
GRA100 = "10.11 4.07 5.0 5.03 5.07 5.11 5.62 5.66 5.71 6.0 6.03 6.07 6.11 6.66 7.0 7.03 7.07 7.11 7.66 8.03 8.11 9.03 9.11".split()
GRA = [(c, 'Rose' if c == 'Pearl' else '', 60) for c in GRA60] + [(c, '', 100) for c in GRA100]
DEVS = {'vibrant': [0, 10, 20, 30, 40], 'grace': [5, 10, 20, 30, 40]}
FAM = {'grace': dict(name='Grace Color', dev='Activators', base=1.5, alt={'100': 2, 'Pearl': 2, 'Silver': 2, '11.19': 2, '11.20': 2}, names=True),
       'vibrant': dict(name='Vibrant Color', dev='Oxidizer', base=1, alt={'90.0': 1.5, '90.1': 1.5, '90.2': 1.5, '90.82': 2}, names=False)}

T = {
 'en': dict(viewList='List', viewChart='Colour chart', write='Type your order', share='Share', repeat='Repeat last order', chartHint='Tap a shade to add one tube. ★ = shades you have already ordered.',
            tone='Level', developers='{d} developers', devTitle='Developer', devP='To use the {f} tubes in this order ({n}) you need about {q} of {d}. Mix {m}; {e} for the shades that require it. In this order: {h}.',
            devNone='no bottle', devMiss='About {q} missing, 1000 ml bottles: {k}. Choose the volumes:', dec='.', refl=["Natural","Ash","Violet","Golden","Copper","Mahogany","Red","Brown","Beige","Pearl"]),
 'it': dict(viewList='Lista', viewChart='Cartella colori', write="Scrivi l'ordine", share='Condividi', repeat='Ripeti ultimo ordine', chartHint='Tocca una nuance per aggiungere un tubo. ★ = nuance che hai già ordinato.',
            tone='Tono', developers='Ossidanti {d}', devTitle='Ossidante', devP='Per usare i tubi {f} di questo ordine ({n}) servono circa {q} di {d}. Miscela {m}; {e} per le nuance che lo richiedono. In questo ordine: {h}.',
            devNone='nessun flacone', devMiss='Mancano circa {q}, cioè flaconi da 1000 ml: {k}. Scegli i volumi:', dec=',', refl=["Naturale","Cenere","Viola","Dorato","Rame","Mogano","Rosso","Marrone","Beige","Perla"]),
 'de': dict(viewList='Liste', viewChart='Farbkarte', write='Bestellung schreiben', share='Teilen', repeat='Letzte Bestellung wiederholen', chartHint='Tippen Sie auf eine Nuance, um eine Tube hinzuzufügen. ★ = bereits bestellte Nuancen.',
            tone='Tonhöhe', developers='Oxidanten {d}', devTitle='Oxidant', devP='Für die {f} Tuben dieser Bestellung ({n}) brauchen Sie etwa {q} {d}. Mischung {m}; {e} für die Nuancen, die es verlangen. In dieser Bestellung: {h}.',
            devNone='keine Flasche', devMiss='Es fehlen etwa {q}, Flaschen zu 1000 ml: {k}. Wählen Sie die Volumen:', dec='.', refl=["Natur","Asch","Violett","Gold","Kupfer","Mahagoni","Rot","Braun","Beige","Perl"]),
 'fr': dict(viewList='Liste', viewChart='Nuancier', write='Écrire la commande', share='Partager', repeat='Répéter la dernière commande', chartHint='Touchez une nuance pour ajouter un tube. ★ = nuances déjà commandées.',
            tone='Hauteur de ton', developers='Oxydants {d}', devTitle='Oxydant', devP='Pour utiliser les tubes {f} de cette commande ({n}), il faut environ {q} de {d}. Mélange {m} ; {e} pour les nuances qui le demandent. Dans cette commande : {h}.',
            devNone='aucun flacon', devMiss='Il manque environ {q}, flacons de 1000 ml : {k}. Choisissez les volumes :', dec=',', refl=["Naturel","Cendré","Violet","Doré","Cuivré","Acajou","Rouge","Marron","Beige","Perle"]),
}
STARS = {'vibrant': {'4.0', '5.0', '5.3', '6.0', '6.1', '6.3', '7.0', '7.1', '7.3', '7.4', '8.0', '8.1', '8.3', '9.0', '9.1', '10.0', '10.1'},
         'grace': {'5.0', '6.0', '6.1', '7.0', '7.1', '7.3', '8.0', '8.1', '9.0'}}
QTY = {'vibrant': {'7.0': 2, '7.1': 1, '8.0': 1}, 'grace': {}}

esc = lambda s: html.escape(str(s), quote=True)
def fmt(s, **o): return re.sub(r'\{(\w+)\}', lambda m: str(o.get(m.group(1), '')), s)

def items(fam):
    out = []
    for code, cname, ml in (VIB if fam == 'vibrant' else GRA):
        k = re.match(r'^(\d{1,2})\.(\d{1,3}|\+)$', code)
        out.append(dict(code=code, cname=cname, ml=ml, lv=int(k.group(1)) if k else 0, rf=k.group(2) if k else ''))
    return out

def chip(x, fam, dev=None):
    if dev is not None:
        return f'<span class="cc-qo__cw"><button type="button" class="cc-qo__cp"><b>{dev} vol</b> <i>1000 ml</i></button><span class="cc-qo__cq"></span></span>'
    q = QTY[fam].get(x['code'], 0) if x['lv'] else 0
    mine = x['code'] in STARS[fam] and (fam == 'vibrant' or x['ml'] == 60 or x['code'] in ('5.0', '7.0'))
    sub = f"{x['ml']} ml" if x['lv'] else (x['cname'] or f"{x['ml']} ml")
    cls = 'cc-qo__cw' + (' is-on' if q else '') + (' is-mine' if mine else '')
    return (f'<span class="{cls}"><button type="button" class="cc-qo__cp"><b>{esc(x["code"])}</b> <i>{esc(sub)}</i></button>'
            f'<span class="cc-qo__cq">{q or ""}</span><button type="button" class="cc-qo__cm"{"" if q else " hidden"}>−</button></span>')

def rfv(x): return 99 if x['rf'] == '+' else int(x['rf'])

def chart(l, fam, show_dev_hint):
    t, F = T[l], FAM[fam]
    allx = items(fam); reg = [x for x in allx if x['lv']]
    lvs = sorted({x['lv'] for x in reg}); cols = sorted({x['rf'][0] for x in reg}, key=lambda c: 99 if c == '+' else int(c))
    h = '<div class="cc-qo__chart"><div class="cc-qo__cbar"><div class="cc-qo__seg" role="group">'
    h += ''.join(f'<button type="button" aria-pressed="{"true" if k == fam else "false"}">{FAM[k]["name"]}</button>' for k in ('grace', 'vibrant'))
    h += f'</div><p>{esc(t["chartHint"])}</p></div>'
    h += f'<div class="cc-qo__csc"><table class="cc-qo__ct"><thead><tr><th scope="col">{esc(t["tone"])}</th>'
    h += ''.join(f'<th scope="col">{(esc(t["refl"][int(c)]) + " ") if F["names"] and c != "+" else ""}<small>.{c}</small></th>' for c in cols) + '</tr></thead><tbody>'
    for lv in lvs:
        h += f'<tr><th scope="row">{lv}</th>' + ''.join('<td>' + ''.join(chip(x, fam) for x in sorted([x for x in reg if x['lv'] == lv and x['rf'][0] == c], key=lambda x: (rfv(x), x['ml']))) + '</td>' for c in cols) + '</tr>'
    h += '</tbody></table></div>'
    h += f'<div class="cc-qo__csec"><h3>{esc(fmt(t["developers"], d=F["dev"]))}</h3>' + ''.join(chip(None, fam, v) for v in DEVS[fam]) + '</div>'
    if show_dev_hint:
        tubes = sum(QTY[fam].values()); need = sum(q * 100 * F['alt'].get(c, F['base']) for c, q in QTY[fam].items())
        lit = lambda ml: f'{int(round(ml / 10) * 10)} ml' if ml < 1000 else f'{ml / 1000:.1f}'.replace('.', t['dec']) + ' l'
        mix = lambda r: '1:' + str(r).replace('.', t['dec'])
        exc = ' / '.join(mix(v) for v in dict.fromkeys(F['alt'].values()))
        hp = f'<p><b>{esc(t["devTitle"])}.</b> ' + esc(fmt(t['devP'], n=tubes, f=F['name'], q=lit(need), d=F['dev'], m=mix(F['base']), e=exc, h=t['devNone'])) + '</p>'
        hp += '<p>' + esc(fmt(t['devMiss'], q=lit(need), k=-(-int(need) // 1000))) + '</p><div class="cc-qo__drow">' + ''.join(f'<button type="button" class="cc-qo__ghost">+ {v} vol</button>' for v in DEVS[fam]) + '</div>'
        h += f'<div class="cc-qo__hint">{hp}</div>'
    return h + '</div>'

CSS = """*{box-sizing:border-box}html,body{margin:0;background:#ecebe5}body{font-family:'Inter',sans-serif;color:#333;-webkit-font-smoothing:antialiased;font-size:14px}
#shot{width:WIDTHpx;padding:28px;background:#ecebe5}
.cc-qo{--cc-q-text:#333333;--cc-q-muted:rgba(51,51,51,.72);--cc-q-red:#a20000;--cc-q-border:#e2dfd8;--cc-q-hair:rgba(226,223,216,.55);--cc-q-bg:#ffffff;--cc-q-soft:#f3f1ec;--cc-q-accent:#333333;--cc-q-accent-text:#ffffff;--cc-q-radius:24px;--cc-q-pad:20px;
 box-sizing:border-box;padding:28px;background:#f3f1ec;border-radius:32px;color:#333}
.cc-qo button{font-family:inherit;cursor:pointer}
.cc-qo .cc-qo__box{background:var(--cc-q-bg);border:1px solid var(--cc-q-border);border-radius:var(--cc-q-radius);padding-bottom:16px}
.cc-qo .cc-qo__bar{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:14px var(--cc-q-pad) 0}
.cc-qo .cc-qo__acts{margin-left:auto;display:flex;gap:8px}
.cc-qo .cc-qo__seg{display:inline-flex;background:var(--cc-q-soft);border-radius:999px;padding:3px}
.cc-qo .cc-qo__seg button{border:0;background:transparent;color:var(--cc-q-text);padding:6px 14px;border-radius:999px;font-weight:700;font-size:12px;text-transform:uppercase;letter-spacing:.05em;white-space:nowrap}
.cc-qo .cc-qo__seg button[aria-pressed="true"]{background:var(--cc-q-accent);color:var(--cc-q-accent-text)}
.cc-qo .cc-qo__ghost{border:1px solid var(--cc-q-text);background:var(--cc-q-bg);color:var(--cc-q-text);border-radius:999px;padding:7px 14px;font-weight:700;font-size:12px;text-transform:uppercase;letter-spacing:.05em;white-space:nowrap;min-height:36px}
.cc-qo .cc-qo__chart{padding:0 var(--cc-q-pad) 6px;border-top:1px solid var(--cc-q-border);padding-top:12px;margin-top:14px}
.cc-qo .cc-qo__cbar{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:10px}
.cc-qo .cc-qo__cbar p{margin:0;font-size:13px;color:var(--cc-q-muted)}
.cc-qo .cc-qo__csc{overflow-x:hidden;border:1px solid var(--cc-q-hair);border-radius:10px}
.cc-qo .cc-qo__ct{border-collapse:separate;border-spacing:0;width:100%;margin:0}
.cc-qo .cc-qo__ct th,.cc-qo .cc-qo__ct td{border:0;border-bottom:1px solid var(--cc-q-hair);padding:6px 4px;vertical-align:middle;text-align:left;background:var(--cc-q-bg)}
.cc-qo .cc-qo__ct tr:last-child>*{border-bottom:0}
.cc-qo .cc-qo__ct thead th{font-size:12px;color:var(--cc-q-muted);font-weight:600;background:var(--cc-q-soft);white-space:nowrap;padding:8px}
.cc-qo .cc-qo__ct thead th small{font-weight:500;font-size:12px}
.cc-qo .cc-qo__ct tbody th{position:sticky;left:0;background:var(--cc-q-soft);font-size:15px;width:46px;min-width:46px;text-align:center;z-index:1;border-right:1px solid var(--cc-q-hair)}
.cc-qo .cc-qo__ct td{min-width:78px;white-space:nowrap}
.cc-qo .cc-qo__cw{position:relative;display:inline-flex;margin:5px}
.cc-qo .cc-qo__cp{min-width:60px;max-width:108px;height:44px;border:1px solid var(--cc-q-border);border-radius:10px;background:#fff;color:var(--cc-q-text);padding:3px 8px;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.15}
.cc-qo .cc-qo__cp b{font-size:13.5px}
.cc-qo .cc-qo__cp i{font-style:normal;font-size:10.5px;color:var(--cc-q-muted);max-width:92px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.cc-qo .cc-qo__cw.is-mine .cc-qo__cp::before{content:"★";position:absolute;top:2px;left:5px;font-size:9px;color:var(--cc-q-red)}
.cc-qo .cc-qo__cw.is-on .cc-qo__cp{background:var(--cc-q-accent);color:var(--cc-q-accent-text);border-color:var(--cc-q-accent);box-shadow:inset 3px 0 0 var(--cc-q-red)}
.cc-qo .cc-qo__cw.is-on .cc-qo__cp i,.cc-qo .cc-qo__cw.is-on.is-mine .cc-qo__cp::before{color:var(--cc-q-accent-text)}
.cc-qo .cc-qo__cq{position:absolute;top:-8px;right:-8px;background:var(--cc-q-red);color:#fff;border-radius:999px;font-size:11px;font-weight:700;min-width:21px;height:21px;display:flex;align-items:center;justify-content:center;padding:0 5px}
.cc-qo .cc-qo__cq:empty{display:none}
.cc-qo .cc-qo__cm{position:absolute;bottom:-9px;left:-9px;width:26px;height:26px;border-radius:50%;border:1px solid var(--cc-q-text);background:#fff;color:var(--cc-q-text);font-weight:700;line-height:1;padding:0}
.cc-qo .cc-qo__cm[hidden]{display:none}
.cc-qo .cc-qo__csec{margin-top:14px}
.cc-qo .cc-qo__csec h3{font-size:13px;margin:0 0 4px;color:var(--cc-q-muted);font-weight:600}
.cc-qo .cc-qo__hint{border:1px solid var(--cc-q-border);border-left:3px solid var(--cc-q-red);border-radius:10px;padding:10px 14px;margin-top:12px;font-size:13.5px}
.cc-qo .cc-qo__hint p{margin:0 0 8px}.cc-qo .cc-qo__hint p:last-child{margin-bottom:0}
.cc-qo .cc-qo__drow{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:10px 0 0}
"""

def page(l, fam, width, rows=None):
    t = T[l]
    bar = (f'<div class="cc-qo__bar"><div class="cc-qo__seg" role="group"><button type="button" aria-pressed="false">{esc(t["viewList"])}</button>'
           f'<button type="button" aria-pressed="true">{esc(t["viewChart"])}</button></div><div class="cc-qo__acts">'
           f'<button type="button" class="cc-qo__ghost">{esc(t["repeat"])} (20.11)</button><button type="button" class="cc-qo__ghost">{esc(t["write"])}</button>'
           f'<button type="button" class="cc-qo__ghost">{esc(t["share"])}</button></div></div>')
    return (f'<!doctype html><html lang="{l}"><head><meta charset="utf-8"><style>{CSS.replace("WIDTH", str(width))}</style></head><body><div id="shot">'
            f'<div class="cc-qo"><div class="cc-qo__box">{bar}{chart(l, fam, fam == "vibrant")}</div></div></div></body></html>')

async def main():
    os.makedirs('chart_out', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for l in ['en', 'it', 'de', 'fr']:
            for fam, w in (('vibrant', 1100), ('grace', 1100)):
                pg = await b.new_page(viewport={'width': w, 'height': 900}, device_scale_factor=2)
                await pg.set_content(page(l, fam, w)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
                await pg.locator('#shot').screenshot(path=f'chart_out/{fam}-{l}.png')
                await pg.close()
        await b.close()
asyncio.run(main())
