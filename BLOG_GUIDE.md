# Guía editorial del blog Grupo Goyeneche

Esta guía la sigue la tarea automática que publica 4 entradas por semana. Cualquier persona que escriba en el blog debe seguirla también.

## Formato de cada entrada

- Dos archivos por entrada: `posts/es/NN-slug.md` y `posts/en/NN-slug.md` (NN = número correlativo siguiente al último).
- Cabecera obligatoria:

```
---
title: (máx. 70 caracteres, con la palabra clave principal)
description: (140-160 caracteres, sin comillas dobles)
slug: (en minúsculas, sin tildes, palabras separadas por guiones)
alt: (slug de la versión en el otro idioma)
date: AAAA-MM-DD (fecha de publicación)
category: (una de las categorías de abajo)
---
```

- Cuerpo en Markdown: párrafos, `##` y `###`, listas con `-` o `1.`, **negrita** y enlaces `[texto](url)`. Sin tablas ni imágenes.
- Excepción: el equipo puede pedir una imagen propia (con el logo, nunca copiada de otra web). Se genera con `tools/guia_fotos.py` y se inserta en una línea aparte con `![texto alternativo](/img/guias/archivo.svg)`. Las entradas automáticas no llevan imágenes.
- Extensión: 600-900 palabras en español; la versión en inglés es una traducción fiel y natural (inglés británico), no un texto distinto.
- Al menos 2 enlaces internos a entradas existentes (rutas `/blog/slug/` en español y `/en/blog/slug/` en inglés).
- Termina con un párrafo breve que conecte con un servicio de Grupo Goyeneche, sin presión comercial.

## Categorías

Antes de comprar / Before you buy · Documentación / Paperwork · La verdad del coche / The truth about the car · Derechos del comprador / Buyer's rights · Compra asistida / Assisted purchase · Comprar con kilometraje / Buying with mileage · Importación sin mitos / Imports without myths · Buenas prácticas / Good practice · Electrificados / Electrified cars · Mercado / Market

## Reglas de veracidad (obligatorias)

1. Cada cifra, fecha, precio o norma debe proceder de una fuente consultada ese día, enlazada en el texto. Preferir fuentes oficiales (DGT, BOE, AEPD, Comunidad o Ayuntamiento de Madrid, OCU, Ganvam, Faconauto, ANFAC) y medios especializados.
2. Si un dato no se puede verificar, no se escribe.
3. Nunca afirmar que Grupo Goyeneche "certifica", es "la única", "garantiza ahorro", vende "piezas a coste" ni tiene relación con DEKRA u otra entidad.
4. No prometer coberturas, precios ni plazos de Grupo Goyeneche. Los servicios "próximamente" se describen como tales.
5. Temas legales y fiscales: explicar la norma general y recomendar consultar a un profesional para el caso concreto.
6. No mencionar ni criticar a competidores por su nombre de forma negativa.
7. No usar datos personales de clientes ni casos reales sin permiso escrito.
8. No copiar textos de otras webs: redactar siempre con palabras propias.

## Calendario

Lunes, miércoles, viernes y domingo. Alternar categorías; no repetir un tema ya publicado (revisar los títulos y slugs existentes en `posts/es/`).

## Banco de temas pendientes

Marcar con [x] al publicar.

- [x] Cómo negociar el precio de un coche usado con un informe en la mano
- [x] Qué es la ITV y qué mirar en el historial de inspecciones
- [ ] Etiquetas ambientales de la DGT y zonas de bajas emisiones en Madrid
- [ ] Contrato de compraventa de un coche usado: qué debe incluir
- [ ] Cambio de titularidad: pasos, impuestos y plazos
- [ ] Correa o cadena de distribución: cuándo cambiarla
- [ ] Embrague: señales de desgaste y coste de cambiarlo
- [ ] Coche de renting de segunda mano: ventajas y qué revisar
- [ ] Diésel o gasolina de ocasión en la actualidad
- [ ] Neumáticos: cómo leer la fecha y el desgaste
- [ ] Cómo detectar un coche que ha sufrido una inundación
- [ ] Coche de flota o rent a car de ocasión: qué saber
- [ ] Testigos del cuadro de mandos: cuáles exigen parar
- [ ] Batería de 12 V: síntomas de fallo y cuidados en invierno
- [ ] Cómo vender tu coche usado al mejor precio y con seguridad
- [ ] Cajas de cambio automáticas: mantenimiento que suele olvidarse
- [ ] Seguro del coche usado: qué coberturas considerar
- [ ] Financiar un coche usado: qué mirar en la oferta
- [ ] Coches con más de diez años: cuándo compensa comprarlos
- [ ] Revisión precompra en un taller: qué incluye y por qué hacerla
- [ ] Fraudes habituales en anuncios de coches y cómo evitarlos
- [ ] Mantenimiento de un híbrido no enchufable
- [ ] Cómo preparar el coche para un viaje largo
- [ ] Qué significa "km 0" y "seminuevo"
- [ ] El mercado de ocasión en España: datos del último mes (Ganvam/Faconauto)
- [ ] Coches de importación: matriculación en España paso a paso
- [ ] Frenos: cuándo cambiar pastillas y discos
- [ ] Climatización: mantenimiento y averías comunes
- [ ] Derecho de desistimiento en compras a distancia de vehículos
- [ ] Datos del coche conectado y el Reglamento de Datos europeo
- [x] Vender tu coche en el Club Grupo Goyeneche: qué necesitamos
