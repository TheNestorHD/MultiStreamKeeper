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


## 2026-12-10 — Baseline manual del propietario y primer ajuste

Resultado de la prueba del programa original en Windows, informado por Néstor: 14/22 comprobaciones aprobadas, 8 pendientes (64% redondeado). No se recibió todavía el resultado de la suite automatizada.

- Funcionamiento básico, 5/5: abre, pestañas, persistencia de ajustes, bandeja y ausencia de consolas secundarias.
- Grabación, 4/7: detecta YouTube y Kick, muestra resolución/FPS/bitrate y vista previa. Pendientes: inicio de emisión YouTube (se observó que no retrocede cuando la emisión ya estaba iniciada), remux al terminar y reproducción MP4 con audio/video.
- Clips/DVR, 5/5: Clip Now 30 s, retroceso durante grabación, audio, selección In/Out y exportación sin cortar captura.
- Estabilidad, 0/5 verificados: corte breve de red, conservación de parciales, cierre de procesos propios, no afectar otros FFmpeg/yt-dlp y funcionamiento por horas. No interpretar pendiente como fallo.
- Feedback de interfaz: confusa; rediseñar con Fluent 2 priorizando acciones y estado de grabación.

Decisiones del propietario: retirar Twitch Instant Alerts y Fishtank (incluidos login, controles y soporte específico, sin romper otras plataformas; migración no destructiva). Preferir consultas de 30 s. Se decide conservar Telegram opcional, desactivado por defecto, en integración avanzada; añadir webhooks Discord para inicio, finalización verificada y errores. No enviar el video por Discord ni exponer URLs de webhook o secretos. No copiar tokens ni reutilizar client IDs upstream sin revisar autorización. No retirar las pruebas upstream antes de revisar qué comportamiento protegen.

Cambios de este incremento:
- Defaults para nuevas configuraciones: polling nominal de 30 s (0.5 min), con jitter existente de ±20% y backoff/floors upstream; selector explícito 30 sec. No se sobrescriben ajustes persistidos. Para una frecuencia sin jitter, configurar 0% manualmente. Twitch push y Kick push conservan aún el comportamiento upstream; la retirada completa de Twitch queda pendiente.
- YouTube: límite por defecto 0 (sin límite de antigüedad, sujeto al DVR disponible y yt-dlp). Un valor explícito 15 de una instalación previa sigue respetándose. La lógica upstream sigue requiriendo identificador y hora de inicio conocidos y evita recapturar un ID ya marcado; si DVR no funciona, cae a live. Diagnosticar esos casos antes de modificar el plan de captura. Si el evento observado fue por límite de 15 minutos, esto elimina ese bloqueo para nuevas configuraciones; no afirmar que la causa exacta del caso del usuario fue confirmada sin log.
- Vista previa: intervalo objetivo 1000 ms frente a 4000 ms. Conservar cola de una captura por lote, backoff por fallo y omisión si el panel no está visible. No garantizar un fotograma por segundo por canal bajo carga; medir CPU/RAM y disco.
- Pruebas de regresión y expectativas de defaults ajustadas; no ejecutadas en este entorno. No se cambió la versión ni se compiló; no se tocó main ni se usó GitHub Actions.

Próximo paso: validar estos cambios con la configuración real (Options > YouTube > Only if live for at most = 0; Polling > 30 sec; Twitch instant alerts desactivados). Probar con una emisión nueva autorizada de más de 15 min y DVR activo; observar el log "Recording from the start of the broadcast" o razón explícita de fallback. No borrar marcadores ni repetir una emisión ya capturada indiscriminadamente. Completar pruebas de remux y estabilidad, enviar baseline-tests.log. Luego retirar Twitch Instant Alerts y Fishtank de forma incremental, preservando las pruebas de otras plataformas. Separar rediseño, packaging y Discord de esos cambios.


## 2026-12-10 — Segundo incremento de pruebas

Néstor confirmó con una captura que YouTube recupera una emisión de 2:02:51 de antigüedad (estado "catching up from start") mientras Kick graba simultáneamente, y que las miniaturas a 1 s son útiles. La captura confirma que empezó la recuperación histórica, no que terminó el archivo íntegro. Baseline manual actualizado: 15/22 comprobaciones (7 pendientes: MP4 final y audio/video, más cinco de estabilidad). Se conserva la regla de no volver a descargar un ID marcado a ciegas.

Implementado para la siguiente prueba:
- Tema selectable Fluent Dark con tokens en msr/themes.py, superficies neutras, acento celeste y estados legibles. No cambia el tema elegido ni el layout completo; conservar todos los temas upstream.
- Options > Live previews: 1 s por defecto, presets 0 (off), 1, 2, 5, 10; acepta enteros 0–10. Aplica durante ejecución, conserva una sola tarea por lote y backoff, deja de solicitar frames si está oculto o desactivado.
- UI principal sin Twitch Instant Alerts ni login Fishtank. No se crea el listener EventSub al iniciar sesión; el poller de Twitch no usa el floor de push. Se conserva la detección temporizada, incluso Helix si ya hay una autorización. Kick push no cambia. No borrar tokens o config antiguos automáticamente. Los módulos legacy y pruebas se mantienen; el CLI legacy de autenticación aún existe, pero no habilita el listener de producción.
- Fishtank no aparece entre opciones de nuevos canales; GUI/CLI rechazan altas específicas y poller omite entradas antiguas con un aviso. Se preservan parseo y etiquetas de archivos históricos, configuración, código y pruebas upstream para evitar una migración destructiva. No se borran grabaciones. Retirar módulos legacy y comandos OAuth después de revisar dependencias.
- Telegram queda después de ajustes comunes, sigue opcional y no se habilita automáticamente. Discord webhook, captura de chat, rediseño estructural, autoactualizador y empaquetado siguen pendientes.
- Pruebas nuevas de configuración, compatibilidad y contraste; no ejecutadas aún en Windows. No se cambia versión upstream ni main ni GitHub Actions. No se detuvo la grabación del propietario.

Prueba: cerrar de forma normal solo si se acepta separar la captura actual, esperar finalización/remux, git pull, run_msr.bat, seleccionar Fluent Dark, verificar Options y previews, iniciar monitorización. No forzar cierre ni borrar yt_from_start: el ID ya visto continuará en vivo tras un reinicio y puede quedar un corte. Preferir terminar la emisión actual antes de reemplazar la instancia si la prioridad es el archivo completo. Registrar remux, audio y duración.
