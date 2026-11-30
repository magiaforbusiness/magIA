# MagIA · agencia digital

Webs, automatizaciones con IA, CRM a medida y edición de vídeos para negocios de España y Latinoamérica.

Este repositorio reúne todo el material para lanzar la agencia.

| Archivo | Qué es |
| --- | --- |
| [`web/index.html`](web/index.html) | La web de MagIA: modo oscuro, red de partículas con la estrella del logo, manifiesto que se ilumina al hacer scroll, servicios, proyectos y contacto. Sin precios |
| [`docs/kit-lanzamiento.md`](docs/kit-lanzamiento.md) | Modelo de negocio, precios y plan de 30 días |
| [`docs/prompt-maestro.md`](docs/prompt-maestro.md) | Los prompts para fabricar las webs con IA |
| [`docs/guion-comercial.md`](docs/guion-comercial.md) | Cómo vender: proceso, argumentos y objeciones |
| [`docs/servicios.md`](docs/servicios.md) | Los 4 servicios explicados en una frase |
| [`docs/marca.md`](docs/marca.md) | Nombre, colores, tipografía, nombres alternativos y correos |

## Ver la web

- **En tu ordenador:** descarga el repositorio (botón verde «Code» › «Download ZIP») y abre `web/index.html` con el navegador.
- **Online con GitHub Pages:** Settings › Pages › Branch `main` / carpeta `/ (root)` › Save. La web queda en `https://mariasanchez-enfoque.github.io/magia-agencia/`. En un repositorio privado, GitHub Pages necesita un plan de pago; si no lo tienes, haz el repositorio público o publícala gratis en Netlify (el archivo `netlify.toml` ya hace que solo se publique la carpeta `web/`).

## Pendiente antes de publicar

- [x] Correo: `magiaforbusiness@gmail.com` · Instagram y TikTok: `@magiaforbusiness`.
- [x] Teléfono y WhatsApp: +34 614 234 064.
- [x] El formulario prepara un mensaje de WhatsApp con lo que escribe el cliente.
- [x] Proyectos: 8 webs reales enlazadas en la sección «Proyectos».
- [x] Portadas reales de los proyectos (las genera la acción «Capturas de proyectos» en `web/img/`; vuelve a lanzarla desde la pestaña Actions si cambias una web).
- [ ] Comprobar en la OEPM que la marca «MagIA» está libre.

## Compartir con un compañero

Settings › Collaborators › Add people › escribe su usuario o correo de GitHub.

## Formulario de contacto → correo + hoja de cálculo
- Hoja en Google Drive: «MagIA · Contactos de la web» (https://docs.google.com/spreadsheets/d/1EkX9xTD4yo-Bts_XUoaa4AcmMKIVRbFcAuOmc7ZUj8c).
- Código para pegar en la hoja (Extensiones → Apps Script): `tools/contactos-apps-script.gs`. Instrucciones dentro del archivo.
- Conectado: la URL `/exec` ya está en `web/index.html` y `web/reserva.html` (cuenta magiaforbusiness@gmail.com).
- Mientras esté vacía, los mensajes llegan al correo `magiaforbusiness@gmail.com` mediante FormSubmit (la primera vez hay que activar el aviso desde el correo que envían).
