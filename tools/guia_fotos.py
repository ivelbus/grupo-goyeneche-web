#!/usr/bin/env python3
"""Imágenes propias del blog. Netlify lo ejecuta después de build.py.

- Genera en dist/img/guias/ la guía «12 fotos que necesitamos de tu coche» (ES y EN),
  con el logo de la marca y el teléfono de site.json.
- En las entradas, una línea aparte con ![texto](/img/...) se convierte en imagen.
"""
import base64
import glob
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
with open(os.path.join(ROOT, "site.json"), encoding="utf-8") as f:
    PHONE = json.load(f)["phone"]
with open(os.path.join(DIST, "img", "logo-brand.jpg"), "rb") as f:
    LOGO = base64.b64encode(f.read()).decode()

BG = "#062C13"
GOLD = "#D4AF5A"
GOLD_HI = "#F6E2A6"
INK = "#E9E6DD"
TILE = "#0A3A1B"

W, H = 1200, 1560
COLS, ROWS = 3, 4
TX, TY = 60, 330          # origen de la cuadrícula
TW, TH, GAP = 340, 240, 30  # tamaño de cada tarjeta

TEXT = {
    "es": {
        "title": "Las 12 fotos que necesitamos de tu coche",
        "sub": "Con buena luz, el coche limpio y la matrícula visible. Una foto por cada punto.",
        "labels": ["Frontal", "Tres cuartos delantero", "Lateral izquierdo", "Tres cuartos trasero",
                   "Trasera", "Lateral derecho", "Cuadro con el motor arrancado", "Consola central",
                   "Asientos delanteros", "Asientos traseros", "Maletero", "Golpes o daños, de cerca"],
        "foot1": f"Envíalas por WhatsApp al {PHONE}",
        "foot2": "Cuando el coche llega, lo primero es el peritaje de un perito colegiado independiente",
    },
    "en": {
        "title": "The 12 photos we need of your car",
        "sub": "In good light, with the car clean and the number plate visible. One photo per point.",
        "labels": ["Front", "Front three-quarter", "Left side", "Rear three-quarter",
                   "Rear", "Right side", "Dashboard, engine running", "Centre console",
                   "Front seats", "Rear seats", "Boot", "Dents or damage, close up"],
        "foot1": f"Send them on WhatsApp to +34 {PHONE}",
        "foot2": "When the car arrives, the first step is an inspection by an independent registered assessor",
    },
}

S = f'fill="none" stroke="{GOLD}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"'


def car_top(cx, cy):
    """Coche visto desde arriba, morro hacia arriba."""
    return (f'<g {S}>'
            f'<rect x="{cx-34}" y="{cy-70}" width="68" height="140" rx="24"/>'
            f'<path d="M{cx-26} {cy-30} Q{cx} {cy-42} {cx+26} {cy-30} L{cx+22} {cy-12} L{cx-22} {cy-12} Z"/>'
            f'<path d="M{cx-22} {cy+34} L{cx+22} {cy+34} L{cx+25} {cy+48} Q{cx} {cy+56} {cx-25} {cy+48} Z"/>'
            f'<path d="M{cx-34} {cy-28} l-8 -4 M{cx+34} {cy-28} l8 -4"/>'
            f'</g>'
            f'<rect x="{cx-38}" y="{cy-52}" width="6" height="18" rx="2" fill="{GOLD}"/>'
            f'<rect x="{cx+32}" y="{cy-52}" width="6" height="18" rx="2" fill="{GOLD}"/>'
            f'<rect x="{cx-38}" y="{cy+36}" width="6" height="18" rx="2" fill="{GOLD}"/>'
            f'<rect x="{cx+32}" y="{cy+36}" width="6" height="18" rx="2" fill="{GOLD}"/>')


def camera(x, y, ang):
    """Cámara en (x, y) mirando con ángulo ang (grados, 0 = derecha) y su cono de visión."""
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<path d="M14 0 L58 -24 L58 24 Z" fill="{GOLD_HI}" opacity="0.16"/>'
            f'<rect x="-15" y="-11" width="28" height="22" rx="5" fill="{GOLD_HI}"/>'
            f'<circle cx="6" cy="0" r="6" fill="{BG}"/>'
            f'<rect x="-11" y="-15" width="10" height="5" rx="1.5" fill="{GOLD_HI}"/>'
            f'</g>')


def exterior(cx, cy, pos):
    # posición de la cámara alrededor del coche: (dx, dy, ángulo hacia el coche)
    P = {
        "front": (0, -104, 90), "front34": (-82, -82, 45), "left": (-100, 0, 0),
        "rear34": (-82, 82, -45), "rear": (0, 104, -90), "right": (100, 0, 180),
    }
    dx, dy, a = P[pos]
    return (f'<g transform="translate({cx} {cy}) scale(0.75)">'
            + car_top(0, 0) + camera(dx, dy, a) + '</g>')


def dashboard(cx, cy):
    return (f'<g {S}>'
            f'<path d="M{cx-110} {cy+40} Q{cx-110} {cy-50} {cx} {cy-50} Q{cx+110} {cy-50} {cx+110} {cy+40} Z"/>'
            f'<circle cx="{cx-50}" cy="{cy}" r="34"/><circle cx="{cx+50}" cy="{cy}" r="34"/>'
            f'<path d="M{cx-50} {cy} L{cx-30} {cy-18} M{cx+50} {cy} L{cx+68} {cy-14}"/>'
            f'<rect x="{cx-18}" y="{cy+14}" width="36" height="16" rx="3"/>'
            f'</g>'
            f'<text x="{cx}" y="{cy+27}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="11" font-weight="700" fill="{GOLD_HI}">km</text>'
            f'<circle cx="{cx-14}" cy="{cy-30}" r="4" fill="{GOLD_HI}"/><circle cx="{cx}" cy="{cy-30}" r="4" fill="{GOLD_HI}"/><circle cx="{cx+14}" cy="{cy-30}" r="4" fill="{GOLD_HI}"/>')


def console(cx, cy):
    return (f'<g {S}>'
            f'<rect x="{cx-62}" y="{cy-58}" width="124" height="74" rx="8"/>'
            f'<path d="M{cx-48} {cy-6} L{cx-20} {cy-34} L{cx+4} {cy-14} L{cx+46} {cy-44}"/>'
            f'<rect x="{cx-80}" y="{cy+28}" width="160" height="34" rx="8"/>'
            f'<circle cx="{cx-46}" cy="{cy+45}" r="9"/><circle cx="{cx}" cy="{cy+45}" r="9"/><circle cx="{cx+46}" cy="{cy+45}" r="9"/>'
            f'</g>')


def seat(x, y, sc=1.0):
    return (f'<g transform="translate({x} {y}) scale({sc})" {S}>'
            f'<path d="M-18 -66 Q-24 -10 -16 24 L22 24 Q16 -10 14 -66 Q-2 -74 -18 -66 Z"/>'
            f'<path d="M-24 24 L34 24 Q42 26 40 40 L-26 40 Q-30 30 -24 24 Z"/>'
            f'<rect x="-12" y="-92" width="24" height="18" rx="7"/>'
            f'</g>')


def front_seats(cx, cy):
    return seat(cx - 44, cy + 26) + seat(cx + 44, cy + 26)


def rear_seats(cx, cy):
    return (f'<g {S}>'
            f'<path d="M{cx-100} {cy+30} L{cx-100} {cy-44} Q{cx-100} {cy-58} {cx-86} {cy-58} L{cx+86} {cy-58} Q{cx+100} {cy-58} {cx+100} {cy-44} L{cx+100} {cy+30}"/>'
            f'<path d="M{cx-34} {cy-58} L{cx-34} {cy+30} M{cx+34} {cy-58} L{cx+34} {cy+30}"/>'
            f'<path d="M{cx-110} {cy+30} L{cx+110} {cy+30} L{cx+104} {cy+54} L{cx-104} {cy+54} Z"/>'
            f'<rect x="{cx-78}" y="{cy-82}" width="30" height="16" rx="6"/><rect x="{cx-15}" y="{cy-82}" width="30" height="16" rx="6"/><rect x="{cx+48}" y="{cy-82}" width="30" height="16" rx="6"/>'
            f'</g>')


def boot(cx, cy):
    return (f'<g {S}>'
            f'<path d="M{cx-90} {cy+50} L{cx-90} {cy-6} L{cx+90} {cy-6} L{cx+90} {cy+50} Z"/>'
            f'<path d="M{cx-90} {cy-6} L{cx-70} {cy-70} L{cx+70} {cy-70} L{cx+90} {cy-6}"/>'
            f'<rect x="{cx-56}" y="{cy+8}" width="52" height="34" rx="4"/><rect x="{cx+4}" y="{cy+16}" width="44" height="26" rx="4"/>'
            f'<path d="M{cx-22} {cy+8} q0 -10 10 -10 h8 q10 0 10 10"/>'
            f'</g>')


def damage(cx, cy):
    return (f'<g {S}>'
            f'<path d="M{cx-110} {cy+40} Q{cx-60} {cy-40} {cx+20} {cy-40} L{cx+110} {cy-40}"/>'
            f'<path d="M{cx-60} {cy+2} l14 10 l-6 12 l16 -4 l8 14"/>'
            f'<circle cx="{cx+30}" cy="{cy+6}" r="38"/>'
            f'<path d="M{cx+57} {cy+33} L{cx+88} {cy+64}" stroke-width="9"/>'
            f'<path d="M{cx+14} {cy-2} l12 8 l-4 10 l12 -2"/>'
            f'</g>')


def tile(i, label):
    c, r = i % COLS, i // COLS
    x, y = TX + c * (TW + GAP), TY + r * (TH + GAP)
    cx, cy = x + TW / 2, y + 108
    draw = [
        lambda: exterior(cx, cy, "front"), lambda: exterior(cx, cy, "front34"), lambda: exterior(cx, cy, "left"),
        lambda: exterior(cx, cy, "rear34"), lambda: exterior(cx, cy, "rear"), lambda: exterior(cx, cy, "right"),
        lambda: dashboard(cx, cy), lambda: console(cx, cy), lambda: front_seats(cx, cy),
        lambda: rear_seats(cx, cy), lambda: boot(cx, cy), lambda: damage(cx, cy),
    ][i]()
    return (f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" rx="18" fill="{TILE}" stroke="{GOLD}" stroke-opacity="0.35"/>'
            f'<circle cx="{x+30}" cy="{y+30}" r="17" fill="{GOLD}"/>'
            f'<text x="{x+30}" y="{y+36}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700" fill="{BG}">{i+1}</text>'
            f'{draw}'
            f'<text x="{x+TW/2}" y="{y+TH-20}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="21" fill="{INK}">{label}</text>')


def build(lang):
    t = TEXT[lang]
    tiles = "".join(tile(i, lab) for i, lab in enumerate(t["labels"]))
    fy = TY + ROWS * (TH + GAP) + 10
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{t['title']}">
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect x="18" y="18" width="{W-36}" height="{H-36}" rx="22" fill="none" stroke="{GOLD}" stroke-opacity="0.5" stroke-width="2"/>
<image x="{W/2-150}" y="34" width="300" height="181" href="data:image/jpeg;base64,{LOGO}" xlink:href="data:image/jpeg;base64,{LOGO}"/>
<text x="{W/2}" y="262" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="44" font-weight="700" fill="#FFFFFF">{t['title']}</text>
<text x="{W/2}" y="302" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="21" fill="{INK}" opacity="0.85">{t['sub']}</text>
{tiles}
<rect x="{TX}" y="{fy}" width="{W-2*TX}" height="120" rx="18" fill="{GOLD}"/>
<text x="{W/2}" y="{fy+52}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="30" font-weight="700" fill="{BG}">{t['foot1']}</text>
<text x="{W/2}" y="{fy+92}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="20" fill="{BG}">{t['foot2']}</text>
</svg>"""


def figuras(t):
    """<p>![texto](/img/...)</p>, que build.py deja como enlace, pasa a ser una imagen."""
    def fig(m):
        src, alt = m.group(1), html.escape(html.unescape(m.group(2)))
        return (f'<figure class="post-figure" style="margin:1.6em 0"><img src="{src}" alt="{alt}" loading="lazy" '
                f'style="display:block;width:100%;height:auto;border-radius:14px"></figure>')
    return re.sub(r'<p>!<a href="(/img/[^"]+)">([^<]*)</a></p>', fig, t)


def main():
    os.makedirs(os.path.join(DIST, "img", "guias"), exist_ok=True)
    for lang in ("es", "en"):
        with open(os.path.join(DIST, "img", "guias", f"fotos-vender-coche-{lang}.svg"), "w", encoding="utf-8") as f:
            f.write(build(lang))
    for ruta in glob.glob(os.path.join(DIST, "blog", "*", "index.html")) + glob.glob(os.path.join(DIST, "en", "blog", "*", "index.html")):
        with open(ruta, encoding="utf-8") as f:
            t = f.read()
        n = figuras(t)
        if n != t:
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(n)


if __name__ == "__main__":
    main()
