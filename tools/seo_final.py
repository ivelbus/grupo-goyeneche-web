#!/usr/bin/env python3
"""Ajustes SEO sobre dist/. Netlify lo ejecuta después de build.py.

- Títulos que caben en Google (portada y fichas).
- Al compartir una ficha (WhatsApp, redes) se ve la foto del coche, no el logo.
- Las fichas sin descripción llevan un texto propio, hecho solo con los datos del panel.
- Cada ficha enlaza a otros coches en venta.
- El listado y las fichas destacan el informe pericial de un perito colegiado y la garantía propia de 1 año (pedido por Ignacio, dic. 2026).
- La descripción que ve Google (y la de compartir) también lo dice, con «Comunidad de Madrid» en vez de «(Madrid)».
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
sys.path.insert(0, ROOT)
from build import BASE, CARS, FUEL, GEAR, load_cars, num  # noqa: E402

PORTADA = {
    "index.html": "Coches de segunda mano en la Comunidad de Madrid | Grupo Goyeneche",
    "en/index.html": "Used cars in the Community of Madrid | Grupo Goyeneche",
}

PORTADA_DESC = {
    "index.html": ("Coches de segunda mano en Torres de la Alameda, Comunidad de Madrid, revisados por perito colegiado "
                   "independiente, con informe técnico y 1 año de garantía."),
    "en/index.html": ("Used cars in Torres de la Alameda, Community of Madrid, inspected by an independent chartered "
                      "assessor, with a technical report and a 1-year warranty."),
}


PERITO = {
    "es": ("Todos nuestros coches vienen revisados por un perito colegiado independiente, con su informe técnico de estado "
           "y funcionamiento, y con 1 año de garantía propia de Grupo Goyeneche.",
           ["Informe pericial de un perito colegiado independiente: frenos, dirección, transmisión, suspensión, motor, "
            "carrocería, interior, bajos, luces y neumáticos, y comprobación de los kilómetros.",
            "1 año de garantía propia de Grupo Goyeneche."]),
    "en": ("All our cars are inspected by an independent chartered assessor (perito colegiado), with a technical report on "
           "their condition, and come with Grupo Goyeneche's own 1-year warranty.",
           ["Expert report from an independent chartered assessor (perito colegiado): brakes, steering, transmission, "
            "suspension, engine, bodywork, interior, underbody, lights and tyres, plus a mileage check.",
            "Grupo Goyeneche's own 1-year warranty."]),
}


def editar(ruta, fn):
    with open(ruta, encoding="utf-8") as f:
        t = f.read()
    n = fn(t)
    if n != t:
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(n)


def poner_titulo(t, titulo):
    e = html.escape(titulo)
    t = re.sub(r"<title>.*?</title>", lambda m: f"<title>{e}</title>", t, count=1)
    return re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e, t, count=1)


def poner_desc(t, desc):
    e = html.escape(desc)
    t = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + e, t, count=1)
    return re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + e, t, count=1)


def desc_coche(c, lang):
    nombre = c["title"]  # sin versión: así cabe lo importante en lo que muestra Google
    fuel = FUEL[lang].get(c.get("combustible", ""), "").lower()
    km, precio = num(c.get("km")), num(c.get("precio"))
    if lang == "es":
        datos = ", ".join(x for x in [f"{km} km" if km else "", fuel, f"{precio} €"] if x)
        return (f"{nombre} de {c.get('anio')}, {datos}. Revisado por perito colegiado independiente, con informe técnico "
                f"y 1 año de garantía. Torres de la Alameda, Comunidad de Madrid.")
    datos = ", ".join(x for x in [f"{km} km" if km else "", fuel, f"€{precio}"] if x)
    return (f"{c.get('anio')} {nombre}: {datos}. Inspected by an independent chartered assessor, with a technical report "
            f"and a 1-year warranty. Torres de la Alameda, Community of Madrid.")


def texto_coche(c, lang):
    nombre = f"{c['title']} {c.get('version') or ''}".strip()
    km, cv, precio = num(c.get("km")), c.get("potencia_cv"), num(c.get("precio"))
    fuel = FUEL[lang].get(c.get("combustible", ""), "").lower()
    gear = GEAR[lang].get(c.get("cambio", ""), "").lower()
    if lang == "es":
        if fuel in ("gasolina", "glp"):
            fuel = "de " + fuel
        estado = "está reservado" if c.get("estado") == "reservado" else f"está a la venta por {precio} €"
        datos = [f"{km} km" if km else "", f"motor {fuel}" + (f" de {cv} CV" if cv else "") if fuel else "", f"cambio {gear}" if gear else ""]
        datos = [d for d in datos if d]
        lista = ", ".join(datos[:-1]) + (" y " if len(datos) > 1 else "") + (datos[-1] if datos else "")
        return (f"Este {nombre} de segunda mano, de {c.get('anio')}, {estado} en Grupo Goyeneche Gallery, en Torres de la Alameda, "
                f"Comunidad de Madrid." + (f" Tiene {lista}." if lista else ""))
    estado = "is reserved" if c.get("estado") == "reservado" else f"is for sale for €{precio}"
    datos = [f"{km} km" if km else "", f"{fuel} engine" + (f" ({cv} CV)" if cv else "") if fuel else "", f"{gear} gearbox" if gear else ""]
    datos = [d for d in datos if d]
    return (f"This used {c.get('anio')} {nombre} {estado} at Grupo Goyeneche Gallery in Torres de la Alameda, Community of Madrid."
            + (" Key facts: " + ", ".join(datos) + "." if datos else ""))


def main():
    for rel, titulo in PORTADA.items():
        editar(os.path.join(DIST, rel), lambda t, x=titulo, d=PORTADA_DESC[rel]: poner_desc(poner_titulo(t, x), d))
    coches = load_cars()
    for lang in ("es", "en"):
        aviso = f'<p class="lead"><strong>{html.escape(PERITO[lang][0])}</strong></p>'
        ldesc = (f"{len(coches)} coches de segunda mano revisados por perito colegiado independiente, con informe técnico y 1 año "
                 "de garantía. Torres de la Alameda, Comunidad de Madrid." if lang == "es" else
                 f"{len(coches)} used cars inspected by an independent chartered assessor, with a technical report and a 1-year "
                 "warranty. Torres de la Alameda, Community of Madrid.")
        editar(os.path.join(DIST, CARS[lang].strip("/"), "index.html"),
               lambda t, a=aviso, d=ldesc: poner_desc(t if a in t else t.replace('</p><div class="stock-grid">', '</p>' + a + '<div class="stock-grid">', 1), d))
        for i, c in enumerate(coches):
            ruta = os.path.join(DIST, CARS[lang].strip("/"), c["slug"], "index.html")
            nombre = f"{c['title']} {c.get('version') or ''}".strip()
            def tit(n):
                return (f"{n} {c.get('anio')} de segunda mano · {num(c.get('precio'))} €" if lang == "es"
                        else f"Used {n} {c.get('anio')} · €{num(c.get('precio'))}")
            titulo = tit(nombre)
            if len(titulo) > 53:  # con « | Goyeneche» pasaría de ~65: Google cortaría el precio
                titulo = tit(c["title"])
            otros = (coches[i + 1:] + coches[:i])[:3]

            def fn(t):
                t = poner_titulo(t, titulo + " | Goyeneche")
                t = poner_desc(t, desc_coche(c, lang))
                perito = "".join(f'<p class="car-perito"><strong>✓ {html.escape(x)}</strong></p>' for x in PERITO[lang][1])
                if perito not in t:
                    t = t.replace('</strong></p>\n<ul class="stock-specs">', '</strong></p>\n' + perito + '\n<ul class="stock-specs">', 1)
                if c["fotos"]:
                    u = c["fotos"][0]
                    u = u if u.startswith("http") else BASE + u
                    t = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + html.escape(u), t, count=1)
                if not c.get("descripcion"):
                    t = t.replace('<div class="prose"><p>', f'<div class="prose"><p>{html.escape(texto_coche(c, lang))}</p><p>', 1)
                if otros:
                    cab = "Otros coches en venta" if lang == "es" else "Other cars for sale"
                    lis = "".join(f'<li><a href="{CARS[lang]}{o["slug"]}/">{html.escape(o["title"])} {html.escape(o.get("version") or "")} · {num(o.get("precio"))} €</a></li>' for o in otros)
                    bloque = f'<div class="prose"><h2>{cab}</h2><ul>{lis}</ul></div>\n'
                    t = t.replace(f'<p><a href="{CARS[lang]}">← ', bloque + f'<p><a href="{CARS[lang]}">← ', 1)
                return t
            editar(ruta, fn)
    print(f"SEO: {len(coches)} coches ajustados")


if __name__ == "__main__":
    main()
