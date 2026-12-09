# Changelog — Stellantis Cars

> **IMPORTANTE**
>
> Si no hay información sobre una actualización, es porque esta se refiere únicamente a documentación,
> traducción o texto.

> ⚠️ El plugin está en **desarrollo activo** y se basa en una **API no oficial** (la de las aplicaciones
> móviles MyPeugeot / MyCitroën / MyDS / MyOpel / MyVauxhall). Consulte la advertencia al principio de
> la documentación antes de usarlo.

# 09/12/2026

- **1.1 — Añadido: panel «Mis vehículos»**: tres pestañas nuevas, Batería (curvas del nivel y de la batería de 12 V), Cargas (registro de cargas con energía y coste) y Trayectos (registro de trayectos con mapa y exportación CSV).
- **1.1 — Añadido: coste de las cargas**: tarifa de horas valle y tarifa fuera de casa, resumen de costes del periodo, introducción del coste real y recálculo de los costes estimados.
- **1.1 — Añadido: direcciones**: las cargas y los trayectos muestran la calle y la ciudad, obtenidas de OpenStreetMap; una opción de la configuración permite no enviar nada.
- **1.1 — Añadido: mosaico del vehículo**: programación de la hora de carga con una casilla «Programar», modo y velocidad de carga durante una carga, batería de 12 V más arriba; se retiran las líneas Alarma, Modo privacidad y Revisión próxima.
- **1.1 — Corrección: mantenimiento**: el comando «Revisión en» indica la distancia que queda antes de la revisión y la alerta «Revisión próxima» la compara con el umbral.
- **1.1 — Corrección: desactivación del plugin**: volver a activarlo ya no exige un nuevo SMS, la activación del control remoto se conserva.
- **1.1 — Corrección: panel «Mis vehículos»**: leyenda del mapa legible en el tema claro, márgenes y alineación de las tablas revisados.
- **1.0 — Añadido: primera versión estable**: el plugin conecta a Jeedom los vehículos Stellantis (Peugeot, Citroën, DS, Opel, Vauxhall) con la cuenta de la aplicación móvil de la marca, hasta tres cuentas.
- **1.0 — Añadido: telemetría actualizada automáticamente**: batería y carga, autonomía, combustible, kilometraje, posición GPS, aperturas y bloqueo, batería de 12 V, temperatura exterior, neumáticos, alertas y próxima revisión.
- **1.0 — Añadido: control a distancia tras una activación por SMS**: despertar, iniciar, detener y programar la carga, preacondicionamiento, bloqueo, claxon y luces (según las funciones que el fabricante habilite para el vehículo), con el resultado de cada comando.
- **1.0 — Añadido**: seguimiento de la última carga (energía, duración y coste estimados) y del último trayecto, presencia en el domicilio y despertar automático adaptativo que protege la batería de 12 V.
- **1.0 — Añadido**: mosaico propio en el dashboard (foto, indicador, botones, minimapa) y panel « Mis vehículos » con un mapa de todos los vehículos y del domicilio.
- **1.0 — Añadido**: protecciones contra el bloqueo de la cuenta (ritmo de actualización, cuotas de despertares y comandos), modo privacidad, página Salud, copia y restauración de la autenticación, exportación de diagnóstico anonimizada.
- **1.0 — Añadido**: interfaz y documentación en francés, inglés, alemán y español; las novedades llegan primero a la versión beta, con su propio registro de cambios.
