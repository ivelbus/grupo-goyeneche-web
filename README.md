# Web Grupo Goyeneche Gallery

Web estática bilingüe (español / inglés) con blog, banner de cookies, chatbot de respuestas fijas y textos legales. No necesita base de datos ni plugins.

## Estructura

| Carpeta / archivo | Contenido |
| --- | --- |
| `site.json` | Datos de la empresa, dominio, contacto y analítica. **Rellenar antes de publicar.** |
| `pages/es`, `pages/en` | Inicio, textos legales y páginas de gracias |
| `posts/es`, `posts/en` | Entradas del blog en Markdown |
| `static/` | CSS, JavaScript (cookies y chatbot) e imágenes (guardadas en base64) |
| `build.py` | Generador: crea la web en `dist/` (sin dependencias) |
| `BLOG_GUIDE.md` | Normas editoriales y banco de temas del blog automático |
| `netlify.toml` | Configuración de despliegue en Netlify |

## Publicar en Netlify (una sola vez)

1. Entra en netlify.com con la cuenta de GitHub y elige **Add new site → Import an existing project**.
2. Selecciona este repositorio. Netlify leerá `netlify.toml` (comando `python3 build.py`, carpeta `dist`).
3. En **Domain management**, conecta el dominio de la empresa. El certificado HTTPS es automático.
4. En **Forms**, activa la detección de formularios y configura el aviso por email a la dirección de la empresa.

Cada cambio que llegue a la rama `main` (incluidas las entradas automáticas) se publica solo en un par de minutos.

## Antes de publicar

- Sustituir todos los campos entre corchetes de `site.json` (razón social, CIF, domicilio, registro mercantil, emails, teléfono, WhatsApp, dominio).
- Revisar los textos legales con un abogado: son una base completa, pero dependen de los datos reales de la empresa y de sus proveedores.
- Analítica: `ga4_id` vacío = sin analítica ni cookies opcionales. Si se rellena con un ID de Google Analytics 4, solo se carga tras el consentimiento.
- Añadir el vídeo del fundador cuando exista (si se incrusta de YouTube, usar el modo de privacidad mejorada y añadirlo a la política de cookies).

## Probar en local

```
python3 build.py
cd dist && python3 -m http.server 8000
```

## Zona privada: panel de coches (/admin/)

El equipo entra en https://grupogoyenechegallery.com/admin/ con su email y contraseña. Desde ahí puede:

- dar de alta coches con fotos, precio, kilómetros, descripción (ES y EN) y estado;
- marcar un coche como Disponible, Reservado o Vendido (los vendidos desaparecen de la web);
- editar las reseñas de clientes (solo reseñas reales).

Cada coche genera su propia ficha (/coches/<marca-modelo-version-año>/ y /en/cars/…) con datos estructurados de Google (Car + Offer), entra en el sitemap y aparece en la portada (primero los destacados). Cada cambio publica la web sola en 1-2 minutos.

### Activarlo (una sola vez, el administrador)

1. La web debe estar en Netlify conectada al repositorio de GitHub (rama `main`).
2. Netlify > tu sitio > **Project configuration > Identity** > Enable Identity.
3. Identity > **Registration**: «Invite only» (nadie puede registrarse por su cuenta).
4. Identity > Services > **Git Gateway** > Enable.
5. Identity > **Invite users**: escribe el email de cada persona del concesionario. Le llega un correo, pulsa el enlace, **elige su contraseña** y entra al panel.
6. (Recomendado) Identity > Emails: traducir los correos de invitación y recuperación al español.

Roles:
- **Administrador**: el titular de la cuenta de Netlify. Invita y da de baja usuarios, restablece accesos y ve el historial de cambios (cada cambio queda registrado en GitHub con su autor).
- **Usuarios del concesionario**: los invitados en Identity. Pueden crear, editar y borrar coches y reseñas. No pueden tocar el diseño, los textos legales ni la configuración.

Nunca se comparten contraseñas: cada persona pone la suya desde el correo de invitación, y si la olvida usa «¿Olvidaste tu contraseña?» en /admin/.

Fotos: se guardan en `static/img/coches/`. Mejor en horizontal, 1600 px de ancho y menos de 1 MB.
