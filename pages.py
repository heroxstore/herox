# -*- coding: utf-8 -*-
# Builds the site: copies repo files and writes one static page per product + sitemap.
import json, os, shutil, html, re
U="https://heroxstore.github.io/herox/"
out="."
h=open("index.html",encoding="utf-8").read()
i0=h.index("var PRODUCTS=")+13
P,_=json.JSONDecoder().raw_decode(h[i0:])
e=html.escape
CSS="body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Tahoma,sans-serif;background:#eaeded;color:#0f1111}header{background:#131921;padding:12px 14px}header a{color:#fff;font-weight:900;font-size:22px;text-decoration:none}header b{color:#febd69}main{max-width:640px;margin:0 auto;background:#fff;padding:0 0 24px}.im{background:#fff;text-align:center}.im img{max-width:100%;max-height:70vh;width:auto;height:auto;object-fit:contain}.b{padding:14px 16px}h1{font-size:19px;line-height:1.6;margin:4px 0}.pr{font-size:28px;font-weight:700;color:#b12704}.tr{color:#007600;font-size:13px;margin:4px 0}.btn{display:block;text-align:center;background:#ffd814;color:#0f1111;font-weight:700;border-radius:22px;padding:14px;text-decoration:none;margin:12px 0}h2{font-size:16px;border-top:1px solid #e3e6e6;padding-top:12px;margin-top:16px}p,li{font-size:14px;line-height:1.9;color:#333}ul{padding-right:20px}.cat{font-size:12px;color:#565959}"
sm=['<url><loc>%s</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>'%U]
for p in P:
    d=os.path.join(out,"p",p["id"]); os.makedirs(d, exist_ok=True)
    url="%sp/%s/"%(U,p["id"])
    sub=p["cat"]+((" · "+p["sub"]) if p.get("sub") else "")
    desc=p["desc"]
    OGU="https://maksib.com/storage/products/7d56f868-e9f5-4a20-a97a-404f3d981e75.jpg"
    img=p["image"]
    if not img.split("?")[0].lower().endswith((".jpg",".jpeg",".png",".webp")):
        img=OGU
    ld={"@context":"https://schema.org","@type":"Product","name":p["name"],"image":[p["image"]],"description":desc,"url":url,
        "offers":{"@type":"Offer","priceCurrency":"EGP","price":str(p["price"]),"availability":"https://schema.org/InStock","url":url,"seller":{"@type":"Organization","name":"Hero X"}}}
    bl="".join("<li>%s</li>"%e(x) for x in p.get("b",[]))
    dt="<li><b>القسم:</b> %s</li><li><b>التوصيل:</b> لكل المحافظات</li><li><b>الدفع:</b> كاش عند الاستلام أو فودافون كاش</li>"%e(sub)
    if p.get("src")=="c1": dt+="<li><b>الشحن:</b> من 70 لـ 140 جنيه حسب المحافظة، بنأكد الرقم النهائي على واتساب</li>"
    dt+="".join("<li><b>%s</b> %s</li>"%(e(r[0]+":"),e(r[1])) for r in p.get("dt",[]))
    page='''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%(n)s | Hero X</title><meta name="description" content="%(dd)s"><link rel="canonical" href="%(u)s"><meta property="og:type" content="product"><meta property="og:title" content="%(n)s"><meta property="og:description" content="%(dd)s"><meta property="og:image" content="%(ogimg)s"><meta property="og:image:alt" content="%(n)s"><meta property="og:url" content="%(u)s"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%(n)s"><meta name="twitter:description" content="%(dd)s"><meta name="twitter:image" content="%(ogimg)s"><meta name="theme-color" content="#131921"><script type="application/ld+json">%(ld)s</script><style>%(css)s</style></head><body><header><a href="../../">Hero <b>X</b></a></header><main><div class="im"><img src="%(i)s" alt="%(n)s"></div><div class="b"><div class="cat">%(c)s</div><h1>%(n)s</h1><div class="pr">%(pr)s جنيه</div><div class="tr">الدفع عند الاستلام &bull; توصيل لكل المحافظات</div><a class="btn" href="../../?p=%(id)s">أضف للسلة واطلب الآن</a><h2>الوصف</h2><p>%(d)s</p><ul>%(bl)s</ul><h2>تفاصيل المنتج</h2><ul>%(dt)s</ul><a class="btn" href="../../">كمّل تسوق في Hero X</a></div></main></body></html>'''%dict(n=e(p["name"]),dd=e(desc[:155]),u=url,i=e(p["image"]),ld=json.dumps(ld,ensure_ascii=False).replace("</","<\\/"),css=CSS,c=e(sub),pr=p["price"],id=p["id"],ogimg=e(img),d=e(desc),bl=bl,dt=dt)
    open(os.path.join(d,"index.html"),"w",encoding="utf-8").write(page)
    sm.append('<url><loc>%s</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>'%url)
open(os.path.join(out,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(sm)+'</urlset>')
# prune pages for products no longer in the catalog
keep={p["id"] for p in P}
pdir=os.path.join(out,"p")
if os.path.isdir(pdir):
    for d in os.listdir(pdir):
        if d not in keep:
            shutil.rmtree(os.path.join(pdir,d), ignore_errors=True)
print("pages",len(P),"sitemap urls",len(sm))
