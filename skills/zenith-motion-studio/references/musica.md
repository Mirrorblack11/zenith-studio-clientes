# Música y ritmo de montaje

## Si Suno no resuelve la pieza

Primero definí dónde saldrá: revisión privada, contenido orgánico de marca, trabajo para un cliente o anuncio pago. Si puede terminar en pauta, buscá cobertura para pauta desde el principio. No confundas una canción que se puede escuchar con un archivo autorizado para sincronizar. Respetá si se pidió una fuente exclusiva o mantener el audio original.

1. **Aprovechá lo disponible.** Revisá pistas del proyecto y sus permisos, no todo el disco. Descartá duplicados por contenido. Probá otra parte del tema antes de generar uno nuevo. Para una edición solo visual, preservá la mezcla aprobada.
2. **Suno si corresponde.** Comprobá por separado acceso, generación, saldo, descarga y permiso comercial aplicable. Si se necesita un gasto no autorizado, no lo hagas. Ante un estado incierto no repitas una generación: comprobá el trabajo existente y evitá cargos duplicados. Si falta cuota, falla o el resultado no funciona, pasá a otra opción sin trabar la producción.
3. **Elegí según el problema, no por marca del proveedor.** Para salir rápido usá una pista aprobada o catálogo habilitado para esa entrega. Si la narración requiere un arreglo exacto, probá la base local o Eleven Music con autorización. Para trabajo de agencia con una suscripción adecuada, priorizá el catálogo profesional. No compres planes ni gastes créditos de otro servicio por tu cuenta.
4. **Sin servicios externos.** Si no hay música con permiso suficiente, componé una base original local con sonidos sintetizados. El ejemplo de house que sigue es una opción para moda o producto, no una plantilla universal. Variá el arreglo y los timbres según el género. Para un relato íntimo, preferí pocos elementos y más aire. Si no se puede completar, entregá una maqueta claramente identificada, explicá el bloqueo y no la presentes como lista para pauta.
5. **Conservá trazabilidad.** Anotá en el proyecto: título, fuente, autor, URL o archivo, fecha, titular y plan si aplica, usos habilitados, licencia y comprobante, atribución, vencimiento, fragmentos y ediciones. Antes de publicar revisá condiciones vigentes, canal, cliente y territorio. No compartas masters musicales aislados si la licencia no permite redistribuirlos. Nunca extraigas audio de contenidos ajenos ni uses una pista en tendencia solo porque aparece en una red social.

### Fuentes a verificar para cada producción

- [Suno](https://help.suno.com/en/articles/9601665): revisar comprobante y condiciones del tema y de la descarga. Tener saldo o un MP3 no demuestra por sí solo la licencia de un trabajo específico.
- [Mixkit Stock Music Free License](https://mixkit.co/license/modal/musicFree/): opción sin abono para videos sociales y publicidad online cuando la pista pertenece a esa licencia. Usá la descarga oficial, verificá los términos del ítem y distinguí ofertas externas. No hagas una remezcla musical independiente ni registres la pista como propia. No extrapoles a otros medios.
- [Artlist](https://help.artlist.io/hc/en-us/articles/29490991524253-Understanding-Artlist-s-license): para clientes o marcas comprobá cobertura Pro o empresarial, vigencia al publicar y registro de canales. No entregues el archivo de catálogo por separado al cliente.
- [Eleven Music](https://elevenlabs.io/music-terms): si está habilitado para la cuenta y el gasto está autorizado, evaluá generación instrumental por [secciones](https://elevenlabs.io/docs/changelog/2026/6/15). Verificá elegibilidad de la organización, límites de generación y descarga, atribución y permisos de uso. Poder generar voz no garantiza acceso a música.
- Para catálogos de una plataforma, tratá el uso como restringido a esa plataforma hasta verificar lo contrario. Si vas a exportar a varios canales, prepará una mezcla apta para todos o masters independientes.

## Cómo darle flow

1. Escuchá primero la voz. Elegí los acentos que importan: giro, primer comprobante, gesto, resultado y cierre. Separá golpes deseados de pausas en las que la música debe salir. No pongas una percusión sobre cada palabra.
2. Marcá el pulso que te hace mover la cabeza, no solo el BPM escrito. Si dos acciones fuertes están separadas por D segundos, ensayá una cantidad entera N de pulsos: BPM = 60 × N / D. Probá medio tiempo o doble tiempo. Para 9,97 s entre solución y cierre, 20 pulsos dan 120,36 BPM.
3. Probá cambios de arreglo antes que cortes arbitrarios: quitá el bajo un momento antes del conflicto, dejá la pregunta en primer plano y devolvé el groove con la demostración. En un mismo pulso, la mano puede anticipar el toque y el sonido caer al contacto. Dejá que una cola una dos planos sin tapar la frase siguiente.
4. Compará dos fragmentos a volumen percibido similar, misma imagen, misma voz, mismos efectos. Evitá melodías que compitan con el habla. Comprobá el audio final en mono y estéreo cuando sea posible; un bajo que desaparece en el teléfono necesita un ritmo legible también en medios. Usá [atenuación bajo la voz](https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/automatically-duck-audio.html) con transiciones suaves.
5. Descartá cualquier versión con texto hablado tapado, frase musical truncada o permiso insuficiente para su destino. Entre las demás priorizá claridad, emoción, continuidad y cierre. Sincronía matemática desempata; nunca equivale a retención. Si no podés oír, no afirmes que escuchaste ni que una versión suena mejor.

## Utilidades incluidas

Requieren Python 3 y NumPy. Escribí las salidas dentro del proyecto, no en la skill. Los comandos suponen las rutas resueltas desde la carpeta de la skill. No necesitan API, red ni voz como entrada.

### Buscar puntos de entrada

`scripts/flow_fit.py` requiere además FFmpeg en PATH o `--ffmpeg RUTA`. Pasale instrumentales aislados, sin narración ni efectos. Detecta ataques espectrales (no compases), prueba inicios cada 10 ms en los primeros 60 s y cuenta coincidencias de marcas dentro de ±40 ms. Las marcas son relativas al tramo. Para probar otro umbral usá `--tolerance-ms`; para ampliar la ventana, `--scan 120` (máximo 180 s).

```sh
python scripts/flow_fit.py --seconds 5.66 --marks 0.04,1.82,2.18,3.18,4.36,5.32 pista1.mp3 pista2.wav
python scripts/flow_fit.py --fixed 8.44 --seconds 11.06 --marks 0.03,1.11,2.24,3.88,4.99,5.64,6.63,7.39,8.04,9.97 musica-montada.wav
```

`start_s` propone el segundo de entrada, `hits` cuenta marcas cercanas, `offsets_ms` indica si un ataque fue anterior (negativo) o posterior. Desempata por error medio limitado a tres veces la tolerancia. Los patrones densos tienen ventaja y un mismo ataque puede quedar cerca de dos marcas. No fuerces el encaje en pads o pistas ambientales. Volvé a medir después de los fundidos. Para el cierre de la campera, por ejemplo, 8,44 es el inicio absoluto y 9,97 la diferencia hasta 18,41.

### Componer una opción local

`scripts/groove.py` crea un WAV estéreo de 48 kHz de 1 a 60 s. Sintetiza batería, bajo, teclas, swing y ambiente sin muestras externas. Es un acompañamiento, no una mezcla final. No sube ni sobrescribe archivos.

```sh
python scripts/groove.py apertura.wav --seconds 5.66 --bpm 132 --root 38
python scripts/groove.py salida.wav --seconds 11.06 --bpm 120.36 --lift --root 38 --seed 74
```

`--root` controla la nota MIDI de bajo (33–45), `--bpm` admite 70–170, `--lift` cambia armonía y percusión, `--seed` varía detalles tímbricos. Para la variante de referencia poné la primera parte en 0 y la segunda en 8,44 s. Dejales fundidos, normalizá y reducí el volumen con la voz. No reutilices esta combinación por defecto en otros anuncios.
