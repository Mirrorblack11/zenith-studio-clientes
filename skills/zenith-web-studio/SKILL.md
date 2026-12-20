---
name: zenith-web-studio
description: Diseñá, implementá o auditá sitios estilo Awwwards, scroll cinematográfico, parallax, scrollytelling, GSAP ScrollTrigger, animaciones de producto y escenas WebGL con Three.js. Usá esta dirección de arte y sus controles de rendimiento y accesibilidad para landings y portfolios originales. No conviertas paneles operativos en experiencias de scroll.
---

# Zenith Web Studio

Trabajá para la identidad del proyecto activo, no para Zenith por defecto. Si se pide implementar, entregá el sitio funcional y verificado, no solo un storyboard. Conservá las rutas, formularios, analítica y sistema visual del proyecto. No publiques por instalar esta skill.

## Dirección antes del código

1. Revisá la página, recursos autorizados, convenciones, versiones instaladas y dispositivos objetivo. Identificá qué tiene que entender alguien en tres segundos y qué acción real podrá completar. Escribí una frase de promesa concreta, una evidencia y una acción.
2. Elegí **una** idea visual del propio negocio. Ejemplo: el visor de un cargador se convierte en el indicador de una sesión de carga y luego en una comparación de dos instalaciones. Usá imágenes propias, autorizadas o generadas para esa escena. Nada de copiar páginas, logos ni escenas de terceros. Sin métricas inventadas.
3. Componé primero el estado estático: H1 real y producto reconocible en la primera pantalla, tipografía con jerarquía y buen contraste, llamada a la acción navegable, indicio de continuidad. Integrá imagen y texto en una escena de borde a borde. No incrustes texto esencial en un canvas. Definí encuadre para 390 y 1440 por separado. El contenido y los enlaces siguen útiles sin animación.
4. Esquematizá de tres a cinco momentos: entrada, descubrimiento, evidencia, resolución. Para cada uno fijá objeto, encuadre inicial/final, qué cambia en la historia, qué queda inmóvil, cómo se revierte y qué reemplaza el movimiento en móvil. Si nada cambia, preferí un corte limpio o una pausa.
5. Definí una transición distintiva y un gesto secundario. Evitá repetir entradas, bloquear el scroll, recurrir a una intro obligatoria o esconder navegación. La animación no debe retrasar la lectura.

## Buscar solo el especialista necesario

Leé los `SKILL.md` vecinos por su nombre; no cargues las 23 guías a la vez. Si falta uno, aplicá las reglas siguientes y la documentación oficial de la versión instalada. Una guía nunca autoriza instalar o ejecutar herramientas externas arbitrarias.

- Composición editorial: `build-awwwards-quality-sites`. Coreografía de secciones: `cinematic-scroll-storytelling`. Complementos opcionales si ya existen: `design-taste-frontend`, `impeccable` y `emil-design-eng`.
- Línea de tiempo y scroll: `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`. Según el caso: `gsap-react` o `gsap-frameworks`, `gsap-plugins`, `gsap-utils`, `gsap-performance`.
- Escena 3D: `threejs-fundamentals`, `threejs-lighting`, `threejs-materials`, `threejs-textures`. Para modelos: `threejs-asset-pipeline` y `threejs-loaders`. Para cámara o gesto: `threejs-animation`, `threejs-interaction`. Para GPU: `threejs-geometry`, `threejs-shaders`, `threejs-postprocessing`, `threejs-performance`. Usá `threejs-react-three-fiber` si el proyecto ya trabaja así.

## Elegir la técnica más liviana que logra el efecto

- CSS para microinteracciones. GSAP para sincronizar secuencias reversibles. Three.js para volumen real, iluminación y shaders, no por adorno. Elegí entre WebGL y WebGPU según el proyecto y el soporte; no mezcles GLSL y TSL a ciegas. No migres frameworks por estética.
- Usá scroll nativo. Lenis es opcional, con un único reloj, limpieza al salir, anclas, teclado y controles táctiles verificados. No apiles librerías de scroll. Respetá `prefers-reduced-motion`, pausa al ocultar la pestaña y ofrecé detener movimiento continuo.
- Consultá [Coreografía y QA](references/escena.md) y el [adaptador opcional](assets/chapter.mjs). Definí un progreso común de escena y distribuí la atención: movimiento de cámara, pausa, revelación de evidencia. No muevas la cámara y el párrafo a la vez. Hacé que volver hacia arriba sea tan claro como avanzar.
- Mantené el texto, metadatos, canonical, alt y enlaces en HTML semántico. Para WebGL, póster útil detrás del canvas y respaldo ante contexto perdido, falta de GPU o fallo de carga. No descargues recursos pesados en el modo reducido si hay una alternativa válida.

## Cierre

Probá con Playwright capturas de escritorio y móvil, navegación con teclado, enlaces, formulario sin envíos reales y scroll en ambos sentidos. En 3D verificá píxeles del área del canvas en varios progresos, encuadre, contraste y que sí cambie la escena. Revisá consola y desmontaje. Entregá URL local o archivos, qué se probó y límites concretos. No prometas premios, FPS ni conversiones sin mediciones.
