#!/usr/bin/env python3
"""Reglas de texto pedidas por Ramón (dic. 2026). Netlify lo ejecuta antes de build.py.

- Portada sin el dibujo del coche.
- Los textos comerciales dicen «Comunidad de Madrid», no «Madrid», y no mencionan el Corredor del Henares.
No toca direcciones postales, textos legales ni el blog. Se puede ejecutar varias veces sin problema.
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMBIOS = [
    (" en Madrid y el Corredor del Henares", " en la Comunidad de Madrid"),
    (" in Madrid and the Henares Corridor", " in the Community of Madrid"),
    (" y del Corredor del Henares", ""),
    (" and the Henares Corridor", ""),
    ("Madrid capital, Alcalá de Henares, Torrejón de Ardoz, Arganda del Rey, el Corredor del Henares y el resto", "toda la Comunidad de Madrid y del resto"),
    ("Madrid city, Alcalá de Henares, Torrejón de Ardoz, Arganda del Rey, the Henares Corridor", "all over the Community of Madrid"),
    ("fuera de Madrid?", "fuera de la Comunidad de Madrid?"),
    ("outside Madrid?", "outside the Community of Madrid?"),
    ("Arganda del Rey\", \"Madrid\")", "Arganda del Rey\")"),
]

archivos = ["build.py"]
for idioma in ("es", "en"):
    for patron in ("home.html", "svc-*.html"):
        archivos += [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "pages", idioma, patron))]

for nombre in archivos:
    ruta = os.path.join(ROOT, nombre)
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    texto = re.sub(r'<div><img class="hero-car"[^>]*></div>\n', "", texto)
    texto = texto.replace('id="inicio">\n<div class="wrap split">', 'id="inicio">\n<div class="wrap">')
    for antes, ahora in CAMBIOS:
        texto = texto.replace(antes, ahora)
    region = "Community of Madrid" if "/en/" in nombre else "Comunidad de Madrid"
    texto = texto.replace("Torres de la Alameda · Madrid</p>", f"Torres de la Alameda · {region}</p>")
    lineas = []
    for linea in texto.split("\n"):
        # La etiqueta ambiental sí se refiere a la ciudad de Madrid
        if "Etiqueta ambiental" not in linea and "Environmental label" not in linea:
            linea = re.sub(r"\ben Madrid\b", "en la Comunidad de Madrid", linea)
            linea = re.sub(r"\bin Madrid\b", "in the Community of Madrid", linea)
        lineas.append(linea)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas))
