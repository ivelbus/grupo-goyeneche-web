#!/usr/bin/env python3
"""Quita los huecos sin rellenar de los textos legales. Netlify lo ejecuta antes de build.py."""
import os

PAGES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pages")
CAMBIOS = {
    "es/privacidad.html": [
        (", [CRM], [CORREO ELECTRÓNICO], [ASESORÍA].", " y proveedores de servicios informáticos, de correo electrónico y de asesoramiento."),
        (" [VERIFICAR LA GARANTÍA APLICABLE A CADA PROVEEDOR.]", ""),
    ],
    "en/privacy.html": [
        (", [CRM], [EMAIL PROVIDER], [ADVISORS].", " and providers of IT, email and advisory services."),
        (" [VERIFY THE SAFEGUARD FOR EACH PROVIDER.]", ""),
    ],
    "es/aviso-legal.html": [(" [INDICAR SI LA EMPRESA ESTÁ ADHERIDA AL SISTEMA ARBITRAL DE CONSUMO.]", "")],
    "en/legal-notice.html": [(" [STATE WHETHER THE COMPANY IS A MEMBER OF THE CONSUMER ARBITRATION SYSTEM.]", "")],
}

for nombre, cambios in CAMBIOS.items():
    ruta = os.path.join(PAGES, nombre)
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    for antes, ahora in cambios:
        texto = texto.replace(antes, ahora)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)
