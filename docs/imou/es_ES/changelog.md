# Registro de cambios del plugin IMOU

>**IMPORTANTE**
>
>Si no hay información sobre la actualización, es que solo se refiere a una actualización de documentación, de traducción o de texto.

# 12/12/2026

- **1.4 — Añadido: preajustes PTZ**: en las cámaras motorizadas, «Ir al preajuste» (panel PTZ del mosaico y escenarios) y «Guardar la posición actual»; la lista se actualiza en la sincronización.
- **1.4 — Añadido: cámaras clásicas (no IoT)**: comandos de LED del aparato, detección de forma humana y seguimiento inteligente cuando la cámara los admite (ocultos por defecto; volver a lanzar la sincronización).
- **1.4 — Añadido: página de equipos**: nueva tarjeta «Documentación» que abre la documentación del plugin en una nueva pestaña.
- **1.4 — Corrección: documentación en línea**: las listas vuelven a mostrarse correctamente y la ficha del Market enlaza con el tema de presentación del foro.
- **1.3 — Añadido: anuncio de nuevas versiones**: cada instalación o actualización del plugin deja una línea en el centro de mensajes de Jeedom, con la versión instalada y enlaces a las novedades y a la documentación.
- **1.3 — Añadido: apoyo**: tarjeta «Invítame a un café» (PayPal) en la página de equipos, y capturas de pantalla en la documentación y en el Market.
- **1.3 — Evolución: seguridad**: lista de equipos: los nombres de las cámaras procedentes de la nube IMOU se muestran ahora sin riesgo de inyección de código.
- **1.2 — Añadido: nuevo mosaico de cámara**: en el dashboard, cada cámara se muestra en un mosaico ordenado (estado en línea y batería, imagen clicable para abrir el directo, botones de cámara, vigilancia y foco, sirena con confirmación, última alarma, mando PTZ), con una opción para volver a la visualización estándar.
- **1.2 — Añadido: mosaico de cámara en móvil**: en la aplicación móvil y la vista móvil de Jeedom, las cámaras se muestran con el mismo mosaico, a ancho completo y utilizable con el dedo (confirmación nativa de la sirena, directo a pantalla completa).
- **1.2 — Añadido: cámara desactivada**: cuando una cámara está en modo privado, el directo del mosaico muestra «Cámara desactivada» en lugar de reintentar sin fin y consumir cuota, se reanuda solo al reactivarla y ofrece un botón «Reintentar».
- **1.2 — Corrección: página de configuración**: en una instalación nueva, los ajustes (centro de datos, cuota, frecuencia de actualización, flujo en directo) muestran su valor por defecto en lugar de campos vacíos.
- **1.2 — Corrección: fiabilidad**: un paso de migración fallido ya no impide los siguientes, y un error inesperado en la administración (prueba de conexión, sincronización, miniatura) muestra un mensaje legible en lugar de fallar en silencio.
- **1.2 — Corrección: seguridad**: el archivo interno plugin_info/configuration.txt ya no se instala en la box, y una copia dejada por una versión anterior se elimina durante la actualización.
- **1.2 — Documentación: documentación completada**: mosaico de cámara en el dashboard y en móvil, mensajes mostrados, acciones que consumen cuota y nuevas entradas de solución de problemas.

# 10/12/2026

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
