#!/usr/bin/env python3
"""Añade en cada ficha el enlace al anuncio de Wallapop (campo enlace_wallapop del panel).
Netlify lo ejecuta después de build.py."""
import html
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from build import CARS, DIST, load_cars  # noqa: E402

for c in load_cars():
    if not c.get("enlace_wallapop"):
        continue
    for lang in ("es", "en"):
        ruta = os.path.join(DIST, CARS[lang].strip("/"), c["slug"], "index.html")
        with open(ruta, encoding="utf-8") as f:
            t = f.read()
        texto = "Ver también el anuncio en Wallapop" if lang == "es" else "See also the listing on Wallapop"
        enlace = f'<p class="small"><a href="{html.escape(c["enlace_wallapop"])}" target="_blank" rel="noopener">{texto} →</a></p>\n'
        marca = f'<p><a href="{CARS[lang]}">← '
        if texto not in t and marca in t:
            t = t.replace(marca, enlace + marca, 1)
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(t)
