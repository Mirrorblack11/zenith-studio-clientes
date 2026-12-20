---
name: zenith-motion-studio
description: Producí o revisá Reels, Shorts y videos con guion, motion graphics, locución natural, ElevenLabs, Suno o música alternativa por industria, efectos y ritmo. Usá esta skill para recortar personas o productos en video, rotoscopia automática, generar por lotes hasta diez aperturas con hipótesis de retención y comparar variantes. No se usa para publicar ni gestionar pauta.
---

# Zenith Motion Studio

Dirigí una pieza para la marca del proyecto actual. Zenith identifica el método, no la marca que hay que poner en pantalla. Si piden una prueba, entregá un video reproducible; si solo quieren ideas, guion, audio o una revisión, respetá ese alcance.

## Antes de producir

- Identificá público, canal, problema, prueba visible, tono, duración, destino y acción final. Aprovechá el contexto y los archivos autorizados del proyecto. Preguntá solo por faltantes que cambien el resultado. En una adaptación, respetá el audio o el guion aprobado y trabajá en una versión aparte.
- Priorizá herramientas de la sesión y procesamiento local. No presupongas cuentas conectadas ni transfieras voces, marcas, fotos, datos o derechos entre proyectos. Usá únicamente voces autorizadas para esa pieza. No pegues claves en archivos.
- No uses la API de OpenAI, Atlas Cloud ni servicios con gasto nuevo sin autorización específica vigente. Si hay material aprobado, reutilizalo. Si falta una conexión, avanzá con recursos locales y aclaralo. No publiques, programes ni actives pauta por el solo hecho de renderizar.
- Para una referencia concreta leé [La última campera](references/caso-campera.md). Para producción, montaje y exportación consultá [Taller](references/taller.md). Las dos guías son independientes de otras skills.

## Elegir el flujo

- Voz humana o sintética, guion, casting, subtítulos y mezcla: [Taller de voz](references/voz.md). Cerrá una toma autorizada antes de animar las frases.
- Identidad sonora: elegí dos direcciones de [16 rubros](references/biblioteca.md), compará a volumen parejo y aplicá [Música y ritmo](references/musica.md). La biblioteca orienta el arreglo, no contiene canciones.
- Rotoscopia y variantes: leé [Recorte y experimentación](references/recorte-y-lotes.md). Para aislar sujetos usá `scripts/rotoscopia.py` con video local y modelo verificado. Para una tanda, adaptá `assets/hipotesis.json` y probá `scripts/variantes.py` en modo plan antes de `--render`. Generá un control y hasta nueve cambios de titular por máster. No vuelvas a sintetizar voz o música para una prueba de texto.
- En la entrega indicá qué es muestra, qué está aprobado y qué sigue sin datos. Los ZIP de trabajo de un cliente no llevan voces, credenciales, renders ni carpetas de otro.

## Dirigir la historia

1. Empezá dentro de una situación, sin logo introductorio ni saludo genérico. Para venta breve: hecho cotidiano, giro antes de 3 s, costo para la persona, demostración y una acción. Para relatos largos: decisión, obstáculo, resultado y una pregunta que admita respuestas diferentes. Verificá las anécdotas reales antes de atribuir nombres, cifras o resultados. Señalá las simulaciones.
2. Hablá como a una persona. Por defecto, español rioplatense sereno, sin gritos ni solemnidad. Adaptá el registro al público. Decí el guion en voz alta; si no entra, recortá ideas antes de acelerar la voz.
3. Elegí un objeto que permita contar qué cambia. Mostrá la secuencia causa → acción → consecuencia. Distinguí un paso manual de uno automático. No presentes una interfaz simulada como captura de producción.
4. Construí el mapa temporal sobre la locución real: inicio, frase, objeto, acción, cámara, texto y señal sonora. Apoyá cada cambio en una palabra o un silencio. El primer fotograma ya debe leerse. En piezas breves, 18–25 s y un cambio con sentido cada 1–3 s son referencias, no una obligación. Para historias, dejá respirar los momentos importantes.
5. Si están disponibles, aprovechá Vox Director para arco y collage, y Bang Motion para coreografía. No dependas de su instalación ni ejecutes la cadena externa de generación por defecto. Elegí la estética según el rubro: recortes de imprenta, fotografía, mockup o tipografía. La guía funciona sin proveedores externos.

## Producir y comprobar

- Poné en primer plano la acción que vende el servicio. Coreografiá capas independientes, combiná detalle y contexto, variá las entradas y dejá quieta la cámara cuando la acción necesite atención. No encadenes placas con zoom. Usá texto breve generado por código para cifras, nombres y controles.
- Al elegir, sustituir o montar música, seguí [Música y ritmo](references/musica.md). Suno es una opción, no un requisito. Si no genera, no permite descargar, se quedó sin saldo o la pista no suma, seguí con la mejor alternativa habilitada: material aprobado, catálogo con permiso para el destino, composición local o generación alternativa ya autorizada. No gastes ni cambies de cuenta por defecto. No entregues una pieza sin música por un fallo técnico como si fuese una decisión creativa.
- Priorizá la voz, el pulso y la demostración. Probá el giro y la resolución con dos entradas o bases distintas si hay duda. Conservá la pausa que sostiene la pregunta. Elegí a oído, no por cantidad de golpes. En [Taller](references/taller.md) tenés un kit de Canvas y un sintetizador local de efectos.
- Por defecto entregá un MP4 vertical 1080 × 1920 a 30 fps, versión de revisión liviana, portada, subtítulos sincronizados y editables en una carpeta separada. Adaptá las salidas a lo solicitado. Verificá el archivo decodificado, no solo el lienzo.
- Revisá la lectura en celular, extremos de cada transición, acentos, contraste, márgenes de interfaz, continuidad, audio y CTA. Miralo sin sonido y escuchalo sin imagen cuando sea posible. Distinguí controles técnicos de revisión perceptiva; no afirmes haber escuchado o probado lo que no verificaste.
- Para variantes, mantené una base y cambiá una variable por hipótesis. Si se compara el montaje, conservá exactamente el mismo audio. Identificá cada versión y medí resultados reales antes de declarar una ganadora.
- Entregá enlaces directos, duración, herramientas realmente usadas, gastos autorizados si los hubo y cualquier limitación. No prometas viralidad ni confundas un render local con una publicación.
