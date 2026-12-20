# Taller de voz para clientes

## Qué hace cada herramienta

- **Grabación directa**: primera opción si el valor está en una historia personal, una demostración real o una tonada propia. Pedí permiso y archivos de esa marca. Grabá dos tomas completas y un remate alternativo en un espacio tranquilo, misma distancia, sin saturar. Conservá unos segundos de ambiente. Guardá el original fuera de la mezcla.
- **ElevenLabs o TTS equivalente**: usá solo la cuenta habilitada y una voz autorizada para ese trabajo. No entrenes, clones ni transfieras voces por defecto. Si falta acceso, entregá guion cronometrado y guía de lectura o grabá una referencia con permiso. No pongas una locución sintética como testimonio real. No guardes tokens o IDs privados en plantillas.
- **Transcripción**: usá el transcriptor local disponible o uno aprobado por el cliente. Verificá nombres, cifras, moneda, silencios y pronunciación contra la toma. El texto final sigue lo efectivamente dicho, no el guion anterior.
- **Suno, biblioteca autorizada o base local**: para el fondo, no para resolver la voz. Consultá [Biblioteca](biblioteca.md). Para efectos, combiná foley del producto con `scripts/sfx.mjs` si tenés Node. Para animar, `assets/motion-kit.mjs` con Canvas o un proyecto Remotion existente. Vox Director y Bang Motion son complementos opcionales, no requisitos.

## Sesión reproducible

1. Ficha: persona a la que le hablás, conflicto, qué mostrar, palabras que no deben cambiar, tono regional, canal, permiso de voz y límite de gasto. Confirmá proveedor, modelo disponible, costo de prueba y derecho de uso antes de usar crédito. No compartas archivos con servicios externos por defecto.
2. Leé a una sola persona. Idea por frase, pregunta corta y silencio antes de la prueba. Evitá el entusiasmo sostenido y el relato que explica lo que ya se ve. Marcá la intención en una columna aparte: el locutor no debe pronunciar las acotaciones.
3. Hacé un casting de 6–10 s si el presupuesto lo permite. A: confidencial y directo. B: curiosidad con una pausa. Mismas palabras y volumen. Escuchá las eses, la articulación del nombre y el final de la pregunta. Elegí una y corregí primero el texto, luego la interpretación; no aceleres todo el archivo.
4. Ejemplo actuado: «Te entró un pedido por la web. [pausa] Y otro por mensaje. [bajá el tono] Te queda uno solo. ¿A quién se lo entregás?». Para TTS mandá solo el diálogo, salvo que el modelo documente las marcas. Escribí números y siglas como deben sonar. Guardá pronunciaciones y ajustes aprobados por proyecto, no por cliente ajeno.
5. Una vez aprobada, cerrá la locución. Exportá WAV sin pérdidas siempre que la fuente lo permita; editá a 48 kHz. Armá una tabla `inicio | fin | texto real | intención | imagen | golpe o silencio`. Si hay un corte audible regrabá la frase completa con aire a ambos lados. Subtítulos cortos de una o dos líneas en SRT editable.
6. Mezclá por capas: voz → ambiente → música bajo la voz → acentos. Automatizá la base para que baje antes de hablar y regrese en las pausas largas. No uses el mismo sonido para entrada, confirmación y salida. Escuchá en mono y en altavoz de celular. Medí picos del archivo final decodificado y comprobá que no esté recortado. Usá [Taller](taller.md) para exportar.
7. Entregá máster, vista previa, subtítulos, hoja de decisiones, fuentes con permisos y limitaciones. Pistas separadas solo cuando la licencia permita distribuirlas. Anotá proveedor y versión efectivamente usados, no «último modelo» por costumbre. No incluyas perfiles de voz privados ni sesiones de tus cuentas.
