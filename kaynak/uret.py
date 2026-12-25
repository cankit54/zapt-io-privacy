# -*- coding: utf-8 -*-
"""index.html (gizlilik) ve support.html (tanıtım ve destek) sayfalarını üretir: python3 -X utf8 kaynak/uret.py

magaza.json   App Store metinleri (world-io docs/magaza/ios/<dil>.md): ad, alt başlık, tanıtım, kart bölümleri
destek.json   sayfa sözcükleri, yenilikler ve destek soruları, dil başına
gizlilik.html gizlilik metninin kaynağı; metin buradan değişmeden taşınır, yalnız görünüşü giydirilir
img/<dil>-0N.jpg mağaza kareleri (414 en); üretilen iki sayfa elle düzenlenmez.
"""
import html, json, os, re

B = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(B)
oku = lambda a: open(os.path.join(B, a), encoding="utf-8").read()
M, D, STIL, JS = json.loads(oku("magaza.json")), json.loads(oku("destek.json")), oku("stil.css"), oku("dil.js").strip()
EPOSTA = re.search(r"[\w.]+@[\w.]+", oku("gizlilik.html")).group(0)
ACIK = dict(bg="#E6F1F4", card="#FBFDFD", line="#B7D3DD", ink="#12304A", mute="#47617A", acc="#A8246B", on="#FFFFFF", deniz="#CBE3EA")
KOYU = dict(bg="#0B1B29", card="#12293C", line="#2A4A62", ink="#E6F1F4", mute="#A9C3D0", acc="#F286BB", on="#2B0A1B", deniz="#10283B")
EK = """
.hero{background:var(--deniz)}.hero-shot{box-shadow:none}.card,.box,.panel,details,.btn,.pack{border-radius:8px}
.soon{display:inline-block;padding:12px 20px;border-radius:8px;background:var(--acc);color:var(--on);font-weight:700}
.top nav{position:relative}@media(min-width:760px){.top nav{flex-wrap:wrap}}.card h3{line-height:1.3}.doc h2{font-size:1.15rem;margin:1.9em 0 .4em;color:var(--acc)}.doc h2::before{display:none}
.doc p,.doc li,.body p,.box p{overflow-wrap:anywhere}
"""
d = lambda r: ";".join("--%s:%s" % x for x in r.items())
CSS = ":root{color-scheme:light dark;%s}@media(prefers-color-scheme:dark){:root{%s}}\n%s%s" % (d(ACIK), d(KOYU), STIL, EK)
e = html.escape


def sayfa(ad, baslik, aciklama, diller, govde):
    nav = "".join('<a href="#%s" lang="%s" hreflang="%s">%s</a>' % (x, D[x].get("lang", x), D[x].get("lang", x), D[x]["dil"]) for x in diller)
    with open(os.path.join(K, ad), "w", encoding="utf-8") as f:
        f.write('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n'
                '<meta name="description" content="%s">\n<meta name="theme-color" media="(prefers-color-scheme:light)" content="%s"><meta name="theme-color" media="(prefers-color-scheme:dark)" content="%s">'
                '<link rel="icon" href="img/icon.png">\n<style>%s</style></head>\n<body>\n<div class="top"><nav aria-label="Languages">%s</nav></div>\n%s\n<script>%s</script>\n</body></html>\n'
                % (baslik, e(aciklama), ACIK["bg"], KOYU["bg"], CSS, nav, govde, JS))


def destek(l):
    m, x = M[l], D[l]
    des, giz, ile, yakin, ana, yasal, ekle = x["ui"]
    tur = e(m["Ad"].split(" - ", 1)[1]); kod = x.get("lang", l); gl = l if l in ("en", "tr") else "en"
    bag = lambda s: re.sub(r"\{(.+?)\}", r'<a href="./#%s">\1</a>' % gl, e(s, quote=False))
    b = m["Açıklama"].split("\n\n")
    kart = [p.split("\n", 1) for p in b[1:-1]]
    assert len(kart) == 7 and len(x["sss"]) == 5, l
    kart[-1][1] = x["cevrimdisi"]
    kart.append(b[-1].split("\n", 1))
    ray = "".join('<li><img src="img/%s-0%d.jpg" width="414" height="897" loading="lazy" alt="Zapt.io %d/6"></li>' % (l, n, n) for n in range(1, 7))
    return ('<section class="lang" id="%s" lang="%s" data-title="Zapt.io · %s">\n<header class="hero"><div class="hero-in"><div class="hero-text"><img class="icon" src="img/icon.png" width="256" height="256" alt="Zapt.io">'
            '<h1>Zapt.io</h1><p class="sub">%s</p><p class="promo">%s</p><p class="intro">%s</p><p class="cta"><span class="soon">%s</span><a class="btn" href="#%s-support">%s</a></p></div>'
            '<div class="hero-art" aria-hidden="true"><img class="hero-shot" src="img/%s-03.jpg" width="414" height="897" alt=""></div></div></header>\n<main>\n'
            % (l, kod, des, tur, e(m["Alt başlık"]), e(m["Tanıtım metni"]), e(yakin), l, des, l)
            + '<section class="shots" aria-label="Zapt.io"><ul class="rail phone" tabindex="0" role="list">%s</ul></section>\n' % ray
            + '<section class="wrap"><div class="grid">%s</div></section>\n' % "".join('<article class="card"><h3>%s</h3><p>%s</p></article>' % (e(a), e(c)) for a, c in kart)
            + '<section class="wrap new"><div class="panel"><h2>%s</h2><ul>%s</ul></div></section>\n' % (e(x["yeni"][0]), "".join("<li>%s</li>" % e(i) for i in x["yeni"][1]))
            + '<section class="wrap support" id="%s-support"><h2>Zapt.io: %s</h2>%s\n' % (l, des, "".join(
                '<details%s><summary>%s</summary><div class="body"><p>%s</p></div></details>' % (" open" if i == 0 else "", e(q), bag(a)) for i, (q, a) in enumerate(x["sss"])))
            + '<div class="two"><div class="box"><h3>%s</h3><ul><li><a href="./#%s">%s</a></li></ul></div><div class="box"><h3>%s</h3><p><a href="mailto:%s?subject=Zapt.io">%s</a><br>%s</p></div></div></section>\n</main>\n</section>'
            % (e(yasal), gl, e(giz), e(ile), EPOSTA, EPOSTA, e(ekle)))


def gizlilik(l):
    s = re.search(r'<section id="%s" lang="%s">\n(.*?)</section>' % (l, l), oku("gizlilik.html"), re.S).group(1)
    x = D[l]["ui"]
    return ('<section class="lang doc" id="%s" lang="%s" data-title="Zapt.io · %s"><main class="wrap"><img class="icon small" src="img/icon.png" width="256" height="256" alt="">\n%s</main>'
            '<footer class="wrap foot"><a href="support.html#%s">Zapt.io · %s</a></footer></section>' % (l, l, x[1], s, l, x[0]))


sayfa("support.html", "Zapt.io · Support", M["en"]["Tanıtım metni"], list(D), "\n".join(map(destek, D)))
sayfa("index.html", "Zapt.io — Privacy Policy / Gizlilik Politikası", "Zapt.io Privacy Policy", ["en", "tr"], "\n".join(map(gizlilik, ("en", "tr"))))
for a in ("index.html", "support.html"):
    t = open(os.path.join(K, a), encoding="utf-8").read(); kimlik = re.findall(r' id="([^"]+)"', t)
    assert len(kimlik) == len(set(kimlik)), a
    assert all(os.path.exists(os.path.join(K, x)) for x in re.findall(r'src="(img/[^"]+)"', t)), a
    assert all(x in kimlik for x in re.findall(r'href="#([^"]+)"', t)), a
duz = lambda s: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split())
yeni = open(os.path.join(K, "index.html"), encoding="utf-8").read()
for l in ("en", "tr"):
    s = re.search(r'<section id="%s" lang="%s">\n(.*?)</section>' % (l, l), oku("gizlilik.html"), re.S).group(1)
    assert duz(s) in duz(yeni), "gizlilik metni değişti: " + l
print("tamam: %d dil, gizlilik metni aynı" % len(D))
