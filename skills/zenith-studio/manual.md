# Cómo dirigir Zenith Studio

En cualquier proyecto de Codex empezá por **$zenith-studio**. Pedí el resultado y las restricciones; no hace falta memorizar las demás skills. El instalador no envía archivos del proyecto. No agregues secretos, clips de clientes ni muestras de voz a la carpeta del kit.

## Ejemplos que podés pegar

**Web:** «Usá $zenith-studio. Tenemos un negocio de muebles a medida. Quiero una landing donde al hacer scroll se vea la transformación de un ambiente. Priorizá el producto, mantené mis formularios y mostrámela en móvil y escritorio. Sin publicar».

**Reel:** «Usá $zenith-studio. Quiero contar en 38 segundos cómo resolvemos dos pedidos simultáneos con un solo stock. Narración cercana, una prueba visual y una pregunta final. Proponé primero tres aperturas y dos estilos musicales. No gastes créditos sin consultarme».

**Prueba con voz:** «Comprobá si están disponibles Suno y ElevenLabs sin generar nada. Si están conectados, decime las opciones y pedime permiso para una muestra de voz de ocho segundos. No clones voces ni gastes sin mi aprobación».

**Iterar:** «Sobre el máster aprobado prepará un control y nueve aperturas de texto. Mantené el mismo audio. Antes de renderizar, mostrame las hipótesis y cómo medirías la retención a 3 segundos, finalización y consultas».

**Mantenimiento:** «Usá $zenith-studio para comprobar mi instalación y la última versión de mi canal. Si hay una release de Zenith más nueva, actualizá sin pisar mis cambios. Mostrame los complementos pendientes. No conectes cuentas ni instales terceros nuevos».

## Catálogo base: 26 skills

Elegí una con `$nombre` si necesitás aislar una parte del trabajo. Los documentos completos se encuentran en la carpeta hermana del mismo nombre.

| Skill | Cuándo usarla | Ejemplo de pedido |
|---|---|---|
| zenith-studio | Coordinación y mantenimiento | Revisá el kit y elegí el flujo para este brief. |
| zenith-web-studio | Dirección web completa | Diseñá la experiencia y probá los tamaños. |
| zenith-motion-studio | Guion, voz, música y montaje | Armá un demo narrado con subtítulos y mezcla. |
| build-awwwards-quality-sites | Composición y estética original | Definí retícula, jerarquía y encuadre principal. |
| cinematic-scroll-storytelling | Progresión por capítulos | Hacé que el scroll revele la prueba sin bloquear navegación. |
| gsap-core | Interpolaciones y easing | Ajustá el gesto de entrada del producto. |
| gsap-scrolltrigger | Progreso, pin y sentido inverso | Sincronizá el giro con el scroll. |
| gsap-timeline | Coordinación y pausas | Ordená presentación, detalle y resolución con marcas. |
| gsap-react | Ciclo de vida en React | Eliminá la animación duplicada al remontar. |
| gsap-frameworks | Vue, Svelte y otros | Limpiá los efectos al cambiar de vista. |
| gsap-performance | Coste de animación | Identificá saltos y recalculado de layout. |
| gsap-plugins | Flip, SplitText y plugins | Expandí la foto desde la grilla hasta la ficha. |
| gsap-utils | Mapeo y límites | Convertí progreso en posición de cámara. |
| threejs-fundamentals | Escena, cámara y render | Encuadrá el objeto en móvil y escritorio. |
| threejs-shaders | Superficies personalizadas | Probá un vidrio esmerilado con alternativa ligera. |
| threejs-performance | Memoria y GPU | Medí coste y reducí pases de render. |
| threejs-react-three-fiber | React y escenas declarativas | Invalidá el render solo cuando cambie la escena. |
| threejs-animation | Clips y transformaciones | Reproducí la apertura del producto hacia ambos lados. |
| threejs-loaders | Carga de modelos | Incorporá el GLB con póster de respaldo. |
| threejs-lighting | Luces y entorno | Mostrá el relieve sin quemar reflejos. |
| threejs-asset-pipeline | Optimización de recursos | Compará el peso y detalle de dos versiones del modelo. |
| threejs-postprocessing | Efectos de cámara | Limitá el brillo a elementos específicos. |
| threejs-interaction | Selección y controles | Hacé que se puedan seleccionar las partes. |
| threejs-materials | Aspecto de superficies | Diferenciá metal, vidrio y pintura. |
| threejs-textures | Mapas y espacio de color | Corregí el color del packaging. |
| threejs-geometry | Mallas e instancias | Repetí piezas sin duplicar geometría. |

## Seis complementos opcionales

Desde la carpeta extraída usá `python studio.py extras NOMBRE`. Con `extras todos` se intentan los seis. Se descargan directamente las revisiones del [registro](fuentes.json) con sus instrucciones y scripts. Se excluyen videos MP4, metadatos Git, archivos de entorno y paquetes anidados. Si el complemento ya existe fuera del gestor, se respeta. No es una auditoría de sus herramientas: revisá requisitos, scripts, permisos y licencias del autor antes de usarlos. Si se corta una descarga, podés repetir el comando.

| Skill | Uso | Autor y actualizaciones |
|---|---|---|
| bang-motion | Coreografía de cámara y títulos, por ejemplo una entrada con pausa de lectura. | [Bang Tutorial](https://github.com/bangtutorial/bang-motion) |
| vox-director | Arco de un relato con locución y collage, por ejemplo estructurar una anécdota. | [Vox Director](https://github.com/Alisa0808/vox-director) |
| remotion-best-practices | Composición de video en React y render por cuadros. | [Remotion](https://github.com/remotion-dev/skills) |
| design-taste-frontend | Dar identidad a la primera pantalla. | [Taste](https://github.com/Leonxlnx/taste-skill) |
| impeccable | Revisar legibilidad, estados y accesibilidad. | [Impeccable](https://github.com/pbakaus/impeccable) |
| emil-design-eng | Afinar la duración y sensación de microinteracciones. | [Emil](https://github.com/emilkowalski/skill) |

## Suno y ElevenLabs

Comprobá primero si tu app ya ofrece los plugins. En ese caso conectá tu usuario desde la interfaz y no dupliques la integración. Si usás Codex CLI y no están instalados, `python studio.py conectar suno` y `python studio.py conectar elevenlabs` registran los servidores HTTP oficiales e inician la autorización si el cliente lo admite. También se puede usar `conectar todos`. Si falta el navegador, usá `codex mcp login suno` o `codex mcp login elevenlabs`. Cada titular elige su propia cuenta o espacio de trabajo y revisa permisos. En entornos empresariales consultá con el administrador antes de usar servidores externos o una región distinta.

Sin CLI, agregá el servidor HTTP desde la configuración MCP de tu aplicación:

- [Suno](https://suno.com/mcp): `https://api.suno.com/mcp`. Comenzá pidiendo consultar saldo y opciones disponibles sin generar, descargar ni comprar.
- [ElevenLabs](https://elevenlabs.io/docs/eleven-api/resources/mcp-server): `https://api.elevenlabs.io/v1/mcp`. Comenzá pidiendo verificar acceso y disponibilidad de voces sin generar ni exponer identificadores de voz.
- [Configurar MCP en Codex](https://developers.openai.com/codex/mcp/). Si quedan deshabilitados o no tenés permisos, resolvelo desde esa cuenta. Para retirar conexiones CLI usá `codex mcp logout NOMBRE` y `codex mcp remove NOMBRE` para esos servidores concretos.

En el primer trabajo, fijá límite de créditos, cantidad de variantes, destino comercial y materiales que pueden salir del equipo. Autorizá por separado voces, uso de música y exportaciones que consuman saldo. No pegues tokens en el chat. Las funciones y los créditos pertenecen a la cuenta conectada. La licencia de las guías no da derechos sobre voces, canciones, tipografías, software o archivos de terceros.

## Recursos

- [Guía de web](../zenith-web-studio/SKILL.md), [ejemplo y QA](../zenith-web-studio/references/escena.md).
- [Voz](../zenith-motion-studio/references/voz.md), [biblioteca de 16 industrias](../zenith-motion-studio/references/biblioteca.md), [alternativas de música](../zenith-motion-studio/references/musica.md).
- [Montaje y exportación](../zenith-motion-studio/references/taller.md), [recortes y lotes](../zenith-motion-studio/references/recorte-y-lotes.md).
- Fuentes web: [GSAP](https://github.com/greensock/gsap-skills), [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), [Meng To](https://github.com/MengTo/Skills). Sus guías están incluidas con las licencias correspondientes.

