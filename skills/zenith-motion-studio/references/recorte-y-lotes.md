# Recorte y experimentación local

## Preparación

Los comandos se muestran desde el directorio de la skill, con rutas de ejemplo. Usá rutas absolutas del proyecto para entradas y salidas. Nunca escribas los renders dentro de la skill. Usá el Python 3.12 del entorno de video: `~/.codex/tools/zenith-motion-v2/Scripts/python.exe` en Windows o `~/.codex/tools/zenith-motion-v2/bin/python` en macOS/Linux. Si falta, creá un entorno aislado y con permiso instalá `python -m pip install --only-binary=:all: -r scripts/requirements.txt`. El paquete imageio-ffmpeg facilita el binario; si tu plataforma no lo incluye, configurá `IMAGEIO_FFMPEG_EXE` con una versión local compatible con libass, libx264 y ProRes. Podés obtener la ruta para los módulos antiguos con `python -c "import imageio_ffmpeg as f; print(f.get_ffmpeg_exe())"`.

## Recorte automático de un sujeto

Usalo para aislar una persona o producto dominante en un plano SDR con buen contraste. No identifica quién es la persona ni mantiene un ID cuando se cruzan sujetos. Usá original autorizado, con margen de encuadre, cámara estable y una toma por plano. Para un celular, cabello, manos o reflejos, probá dos segundos antes del render completo. No reemplaces un buen alfa de origen.

```sh
python scripts/rotoscopia.py --descargar-modelo
python scripts/rotoscopia.py "proyecto/toma.mp4" "proyecto/capa01" --fps 30 --suavizado 0.28
```

La primera instrucción es opcional y necesita permiso de red. Solo descarga y comprueba [U²-Net ligero](https://github.com/xuebinqin/U-2-Net) desde el [release de rembg](https://github.com/danielgatis/rembg/releases/tag/v0.0.0). No incluye pesos en este kit. Confirmá condiciones de uso del modelo en tu entorno. Si ya existe, usá `--modelo ruta/u2netp.onnx`; se valida la huella igualmente. La inferencia es local por CPU con ONNX Runtime y no sube el video.

Salidas: `recorte.mov` ProRes 4444 con transparencia, sin audio, a resolución de entrada y FPS constantes; `mascara.mkv` mate gris FFV1 de trabajo 320×320 (escalalo al lienzo de entrada para retocar); `revision.json` con cuadros de cobertura extrema. Conservá la locución del máster, no la vuelvas a mezclar. El recorte encuadra el objeto real; no generes dedos ni etiquetas faltantes. Un MOV con alfa ocupa bastante: revisá espacio antes de lotes.

**Control:** compará sobre fondo blanco, oscuro y color de marca. Mirá bordes, huecos, sombras, entradas y salidas. Si arrastra estela probá `--suavizado 0`. Si hay vibración en un contorno estático probá 0.4. No es seguimiento 3D ni rotoscopia manual precisa. Si falla en pelo, oclusiones, vidrio o varios sujetos, refiná las máscaras con keyframes o una herramienta autorizada, o conservá el plano completo. No apruebes por el solo hecho de que el reporte no marque alertas.

**Composición:** fondo casi quieto → sujeto recortado con sombra de contacto acorde a la escena → una palabra detrás del sujeto → acción real en primer plano. Mové la cámara virtual poco y en profundidad; dejá despejada la evidencia. Alterná con un plano contexto. El recorte se usa si aporta información.

## Diez aperturas, una sola variable

1. Cerrá un máster limpio vertical 9:16 (preferentemente 1080×1920, audio AAC o sin audio, SDR, máximo 5 minutos). Reservá un área libre para el título y no quemes un gancho en el máster. Partí de una copia de [hipotesis.json](../assets/hipotesis.json) en el proyecto. No uses el caso de la campera en otra marca.
2. Usá un control y hasta nueve alternativas. Definí textos originales y una razón falsable para cada uno. No inventes cifras, escasez, testimonios ni resultados. `altura` indica el centro vertical relativo, `segundos` se aplica a todos. El script centra texto blanco con contorno oscuro; para tipografía de marca, adaptá el estilo ASS en una copia de proyecto **idéntica** para todas las variantes.
3. Revisá el plan antes del render. Usá carpetas nuevas. No hay llamadas a APIs, posteos ni pautas. El script genera subtítulos temporales ASS para el inicio, plan y planilla; con `--render` también genera los MP4 independientes. Mantiene el stream AAC; el video se recodifica. Si falla a mitad de camino queda un plan parcial, no un lote aprobado.

```sh
python scripts/variantes.py "proyecto/master.mp4" "proyecto/brief.json" "proyecto/plan01"
python scripts/variantes.py "proyecto/master.mp4" "proyecto/brief.json" "proyecto/lote01" --render
```

4. Controlá cortes, lectura a tamaño móvil, acentos, audio y subtítulos. Descartá textos que prometan algo que no se demuestra. Mantené ventanas, canal y público comparables. Solo publicá bajo instrucciones separadas. No confundas una variante exportada con un Reel de prueba de plataforma.
5. Antes de publicar, fijá ventana y muestra mínima razonable por versión según el tráfico. En `resultados.csv` anotá datos de la misma definición y fuente. Si está disponible, compará `vistas de 3 s / inicios`, `finales / inicios` y `consultas / inicios`; sin denominador suficiente, dato no comparable o métrica ausente, marcá inconcluso, no cero. No juntes TikTok con Instagram ni pago con orgánico. Si un título retiene más pero pierde consultas, no lo declares ganador comercial.
6. Repetí control vs. mejor candidato en otra tanda antes de generalizar. Si el problema está después del segundo 3, probá **en un lote distinto** adelantar la prueba, quitar una explicación o cambiar la pausa. El renderer incluido solo automatiza aperturas de texto. Para cambiar voz, música o montaje, creá másteres separados y registrá qué variable cambió. En la próxima historia reutilizá el aprendizaje, no el mismo contenido.
