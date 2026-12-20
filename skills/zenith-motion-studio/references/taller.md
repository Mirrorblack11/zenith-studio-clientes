# Taller de producción

Las rutas de esta guía parten de la carpeta de la skill. Trabajá en una carpeta propia del proyecto; no guardes los renders ni datos de clientes dentro de la instalación. Las utilidades son opcionales y locales. Si el proyecto ya tiene un motor de video, aplicá los criterios a ese motor.

## 1. Mapa de tiempos

Elegí una hipótesis observable, por ejemplo: «¿Se entiende el beneficio si se muestra antes de presentar la marca?». Una variante cambia solo ese punto. Para historias más largas, una decisión real y su consecuencia valen más que acumular datos. Mantené la identidad del protagonista sin inventar citas.

- Reuní guion y audio autorizados. Si hay tomas, elegí por naturalidad, no por volumen. Si se autoriza generar, usá el perfil correcto en ElevenLabs o la herramienta acordada, sin copiar al proveedor material de otro cliente. Guardá el nombre de la toma y el modelo efectivamente utilizado, nunca la clave.
- Marcá pausa, palabra de giro, contacto, prueba y CTA al escuchar la pista o leer su alineación. Usá segundos del audio definitivo, no un reparto uniforme por cantidad de palabras.
- Por cada momento anotá: inicio/fin, frase, acción, posición de cámara, texto legible, sonido y propósito. Ejemplo: 12,10–16,03 | «registrás la venta» | toca el botón, 1 → 0 | detalle | «Agotado» | toque y sello | confirmar la consecuencia.
- Para experimentos con aperturas, cerrá el nuevo inicio sobre el mismo punto de entrada del cuerpo. Si cambia la duración, realineá letras, SRT, mezcla y metraje; no estires la voz.

## 2. Imagen y movimiento

Partí del material real cuando el espectador necesite reconocer un producto. Mantené la marca original. Para un collage, separá objeto, gesto, consecuencia y resultado; usá capas con alfa y márgenes. No metas texto preciso en el generador de imagen. Hay un prompt de recortes y un desglose visual en [el caso de referencia](caso-campera.md).

- Acordá tres decisiones: qué objeto une el relato, qué cambia en pantalla y qué sonido confirma ese cambio. Elegí un color para conflicto y otro para resolución, sin depender solo del color.
- Separá el fondo del primer plano. Si la cámara se acerca, que revele algo. Si se abre, que muestre una relación nueva. Para seguir la acción se puede desplazar primero la mano, luego la cámara y por último confirmar con el texto. Evitá barridos simultáneos que oculten la prueba.
- Ubicá cifras y mensajes imprescindibles dentro del área legible con los controles de la plataforma presentes. No grabes dos veces el mismo subtítulo si ya existe en la toma. Comprobá el primer y el último cuadro de cada transición además del fotograma «lindo».

### Kit Canvas opcional

Copiá `assets/motion-kit.mjs` y su licencia `assets/LICENSE-bang-motion.txt` al proyecto cuando convenga. Funciona con Canvas 2D del navegador o un contexto compatible de Node. No necesita GSAP. Para coreografía compleja podés animar una cámara con GSAP en pausa: avanzá su timeline hasta el segundo del cuadro antes de dibujarlo. No uses el reloj de la máquina para decidir posiciones.

Ejemplo de uso en un módulo con un canvas de 1080 × 1920 y fuentes disponibles:

```js
import { motion } from './motion-kit.mjs'
const m = motion(canvas.getContext('2d'), {
  fonts: { Poster: 'Impact, sans-serif', Heavy: 'Arial, sans-serif' }
})
function render(t) {
  const cam = { x: 270, y: 480, z: 1 + 0.08 * Math.min(t, 1), r: 0 }
  m.frame(t, () => {
    m.rect(-100, -100, 740, 1160, '#183bc8')
    m.strip(270, 310, -3, 410, 105, '#fffef4')
    m.words('16:00', 270, 310, 78, '#16151a', 'Poster')
    m.stamp(270, 485, 345, -7, 'RESERVADO', 0.95)
    m.check(270, 630, 62, '#dcff47', m.sm(1.1, 0.25))
  }, cam)
}
```

Este fragmento prueba la temporización; falta el objeto y el resto del relato. El espacio lógico predeterminado es 540 × 960. Los ángulos van en grados, el tiempo en segundos. `frame` limpia el lienzo. Usá duraciones positivas con `p` (lineal), `ease` (frenado), `sm` (suave) y `pop` (rebote). Los helpers incluyen `group`, `tear`, `strip`, `burst`, `barcode`, `marker`, `underline`, `stamp` y `check`. La tipografía depende del equipo: medí y revisá el resultado si cambia la fuente.

## 3. Audio y diseño sonoro

- Conservá voz, música y efectos por separado. Si el encargo es solo un cambio visual, montá la mezcla ya aprobada y no agregues otra vez los efectos.
- Seguí [Música y ritmo](musica.md) para elegir la fuente y ajustar entradas al montaje. Cambiá de clima por el sentido del relato, no por cumplir una cantidad. Recortá al compás, cuidá los fundidos y reducí la música durante la voz. Cuando una decisión merece aire, quitá la base y mantené la voz. Para una pieza íntima puede bastar un solo tema.
- Si el usuario habilitó un proveedor, respetá el límite de créditos y la autorización de descarga. Si no, trabajá con archivos existentes, efectos locales o una maqueta identificada como tal. No envíes el audio privado a terceros para comprobarlo.
- Separá notificaciones de acciones diferentes con tono y estéreo. Usá golpes aislados para los cambios de estado y sonidos de material para el movimiento físico. Mezclá la pista de efectos por debajo de la voz.

### Sintetizador opcional sin API

Requiere Node.js 18 o posterior, sin paquetes. Adaptá el ejemplo `assets/cues-campera.json` a la historia en el proyecto. Ejecutá con las rutas apropiadas:

```sh
node scripts/sfx.mjs assets/cues-campera.json efectos.wav
```

Genera únicamente efectos, no narración ni música. Es una recreación local del patrón de sonido del ejemplo, no una réplica de su mezcla. WAV PCM de 16 bits, 48 kHz, estéreo. No sobrescribe archivos existentes. El archivo JSON contiene `duration` en segundos (0,1 a 180) y hasta 500 entradas en `cues`:

```json
{"duration":4,"cues":[{"at":0.1,"fx":"paper"},{"at":1.2,"fx":"tap","pan":-0.25},{"at":2.1,"fx":"chime","count":3,"pitch":1.1,"db":-18}]}
```

`at`: inicio en segundos. `fx`: impact, stamp, swipe, paper, tap, keys, chime o pulse. Opcionales: `db` de −72 a 0, `pan` de −1 (izquierda) a 1 (derecha), `pitch` de 0,25 a 3, `count` de 1 a 16 y `step` de 0,01 a 3 segundos. Todas las repeticiones deben iniciar antes del final. Dejá margen para la cola. Si un sonido se corta, adelantalo o ajustá la duración.

## 4. Exportar y revisar

Para 30 fps, dibujá el cuadro i en i/30 segundos, desde cero hasta N−1. Usá el mismo mapa temporal en la previsualización y en el render final. Para PNG numerados desde 00000 y una mezcla WAV con la misma duración, un punto de partida es:

```sh
ffmpeg -n -framerate 30 -start_number 0 -i frames/%05d.png -i mezcla.wav -map 0:v:0 -map 1:a:0 -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -ar 48000 -b:a 256k -movflags +faststart master.mp4
ffmpeg -n -i master.mp4 -c:v libx264 -crf 20 -maxrate 8500k -bufsize 13000k -c:a copy -movflags +faststart revision.mp4
ffmpeg -hide_banner -i master.mp4 -vn -af ebur128=peak=true:framelog=verbose -f null -
ffmpeg -v error -i revision.mp4 -f null -
```

No cortes para esconder desajustes de duración. Volvé a generar la pista o los cuadros que faltan. Como punto de partida, −14 LUFS integrados y pico verdadero inferior a −1 dBTP, no como regla universal. Mirá el archivo decodificado al inicio, después de cada transición y en el último segundo. Verificá que imagen y audio tengan la misma duración dentro de un cuadro, no haya un cierre negro y la copia liviana siga siendo legible.

En las entregas dejá rutas relativas a los recursos, instrucciones de render y una lista de lo realmente usado. En la comparación A/B, sincronizá el tiempo y escuchá una sola versión. Separá métricas observadas de hipótesis creativas.
