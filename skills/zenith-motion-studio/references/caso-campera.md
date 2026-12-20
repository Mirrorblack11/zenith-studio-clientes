# Caso: La última campera
Zenith Shift | Guía de producción para replicar el método

La idea en una línea: usar un objeto para que se vea un problema, dejar que el espectador sienta la consecuencia y demostrar una solución con una acción concreta.

La ficha de producción describe una locución autorizada con ElevenLabs, dos pistas instrumentales de Suno y efectos locales. No se incluyen ni transfieren las grabaciones. El collage se preparó con ImageGen. Se usaron criterios de Vox Director y el esquema de cámara de Bang Motion, adaptado a Canvas, GSAP y FFmpeg. Usá recursos autorizados de tu propia marca.

La prueba dura 19,5 segundos. Es un anuncio vertical sobre una tienda que comparte el stock de las ventas por chat y por la web. El original y la prueba tienen exactamente la misma mezcla de sonido. Eso permite comparar la puesta en escena sin cambiar el guion, la voz ni la música.


## GUION Y DECISIONES CREATIVAS

«Vendiste la última campera. ¡Dos veces! Una por Instagram. La otra, por la web. ¿A cuál de los dos le devolvés la plata? En Zenith Shift te armamos una tienda con un solo stock. Cuando vendés por chat, registrás la venta y la web muestra agotado. Escribime STOCK y lo vemos con tus productos.»

Lo que vale la pena conservar:

- El arranque parece una buena noticia. Dos palabras, «dos veces», lo convierten en un problema. La contradicción se entiende antes de que aparezca la marca.
- La campera roja es siempre la misma. Los comprobantes cambian de color, canal y número. Esa diferencia permite reconocer de un vistazo qué se duplicó.
- «¿A cuál de los dos le devolvés la plata?» reemplaza una explicación abstracta sobre gestión de inventario por una decisión que le duele al vendedor.
- La música se retira justo ahí. La voz y los pequeños golpes siguen presentes. El regreso del ritmo marca el alivio.
- La solución se puede seguir con el sonido apagado: llega un mensaje, una mano toca «Registrar venta», el 1 baja a 0 y aparece «AGOTADO». La interfaz es ilustrativa. No se promete que leer un mensaje descuente stock automáticamente.
- «Escribime STOCK» es un paso concreto. La animación muestra qué escribir y qué pasa al enviarlo.

Estas son decisiones de diseño. No hay datos de retención, ventas ni viralidad de esta prueba.



## MAPA DE MONTAJE

00,00 a 03,04 s | El giro
Arrancamos con la campera sobre papel recortado. Aparece «VENDIDA», oscila la etiqueta ×1 y entra una mano. La cámara retrocede para revelar la prenda, luego se acerca. Alrededor de 1,8 s la campera se duplica y una estrella de imprenta enmarca «¡DOS VECES!». El primer golpe cae en «dos» y el segundo en «veces».

03,04 a 05,86 s | La evidencia
Entra desde abajo un ticket de Instagram, #421. El encuadre se abre para recibir el de la tienda web, #422. Los dos dicen «PAGADO». Una tira roja recuerda «1 SOLA CAMPERA». Los números son ficticios.

05,86 a 08,44 s | La decisión
Una hoja rasgada barre la pantalla. Dos manos con billetes enmarcan la pregunta. El texto se arma por frases; un trazo rodea «LA PLATA?». La pausa musical empieza un poco antes que la pregunta.

08,44 a 12,10 s | La propuesta
Cambia la música y el fondo pasa a negro. Aparecen la marca y la tienda. La cámara baja hasta la ficha de producto. «UN SOLO STOCK» y el número 1 reciben anotaciones a mano.

12,10 a 16,03 s | La prueba visual
Entra «Me la llevo». A los 13,4 s el dedo toca «Registrar venta». Un aro marca el contacto, el botón confirma, el contador rueda de 1 a 0 y a los 15,0 s cae «AGOTADO». La acción ocurre antes que el resultado.

16,03 a 19,50 s | La invitación
Vuelven el azul, la campera y dos paquetes. «STOCK» se escribe letra por letra. Un dedo toca el avión de papel, que se transforma en una tilde de confirmación. El cierre queda visible hasta el final.

Los tiempos son puntos narrativos, no cortes rígidos. Algunas capas empiezan a entrar antes para que el golpe coincida con la palabra importante.
## ARTE Y MOVIMIENTO

Paleta de esta pieza, no obligatoria para todas las marcas:
- Azul #183BC8: fondo de apertura, interfaz y cierre.
- Rojo #F93726: sellos y llamadas de atención.
- Lima #DCFF47: etiqueta de cantidad, contraste y acción final.
- Marfil #F4F0DF, blanco cálido #FFFEF4 y negro #16151A: papel, texto y contraste.

Tipografía: Impact para titulares condensados; Georgia Italic para la voz más conversada; Arial Black para sellos; Arial Bold para interfaz; Consolas Bold para comprobantes y datos. No aparecen las cinco a la vez. En otros equipos, verificá que existan o elegí equivalentes con licencia adecuada.

Recortes: una lámina transparente de 1254 × 1254 px, dispuesta en 2 × 2. Arriba, prenda roja y mano que señala. Abajo, mano con dinero y paquetes. En el montaje se recorta cada zona por coordenadas y se mueve por separado. La marca se incorporó desde su archivo original. La tipografía, los importes, los botones y las etiquetas se dibujan después para evitar texto deformado.

Prompt adaptable para generar los recortes (reconstrucción, no copia literal):
«Creá una sola lámina cuadrada con fondo verdaderamente transparente. Dividila visualmente en cuatro cuadrantes iguales con franjas centrales y bordes despejados. En cada cuadrante, un objeto fotográfico entero y aislado: [protagonista], [gesto], [consecuencia], [resultado]. Estética de recorte de revista independiente. Contorno irregular fino de papel marfil, grano impreso y trama de semitono en las sombras. Solo [objeto clave] y [detalle] en [color distintivo]; el resto, blanco y negro. Sin tipografía, logotipos, marcos ni sombras proyectadas. No superpongas objetos.»

Efectos que conviene replicar:
- Papel rasgado: bordes irregulares y cortes diagonales que entran por encima de la escena anterior. La hoja que entra tapa el cambio de plano.
- Semitono y grano: puntos de tamaño decreciente para simular impresión. Textura fina con posición renovada diez veces por segundo. Evitá que el ruido tape letras o infle demasiado el archivo.
- Recortes físicos: sombra desplazada, inclinación leve y cinta semitransparente para unir el ticket al fondo.
- Cámara: acercarse para señalar un detalle, retroceder para presentar el segundo pedido, desplazarse para conectar causa y efecto. Alternar con planos quietos donde actúan las manos.
- Movimiento por capas: mano, prenda, etiqueta, letras y fondo tienen ritmos distintos. La etiqueta oscila; las manos llegan desde fuera de cuadro. Los fondos se desplazan menos que los objetos cercanos.
- Aceleración y frenado: GSAP power3.out para entradas rápidas que se acomodan, power3.inOut para traslados y sine.inOut para movimientos suaves. El rebote se calcula con una pequeña sobrepasada y retorno. Reservalo para el giro o la confirmación.
- Tipografía en movimiento: separar la frase en unidades con sentido. Cambiar el tamaño al revelar el giro, escribir la palabra clave y dibujar el resaltado recién cuando la palabra esté completa.
- Microacciones: sello que cae desde un tamaño mayor, toque con onda circular, botón que se comprime, número que rueda dentro de una máscara, verificación dibujada en dos trazos.

La regla: cada efecto tiene que presentar algo, cambiar el significado o confirmar una acción. Si solo distrae, sacalo.


## VOZ, MÚSICA Y EFECTOS

Dirección de voz sugerida: «Contáselo a alguien que tiene un local. Sin saludo ni entusiasmo de vendedor. Decí la primera frase como una buena noticia. Dejá un pequeño espacio antes de “dos veces”. Hacé la pregunta con curiosidad. Al explicar la solución, bajá la intensidad. Cerrá como quien ofrece una mano.»

Música: el tema A suena de 0 a 5,66 s. El tema B entra a los 8,44 s del Reel desde el segundo 7,61 de la canción. Entre ambos quedan 2,78 s sin música, pero con voz y efectos. La mezcla tiene entradas breves, una salida final suave y reducción automática de la música cuando hay voz (ducking). El volumen musical puede bajar hasta cerca del 41 % de su amplitud de base.

Prompts de partida para otra producción, no los originales de Suno:
A. «Instrumental de electro house de pasarela. Bajo corto y tenso, percusión seca, pulso inmediato, sin introducción larga ni voces. Dejá espacio para una voz hablada.»
B. «Instrumental de electro house luminoso, con el mismo carácter de moda urbana. Bajo más abierto, ritmo decidido, resolución clara. Sin voces ni melodía que compita con la narración.»

Hoja de sonido de la mezcla original:
- 0,05 y 0,46 s: golpe de apertura y roce sintético de tela.
- 1,65 a 2,18 s: ruido corto y dos graves descendentes que acentúan el giro.
- 2,72 a 2,90 s: ocho pulsos breves, como la salida del papel.
- 3,18 y 4,36 s: un aviso ascendente y otro descendente para distinguir las compras.
- 5,75 a 7,54 s: barrido descendente, cuatro pulsos alternados a izquierda y derecha y golpe al destacar la plata.
- 8,12 y 8,47 s: barrido ascendente e impacto al volver el ritmo.
- 9,55 y 10,68 s: roce y tono breve para pasar de la marca a la tienda.
- 12,32 a 15,07 s: cuatro teclas, contacto del dedo, confirmación de dos notas y golpe de sello.
- 15,83 a 18,41 s: barrido de papel, cinco teclas para STOCK y tres notas finales.

La mezcla original combina tonos con cambios de frecuencia, ruido filtrado, envolventes de volumen y paneo estéreo. No son muestras de sonido generadas por Suno. En el MP4 máster se midieron −14,2 LUFS integrados y un pico verdadero de −2,2 dBTP.



## CÓMO LLEVARLO A OTRO RUBRO

Turnos de una peluquería
«Llenaste la agenda del sábado. A las cuatro vienen dos personas. Tenés una sola silla. ¿A quién le pedís que espere?»
Objeto: la silla. Evidencia: dos reservas a las 16:00. Demostración: confirmar un turno y mostrar que esa hora deja de estar disponible en el segundo canal. Cierre: «Escribime TURNOS». Usar sonidos de tijera, timbre y calendario en vez de caja registradora.

Servicio técnico a domicilio
«Terminaste el arreglo. El cliente ya pagó. ¿Quién le avisa a la oficina para que no lo vuelva a llamar?»
Objeto: una orden de trabajo. Evidencia: el comprobante y la orden todavía abierta. Demostración: el técnico marca «Completar visita» y la oficina ve el nuevo estado. Cierre: «Escribime VISITA». Usar un roce de herramientas, un toque y un cierre de carpeta.

Ambos son ejemplos de guion. Confirmá las funciones reales del servicio antes de mostrarlas. Para comparar dos versiones, cambiá una variable por vez: el arranque, el tratamiento visual o la música. Conservá las demás.
