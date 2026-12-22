# Changelog plugin Imou - beta

# 22/12/2026

- **1.4.2 — Evolución: la tarjeta «Invítame a un café» abre una ventana de apoyo**: unas palabras sobre el plugin, el nombre del plugin para copiar en la nota del pago y el enlace a PayPal.

# 15/12/2026

- **1.4.1 — Evolución**: la descripción emergente de la tarjeta «Invítame a un café» invita a indicar el nombre del plugin en la nota del pago de PayPal.

# 12/12/2026

- **Paso a estable 1.4**
- **1.3.5 — Añadido**: tarjeta «Documentación» en la parte superior de la página de equipos, junto a «Configuración»: abre la documentación del plugin en una nueva pestaña.
- **1.3.4 — Documentación**: ejemplo de escenario (cámara encendida, detección humana activada, orientación hacia un preajuste), consumo de cuota de los preajustes y de los ajustes de LED, detección humana y seguimiento inteligente, lugar de estos comandos en el mosaico y nuevas entradas de resolución de problemas <!-- UC599 -->
- **1.3.3 — Documentación**: preajustes PTZ descritos en la lista de comandos disponibles, el mosaico de la cámara, la resolución de problemas y las limitaciones conocidas <!-- UC502 -->
- **1.3.3 — Añadido**: las cámaras motorizadas que admiten preajustes ofrecen ahora el comando «Aller au préréglage» (ir al preajuste), disponible en el panel PTZ del mosaico y en escenarios, y el comando «Enregistrer la position actuelle» (guardar la posición actual); la lista de preajustes se actualiza en la sincronización (volver a lanzar la sincronización tras la actualización) <!-- UC502 -->
- **1.3.2 — Documentación**: ajustes de LED, detección de forma humana y seguimiento inteligente de las cámaras clásicas descritos en la lista de comandos disponibles <!-- UC501 -->
- **1.3.2 — Añadido**: las cámaras clásicas (no IoT) ofrecen ahora los comandos de LED del dispositivo, detección de forma humana y seguimiento inteligente cuando los admiten (ocultos y no consultados por defecto; vuelva a ejecutar la sincronización tras la actualización) <!-- UC501 -->
- **1.3.1 — Documentación**: corregida la visualización de las listas en el sitio (mosaico de cámara, configuración del plugin); enlace al tema de presentación del foro añadido a la ficha del Market.
- **Paso a estable 1.3**
- **1.2.1 — Documentación**: capturas de pantalla añadidas a la documentación y a la ficha del Market: panel «muro de cámaras», mosaico, lista de equipos y configuración del plugin
- **1.2.1 — Añadido**: cada nueva versión se anuncia en el centro de mensajes de Jeedom, en una línea: versión instalada, enlaces a las novedades y a la documentación; tarjeta «Invítame a un café» (PayPal) en la página de equipos; nombres de las cámaras escapados de forma segura en la lista de equipos
- **Paso a estable 1.2**
- **1.1.13 — Documentación**: documentación del directo cuando la cámara está desactivada (modo privado): visualización, reanudación automática y botón «Reintentar». <!-- UC103 -->
- **1.1.13 — Añadido**: cuando una cámara está desactivada (modo privado), el directo del mosaico muestra «Cámara desactivada» en lugar de reintentar sin fin (y consumir cuota), se reanuda solo en cuanto se reactiva la cámara y ofrece un botón «Reintentar». <!-- UC103 -->

# 11/12/2026

- **1.1.12 — Documentación: etiquetas actualizadas**: el botón «Sincronizar las cámaras IMOU» y el mensaje de reloj desincronizado se citan tal como se muestran <!-- UC399 -->
- **1.1.11 — Documentación: solución de problemas**: qué hacer cuando la administración muestra «Error inesperado» <!-- UC305 -->
- **1.1.11 — Corrección**: un error inesperado durante la prueba de conexión, la sincronización o la obtención de una miniatura muestra ahora un mensaje legible en lugar de fallar sin aviso, y deja una línea en el log del plugin <!-- UC305 -->
- **1.1.10 — Evolución: código principal del plugin repartido por áreas**: la clase de las cámaras se divide en varios archivos más cortos, sin cambios en pantalla <!-- UC304 -->
- **1.1.9 — Evolución: código de acceso a la API IMOU reorganizado**: la gestión de las llamadas y de los errores está ahora en sus propios archivos, sin cambios en pantalla. <!-- UC303 -->
- **1.1.8 — Evolución: archivos de ejemplo sin uso eliminados**: un widget de ejemplo sin función ya no se ofrece al elegir el widget de un comando; ningún otro cambio en pantalla. <!-- UC302 -->
- **1.1.7 — Evolución: archivos de traducción depurados**: se han eliminado dos traducciones que ya no se usaban, sin cambios en pantalla. <!-- UC301 -->
- **1.1.6 — Documentación: documentación del mosaico de cámara completada**: mensajes que muestra el mosaico, acciones que consumen cuota y nuevas entradas de solución de problemas. <!-- UC199 -->
- **1.1.5 — Documentación: documentación del mosaico de cámara en móvil**: visualización, confirmación de la sirena, directo a pantalla completa y gesto Atrás. <!-- UC102 -->
- **1.1.5 — Añadido**: en la aplicación móvil y la vista móvil de Jeedom, las cámaras se muestran ahora con el mismo mosaico que en el dashboard, a ancho completo y fácil de usar con el dedo (botones más grandes, confirmación nativa de la sirena, directo a pantalla completa). <!-- UC102 -->
- **1.1.4 — Documentación: documentación del mosaico de cámara del dashboard**: contenido, directo al hacer clic, conmutadores, opción para volver al widget estándar y limitaciones. <!-- UC101 -->
- **1.1.4 — Añadido**: en el dashboard, cada cámara se muestra ahora en un mosaico ordenado: estado en línea y batería, imagen en la que se puede hacer clic para abrir el directo, botones redondos de cámara, vigilancia y foco, sirena con confirmación, última alarma como fecha legible, panel PTZ y botón Actualizar; una opción por equipo permite volver a la visualización estándar de Jeedom. <!-- UC101 -->

# 10/12/2026

- **1.1.3 — Corrección: seguridad**: el archivo interno plugin_info/configuration.txt ya no se instala en la box, y la copia dejada por una versión anterior se elimina al actualizar (era legible sin autenticación).
- **1.1.2 — Corrección: actualización del plugin**: un paso de migración fallido ahora se registra y ya no impide los siguientes.
- **1.1.1 — Corrección: página de configuración**: en una instalación nueva, los ajustes (centro de datos, cuota, frecuencia de actualización, flujo en directo) muestran su valor por defecto en lugar de campos vacíos.
- **Paso a estable 1.1**
- **1.1 — Evolución: crédito de la cuenta IMOU agotado**: el error OP1013 se reconoce; el plugin pausa sus
  llamadas automáticas (un único aviso), comprueba cada hora y se reanuda solo una vez recargada la cuenta.
- **1.1 — Evolución: regulación de la actualización**: la frecuencia tiene en cuenta el coste real medido
  de cada cámara y reserva las lecturas horarias (tarjeta SD, nube) en el presupuesto mensual; cuota de
  datos por defecto reducida a 2 GB (tarifa oficial IMOU).
- **1.1 — Corrección: página Salud**: las cámaras desactivadas ya no se tienen en cuenta (una cámara
  desactivada fuera de línea ya no pone el plugin en error).
- **1.1 — Evolución: logs de alarmas**: el mensaje «más de 30 mensajes en la ventana» de la consulta de
  alarmas pasa al nivel debug (normal cuando el intervalo es largo; no se pierde ninguna alarma).

# 01/07/2026

- **1.0 — Añadido: primera versión completa**, por dominio funcional:
  - **Base**: configuración (appId/appSecret/datacenter cifrados), prueba de conexión, descubrimiento y
    sincronización de cámaras (personalizaciones conservadas, sincronización selectiva por comando).
  - **Control**: encendido/apagado, vigilancia (detección de movimiento), foco/luz, sirena (a través del
    modelo IoT «Things»), PTZ (almohadilla direccional + zoom), visión nocturna, ajustes de imagen
    (volteo, WDR, OSD, LED).
  - **Video e imágenes**: transmisión en vivo (imágenes del directo), visualización a pantalla completa, página «panel de cámaras»,
    miniatura de cámara (fuente a elegir).
  - **Alarmas y detección**: último evento (movimiento/persona), sensibilidad de detección, planes de
    armado (preajustes), detección humana/IA.
  - **Gestión de dispositivos**: visualización del código de modelo (solo código técnico), reinicio, seguimiento de
    batería y activación de dispositivos en reposo.
  - **Control de acceso**: timbre de video, apertura de puerta (hardware compatible).
  - **Almacenamiento**: estado de la tarjeta SD (presencia, uso, capacidad) + formateo; estado del abono
    cloud (solo lectura, desactivado por defecto — activar si tiene un abono cloud IMOU).
  - **Supervisión y robustez**: estado en línea / salud, gestión de errores y reintentos,
    estadísticas y cuota de llamadas con alerta, regulación automática de la frecuencia de actualización,
    estimación del consumo de datos de la transmisión en vivo.

# 15/06/2026

- **0.1 — Versión inicial** (en desarrollo).
