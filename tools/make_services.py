# Genera las páginas de servicio (ES/EN). Ejecutar una vez; las páginas quedan en pages/.
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ES = [
 dict(file="comprar.html", slug="/comprar-coche-segunda-mano/", alt="/en/buy-used-car/", wa="comprar",
  title="Comprar coche de segunda mano en Madrid revisado y con garantía",
  crumb="Comprar coche de segunda mano",
  desc="Compra un coche de segunda mano revisado en Torres de la Alameda (Madrid): historial verificado, informe del estado y garantía legal por escrito. Consulta el stock por WhatsApp.",
  h1="Comprar un coche de segunda mano en Madrid, sabiendo lo que compras",
  lead="En Grupo Goyeneche Gallery, en Torres de la Alameda, cada coche se vende con su historia contada: de dónde viene, qué mantenimiento ha tenido, qué se ha revisado y qué defectos tiene, si los tiene.",
  body="""<h2>Qué incluye cada coche</h2>
<ul>
<li><strong>Historial verificado:</strong> informe completo de la DGT, cargas, titulares e historial de ITV.</li>
<li><strong>Revisión del estado:</strong> carrocería, motor, transmisión, frenos, neumáticos y electrónica, con fotos.</li>
<li><strong>Explicación honesta:</strong> te contamos qué está bien, qué conviene vigilar y qué habrá que hacer.</li>
<li><strong>Garantía legal por escrito:</strong> al comprar a un profesional tienes la garantía que fija la ley de consumidores; en coches usados nunca es inferior a un año.</li>
<li><strong>Papeleo resuelto:</strong> transferencia, gestoría y, si lo necesitas, transporte a tu domicilio.</li>
</ul>
<h2>Cómo comprar</h2>
<ol>
<li>Escríbenos por WhatsApp con el tipo de coche y el presupuesto que tienes en mente.</li>
<li>Te enviamos las opciones disponibles con fotos e historial.</li>
<li>Vienes a verlo a Torres de la Alameda o te lo enseñamos por videollamada.</li>
<li>Firmamos un contrato claro y te entregamos el coche con su documentación.</li>
</ol>
<p>Atendemos a clientes de Madrid capital, Alcalá de Henares, Torrejón de Ardoz, Arganda del Rey, el Corredor del Henares y el resto de España. Te recomendamos consultar el stock antes de venir.</p>
<p>Antes de comprar, quizá te interese leer nuestra <a href="/blog/checklist-revisar-coche-usado/">lista para revisar un coche usado</a> o la guía sobre la <a href="/blog/garantia-coche-segunda-mano-profesional/">garantía de los coches de segunda mano</a>.</p>"""),
 dict(file="vender.html", slug="/vender-mi-coche/", alt="/en/sell-my-car/", wa="vender",
  title="Vender mi coche en Madrid: compramos tu coche usado",
  crumb="Vender mi coche",
  desc="Vende tu coche usado en Madrid de forma rápida y segura. Grupo Goyeneche Gallery (Torres de la Alameda) te hace una oferta y gestiona la transferencia. Escríbenos por WhatsApp.",
  h1="Vende tu coche sin complicaciones",
  lead="Si quieres vender tu coche, escríbenos por WhatsApp con sus datos y unas fotos. Te diremos si nos interesa y en qué condiciones, y nos ocupamos de la transferencia.",
  body="""<h2>Qué necesitamos para darte una respuesta</h2>
<ul>
<li>Marca, modelo, versión y año de matriculación.</li>
<li>Kilómetros actuales.</li>
<li>Fotos del exterior, del interior y del cuadro de mandos con los kilómetros.</li>
<li>Si lo tienes, el libro de mantenimiento y las facturas de reparaciones.</li>
<li>Cualquier golpe, avería o testigo encendido que conozcas.</li>
</ul>
<h2>Cómo funciona</h2>
<ol>
<li>Nos envías los datos por WhatsApp.</li>
<li>Revisamos la información y, si nos encaja, te proponemos una cita para ver el coche en Torres de la Alameda.</li>
<li>Tras revisarlo, te hacemos una oferta.</li>
<li>Si aceptas, firmamos la compraventa y gestionamos el cambio de titularidad.</li>
</ol>
<h2>Por qué vender a un profesional</h2>
<p>Vender a un particular implica publicar anuncios, atender llamadas, enseñar el coche a desconocidos y asumir el riesgo de reclamaciones por vicios ocultos. Vendiéndonoslo a nosotros, el trato es directo y el papeleo corre de nuestra cuenta.</p>
<p>¿Solo quieres saber cuánto vale? Pide una <a href="/tasar-mi-coche/">tasación de tu coche</a>.</p>"""),
 dict(file="tasar.html", slug="/tasar-mi-coche/", alt="/en/car-valuation/", wa="valorar",
  title="Tasar mi coche en Madrid: valoración de coche usado por WhatsApp",
  crumb="Tasar mi coche",
  desc="Pide la tasación de tu coche usado por WhatsApp. Valoración orientativa según estado, kilómetros y mercado. Grupo Goyeneche Gallery, Torres de la Alameda (Madrid).",
  h1="¿Cuánto vale tu coche? Te lo valoramos",
  lead="Escríbenos por WhatsApp con los datos de tu coche y te damos una valoración orientativa. Si quieres una cifra firme, la confirmamos tras verlo en persona.",
  body="""<h2>Qué influye en el valor de un coche usado</h2>
<ul>
<li><strong>Modelo, versión y año:</strong> la base de cualquier tasación.</li>
<li><strong>Kilómetros y mantenimiento:</strong> un historial completo con facturas suma valor.</li>
<li><strong>Estado de carrocería e interior:</strong> golpes, arañazos y desgaste.</li>
<li><strong>Estado mecánico:</strong> averías conocidas, testigos encendidos, neumáticos y frenos.</li>
<li><strong>Demanda del mercado:</strong> el mismo coche no vale igual en todos los momentos.</li>
<li><strong>Etiqueta ambiental:</strong> en Madrid influye en el acceso a determinadas zonas.</li>
</ul>
<h2>Datos que necesitamos</h2>
<p>Marca, modelo, versión, año, kilómetros, combustible, fotos (exterior, interior y cuadro) y cualquier incidencia que conozcas. Con eso te damos una primera valoración.</p>
<p>La tasación por WhatsApp es orientativa; la oferta definitiva depende de la revisión del coche. Si decides venderlo, te explicamos cómo <a href="/vender-mi-coche/">vender tu coche</a> con nosotros.</p>"""),
 dict(file="buscar.html", slug="/buscar-coche-a-medida/", alt="/en/car-sourcing/", wa="buscar",
  title="Te buscamos el coche: búsqueda de coches de segunda mano a medida",
  crumb="Búsqueda de coche a medida",
  desc="¿Buscas un coche concreto? Grupo Goyeneche Gallery lo localiza, revisa su historial y estado y solo te lo propone si merece la pena. Pídelo por WhatsApp.",
  h1="Dinos qué coche buscas y lo encontramos por ti",
  lead="Buscar el coche adecuado lleva tiempo: comparar anuncios, llamar, desplazarse y desconfiar. Nosotros lo hacemos por ti, con criterio profesional.",
  body="""<h2>Cómo funciona la búsqueda</h2>
<ol>
<li><strong>Nos cuentas qué necesitas:</strong> modelo o tipo de coche, presupuesto, kilómetros máximos, combustible, cambio y uso que le vas a dar.</li>
<li><strong>Localizamos opciones</strong> en nuestra red y en el mercado.</li>
<li><strong>Filtramos:</strong> revisamos historial, documentación y cargas antes de proponerte nada.</li>
<li><strong>Te presentamos las mejores opciones</strong> con su información y lo que sabemos y no sabemos de cada una.</li>
<li><strong>Revisamos el elegido</strong> y te acompañamos hasta la entrega.</li>
</ol>
<p>Las condiciones de cada encargo (plazos, señal si la hubiera y qué ocurre si el coche no supera la revisión) se acuerdan por escrito antes de empezar.</p>
<p>¿Te interesa un coche importado? Lee antes nuestra guía sobre <a href="/blog/coche-importado-alemania-que-comprobar/">qué comprobar en un coche importado de Alemania</a>.</p>"""),
 dict(file="asesoramiento.html", slug="/asesoramiento-compra-coche/", alt="/en/car-buying-advice/", wa="asesorar",
  title="Asesoramiento para comprar coche usado y revisión antes de comprar",
  crumb="Asesoramiento para comprar coche",
  desc="¿Has visto un coche de segunda mano y no te fías? Revisamos su documentación, historial y estado antes de que lo pagues. Asesoramiento por WhatsApp desde Torres de la Alameda (Madrid).",
  h1="¿Has visto un coche y no te fías? Te asesoramos antes de pagar",
  lead="Si has encontrado un coche en un anuncio, en un concesionario o a un particular, te ayudamos a saber si merece la pena antes de comprarlo.",
  body="""<h2>Qué revisamos</h2>
<ul>
<li><strong>Documentación:</strong> que el número de bastidor coincide, ficha técnica, ITV y titular.</li>
<li><strong>Informe de la DGT:</strong> cargas, embargos, historial de ITV y kilometraje registrado.</li>
<li><strong>Coherencia del kilometraje</strong> con facturas, ITV y desgaste.</li>
<li><strong>Estado del coche:</strong> revisión con taller o profesional colaborador cuando el caso lo requiere.</li>
<li><strong>Precio:</strong> si está en mercado según su estado real.</li>
</ul>
<h2>Cómo pedirlo</h2>
<p>Mándanos por WhatsApp el enlace del anuncio o la matrícula y te diremos qué podemos revisar, cómo y en qué plazo. Si el coche no cuadra, te lo decimos claro.</p>
<p>Mientras tanto, puedes empezar por nuestra guía del <a href="/blog/informe-dgt-coche-segunda-mano/">informe de la DGT</a> y la de <a href="/blog/kilometraje-manipulado-como-detectarlo/">cómo detectar un kilometraje manipulado</a>.</p>"""),
]

EN = [
 dict(file="buy.html", slug="/en/buy-used-car/", alt="/comprar-coche-segunda-mano/", wa="comprar",
  title="Buy an inspected used car in Madrid with a guarantee", crumb="Buy a used car",
  desc="Buy an inspected used car in Torres de la Alameda (Madrid, Spain): verified history, condition report and legal guarantee in writing. Check stock on WhatsApp.",
  h1="Buy a used car in Madrid knowing exactly what you buy",
  lead="At Grupo Goyeneche Gallery, in Torres de la Alameda, every car comes with its story told: where it comes from, its maintenance, what has been checked and any defects it has.",
  body="""<h2>What every car includes</h2>
<ul>
<li><strong>Verified history:</strong> full Spanish traffic authority (DGT) report, charges, owners and ITV history.</li>
<li><strong>Condition check:</strong> bodywork, engine, transmission, brakes, tyres and electronics, with photos.</li>
<li><strong>Honest explanation:</strong> what is fine, what to watch and what will need doing.</li>
<li><strong>Legal guarantee in writing:</strong> buying from a professional in Spain gives you the guarantee set by consumer law; for used cars it is never less than one year.</li>
<li><strong>Paperwork handled:</strong> ownership transfer and, if you need it, delivery to your home.</li>
</ul>
<h2>How to buy</h2>
<ol>
<li>Message us on WhatsApp with the type of car and your budget.</li>
<li>We send you the available options with photos and history.</li>
<li>Come and see it in Torres de la Alameda or we show it to you by video call.</li>
<li>We sign a clear contract and hand over the car with its documents.</li>
</ol>
<p>We serve customers from Madrid city, Alcalá de Henares, Torrejón de Ardoz, Arganda del Rey, the Henares Corridor and the rest of Spain. Please check stock before visiting.</p>
<p>Before buying, read our <a href="/en/blog/used-car-inspection-checklist/">used car inspection checklist</a> and our guide to the <a href="/en/blog/used-car-warranty-spain-dealer/">used car guarantee in Spain</a>.</p>"""),
 dict(file="sell.html", slug="/en/sell-my-car/", alt="/vender-mi-coche/", wa="vender",
  title="Sell my car in Madrid: we buy your used car", crumb="Sell my car",
  desc="Sell your used car in Madrid quickly and safely. Grupo Goyeneche Gallery (Torres de la Alameda) makes you an offer and handles the transfer. Message us on WhatsApp.",
  h1="Sell your car without the hassle",
  lead="If you want to sell your car, send us its details and some photos on WhatsApp. We will tell you whether we are interested and on what terms, and we handle the transfer.",
  body="""<h2>What we need to reply</h2>
<ul>
<li>Make, model, version and year of registration.</li>
<li>Current mileage.</li>
<li>Photos of the exterior, interior and dashboard showing the mileage.</li>
<li>If you have them, the service book and repair invoices.</li>
<li>Any damage, fault or warning light you know about.</li>
</ul>
<h2>How it works</h2>
<ol>
<li>Send us the details on WhatsApp.</li>
<li>We review them and, if it fits, arrange to see the car in Torres de la Alameda.</li>
<li>After checking it, we make you an offer.</li>
<li>If you accept, we sign the sale and handle the change of ownership.</li>
</ol>
<p>Just want to know what it is worth? Ask for a <a href="/en/car-valuation/">car valuation</a>.</p>"""),
 dict(file="valuation.html", slug="/en/car-valuation/", alt="/tasar-mi-coche/", wa="valorar",
  title="Car valuation in Madrid: used car valuation on WhatsApp", crumb="Car valuation",
  desc="Get a valuation of your used car on WhatsApp. Indicative valuation based on condition, mileage and market. Grupo Goyeneche Gallery, Torres de la Alameda (Madrid).",
  h1="How much is your car worth? We will value it",
  lead="Send us your car's details on WhatsApp and we will give you an indicative valuation. For a firm figure, we confirm it after seeing the car in person.",
  body="""<h2>What affects a used car's value</h2>
<ul>
<li><strong>Model, version and year:</strong> the basis of any valuation.</li>
<li><strong>Mileage and maintenance:</strong> a complete history with invoices adds value.</li>
<li><strong>Body and interior condition:</strong> dents, scratches and wear.</li>
<li><strong>Mechanical condition:</strong> known faults, warning lights, tyres and brakes.</li>
<li><strong>Market demand</strong> at the time of sale.</li>
<li><strong>Environmental label:</strong> in Madrid it affects access to some areas.</li>
</ul>
<p>A WhatsApp valuation is indicative; the final offer depends on inspecting the car. If you decide to sell, see how to <a href="/en/sell-my-car/">sell your car</a> with us.</p>"""),
 dict(file="sourcing.html", slug="/en/car-sourcing/", alt="/buscar-coche-a-medida/", wa="buscar",
  title="Car sourcing: we find the used car you are looking for", crumb="Car sourcing",
  desc="Looking for a specific car? Grupo Goyeneche Gallery finds it, checks its history and condition and only proposes it if it is worth it. Ask on WhatsApp.",
  h1="Tell us which car you want and we will find it",
  lead="Finding the right car takes time: comparing listings, calling, travelling and doubting. We do it for you, with professional judgement.",
  body="""<h2>How sourcing works</h2>
<ol>
<li><strong>Tell us what you need:</strong> model or type of car, budget, maximum mileage, fuel, gearbox and how you will use it.</li>
<li><strong>We find options</strong> in our network and the market.</li>
<li><strong>We filter:</strong> history, paperwork and charges are checked before we propose anything.</li>
<li><strong>We present the best options</strong> with what we know and do not know about each one.</li>
<li><strong>We check the chosen car</strong> and support you until delivery.</li>
</ol>
<p>The terms of each assignment (timeframes, any deposit and what happens if the car fails the inspection) are agreed in writing before we start.</p>"""),
 dict(file="advice.html", slug="/en/car-buying-advice/", alt="/asesoramiento-compra-coche/", wa="asesorar",
  title="Used car buying advice and pre-purchase checks in Madrid", crumb="Car buying advice",
  desc="Found a used car but not sure you can trust it? We check its paperwork, history and condition before you pay. Advice on WhatsApp from Torres de la Alameda (Madrid).",
  h1="Found a car but not sure? We advise you before you pay",
  lead="If you have found a car in a listing, at a dealer or from a private seller, we help you know whether it is worth it before you buy.",
  body="""<h2>What we check</h2>
<ul>
<li><strong>Paperwork:</strong> chassis number match, technical sheet, ITV and owner.</li>
<li><strong>DGT report:</strong> charges, seizures, ITV history and recorded mileage.</li>
<li><strong>Mileage consistency</strong> with invoices, ITV records and wear.</li>
<li><strong>Condition:</strong> inspection with a partner garage or professional when needed.</li>
<li><strong>Price:</strong> whether it matches the market for its real condition.</li>
</ul>
<p>Send us the listing link or registration plate on WhatsApp and we will tell you what we can check, how and when. Start with our guide to the <a href="/en/blog/dgt-vehicle-report-spain/">DGT vehicle report</a>.</p>"""),
]

TPL = """---
title: {title}
description: {desc}
slug: {slug}
alt: {alt}
crumb: {crumb}
---
<section class="section dark hero"><div class="wrap-narrow" style="padding-top:0;padding-bottom:0">
<p class="crumbs" style="color:var(--soft)"><a href="{home}" style="color:var(--gold)">Grupo Goyeneche Gallery</a> · {crumb}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<p class="actions"><a class="btn btn-gold" href="{{{{wa_{wa}}}}}" target="_blank" rel="noopener">{cta}</a></p>
<p class="small">{line}</p>
</div></section>
<article class="wrap-narrow prose">
{body}
<aside class="post-cta"><h2>{cta_title}</h2><p>{cta_text}</p><a class="btn btn-gold" href="{{{{wa_{wa}}}}}" target="_blank" rel="noopener">{cta}</a></aside>
</article>
"""
for lang, items in (("es", ES), ("en", EN)):
    for it in items:
        d = dict(it)
        if lang == "es":
            d.update(home="/", cta="Escribir por WhatsApp", line="WhatsApp y teléfono: 651 92 16 58 · C. Atenas, 24, 28813 Torres de la Alameda (Madrid)",
                     cta_title="Hablemos por WhatsApp", cta_text="Pulsa el botón y se abrirá WhatsApp con tu mensaje preparado. Te respondemos directamente.")
        else:
            d.update(home="/en/", cta="Message us on WhatsApp", line="WhatsApp and phone: +34 651 92 16 58 · C. Atenas, 24, 28813 Torres de la Alameda (Madrid)",
                     cta_title="Let's talk on WhatsApp", cta_text="Tap the button and WhatsApp opens with your message ready. We reply directly.")
        with open(os.path.join(ROOT, "pages", lang, "svc-" + it["file"]), "w", encoding="utf-8") as f:
            f.write(TPL.format(**d))
print("ok")
