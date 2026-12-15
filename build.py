#!/usr/bin/env python3
"""Generador estático de la web Grupo Goyeneche (sin dependencias externas).

Uso:  python3 build.py        -> genera la web en ./dist

Contenido:
  site.json                    configuración (URL, datos de contacto, analítica)
  pages/{es,en}/*.html         páginas: cabecera de metadatos + cuerpo HTML
  posts/{es,en}/*.md           entradas del blog en Markdown con cabecera
  static/                      CSS, JS e imágenes (se copian tal cual)

Cabecera (pages y posts), entre líneas '---':
  title, description, slug (ruta de salida), alt (ruta del otro idioma),
  date (YYYY-MM-DD, solo posts), category, image_alt (opcional)
Las entradas con fecha futura no se publican (permite programar).
"""
import html
import json
import os
import re
import shutil
from datetime import date, datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")

with open(os.path.join(ROOT, "site.json"), encoding="utf-8") as f:
    SITE = json.load(f)
BASE = SITE["url"].rstrip("/")

T = {
    "es": {
        "nav_cars": "Coches en venta", "nav_buy": "Comprar", "nav_sell": "Vender", "nav_value": "Tasar", "nav_find": "Te lo buscamos",
        "nav_blog": "Blog", "nav_contact": "WhatsApp <span class=\"hide-sm\">651 92 16 58</span>", "switch": "English",
        "legal": "Aviso legal", "privacy": "Privacidad", "cookies": "Cookies", "terms": "Condiciones de uso",
        "cookie_settings": "Configurar cookies", "brand_line": "Una marca de",
        "blog_title": "Blog Grupo Goyeneche: la verdad del coche usado",
        "blog_desc": "Guías prácticas para comprar, revisar y mantener un coche de segunda mano con información veraz.",
        "read_more": "Leer artículo", "published": "Publicado el", "back": "Volver al blog",
        "cta_title": "¿Has visto un coche y no te fías?",
        "cta_text": "Te ayudamos a verificar su estado real antes de pagarlo.",
        "cta_btn": "Pregúntanos por WhatsApp", "min": "min de lectura",
        "months": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
                   "septiembre", "octubre", "noviembre", "diciembre"],
        "disclaimer": "Contenido informativo y general. No sustituye al asesoramiento profesional sobre un vehículo o una operación concreta.",
    },
    "en": {
        "nav_cars": "Cars for sale", "nav_buy": "Buy", "nav_sell": "Sell", "nav_value": "Valuation", "nav_find": "Car sourcing",
        "nav_blog": "Blog", "nav_contact": "WhatsApp <span class=\"hide-sm\">+34 651 92 16 58</span>", "switch": "Español",
        "legal": "Legal notice", "privacy": "Privacy", "cookies": "Cookies", "terms": "Terms of use",
        "cookie_settings": "Cookie settings", "brand_line": "A brand of",
        "blog_title": "Grupo Goyeneche Blog: the truth about used cars",
        "blog_desc": "Practical guides to buy, inspect and maintain a used car in Spain with reliable information.",
        "read_more": "Read article", "published": "Published on", "back": "Back to the blog",
        "cta_title": "Found a car but not sure you can trust it?",
        "cta_text": "We help you check its real condition before you pay.",
        "cta_btn": "Ask us on WhatsApp", "min": "min read",
        "months": ["January", "February", "March", "April", "May", "June", "July", "August",
                   "September", "October", "November", "December"],
        "disclaimer": "General information only. It does not replace professional advice on a specific vehicle or transaction.",
    },
}
HOME = {"es": "/", "en": "/en/"}
SERV = {
    "es": {"buy": "/comprar-coche-segunda-mano/", "sell": "/vender-mi-coche/", "value": "/tasar-mi-coche/",
           "find": "/buscar-coche-a-medida/", "advice": "/asesoramiento-compra-coche/"},
    "en": {"buy": "/en/buy-used-car/", "sell": "/en/sell-my-car/", "value": "/en/car-valuation/",
           "find": "/en/car-sourcing/", "advice": "/en/car-buying-advice/"},
}
BLOG = {"es": "/blog/", "en": "/en/blog/"}
LEGAL = {
    "es": {"legal": "/aviso-legal/", "privacy": "/privacidad/", "cookies": "/cookies/", "terms": "/condiciones/"},
    "en": {"legal": "/en/legal-notice/", "privacy": "/en/privacy/", "cookies": "/en/cookies/", "terms": "/en/terms/"},
}


# ---------------------------------------------------------------- utilidades
def parse_front(text):
    meta, body = {}, text
    if text.startswith("---"):
        _, head, body = text.split("---", 2)
        for line in head.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
    return meta, body.strip()


WA_TEXT = {
    "es": {"comprar": "Hola, quiero comprar un coche.", "vender": "Hola, quiero vender mi coche.",
           "valorar": "Hola, quiero que valoréis mi coche.", "asesorar": "Hola, quiero que me asesoréis sobre un coche.",
           "buscar": "Hola, quiero que me busquéis un coche.", "hablar": "Hola, quiero hablar con una persona de vuestro equipo.",
           "club": "Hola, quiero información del Club Grupo Goyeneche."},
    "en": {"comprar": "Hello, I want to buy a car.", "vender": "Hello, I want to sell my car.",
           "valorar": "Hello, I would like a valuation of my car.", "asesorar": "Hello, I would like advice about a car.",
           "buscar": "Hello, I would like you to find a car for me.", "hablar": "Hello, I would like to talk to someone from your team.",
           "club": "Hello, I would like information about the Grupo Goyeneche Club."},
}


def wa(lang, key):
    from urllib.parse import quote
    return SITE["whatsapp_link"] + "?text=" + quote(WA_TEXT[lang][key])


def _load(name, default):
    p = os.path.join(ROOT, "data", name)
    if not os.path.exists(p):
        return default
    with open(p, encoding="utf-8") as f:
        return json.load(f)


FUEL = {"es": {"diesel": "Diésel", "gasolina": "Gasolina", "hibrido": "Híbrido", "hibrido-enchufable": "Híbrido enchufable",
               "electrico": "Eléctrico", "glp": "GLP"},
        "en": {"diesel": "Diesel", "gasolina": "Petrol", "hibrido": "Hybrid", "hibrido-enchufable": "Plug-in hybrid",
               "electrico": "Electric", "glp": "LPG"}}
GEAR = {"es": {"manual": "Manual", "automatico": "Automático"}, "en": {"manual": "Manual", "automatico": "Automatic"}}
BODY = {"es": {"berlina": "Berlina", "compacto": "Compacto", "suv": "SUV / 4x4", "coupe": "Coupé", "cabrio": "Cabrio",
               "familiar": "Familiar", "monovolumen": "Monovolumen", "furgoneta": "Furgoneta"},
        "en": {"berlina": "Saloon", "compacto": "Hatchback", "suv": "SUV / 4x4", "coupe": "Coupé", "cabrio": "Convertible",
               "familiar": "Estate", "monovolumen": "MPV", "furgoneta": "Van"}}
CARS = {"es": "/coches/", "en": "/en/cars/"}
_CARS_CACHE = None


def num(n):
    try:
        return f"{int(n):,}".replace(",", ".")
    except (TypeError, ValueError):
        return ""


def load_cars():
    """Coches del panel (data/coches/*.json). Los vendidos no se publican."""
    global _CARS_CACHE
    if _CARS_CACHE is not None:
        return _CARS_CACHE
    folder = os.path.join(ROOT, "data", "coches")
    cars = []
    for fn in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not fn.endswith(".json"):
            continue
        with open(os.path.join(folder, fn), encoding="utf-8") as f:
            c = json.load(f)
        if c.get("estado") == "vendido" or not c.get("marca"):
            continue
        c["slug"] = slugify(fn[:-5])
        c["fotos"] = [x["foto"] if isinstance(x, dict) else x for x in (c.get("fotos") or []) if x]
        c["title"] = f"{c.get('marca', '')} {c.get('modelo', '')}".strip()
        body = "suv" if c.get("carroceria") == "suv" else ("electrico" if c.get("combustible") in ("hibrido", "hibrido-enchufable", "electrico") else "berlina")
        c["fallback"] = f"/img/cat-{body}.svg"
        cars.append(c)
    cars.sort(key=lambda c: (c.get("estado") != "reservado" and bool(c.get("destacado")), str(c.get("fecha", ""))), reverse=True)
    _CARS_CACHE = cars
    return cars


def car_img(c, url, alt, cls="", eager=False):
    e = html.escape
    small = url.replace("640x480cut", "252x189cut") if "640x480cut" in url else ""
    return (f'<img src="{e(url)}" {f"data-small={chr(34)}{e(small)}{chr(34)} " if small else ""}data-fallback="{c["fallback"]}" '
            f'alt="{e(alt)}" width="640" height="480"{"" if eager else " loading=" + chr(34) + "lazy" + chr(34)} '
            f'referrerpolicy="no-referrer" onerror="gfix(this)"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>')


def car_specs(c, lang):
    items = [str(c.get("anio", "")), f"{num(c.get('km'))} km" if c.get("km") not in (None, "") else "",
             FUEL[lang].get(c.get("combustible", ""), ""), GEAR[lang].get(c.get("cambio", ""), ""),
             f"{c['potencia_cv']} CV" if c.get("potencia_cv") else ""]
    return "".join(f"<li>{html.escape(i)}</li>" for i in items if i)


def car_msg(c, lang):
    from urllib.parse import quote
    t = f"{c['title']} {c.get('version', '')} {c.get('anio', '')}".replace("  ", " ").strip()
    url = BASE + CARS[lang] + c["slug"] + "/"
    msg = (f"Hola, me interesa el {t} ({num(c.get('precio'))} €). ¿Sigue disponible? {url}" if lang == "es"
           else f"Hello, I'm interested in the {t} (€{num(c.get('precio'))}). Is it still available? {url}")
    return SITE["whatsapp_link"] + "?text=" + quote(msg)


def car_card(c, lang):
    e = html.escape
    path = CARS[lang] + c["slug"] + "/"
    alt = (f"{c['title']} {c.get('version', '')} de segunda mano en venta en Madrid" if lang == "es"
           else f"Used {c['title']} {c.get('version', '')} for sale in Madrid")
    img = car_img(c, c["fotos"][0], alt) if c["fotos"] else f'<img src="{c["fallback"]}" alt="{e(alt)}" width="640" height="480" class="is-fallback" loading="lazy">'
    badge = ""
    if c.get("estado") == "reservado":
        badge = f'<span class="stock-badge">{"Reservado" if lang == "es" else "Reserved"}</span>'
    old = f'<s>{num(c["precio_anterior"])} €</s> ' if c.get("precio_anterior") else ""
    btn, see = ("Me interesa", "Ver coche") if lang == "es" else ("I'm interested", "View car")
    return (f'<article class="stock-card"><a class="stock-img" href="{path}">{img}{badge}'
            f'<span class="stock-price">{old}{num(c.get("precio"))} €</span></a>'
            f'<div class="stock-body"><h3><a href="{path}">{e(c["title"])}</a></h3><p class="stock-ver">{e(c.get("version", ""))}</p>'
            f'<ul class="stock-specs">{car_specs(c, lang)}</ul>'
            f'<div class="stock-actions"><a class="btn btn-gold" href="{car_msg(c, lang)}" target="_blank" rel="noopener">{btn}</a>'
            f'<a class="stock-link" href="{path}">{see} →</a></div></div></article>')


def stock_html(lang, limit=8):
    cars = load_cars()[:limit] if limit else load_cars()
    if not cars:
        return ('<p class="lead">Escríbenos por WhatsApp y te enseñamos el stock disponible.</p>' if lang == "es"
                else '<p class="lead">Message us on WhatsApp and we will show you the available stock.</p>')
    note = ("Confirma la disponibilidad por WhatsApp antes de venir."
            if lang == "es" else "Please confirm availability on WhatsApp before visiting.")
    return '<div class="stock-grid">' + "".join(car_card(c, lang) for c in cars) + f'</div><p class="small stock-note">{note}</p>'


def build_cars():
    """Listado /coches/ y una ficha por coche, en ES y EN."""
    cars = load_cars()
    urls = []
    for lang in ("es", "en"):
        other = "en" if lang == "es" else "es"
        es = lang == "es"
        title = "Coches de segunda mano en venta en Madrid" if es else "Used cars for sale in Madrid"
        desc = (f"{len(cars)} coches de ocasión revisados en Torres de la Alameda (Madrid). Precio, kilómetros y fotos. Pregunta por WhatsApp."
                if es else f"{len(cars)} inspected used cars in Torres de la Alameda (Madrid). Price, mileage and photos. Ask on WhatsApp.")
        body = (f'<section class="section"><div class="wrap"><p class="eyebrow">{"Stock disponible" if es else "Available stock"}</p>'
                f'<h1 class="h-display">{title}</h1><p class="lead">{desc}</p>{stock_html(lang, 0)}'
                f'<div class="stock-more"><a class="btn btn-plain" href="{wa(lang, "buscar")}" target="_blank" rel="noopener">'
                f'{"¿No está el tuyo? Te lo buscamos" if es else "Not here? We will find it for you"}</a></div></div></section>')
        ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": BASE + CARS[lang] + c["slug"] + "/"} for i, c in enumerate(cars)]}
        write(CARS[lang], layout(lang, title, desc, CARS[lang], CARS[other], body, ld))
        urls.append(CARS[lang])
        for c in cars:
            path = CARS[lang] + c["slug"] + "/"
            e = html.escape
            name = f"{c['title']} {c.get('version', '')}".strip()
            fotos = c["fotos"]
            alt = f"{name} {c.get('anio', '')}"
            gallery = ""
            if fotos:
                main = car_img(c, fotos[0], alt, "car-main", eager=True)
                thumbs = "".join(f'<button type="button" class="car-thumb" data-src="{e(u)}">{car_img(c, u, alt + " · " + str(i + 1))}</button>'
                                 for i, u in enumerate(fotos)) if len(fotos) > 1 else ""
                gallery = f'<div class="car-gallery">{main}<div class="car-thumbs">{thumbs}</div></div>'
            else:
                gallery = f'<div class="car-gallery"><img class="car-main is-fallback" src="{c["fallback"]}" alt="{e(alt)}" width="640" height="480"></div>'
            rows = [("Año" if es else "Year", c.get("anio")), ("Kilómetros" if es else "Mileage", f"{num(c.get('km'))} km" if c.get("km") else ""),
                    ("Combustible" if es else "Fuel", FUEL[lang].get(c.get("combustible", ""), "")),
                    ("Cambio" if es else "Gearbox", GEAR[lang].get(c.get("cambio", ""), "")),
                    ("Potencia" if es else "Power", f"{c['potencia_cv']} CV" if c.get("potencia_cv") else ""),
                    ("Carrocería" if es else "Body", BODY[lang].get(c.get("carroceria", ""), "")),
                    ("Etiqueta DGT" if es else "DGT label", c.get("etiqueta_dgt")), ("Color" if es else "Colour", c.get("color")),
                    ("Garantía" if es else "Warranty", c.get("garantia"))]
            table = "".join(f"<tr><th>{k}</th><td>{e(str(v))}</td></tr>" for k, v in rows if v)
            text = c.get("descripcion_en") if (not es and c.get("descripcion_en")) else c.get("descripcion")
            text_html = md_to_html(text) if text else (
                "<p>Pídenos por WhatsApp el historial, el informe de la DGT y más fotos de este coche. Te contestamos con todo detalle y sin compromiso.</p>"
                if es else "<p>Ask us on WhatsApp for this car's history, DGT report and more photos. We will reply in full detail, with no obligation.</p>")
            if not es and not c.get("descripcion_en") and c.get("descripcion"):
                text_html = '<p class="small">Description in Spanish:</p>' + text_html
            old = f'<s>{num(c["precio_anterior"])} €</s>' if c.get("precio_anterior") else ""
            reserved = (f'<p class="stock-badge static">{"Reservado" if es else "Reserved"}</p>' if c.get("estado") == "reservado" else "")
            ext = (f'<p class="small"><a href="{e(c["enlace_cochesnet"])}" target="_blank" rel="noopener">'
                   f'{"Ver también el anuncio en coches.net" if es else "See also the listing on coches.net"} →</a></p>' if c.get("enlace_cochesnet") else "")
            page = f"""<section class="section car-page"><div class="wrap">
<p class="crumbs"><a href="{CARS[lang]}">{"Coches en venta" if es else "Cars for sale"}</a> · {e(c.get('marca', ''))}</p>
<div class="car-layout">
{gallery}
<div class="car-info">
<h1>{e(c['title'])} <span>{e(c.get('version', ''))}</span></h1>
{reserved}
<p class="car-price">{old}<strong>{num(c.get('precio'))} €</strong></p>
<ul class="stock-specs">{car_specs(c, lang)}</ul>
<a class="btn btn-green btn-xl" href="{car_msg(c, lang)}" target="_blank" rel="noopener">{"Me interesa: preguntar por WhatsApp" if es else "I'm interested: ask on WhatsApp"}</a>
<p class="small">{"Te contestamos por WhatsApp en el" if es else "We reply on WhatsApp at"} <a href="tel:{SITE['phone_intl']}">{SITE['phone']}</a> · {e(SITE['address'])}</p>
<a class="btn btn-plain" href="{SITE['maps_link']}" target="_blank" rel="noopener">{"Cómo llegar" if es else "Directions"}</a>
</div></div>
<div class="car-details">
<div class="prose">{text_html}</div>
<table class="car-table">{table}</table>
</div>
{ext}
<p><a href="{CARS[lang]}">← {"Ver todos los coches" if es else "See all cars"}</a></p>
</div></section>"""
            ptitle = (f"{name} {c.get('anio', '')} de segunda mano en Madrid · {num(c.get('precio'))} €" if es
                      else f"Used {name} {c.get('anio', '')} for sale in Madrid · €{num(c.get('precio'))}")
            pdesc = (f"{name} de {c.get('anio', '')} con {num(c.get('km'))} km, {FUEL[lang].get(c.get('combustible', ''), '').lower()}, por {num(c.get('precio'))} €. En Torres de la Alameda (Madrid). Pregunta por WhatsApp."
                     if es else f"{name} from {c.get('anio', '')}, {num(c.get('km'))} km, {FUEL[lang].get(c.get('combustible', ''), '').lower()}, €{num(c.get('precio'))}. In Torres de la Alameda (Madrid). Ask on WhatsApp.")
            imgs = [u if u.startswith("http") else BASE + u for u in fotos]
            car_ld = {"@context": "https://schema.org", "@type": "Car", "name": f"{name} {c.get('anio', '')}".strip(),
                      "brand": {"@type": "Brand", "name": c.get("marca", "")}, "model": c.get("modelo", ""),
                      "vehicleModelDate": str(c.get("anio", "")), "itemCondition": "https://schema.org/UsedCondition",
                      "url": BASE + path,
                      "offers": {"@type": "Offer", "price": c.get("precio"), "priceCurrency": "EUR", "url": BASE + path,
                                 "availability": "https://schema.org/LimitedAvailability" if c.get("estado") == "reservado" else "https://schema.org/InStock",
                                 "seller": {"@id": BASE + "/#negocio"}}}
            if imgs:
                car_ld["image"] = imgs
            if c.get("km"):
                car_ld["mileageFromOdometer"] = {"@type": "QuantitativeValue", "value": c["km"], "unitCode": "KMT"}
            if c.get("combustible"):
                car_ld["fuelType"] = FUEL["en"].get(c["combustible"], c["combustible"])
            if c.get("cambio"):
                car_ld["vehicleTransmission"] = GEAR["en"].get(c["cambio"], c["cambio"])
            if c.get("version"):
                car_ld["vehicleConfiguration"] = c["version"]
            crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": SITE["brand_owner"], "item": BASE + HOME[lang]},
                {"@type": "ListItem", "position": 2, "name": "Coches en venta" if es else "Cars for sale", "item": BASE + CARS[lang]},
                {"@type": "ListItem", "position": 3, "name": name, "item": BASE + path}]}
            write(path, layout(lang, ptitle, pdesc, path, CARS[other] + c["slug"] + "/", page, [car_ld, crumbs], og_type="product"))
            urls.append(path)
    return urls


def reviews_html(lang):
    data = _load("reviews.json", {}).get("resenas", [])
    e = html.escape
    out = []
    for r in data:
        src = "Google" if r["source"] == "google" else "Wallapop"
        stars = '<span class="stars" aria-label="5/5">★★★★★</span>' if r["source"] == "google" else ""
        car = ""
        if r.get("car"):
            car = f'<p class="rev-car">{"Compró" if lang == "es" else "Bought"}: {e(r["car"])}</p>'
        out.append(f'<figure class="rev"><figcaption><strong>{e(r["name"])}</strong>'
                   f'<span class="rev-src rev-{r["source"]}">{src}</span></figcaption>{stars}'
                   f'<blockquote>{e(r["text"])}</blockquote>{car}</figure>')
    return '<div class="rev-grid">' + "".join(out) + "</div>"


def social_html(lang):
    items = [("google_link", "Google"), ("tiktok_link", "TikTok"), ("cochesnet_link", "coches.net"), ("wallapop_link", "Wallapop")]
    return '<p class="social">' + "".join(
        f'<a href="{SITE[k]}" target="_blank" rel="noopener">{n}</a>' for k, n in items if SITE.get(k)) + "</p>"


def map_html(lang):
    if lang == "es":
        t, b, n = "Mapa de Google", "Ver mapa aquí", "Al cargar el mapa, Google puede instalar cookies y tratar tu IP. Si no quieres, usa el botón «Cómo llegar»."
    else:
        t, b, n = "Google map", "Show map here", "Loading the map lets Google set cookies and process your IP. If you'd rather not, use the Directions button."
    return (f'<div class="map-embed" data-map-src="{html.escape(SITE["maps_embed"])}" data-map-title="{t}">'
            f'<p class="map-town">Torres de la Alameda</p><p>C. Atenas, 24 · 28813 · Madrid</p>'
            f'<button type="button" class="btn btn-plain" data-map-load>{b}</button><p class="small">{n}</p></div>')


def fill(text, lang="es"):
    """Sustituye {{clave}} por valores de site.json y {{wa_x}} por enlaces de WhatsApp."""
    blocks = {"stock": stock_html, "reviews": reviews_html, "social": social_html, "map": map_html}

    def rep(m):
        k = m.group(1)
        if k in blocks:
            return blocks[k](lang)
        if k.startswith("wa_") and k[3:] in WA_TEXT[lang]:
            return wa(lang, k[3:])
        return str(SITE.get(k, m.group(0)))
    return re.sub(r"\{\{(\w+)\}\}", rep, text)


def inline_md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)

    def link(m):
        txt, url = m.group(1), m.group(2)
        ext = url.startswith("http")
        attrs = ' rel="noopener" target="_blank"' if ext else ""
        return f'<a href="{url}"{attrs}>{txt}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)


def md_to_html(md):
    out, para, lst, ltype = [], [], [], None

    def flush():
        nonlocal para, lst, ltype
        if para:
            out.append("<p>" + inline_md(" ".join(para)) + "</p>")
            para = []
        if lst:
            out.append(f"<{ltype}>" + "".join(f"<li>{inline_md(i)}</li>" for i in lst) + f"</{ltype}>")
            lst, ltype = [], None

    for raw in md.splitlines():
        line = raw.rstrip()
        if not line.strip():
            flush()
            continue
        h = re.match(r"^(#{2,4})\s+(.*)", line)
        ul = re.match(r"^\s*[-*]\s+(.*)", line)
        ol = re.match(r"^\s*\d+\.\s+(.*)", line)
        if h:
            flush()
            lvl = len(h.group(1))
            txt = h.group(2)
            hid = slugify(txt)
            out.append(f'<h{lvl} id="{hid}">{inline_md(txt)}</h{lvl}>')
        elif line.startswith(">"):
            flush()
            out.append("<blockquote><p>" + inline_md(line.lstrip("> ")) + "</p></blockquote>")
        elif ul or ol:
            if para:
                out.append("<p>" + inline_md(" ".join(para)) + "</p>")
                para = []
            t = "ul" if ul else "ol"
            if ltype and ltype != t:
                flush()
            ltype = t
            lst.append((ul or ol).group(1))
        else:
            if lst:
                flush()
            para.append(line.strip())
    flush()
    return "\n".join(out)


def slugify(s):
    s = s.lower()
    for a, b in zip("áéíóúüñ", "aeiouun"):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def fmt_date(d, lang):
    dt = datetime.strptime(d, "%Y-%m-%d")
    m = T[lang]["months"][dt.month - 1]
    return f"{dt.day} de {m} de {dt.year}" if lang == "es" else f"{m} {dt.day}, {dt.year}"


def reading_minutes(text):
    return max(2, round(len(re.findall(r"\w+", text)) / 220))


def write(path, content):
    full = os.path.join(DIST, path.strip("/"), "index.html") if not path.endswith(".xml") and not path.endswith(".txt") else os.path.join(DIST, path.strip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def wrap_words(text, width):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def cover_svg(title, category):
    """Imagen de portada generada para cada entrada (SVG, colores de la marca)."""
    cat = html.escape(category)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" role="img" aria-label="{html.escape(title)}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#12291D"/><stop offset="1" stop-color="#0B3219"/></linearGradient>
<linearGradient id="au" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B8913A"/><stop offset="0.5" stop-color="#E9CF8A"/><stop offset="1" stop-color="#B8913A"/></linearGradient>
<radialGradient id="l" cx="0.72" cy="0.55" r="0.5"><stop offset="0" stop-color="#2D5A3D"/><stop offset="1" stop-color="#0B3219" stop-opacity="0"/></radialGradient></defs>
<rect width="1200" height="630" fill="url(#g)"/><rect width="1200" height="630" fill="url(#l)"/>
<rect x="28" y="28" width="1144" height="574" fill="none" stroke="url(#au)" stroke-width="2" opacity="0.6"/>
<g fill="none" stroke="url(#au)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity="0.9">
<path d="M560 440 C560 404 580 386 624 376 L712 360 C754 312 806 280 884 276 L990 276 C1046 280 1080 306 1112 350 L1140 356 C1156 362 1162 380 1162 404 L1162 432"/>
<path d="M742 360 C770 326 810 306 860 304 L930 304 L930 360 Z M950 304 L990 304 C1030 306 1056 326 1080 360 L950 360 Z"/>
<circle cx="680" cy="446" r="52"/><circle cx="1070" cy="446" r="52"/><path d="M732 446 H1018"/></g>
<text x="80" y="300" font-family="Georgia, 'Times New Roman', serif" font-size="60" font-weight="700" fill="#FFFFFF">{cat}</text>
<rect x="80" y="330" width="120" height="4" fill="url(#au)"/>
<text x="80" y="540" font-family="Georgia, 'Times New Roman', serif" font-size="34" font-weight="700" fill="#D4AF5A" letter-spacing="2">GRUPO GOYENECHE</text>
<text x="80" y="572" font-family="Arial, Helvetica, sans-serif" font-size="17" letter-spacing="9" fill="#E9DFC6">GALLERY</text>
</svg>"""


WA_ICON = '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></svg>'

WA_LABELS = {
    "es": [("comprar", "Quiero comprar un coche"), ("vender", "Quiero vender mi coche"), ("valorar", "Quiero que valoréis mi coche"),
           ("asesorar", "Quiero que me asesoréis"), ("buscar", "Quiero que me busquéis un coche"), ("hablar", "Quiero hablar con una persona")],
    "en": [("comprar", "I want to buy a car"), ("vender", "I want to sell my car"), ("valorar", "I want a valuation"),
           ("asesorar", "I want advice"), ("buscar", "Find a car for me"), ("hablar", "I want to talk to a person")],
}


def wa_menu(lang):
    title = "¿En qué podemos ayudarte?" if lang == "es" else "How can we help you?"
    sub = ("Elige una opción y se abrirá WhatsApp con tu mensaje listo para enviar a nuestro equipo."
           if lang == "es" else "Choose an option and WhatsApp will open with your message ready to send to our team.")
    close = "Cerrar" if lang == "es" else "Close"
    items = "".join(f'<a href="{wa(lang, k)}" target="_blank" rel="noopener">{html.escape(v)}<span aria-hidden="true">→</span></a>' for k, v in WA_LABELS[lang])
    return (f'<div class="wa-menu" id="wa-menu" role="dialog" aria-modal="false" aria-labelledby="wa-menu-t" hidden>'
            f'<div class="wa-menu-head"><strong id="wa-menu-t">{title}</strong><button type="button" class="wa-close" data-wa-close aria-label="{close}">×</button></div>'
            f'<p>{sub}</p><nav class="wa-menu-list">{items}</nav>'
            f'<p class="wa-menu-tel">WhatsApp · {"" if lang == "es" else "+34 "}{SITE["phone"]}</p></div>')


# ---------------------------------------------------------------- plantilla
def layout(lang, title, description, path, alt, body, jsonld=None, og_type="website", noindex=False):
    t = T[lang]
    other = "en" if lang == "es" else "es"
    canonical = BASE + path
    alt_url = BASE + alt if alt else BASE + HOME[other]
    hreflang = (
        f'<link rel="alternate" hreflang="{lang}" href="{canonical}">\n'
        f'<link rel="alternate" hreflang="{other}" href="{alt_url}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{BASE + (path if lang == "es" else (alt or "/"))}">'
    )
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    full_title = title if "Grupo Goyeneche" in title else f"{title} | Grupo Goyeneche"
    leg = LEGAL[lang]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
{robots}
<link rel="canonical" href="{canonical}">
{hreflang}
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/img/logo.jpg">
<meta property="og:locale" content="{'es_ES' if lang == 'es' else 'en_GB'}">
<link rel="icon" href="/img/favicon.png">
<link rel="stylesheet" href="/css/styles.css">
<link rel="alternate" type="application/rss+xml" title="Blog Grupo Goyeneche" href="{BASE}{'/blog/rss.xml' if lang == 'es' else '/en/blog/rss.xml'}">
{ld}
<script>window.GONE_CONFIG={json.dumps({"ga4": SITE.get("ga4_id", ""), "lang": lang, "cookies": leg["cookies"], "privacy": leg["privacy"], "contact": HOME[lang] + "#contacto"})};</script>
<script src="/js/cookies.js" defer></script>
<script src="/js/wa.js" defer></script>
<meta name="geo.region" content="ES-MD">
<meta name="geo.placename" content="Torres de la Alameda, Madrid">
</head>
<body>
<script>if(/(invite|recovery|confirmation|email_change)_token=/.test(location.hash))location.replace('/admin/'+location.hash);</script>
<script>function gfix(i){{if(i.dataset.small&&!i.dataset.t){{i.dataset.t=1;i.src=i.dataset.small;}}else if(i.dataset.fallback&&i.src.indexOf(i.dataset.fallback)<0){{i.src=i.dataset.fallback;i.classList.add('is-fallback');}}}}</script>
<a class="skip" href="#main">{'Saltar al contenido' if lang == 'es' else 'Skip to content'}</a>
<header class="site-header">
<nav class="wrap nav" aria-label="{'Principal' if lang == 'es' else 'Main'}">
<a class="brand" href="{HOME[lang]}" aria-label="Grupo Goyeneche Gallery"><img src="/img/logo-brand.jpg" alt="Grupo Goyeneche Gallery" width="119" height="72"></a>
<div class="nav-links">
<a href="{CARS[lang]}">{t['nav_cars']}</a>
<a href="{SERV[lang]['buy']}">{t['nav_buy']}</a>
<a href="{SERV[lang]['sell']}">{t['nav_sell']}</a>
<a href="{SERV[lang]['value']}">{t['nav_value']}</a>
<a href="{SERV[lang]['find']}">{t['nav_find']}</a>
<a href="{BLOG[lang]}">{t['nav_blog']}</a>
<a class="lang" href="{alt or HOME[other]}" hreflang="{other}" lang="{other}">{t['switch']}</a>
<a class="btn btn-gold" href="{wa(lang, 'hablar')}" target="_blank" rel="noopener" data-wa-menu aria-haspopup="dialog" aria-controls="wa-menu">{t['nav_contact']}</a>
</div>
</nav>
</header>
<main id="main">
{body}
</main>
<a class="wa-float" href="{wa(lang, 'hablar')}" target="_blank" rel="noopener" data-wa-menu aria-haspopup="dialog" aria-controls="wa-menu" aria-label="{'Escríbenos por WhatsApp' if lang == 'es' else 'Message us on WhatsApp'}">{WA_ICON}<span>WhatsApp</span></a>
{wa_menu(lang)}
<footer class="site-footer">
<div class="wrap footer-grid">
<div>
<img src="/img/logo.jpg" alt="Grupo Goyeneche Gallery" width="200" height="125" loading="lazy" style="width:200px;border-radius:10px;margin-bottom:10px">
<p>{SITE['brand_owner']} · {SITE['company_name']} · {SITE['company_cif']}</p>
<p>{SITE['address']}</p>
<p>{'Teléfono y WhatsApp' if lang == 'es' else 'Phone and WhatsApp'}: <a href="tel:{SITE['phone_intl']}" style="color:var(--soft)">{SITE['phone']}</a> · <a href="{SITE['maps_link']}" target="_blank" rel="noopener" style="color:var(--soft)">{'Cómo llegar' if lang == 'es' else 'Directions'}</a></p>
{social_html(lang)}
</div>
<nav aria-label="{'Servicios' if lang == 'es' else 'Services'}" class="footer-links">
<a href="{CARS[lang]}">{t['nav_cars']}</a>
<a href="{SERV[lang]['buy']}">{t['nav_buy']}</a>
<a href="{SERV[lang]['sell']}">{t['nav_sell']}</a>
<a href="{SERV[lang]['value']}">{t['nav_value']}</a>
<a href="{SERV[lang]['find']}">{t['nav_find']}</a>
<a href="{SERV[lang]['advice']}">{'Asesoramiento' if lang == 'es' else 'Advice'}</a>
<a href="{BLOG[lang]}">{t['nav_blog']}</a>
</nav>
<nav aria-label="Legal" class="footer-links">
<a href="{leg['legal']}">{t['legal']}</a>
<a href="{leg['privacy']}">{t['privacy']}</a>
<a href="{leg['cookies']}">{t['cookies']}</a>
<a href="{leg['terms']}">{t['terms']}</a>
<button type="button" class="linklike" data-cookie-settings>{t['cookie_settings']}</button>
</nav>
</div>
</footer>
</body>
</html>
"""


# ---------------------------------------------------------------- construcción
def build_pages():
    for lang in ("es", "en"):
        folder = os.path.join(ROOT, "pages", lang)
        for name in sorted(os.listdir(folder)):
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                meta, body = parse_front(f.read())
            body = fill(body, lang)
            jsonld = None
            if meta["slug"] in ("/", "/en/"):
                jsonld = {
                    "@context": "https://schema.org", "@type": "AutoDealer",
                    "@id": BASE + "/#negocio", "name": SITE["brand_owner"], "url": BASE + meta["slug"],
                    "logo": BASE + "/img/logo.jpg", "image": BASE + "/img/logo.jpg",
                    "telephone": SITE["phone_intl"], "hasMap": SITE["maps_link"],
                    "sameAs": [SITE[k] for k in ("google_link", "tiktok_link", "cochesnet_link", "wallapop_link") if SITE.get(k)],
                    "address": {"@type": "PostalAddress", "streetAddress": SITE["street"],
                                "postalCode": SITE["postal_code"], "addressLocality": SITE["locality"],
                                "addressRegion": SITE["region"], "addressCountry": "ES"},
                    "areaServed": [{"@type": "City", "name": n} for n in ("Torres de la Alameda", "Alcalá de Henares", "Torrejón de Ardoz", "Arganda del Rey", "Madrid")]
                                  + [{"@type": "AdministrativeArea", "name": "Comunidad de Madrid"}, {"@type": "Country", "name": "España"}],
                    "knowsLanguage": ["es", "en"],
                }
            elif meta.get("crumb"):
                jsonld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": SITE["brand_owner"], "item": BASE + HOME[lang]},
                    {"@type": "ListItem", "position": 2, "name": meta["crumb"], "item": BASE + meta["slug"]}]}
            noindex = meta.get("noindex") == "true"
            write(meta["slug"], layout(lang, meta["title"], meta["description"], meta["slug"],
                                       meta.get("alt"), body, jsonld, noindex=noindex))
            yield lang, meta


def load_posts(lang):
    folder = os.path.join(ROOT, "posts", lang)
    posts = []
    today = date.today().isoformat()
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".md"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            meta, body = parse_front(f.read())
        if meta.get("date", "9999") > today or meta.get("draft") == "true":
            continue
        meta["body"] = body
        meta["path"] = BLOG[lang] + meta["slug"] + "/"
        posts.append(meta)
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)
    return posts


def build_blog(lang, posts, alt_map):
    t = T[lang]
    os.makedirs(os.path.join(DIST, "img", "blog"), exist_ok=True)
    for p in posts:
        p["cover"] = f"/img/blog/{lang}-{p['slug']}.svg"
        with open(os.path.join(DIST, p["cover"].strip("/")), "w", encoding="utf-8") as f:
            f.write(cover_svg(p["title"], p.get("category", "Blog")))
    for p in posts:
        alt = alt_map.get(p.get("alt", ""), None)
        body_html = md_to_html(p["body"])
        article = f"""<article class="post wrap-narrow">
<p class="crumbs"><a href="{BLOG[lang]}">{t['nav_blog']}</a> · {html.escape(p.get('category', ''))}</p>
<h1>{html.escape(p['title'])}</h1>
<img class="cover" src="{p['cover']}" alt="" width="1200" height="630">
<p class="post-meta">{t['published']} <time datetime="{p['date']}">{fmt_date(p['date'], lang)}</time> · {reading_minutes(p['body'])} {t['min']} · Grupo Goyeneche</p>
<div class="prose">
{body_html}
</div>
<p class="disclaimer">{t['disclaimer']}</p>
<aside class="post-cta">
<h2>{t['cta_title']}</h2>
<p>{t['cta_text']}</p>
<a class="btn btn-gold" href="{wa(lang, 'asesorar')}" target="_blank" rel="noopener">{t['cta_btn']}</a>
</aside>
<p><a href="{BLOG[lang]}">← {t['back']}</a></p>
</article>"""
        ld = {
            "@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
            "description": p["description"], "datePublished": p["date"], "inLanguage": lang,
            "author": {"@type": "Organization", "name": "Grupo Goyeneche"},
            "publisher": {"@type": "Organization", "name": "Grupo Goyeneche", "logo": {"@type": "ImageObject", "url": BASE + "/img/logo.jpg"}},
            "mainEntityOfPage": BASE + p["path"], "image": BASE + p["cover"],
        }
        ld = [ld, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": SITE["brand_owner"], "item": BASE + HOME[lang]},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + BLOG[lang]},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": BASE + p["path"]}]}]
        write(p["path"], layout(lang, p["title"], p["description"], p["path"], alt, article, ld, og_type="article"))

    cards = "\n".join(
        f"""<article class="card post-card">
<a href="{p['path']}" tabindex="-1" aria-hidden="true"><img class="cover" src="{p['cover']}" alt="" width="1200" height="630" loading="lazy"></a>
<p class="tag">{html.escape(p.get('category', ''))}</p>
<h2><a href="{p['path']}">{html.escape(p['title'])}</a></h2>
<p>{html.escape(p['description'])}</p>
<p class="post-meta"><time datetime="{p['date']}">{fmt_date(p['date'], lang)}</time> · {reading_minutes(p['body'])} {t['min']}</p>
<a class="more" href="{p['path']}">{t['read_more']} →</a>
</article>""" for p in posts)
    index = f"""<section class="section"><div class="wrap">
<p class="eyebrow">Blog</p>
<h1 class="h-display">{t['blog_title']}</h1>
<p class="lead">{t['blog_desc']}</p>
<div class="grid-3 blog-grid">
{cards}
</div></div></section>"""
    other = "en" if lang == "es" else "es"
    write(BLOG[lang], layout(lang, t["blog_title"], t["blog_desc"], BLOG[lang], BLOG[other], index))

    # RSS
    items = "".join(
        f"<item><title>{html.escape(p['title'])}</title><link>{BASE + p['path']}</link>"
        f"<guid>{BASE + p['path']}</guid><pubDate>{datetime.strptime(p['date'], '%Y-%m-%d').strftime('%a, %d %b %Y 08:00:00 +0000')}</pubDate>"
        f"<description>{html.escape(p['description'])}</description></item>" for p in posts[:30])
    rss = (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{html.escape(t["blog_title"])}</title>'
           f'<link>{BASE + BLOG[lang]}</link><description>{html.escape(t["blog_desc"])}</description><language>{lang}</language>{items}</channel></rss>')
    write(BLOG[lang] + "rss.xml", rss)


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "static"), DIST)
    # imágenes guardadas en base64 (*.b64) para poder versionarlas como texto
    import base64
    for r, _, fs in os.walk(DIST):
        for fn in fs:
            if fn.endswith(".b64"):
                src = os.path.join(r, fn)
                with open(src, encoding="ascii") as f:
                    data = base64.b64decode(f.read())
                with open(src[:-4], "wb") as f:
                    f.write(data)
                os.remove(src)
    urls = [meta for _, meta in build_pages() if meta.get("noindex") != "true"]
    posts = {lang: load_posts(lang) for lang in ("es", "en")}
    # mapa slug->ruta para enlazar traducciones (campo alt = slug del otro idioma)
    paths = {}
    for lang, plist in posts.items():
        for p in plist:
            paths[p["slug"]] = p["path"]
    for lang in ("es", "en"):
        build_blog(lang, posts[lang], paths)
    # lastmod solo cuando la fecha es real (entradas y portadas del blog); poner la fecha
    # de compilación en todas las URLs hace que Google deje de fiarse de esta señal
    loc = [(BASE + m["slug"], "") for m in urls]
    for lang in ("es", "en"):
        loc.append((BASE + BLOG[lang], posts[lang][0]["date"] if posts[lang] else ""))
    loc += [(BASE + p["path"], p["date"]) for pl in posts.values() for p in pl]
    loc += [(BASE + u, "") for u in build_cars()]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    sitemap += "".join(f"<url><loc>{u}</loc>" + (f"<lastmod>{d}</lastmod>" if d else "") + "</url>"
                       for u, d in loc) + "</urlset>"
    write("/sitemap.xml", sitemap)
    write("/robots.txt", f"User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: {BASE}/sitemap.xml\n")
    print(f"OK: {len(urls)} páginas, {len(posts['es'])} entradas ES, {len(posts['en'])} entradas EN -> dist/")


if __name__ == "__main__":
    main()
