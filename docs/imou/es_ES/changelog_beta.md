# Changelog plugin Imou - beta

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
