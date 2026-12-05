# Schermate dimostrative per l'articolo News "Credito negozio" (5.12.2026).
# Ricostruisce in HTML, con dati di prova, il pannello del credito nell'account e il checkout nei due casi
# (credito che copre tutto / solo una parte), con zone evidenziate e numeri. 3 immagini x 4 lingue.
# Etichette: IT copiate dalle schermate di Francesco (5.12.2026); casella e sezione in EN/DE/FR dalle pagine
# di aiuto Shopify; il resto dal vocabolario standard del checkout Shopify (da ricontrollare se cambia).
# Uso: python3 tools/news_store_credit_render.py --out news --stamp 2612051100
import argparse, base64, os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
def _logo():
    from PIL import Image
    import io
    im = Image.open(os.path.join(HERE, "..", "assets", "logo-clichair.png")).convert("RGBA")
    bb = im.getbbox(); im = im.crop(bb) if bb else im
    buf = io.BytesIO(); im.save(buf, "PNG"); return base64.b64encode(buf.getvalue()).decode()
LOGO = _logo()

S = {
 "en": dict(
  sc="Store credit", expiring="will expire", added="Added", spent="Spent", orderpay="Order payment", order="Order",
  exp_title="Expiring amounts", expires="Expires on", no_exp="No expiry", exp_note="Amounts expiring soonest are applied first at checkout",
  d1="5 Dec", dexp="31 Mar 2027", dadd="12 Nov", dorder="20 Nov",
  ship_to="Ship to", shipping_m="Shipping", payment="Payment", card="Credit card", other="Pay another way",
  apply="Apply store credit", covered="Your order is covered by store credit.", bill="Billing address",
  subtotal="Subtotal", shipping="Shipping", free="Free", total="Total", due="Total due", complete="Complete order", paynow="Pay now",
  twint_note="You will be redirected to TWINT to complete your purchase", discount="Discount code", applyb="Apply", qty="Qty"),
 "it": dict(
  sc="Credito in negozio", expiring="scadrà", added="Aggiunto", spent="Speso", orderpay="Pagamento ordine", order="Ordine",
  exp_title="Importi in scadenza", expires="Scade il", no_exp="Senza scadenza", exp_note="Gli importi in scadenza a breve vengono applicati per primi al check-out",
  d1="5 dic", dexp="31 mar 2027", dadd="12 nov", dorder="20 nov",
  ship_to="Spedire a", shipping_m="Spedizione", payment="Pagamento", card="Carta di credito", other="Paga in un altro modo",
  apply="Applica credito in negozio", covered="Il tuo ordine è coperto dal credito in negozio.", bill="Destinatario fattura",
  subtotal="Subtotale", shipping="Spedizione", free="Gratis", total="Prezzo totale", due="Totale dovuto", complete="Completa ordine", paynow="Paga ora",
  twint_note="Ti reindirizzeremo a TWINT per completare l'acquisto", discount="Codice sconto", applyb="Applica", qty="Qtà"),
 "de": dict(
  sc="Shop-Guthaben", expiring="läuft ab", added="Hinzugefügt", spent="Ausgegeben", orderpay="Bestellzahlung", order="Bestellung",
  exp_title="Ablaufende Beträge", expires="Läuft ab am", no_exp="Kein Ablaufdatum", exp_note="Bald ablaufende Beträge werden im Checkout zuerst verwendet",
  d1="5. Dez.", dexp="31. März 2027", dadd="12. Nov.", dorder="20. Nov.",
  ship_to="Versand an", shipping_m="Versand", payment="Zahlung", card="Kreditkarte", other="Andere Zahlungsart",
  apply="Shop-Guthaben anwenden", covered="Ihre Bestellung ist durch das Shop-Guthaben gedeckt.", bill="Rechnungsadresse",
  subtotal="Zwischensumme", shipping="Versand", free="Kostenlos", total="Gesamtpreis", due="Fälliger Betrag", complete="Bestellung abschliessen", paynow="Jetzt bezahlen",
  twint_note="Sie werden zu TWINT weitergeleitet, um den Kauf abzuschliessen", discount="Rabattcode", applyb="Anwenden", qty="Menge"),
 "fr": dict(
  sc="Crédit en magasin", expiring="va expirer", added="Ajouté", spent="Dépensé", orderpay="Paiement de commande", order="Commande",
  exp_title="Montants arrivant à expiration", expires="Expire le", no_exp="Sans expiration", exp_note="Les montants qui expirent bientôt sont appliqués en premier au paiement",
  d1="5 déc.", dexp="31 mars 2027", dadd="12 nov.", dorder="20 nov.",
  ship_to="Livrer à", shipping_m="Livraison", payment="Paiement", card="Carte de crédit", other="Payer autrement",
  apply="Appliquer le crédit en magasin", covered="Votre commande est couverte par le crédit en magasin.", bill="Adresse de facturation",
  subtotal="Sous-total", shipping="Livraison", free="Gratuit", total="Prix total", due="Total dû", complete="Finaliser la commande", paynow="Payer maintenant",
  twint_note="Vous serez redirigé vers TWINT pour finaliser votre achat", discount="Code de réduction", applyb="Appliquer", qty="Qté"),
}

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,-apple-system,Helvetica,Arial,sans-serif;color:#2b2b2b;background:#fff;width:1280px}
.hdr{height:96px;display:flex;align-items:center;justify-content:space-between;padding:0 64px;border-bottom:1px solid #e3e3e3}
.hdr img{height:46px}
.pill{border:1px solid #d6d6d6;border-radius:999px;padding:8px 16px;font-size:17px;font-weight:500}
.av{width:38px;height:38px;border-radius:50%;background:#c9c4bd;display:inline-block;vertical-align:middle;margin-left:10px}
.hl{outline:4px solid #E4572E;outline-offset:6px;border-radius:12px;position:relative}
.num{position:absolute;width:34px;height:34px;border-radius:50%;background:#E4572E;color:#fff;font-weight:700;font-size:18px;
 display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 3px #fff}
.wrap{display:flex}
.left{width:700px;padding:36px 48px 40px 64px}
.right{flex:1;background:#f5f5f5;padding:36px 48px;border-left:1px solid #e3e3e3}
.box{border:1px solid #dcdcdc;border-radius:12px;background:#fff}
.row{display:flex;padding:16px 20px;border-bottom:1px solid #e6e6e6;font-size:16px}
.row:last-child{border-bottom:0}
.row .k{width:150px;color:#707070}
.row .v{flex:1}
.lbl{font-size:17px;color:#707070;margin:22px 0 12px}
.pm{display:flex;align-items:center;gap:12px;padding:14px 18px;font-size:17px}
.radio{width:20px;height:20px;border-radius:50%;border:2px solid #b5b5b5;display:inline-block}
.radio.on{border:6px solid #2b2b2b}
.sel{background:#f3f3f3;border-radius:10px}
.note{font-size:15px;color:#707070;padding:0 18px 14px 50px}
.twint{background:#111;color:#fff;font-size:11px;font-weight:700;padding:5px 7px;border-radius:4px}
.cards span{display:inline-block;width:38px;height:24px;border-radius:4px;margin-right:4px}
.chk{display:flex;align-items:center;gap:14px;border:1px solid #d6d6d6;border-radius:12px;padding:16px 18px;font-size:17px;margin-top:12px;background:#fff}
.cb{width:22px;height:22px;border-radius:6px;border:2px solid #b5b5b5;display:inline-flex;align-items:center;justify-content:center}
.cb.on{background:#2b2b2b;border-color:#2b2b2b}
.cb.on:after{content:"";width:6px;height:11px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(45deg) translate(-1px,-1px)}
.chk .amt{margin-left:auto;font-weight:700}
.msg{background:#f3f3f3;border-radius:10px;padding:20px;text-align:center;color:#707070;font-size:16px;margin-bottom:4px}
.btn{margin-top:28px;background:#2b2b2b;color:#fff;border-radius:10px;text-align:center;padding:18px;font-size:18px;font-weight:600}
.item{display:flex;align-items:center;gap:16px;margin-bottom:14px;font-size:16px}
.thumb{width:58px;height:58px;border-radius:10px;background:#fff;border:1px solid #e0e0e0;position:relative}
.thumb:after{content:"";position:absolute;left:24px;top:10px;width:10px;height:38px;border-radius:4px;background:#bdb7ae}
.item .p{margin-left:auto}
.disc{display:flex;border:1px solid #d6d6d6;border-radius:10px;background:#fff;margin:18px 0 22px}
.disc div{flex:1;padding:14px 16px;color:#8a8a8a;font-size:16px}.disc span{padding:14px 18px;color:#8a8a8a;border-left:1px solid #e3e3e3}
.sum{display:flex;justify-content:space-between;font-size:16px;margin:10px 0}
.sum.big{font-size:22px;font-weight:700;margin-top:18px}
.sum.cr{font-weight:700}
.panel{width:600px;background:#fff;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.18);padding:28px 30px}
.ph{display:flex;justify-content:space-between;font-size:21px;font-weight:600}
.big{font-size:50px;font-weight:700;text-align:center;margin:30px 0 8px}
.exp{text-align:center;font-size:16px;font-weight:600;margin-bottom:24px}
.tx{border:1px solid #e3e3e3;border-radius:14px}
.tx .r{display:flex;justify-content:space-between;align-items:center;padding:16px 20px;border-bottom:1px solid #e9e9e9;font-size:16px}
.tx .r:last-child{border-bottom:0}
.tx small{display:block;color:#707070;font-size:14px;margin-top:3px}
.tx .r > b{white-space:nowrap;margin-left:16px}
.sum span{white-space:nowrap}
.foot{text-align:center;color:#707070;font-size:14px;margin-top:18px}
.stage{background:#8a8a8a;padding:40px 48px;display:flex;gap:40px;align-items:flex-start;justify-content:center}
"""

def num(n, style):
    return '<div class="num" style="%s">%d</div>' % (style, n)

def header(t, pill=None, hl=False):
    right = ""
    if pill:
        p = '<span class="pill">%s</span>' % pill
        if hl:
            p = '<span class="hl" style="display:inline-block;border-radius:999px">%s%s</span>' % (p, num(1, "left:-46px;top:2px"))
        right = p + '<span class="av"></span>'
    return '<div class="hdr"><img src="data:image/png;base64,%s"><div>%s</div></div>' % (LOGO, right)

def account(t):
    panel1 = f'''<div class="panel hl" style="outline-offset:4px">{num(2,"left:-17px;top:-17px")}
     <div class="ph"><span>{t["sc"]}</span><span>✕</span></div>
     <div class="big">CHF 340.00</div><div class="exp">ⓘ CHF 100.00 {t["expiring"]}</div>
     <div class="tx">
      <div class="r"><div><b>{t["added"]}</b><small>{t["d1"]}</small></div><b>CHF 100.00</b></div>
      <div class="r"><div><b>{t["spent"]}</b><small>{t["orderpay"]} · {t["order"]} CHo-0000 · {t["dorder"]}</small></div><b>−CHF 10.00</b></div>
      <div class="r"><div><b>{t["added"]}</b><small>{t["dadd"]}</small></div><b>CHF 250.00</b></div>
     </div></div>'''
    panel2 = f'''<div class="panel hl" style="outline-offset:4px">{num(3,"left:-17px;top:-17px")}
     <div class="ph"><span>← {t["exp_title"]}</span><span>✕</span></div>
     <div class="tx" style="margin-top:24px">
      <div class="r"><div><b>{t["added"]}</b><small>{t["expires"]} {t["dexp"]}</small></div><b>CHF 100.00</b></div>
     </div><div class="foot">{t["exp_note"]}</div></div>'''
    return header(t, "CHF 340.00", True) + f'<div class="stage">{panel1}{panel2}</div>'

def checkout(t, case):
    covered = case == "full"
    sub = "250.00" if covered else "500.00"
    credit = "250.00" if covered else "340.00"
    due = "0.00" if covered else "160.00"
    left = f'''<div class="box">
      <div class="row"><div class="k">{t["ship_to"]}</div><div class="v"><b>Salon Demo</b><br>Bahnhofstrasse 1, 8001 Zürich, CH</div></div>
      <div class="row"><div class="k">{t["shipping_m"]}</div><div class="v"><b>DHL Express · {t["free"]}</b></div></div></div>
      <div class="lbl">{t["payment"]}</div>'''
    chk = f'<div class="chk hl" style="outline-offset:5px">{num(1,"left:-52px;top:12px")}<span class="cb on"></span>{t["apply"]}<span class="amt">CHF 340.00</span></div>'
    if covered:
        left += f'<div class="hl" style="outline-offset:5px">{num(2,"left:-52px;top:14px")}<div class="msg">{t["covered"]}</div></div>' + chk
    else:
        left += f'''<div class="pm"><span class="radio"></span>{t["card"]} <span class="cards"><span style="background:#1a1f71"></span><span style="background:#eb001b"></span></span></div>
        <div class="hl sel" style="outline-offset:5px">{num(3,"left:-52px;top:14px")}<div class="pm"><span class="radio on"></span>TWINT <span class="twint">TWINT</span></div><div class="note">{t["twint_note"]}</div></div>
        <div class="pm" style="color:#555">＋ {t["other"]}</div>''' + chk
    left += f'<div class="btn">{t["complete"] if covered else t["paynow"]}</div>'
    right = f'''<div class="item"><span class="thumb"></span><div>Demo · 1000 ml<br><span style="color:#707070">{t["qty"]} {"5" if covered else "10"}</span></div><span class="p">CHF {sub}</span></div>
      <div class="disc"><div>{t["discount"]}</div><span>{t["applyb"]}</span></div>
      <div class="sum"><span>{t["subtotal"]}</span><span>CHF {sub}</span></div>
      <div class="sum"><span>{t["shipping"]}</span><span>{t["free"]}</span></div>
      <div class="sum"><span>{t["total"]}</span><span>CHF {sub}</span></div>
      <div class="hl" style="outline-offset:8px;margin-top:22px">{num(2 if not covered else 3,"left:-58px;top:6px")}
       <div class="sum cr"><span>{t["sc"]}</span><span>−CHF {credit}</span></div>
       <div class="sum big"><span>{t["due"]}</span><span>CHF {due}</span></div></div>'''
    return header(t) + f'<div class="wrap"><div class="left">{left}</div><div class="right">{right}</div></div>'

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="news"); ap.add_argument("--stamp", required=True)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 200}, device_scale_factor=2)
        for L, t in S.items():
            for name, html in (("account", account(t)), ("checkout-full", checkout(t, "full")), ("checkout-partial", checkout(t, "partial"))):
                pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html}</body></html>")
                png = os.path.join(a.out, f"{a.stamp}_clichair-store-credit-{name}-{L}.png")
                pg.screenshot(path=png, full_page=True)
                from PIL import Image
                path = png[:-4] + ".webp"
                Image.open(png).convert("RGB").save(path, "WEBP", quality=88); os.remove(png)
                print(path)
        b.close()

if __name__ == "__main__":
    main()
