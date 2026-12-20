# Zenith Studio

Herramientas para producir sitios con scroll cinematográfico y videos con voz, música y pruebas de retención. Una entrada para todo: **$zenith-studio**.

Edición pública para clientes. No pide cuenta de GitHub para descargar, instalar o actualizar.

**[Descargar el instalador ZIP actualizado](https://github.com/Mirrorblack11/zenith-studio-clientes/releases/latest/download/zenith-studio-clientes.zip)** · [Cómo usar las 26 skills y los 6 complementos](skills/zenith-studio/manual.md) · [Versiones](https://github.com/Mirrorblack11/zenith-studio-clientes/releases) · [Fuentes revisadas](skills/zenith-studio/fuentes.json)

## Primer uso

1. Instalá Codex y [Python 3.12](https://www.python.org/downloads/) para tu sistema. En Windows, seleccioná Python Launcher o añadí Python al PATH. Para los scripts JS de efectos hace falta [Node.js](https://nodejs.org/). Las librerías del sitio se eligen por proyecto.
2. Descargá el ZIP y **extraé la carpeta completa**. En Windows abrí `INICIAR.cmd` y elegí **1**. En macOS o Linux, desde la carpeta, ejecutá `python3.12 studio.py instalar`. El paquete base se instala sin red. No requiere permisos de administrador. Si la computadora no permite ejecutar scripts, consultá con quien la administra.
3. Reiniciá Codex o abrí un chat nuevo. Probá: «Usá $zenith-studio para preparar una landing y un Reel de mi negocio. Mostrame el concepto sin usar créditos ni publicar».
4. Para video local elegí **5**. Descarga paquetes y el modelo de recorte en un entorno aislado. Para conectar tus propias cuentas, revisá primero si los plugins ya están activos. Si no lo están, elegí **6** para Suno y **7** para ElevenLabs, y aceptá vos los permisos en el navegador. Hay [instrucciones sin CLI](skills/zenith-studio/manual.md). La instalación del kit no genera música ni clona voces.
5. La opción **8** descarga seis complementos opcionales desde los autores con versiones fijadas. Revisá sus licencias y requisitos; no incluye cuentas de servicios pagos. Si solo necesitás uno, usá `extras NOMBRE`. El flujo base es independiente.

## Actualizaciones y diagnóstico

En Windows podés volver a abrir el menú. En una terminal, reemplazá `python` por `py -3.12` o `python3.12` según el sistema.

| Comando | Qué hace |
|---|---|
| `python studio.py doctor` | Estado local, cambios, entorno de video y detección de MCP configurados en la CLI. No comprueba el saldo ni autoriza cuentas. |
| `python studio.py verificar` | Compara la versión instalada con la última release de Zenith en GitHub, sin instalar. |
| `python studio.py actualizar` | Descarga e instala la última versión estable de este canal, si hace falta. Valida el SHA-256 del ZIP publicado y el inventario de skills. También sirve para instalar desde cero con red. |
| `python studio.py fuentes` | Contrasta las revisiones fijadas con los repos originales. Un cambio ajeno al contenido de una skill también puede cambiar el HEAD. |
| `python studio.py integridad` | Comprueba los archivos de la carpeta skills del ZIP extraído. |
| `python studio.py video` | Prepara las versiones fijadas de NumPy, ONNX Runtime, imageio-ffmpeg y el modelo. Repetí tras una actualización de dependencias. |
| `python studio.py extras todos` | Instala o actualiza complementos opcionales gestionados. Si ya tenías una copia ajena al kit, la respeta. |
| `python studio.py conectar todos` | Registro OAuth de los dos proveedores desde Codex CLI. No lo uses si ya funcionan desde los plugins. |

El comando actualizar usa versiones estables revisadas por Zenith, no ejecuta el código de una rama externa. Las actualizaciones son a pedido. No se instala una tarea en segundo plano. Para usar el gestor nuevo después de actualizar, abrí otro chat y pedile a `$zenith-studio` que revise la instalación. Si preferís el menú, descargá el ZIP nuevo para reemplazar también el lanzador de tu carpeta de descargas.

## Dónde se guarda

Para todos los proyectos del usuario. Por defecto usa `~/.agents/skills`, o `~/.codex/skills` si ya tenías allí Zenith Web Studio; con CODEX_HOME explícito usa su subdirectorio skills. Cada PC requiere instalación propia. No mezcles ediciones en el mismo perfil.

Si detecta una modificación que no administra, el instalador se detiene antes de sobrescribirla. Guardá cualquier edición local fuera de la carpeta de skills y comparala antes de continuar. Al reemplazar carpetas gestionadas, las anteriores se guardan en `zenith-respaldos` junto a la carpeta de skills; el estado está en `zenith-studio/estado.json` dentro de CODEX_HOME (normalmente `~/.codex`). Para recuperar, cerrá Codex, respaldá la versión actual y restaurá las carpetas afectadas y su estado del mismo respaldo. No restaures archivos de otra edición.

## Qué incluye y qué no

Las guías de GSAP, Three.js y diseño editorial conservan sus licencias originales. Los seis complementos se obtienen directamente de los autores. Todo el material externo conserva sus condiciones. Las conexiones MCP, los créditos, las voces entrenadas, las cuentas y los permisos comerciales no se transfieren. Autorizá cualquier gasto o publicación por separado.

