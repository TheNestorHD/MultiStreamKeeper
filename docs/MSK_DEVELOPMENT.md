# Multi Stream Keeper — diario de programación

Este archivo complementa AGENTS.md. Registrar cada avance con fecha, alcance, archivos/commit, pruebas ejecutadas (o pendientes), problemas y siguiente paso. El código y sus pruebas son la fuente de verdad: no convertir propuestas en funcionalidades supuestamente implementadas.

## 2026-12-10 — Transición del proyecto

Decisión del propietario: abandonar la expansión aislada de StreamKeep-YT y tomar Multi-Stream Recorder como base de un único producto, Multi Stream Keeper (MSK). El fork activo es https://github.com/TheNestorHD/MultiStreamKeeper. Baseline upstream del fork: `c8b7535df133b75016ecdb5acb83fbd5c401b588`. Trabajamos en `msk-development`; no se modifica main.

### Referencias y atribución
- Multi-Stream Recorder, ManletPride (2026), MIT: https://github.com/ManletPride/Multi-Stream-Recorder — base funcional y modular. Conservar LICENSE, THIRD_PARTY_NOTICES.md y reglas upstream.
- StreamKeep, Nirlicnick (2025), MIT: https://github.com/nirlic/StreamKeep — captura de chat de YouTube, metadatos y visor de chat.
- StreamKeep-YT, fork anterior: https://github.com/TheNestorHD/StreamKeep-YT/tree/windows-desktop — referencia fija `d9d8b0eb3698c2fc0da424d9dc1666335889c8ed`. Consultar DESIGN.md, ROADMAP.md, DESKTOP.md, desktop/ y sus tests. No copiar indiscriminadamente ni sobrescribir el motor de MSR.
- ytm-rust: https://github.com/TheNestorHD/ytm-rust/blob/main/src/update.rs — inspiración conceptual (GPLv3; no copiar su implementación para conservar MIT).

### Qué existía en StreamKeep-YT y qué falta validar
El propietario compiló y abrió una versión del fork anterior en Windows; mostró una captura de consumo de 34,9 MB RAM y 0,1 % CPU en monitorización. Es una observación puntual, no un benchmark comparable ni un objetivo garantizado. Mostró además un MP4 y chat guardados con estado "Parcial / en curso". Las correcciones posteriores no están confirmadas en una ejecución real.

Referencias de cambios del fork anterior (no incorporados a MSK todavía):
- Interfaz Fluent oscura y navegación: `5de0ac07fa0ed09d9ed55169258fa87c6262ad0f`, `5c8220c9679f87fb6be7fbbe9bc90aaead6e7023`.
- Avisos de directos y créditos: `409d20aaa4b9891e94df077f161c9ad9824846d4`.
- Preparación SHA-256 de instalador, bloqueo de reinicio, snapshot de ventana y aviso diferido: `627df3eb16be0bd00395f0b8c4cc431b171e23d7`. La instalación silenciosa y el helper de reapertura no llegaron a implementarse.
- Estado de archivo y evento yt-dlp after_move: `659fa88bad8deb20ff2c77f7d5ab5d18550cb691`, `d9d8b0eb3698c2fc0da424d9dc1666335889c8ed`. Diferenciar archivo guardado, captura completada, chat pendiente y archivo parcial; no confundir 100% de descarga con postprocesado final. Mantener la validación de remux que ya trae MSR.
- Inno Setup y build local, pruebas gráficas fuente/EXE, sin certificados ni consola: revisar scripts desktop/build*.ps1, BUILD-WINDOWS.bat y desktop/installer.iss del fork anterior. Hubo un fallo de arranque por sobrescribir el método Tk state() con una etiqueta; exigir smoke tests reales.

### Arquitectura elegida
Mantener msr/poller.py, recorder.py, worker.py, platforms.py, yt_live_start.py, storage.py, módulos de clips/DVR, library, supervisor, config y protecciones upstream. Chat independiente de grabación, coordinado por identidad de emisión/segmento y su línea temporal. Adaptar la interfaz existente con sus temas y paneles; no duplicar el motor ni importar un segundo bucle GUI. Reutilizar las funcionalidades comprobadas, conservar CLI/headless y compatibilidad existente cuando sea viable. Verificar toda característica con código y pruebas: disponer de un extractor no garantiza chat, DVR o detección automática.

### Pendientes priorizados
- [ ] Baseline: inventario de módulos, dependencias y licencias, ejecutar suite original en Windows local y smoke GUI; registrar errores existentes antes de cambiar código. No usar Actions.
- [ ] Identidad MSK, créditos de ambos autores, licencia MIT y avisos originales íntegros; conservar historial de configuración y migración no destructiva. Evitar todavía renombrar módulos internos si rompe pruebas o empaquetado.
- [ ] Empaquetar en Windows (PyInstaller/Inno Setup u opción validada): Python, FFmpeg/ffprobe, yt-dlp con EJS/runtime JS y Streamlink según corresponda; verificar multiprocessing freeze_support, herramientas sin consola, rutas AppData, licencias y smoke de EXE. Build reproducible local, opción de instalador separado. No depender de pip/venv ni consolas en el equipo final.
- [ ] Integrar chat de YouTube durante la emisión, chat original y datos normalizados, metadatos, estado por captura y finalización; notificaciones de Windows sin repetición. No confiar en el archivo final si su integridad no se comprobó. Reutilizar el visor del StreamKeep original con atribución y revisar sanitización del contenido.
- [ ] Captura de chat Twitch, Kick, TikTok y demás según conectores reales; APIs oficiales y permisos cuando sea viable; credenciales protegidas, sin secretos en logs. Timestamps del servidor y offsets de medios, huecos de reconexión, ajuste manual de sincronía; guardar crudo + normalizado. Validar inicio tardío y pérdida de conexión.
- [ ] Reproductor integrado con chat sincronizado y clips durante la emisión: mantener DVR y editor existentes, exportar sin destruir la fuente. Explorar picos de actividad, risas, emotes, solicitudes de clips y exportar SRT/CSV/JSON. Validar por plataforma.
- [ ] Actualizador propio seguro inspirado en ytm-rust y mecanismos de MSR: consultar releases de nuestro fork, verificar SHA-256 (preferentemente firma adicional), preparar descarga en staging mientras graba, instalar solo tras confirmar todas las emisiones inactivas y finalizar remux, chat, clips y demás tareas críticas. Bloqueo atómico en motor, esperar proceso exacto, sin cierre forzado, instalación silenciosa, recuperación ante fallo. No sobrescribir un checkout, ni ajustes ni archivos de grabación. Mismo estado al reabrir: normal, maximizado, minimizado o bandeja; geometría, pestaña y monitorización previa; no mostrar aviso hasta que el usuario restaure la ventana y conservarlo hasta confirmación. Distinguir instalación de versión portable. Pruebas con dos builds locales reales antes de habilitar autoaplicación. Actualizar yt-dlp/Streamlink por separado sin cortar capturas.
- [ ] Diseño Fluent 2 dark: fondo #202020, superficie #282828, tarjeta #2D2D2D, campo #242424, acento #60CDFF, texto #F5F5F5, secundario #BDBDBD; Segoe UI Variable/Segoe UI, radios 4/8/12, espaciado 8/16/32, navegación lateral adaptable. Integrar tokens exclusivamente donde permita el guard de temas upstream. Controles con foco, estados deshabilitados legibles, escalado 100–200%, contraste, diálogos padreados, iconos originales o permisivos. No fingir Mica/Acrylic; evaluar material nativo. Referencia detallada en DESIGN.md del fork anterior.
- [ ] Benchmarks de estabilidad (24 h o más), CPU/RAM idle y carga real, múltiples canales, cortes de red/drive, disco lleno, recuperación de crasheos, archivo parcial, actualización aplazada y regreso silencioso. Registrar resultados y diferencias con el baseline. Nunca borrar automáticamente sin una política aprobada.
- [ ] Página web GitHub Pages con capturas reales, descargas, checksums, historial, compatibilidad comprobada, documentación y créditos a Nirlicnick y ManletPride. Publicar solo tras validar y revisar licencias de dependencias.

### Resultado de esta sesión
Solo documentación de continuidad y configuración de la rama de trabajo. Se conserva AGENTS.md upstream completo; se retira el workflow automático de pruebas únicamente de la rama de desarrollo para respetar el requisito local-only, sin eliminar las pruebas. No se fusionó código de StreamKeep, no se cambió el programa, no se ejecutaron pruebas ni compilaciones y no se publicó ninguna release. La rama main del nuevo fork y el repositorio anterior permanecen sin cambios.

### Siguiente sesión
Leer AGENTS.md y este diario. Inspeccionar la base y preparar la compilación local de MSR/MSK antes de integrar funcionalidades. Actualizar este diario después de cada avance. No depender del historial de conversaciones.
