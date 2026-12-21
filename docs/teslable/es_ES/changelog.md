# Changelog plugin Tesla BLE

>**IMPORTANTE**
>
>Si no hay información sobre la actualización, es porque esta se refiere únicamente a una actualización de documentación, de traducción o de texto.

# 21/12/2026

- **0.69 — Añadido: más funciones con el proxy oficial**: con wimaha 2.4.0 o posterior, las consignas de temperatura, los maleteros, la programación de carga y la información de conducción funcionan sin el proxy del fork
- **0.69 — Corrección: añadir un vehículo**: añadir o guardar un vehículo ya no falla con el error «Unknown column 'positionsCommandes'»
- **0.69 — Añadido: acciones no disponibles señaladas**: la pestaña de comandos indica con una insignia las acciones que su proxy no admite y las que requieren una clave Owner
- **0.69 — Añadido: novedades y ayuda al alcance**: cada nueva versión se anuncia en el centro de mensajes de Jeedom, y la página de los equipos da acceso a la documentación y al apoyo al autor
- **0.69 — Corrección: seguridad**: el nombre de un vehículo que contenga código HTML ya no puede ejecutarse en la lista de vehículos, y los archivos de bloqueo del plugin están mejor protegidos
- **0.69 — Evolución: documentación más sencilla**: sigue un único recorrido de instalación, responde a las primeras preguntas, precisa las funciones disponibles según el proxy y recomienda una actualización cada 5 minutos
- **0.69 — Evolución: licencia**: el plugin se publica ahora bajo la licencia GPL v3 o posterior

# 15/12/2026

- **0.68 — Corrección: seguridad de la instalación**: el archivo plugin_info/configuration.txt, copia de trabajo de la página de configuración, ya no se distribuye y se elimina de las instalaciones existentes
- **0.68 — Evolución: versiones beta y estable**: cada versión estable (numerada X.Y) va precedida de versiones beta (X.Y.n), detalladas en un changelog beta aparte
