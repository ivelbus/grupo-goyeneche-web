#!/usr/bin/env python3
"""Nombre del sitio e icono para Google. Netlify lo ejecuta después de build.py."""
import json
import os

DIST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dist")
SITIO = {"@context": "https://schema.org", "@type": "WebSite", "name": "Grupo Goyeneche Gallery",
         "alternateName": ["Grupo Goyeneche", "Goyeneche Gallery"], "url": "https://grupogoyenechegallery.com/"}
VIEJO = '<link rel="icon" href="/img/favicon.png">'
NUEVO = ('<link rel="icon" type="image/png" sizes="96x96" href="/img/favicon.png">\n'
         '<link rel="apple-touch-icon" href="/img/favicon.png">')

for carpeta, _, archivos in os.walk(DIST):
    for nombre in archivos:
        if not nombre.endswith(".html"):
            continue
        ruta = os.path.join(carpeta, nombre)
        with open(ruta, encoding="utf-8") as f:
            t = f.read()
        t = t.replace(VIEJO, NUEVO, 1)
        if ruta == os.path.join(DIST, "index.html"):
            t = t.replace("</head>", '<script type="application/ld+json">' + json.dumps(SITIO, ensure_ascii=False) + '</script>\n<meta property="og:site_name" content="Grupo Goyeneche Gallery">\n</head>', 1)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(t)
