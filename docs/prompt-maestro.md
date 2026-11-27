# Prompt maestro · cómo fabricar las webs con IA

Funciona con Claude, Lovable o Claude Code. Se usa en dos pasos.

## Paso A · Convertir la reunión de definición en un briefing

Pega las notas o la transcripción de la reunión con el cliente:

```markdown
Actúa como director creativo de MagIA. A partir de estas notas de reunión, genera un BRIEFING DE WEB con este formato exacto:

1. Negocio: qué hace, a quién vende, ciudad.
2. Objetivo de la web: una sola frase (qué debe sentir y hacer el visitante).
3. Tono y personalidad de marca: 3 adjetivos.
4. Referencias visuales: las webs que le gustaron y qué efecto concreto de cada una.
5. Paleta (hex) y tipografías (Google Fonts) propuestas, con su porqué.
6. Las 5 secciones (6 como máximo): nombre, contenido y la animación protagonista de cada una.
7. Textos: titular principal + 3 alternativas, subtítulo y llamada a la acción.
8. Formulario: campos y correo de destino.
9. Extras contratados (tienda, reservas, blog, idiomas, panel) o «ninguno».
10. Lo que NO entra en el alcance.

Si falta un dato, márcalo como [PENDIENTE] en lugar de inventarlo.

NOTAS DE LA REUNIÓN:
[pegar aquí]
```

## Paso B · Construir la web

Pega el briefing del paso A en el lugar indicado:

```markdown
Eres un desarrollador front-end creativo de nivel Awwwards. Construye una web de una sola página, a medida y lista para producción, para el negocio descrito en el BRIEFING.

OBJETIVO: causar impacto en los primeros 3 segundos y retener al usuario. Debe parecer una experiencia cinematográfica, no una plantilla.

STACK: React + Vite + TypeScript + Tailwind CSS. Animaciones con GSAP + ScrollTrigger y scroll suave con Lenis. Framer Motion para microinteracciones. Si encaja con la marca, un elemento 3D ligero con Three.js / React Three Fiber.

DIRECCIÓN DE ARTE:
- Hero a pantalla completa con titular grande animado letra a letra o por líneas, y un fondo con movimiento (vídeo, gradiente vivo o 3D).
- Scroll que cuenta una historia: secciones fijadas (pin), revelados con máscara, parallax en capas, texto que se desplaza en horizontal.
- Cursor personalizado y botones magnéticos en escritorio.
- Tipografía protagonista, mucho espacio en blanco, máximo 2 fuentes y la paleta del briefing.
- Transiciones de 0,6-1,2 s con curvas suaves (power3/expo). Nada brusco.
- Un «momento wow» por sección, sin saturar.

ESTRUCTURA: exactamente las secciones del briefing, en su orden, con los textos del briefing. Las imágenes, con marcadores claros [IMAGEN: descripción] si no se aportan.

FORMULARIO: un único formulario de contacto con validación, que envíe al correo del briefing (Resend o Formspree) y muestre confirmación animada.

CALIDAD OBLIGATORIA:
- Responsive perfecto en móvil (360 px), tablet y escritorio. En móvil, animaciones simplificadas.
- Respeta prefers-reduced-motion.
- Lighthouse 90+ en rendimiento, accesibilidad y SEO: imágenes WebP con lazy load, fuentes con preload, contraste AA, HTML semántico.
- SEO técnico: title, meta description, Open Graph, datos estructurados JSON-LD (LocalBusiness), sitemap.xml y robots.txt.
- Aviso legal, política de privacidad y banner de cookies conforme al RGPD.
- Código limpio y con componentes reutilizables.

NO HAGAS: plantillas genéricas, iconos de stock por defecto, carruseles automáticos, ni funcionalidades fuera del briefing (tienda, reservas, pagos, blog o idiomas solo si el briefing los incluye).

ENTREGA: primero, un resumen de la dirección de arte en 5 líneas; después, la web completa.

BRIEFING:
[pegar aquí]
```

## Rondas de revisión

Pide los cambios siempre en una lista numerada («Cambia solo esto: 1… 2… 3…»). Cada lista cuenta como una de las 3 rondas incluidas.

## Publicación

Vercel o Netlify (gratis para empezar), con el dominio del cliente.
