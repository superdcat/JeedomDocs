# Changelog plugin Stellantis Cars - beta

# 20/12/2026

- **1.1.18 — Corrección: estadísticas de uso**: el texto y la tabla se leen bien con el tema claro (usan los colores del tema).
- **1.1.17 — Corrección**: sin el control remoto activado (sin OTP), el botón de actualizar vuelve a leer los datos sin mensaje de error y la tarjeta ya no muestra los botones de mando; la documentación indica que los trayectos los detecta el plugin (los de la aplicación del fabricante no se importan).

# 19/12/2026

- **1.1.16 — Corrección: bloqueo**: el comando «Bloqueo» ahora se rellena; permanecía vacío porque no se reconocía el estado enviado por la API.

# 15/12/2026

- **1.1.14 — Evolución: apoyo**: el texto al pasar el ratón sobre la tarjeta «Invítame a un café» invita a indicar el nombre del plugin en la nota del pago de PayPal.
- **1.1.13 — Añadido: documentación**: una tarjeta «Documentación» en la parte superior de la página de equipos, entre «Configuración» e «Invítame a un café», abre la documentación del plugin en una nueva pestaña.

# 11/12/2026

- **1.1.12 — Evolución: apoyo**: el botón de PayPal pasa de la configuración del plugin a una tarjeta «Invítame a un café» en la parte superior de la página de equipos, junto a «Configuración».
- **1.1.11 — Corrección: mosaico del vehículo**: en Jeedom 4.4.7 y 4.4.8, cuando el mosaico no podía mostrarse, podía reaparecer la versión antigua del mosaico en lugar del widget estándar.
- **1.1.11 — Corrección: seguridad**: el nombre de los vehículos se muestra ahora de forma segura en la lista de equipos de la página del plugin.
- **1.1.11 — Añadido: actualizaciones**: tras cada instalación o actualización, un mensaje en el centro de mensajes indica la nueva versión con enlaces a las novedades, la documentación y el foro; la página de configuración también ofrece apoyar el plugin con PayPal.
- **1.1.10 — Añadido: batería**: nuevo comando «Estado de salud de la batería» (en %, con historial), mostrado en el mosaico, para los vehículos cuya API proporciona esta información (por ejemplo los híbridos enchufables Peugeot).
- **1.1.10 — Corrección: carga**: el tiempo de carga restante vuelve a 0 al terminar la carga, en lugar de conservar la última estimación (una batería cargada podía seguir mostrando varias horas restantes).
- **1.1.9 — Evolución: control remoto**: el demonio permanece en espera en reposo y solo se conecta al servidor de comandos al enviar un comando, en lugar de renovar su conexión cada 13 minutos; el primer comando tras un periodo de reposo puede tardar unos segundos más. <!-- UC95 -->
- **1.1.8 — Corrección: mapa**: los fondos de mapa proceden ahora de los servidores oficiales de OpenStreetMap; los de OpenStreetMap Francia ya no respondían y el mapa del mosaico quedaba gris o a medio cargar.
- **1.1.7 — Corrección**: sin capacidad introducida en el equipo, la energía y el coste de las cargas usan la capacidad proporcionada por el fabricante aumentada un 20 %, porque la API la subestima (36,7 kWh para un Corsa-e de 46,3 kWh útiles). <!-- UC24 -->
- **1.1.6 — Evolución**: en nivel debug, el registro anota ahora los datos brutos de la batería de tracción (capacidad, energía restante, estado de salud) en cada cambio, para comprobar la capacidad real de la batería.
- **1.1.5 — Corrección**: desenchufar tras una carga completa ya no escribe en el registro el falso mensaje «fin detectado sin sesión registrada»: la carga sí quedaba guardada en el diario de cargas. <!-- UC24 -->
- **1.1.4 — Evolución: versión mínima de Jeedom**: el plugin requiere ahora Jeedom 4.4.7 o posterior, necesaria para el demonio y el control remoto (entorno Python dedicado).
- **1.1.3 — Corrección: seguridad**: el archivo interno de configuración del plugin ya no se instala en Jeedom, y la actualización lo elimina de una instalación existente (la protección anterior no bastaba en todas las configuraciones del servidor web).

# 10/12/2026

- **1.1.2 — Evolución: limpieza**: el plugin ya no incluye la herramienta de renombrado heredada de la plantilla de plugin, inútil una vez instalado.
- **1.1.1 — Corrección: seguridad**: el archivo interno de configuración del plugin ya no se puede descargar desde la web sin haber iniciado sesión en Jeedom.

# 09/12/2026

- **Paso a estable 1.1**
- **1.0.17 — Evolución: panel «Mis vehículos»**: los botones de periodo y de agrupación están separados, los valores numéricos de las tablas Cargas y Trayectos se alinean bajo su encabezado; nuevas capturas de las cuatro pestañas en la documentación y en el Market.
- **1.0.16 — Evolución: panel «Mis vehículos»**: márgenes añadidos en todas las pestañas (barras de filtros, resúmenes, etiquetas Mínimo / Máximo / Variación de la pestaña Batería, botón de introducción del coste).
- **1.0.15 — Evolución: panel «Mis vehículos»**: una dirección corregida a mano en la base de datos (recuperación de cargas y trayectos tomados del historial) se muestra en las pestañas Cargas y Trayectos.
- **1.0.14 — Evolución: direcciones de las cargas y trayectos**: el registro del plugin (nivel debug) indica en cada pasada el número de direcciones encontradas y de lugares sin dirección.
- **1.0.13 — Corrección: mosaico del vehículo**: el campo de la hora de programación es más ancho para que los minutos sigan visibles.
- **1.0.12 — Evolución: panel «Mis vehículos»**: sin zona de domicilio definida, la dirección de las cargas y los trayectos ahora se busca siempre, domicilio incluido.
- **1.0.11 — Evolución: panel «Mis vehículos»**: la pestaña Batería muestra por defecto la curva de la batería de 12 V en lugar de la autonomía (haga clic en la leyenda para mostrar la autonomía).
- **1.0.11 — Añadido: panel «Mis vehículos»**: las pestañas Cargas y Trayectos muestran la dirección de los lugares (calle y ciudad, o solo ciudad), obtenida de OpenStreetMap; su domicilio nunca se envía y una opción de la configuración permite no enviar nada. Las direcciones de las cargas y trayectos pasados aparecen progresivamente.
- **1.0.11 — Evolución: mosaico del vehículo**: la batería de 12 V sube junto al tiempo restante; la línea Programación ocupa todo el ancho, con la hora y una simple casilla «Programar» (marcada: carga a la hora elegida, desmarcada: carga inmediata); se retira la línea Revisión próxima (el comando sigue disponible para los escenarios).
- **1.0.10 — Corrección: desactivación del plugin**: desactivar y volver a activar el plugin ya no exige un nuevo SMS; la activación del control remoto se conserva (se sigue borrando al desinstalar el plugin).
- **1.0.9 — Añadido: mosaico del vehículo**: la línea Programación permite elegir la hora de inicio de la carga y cambiar entre carga inmediata y programada; se retira la línea Modo privacidad (la posición sigue oculta en este modo).
- **1.0.8 — Corrección: mantenimiento**: el valor de revisión es realmente la distancia que queda por recorrer (comprobado circulando); el comando se llama ahora « Revisión en » y la alerta « Revisión próxima » vuelve a comparar esta distancia con el umbral.
- **1.0.7 — Documentación**: descripción de la nueva pestaña Trayectos (lista, totales, mapa, exportación CSV) y de sus límites: recorrido aproximado, consumo estimado, modo privado, domicilio oculto <!-- UC36 -->
- **1.0.7 — Añadido: panel «Mis vehículos»**: nueva pestaña Trayectos que lista sus trayectos (lugar de salida → lugar de llegada, distancia, duración, velocidad media, niveles y consumo estimado) con totales por día o por mes, un mapa del trayecto seleccionado con su recorrido aproximado y una exportación CSV; los trayectos anteriores se recuperan del historial <!-- UC36 -->
- **1.0.6 — Evolución: mosaico del vehículo**: la velocidad de carga (km de autonomía ganados por hora) se muestra en la sección Recarga durante una carga.
- **1.0.5 — Documentación**: descripción de las tarifas de carga (horas valle, fuera de casa), del cálculo de los costes y sus límites, de la corrección y el recálculo de los costes y del resumen de la pestaña Cargas. <!-- UC29 -->
- **1.0.5 — Añadido: coste de las cargas**: tarifa de horas valle con una o dos franjas horarias y tarifa fuera de casa en la configuración del vehículo; en la pestaña Cargas del panel « Mis vehículos », resumen de costes del periodo (total, en casa y fuera de casa, parte en horas valle, precio medio, coste por 100 km), introducción del coste real de una carga y recálculo de los costes estimados. Una carga fuera de casa ya no se estima mientras la tarifa fuera de casa esté vacía <!-- UC29 -->
- **1.0.4 — Evolución: mosaico del vehículo**: se retira la línea Alarma (la API solo indica que el servicio de alarma está activo, nunca si la alarma está armada) y el modo de carga (Normal o Rápida) se muestra en la sección Recarga.
- **1.0.3 — Documentación**: descripción de la nueva pestaña Cargas (filtros, agrupaciones y totales, cálculo de las estimaciones, exportación CSV). <!-- UC28 -->
- **1.0.3 — Añadido: panel « Mis vehículos »**: nueva pestaña Cargas que lista todas las cargas (en casa o fuera de casa, duración, niveles inicial y final, energía y coste estimados) con totales por año, mes o día y exportación CSV; las cargas anteriores se recuperan del historial y los periodos de carga se resaltan en el gráfico Batería. <!-- UC28 -->
- **1.0.2 — Documentación**: descripción de las pestañas del panel « Mis vehículos » y de la nueva pantalla Batería (periodos, gráfico, zoom, estadísticas). <!-- UC27 -->
- **1.0.2 — Añadido: panel « Mis vehículos »**: nueva pestaña Batería que traza el nivel de carga (o de combustible) y la autonomía en 24 horas, 7 días, 30 días, 1 año o fechas libres, con zoom, mínimo, máximo y variación, a partir del historial ya registrado por Jeedom. <!-- UC27 -->
- **1.0.1 — Corrección: panel « Mis vehículos »**: la leyenda del mapa vuelve a ser legible con el tema claro.
- **Evolución**: continuación de la reorganización interna del código del plugin, ahora organizado por funcionalidad, sin cambios de funcionamiento. <!-- UC94 -->
- **Corrección: mosaico del vehículo**: el estado de carga muestra «Sin cargar» en lugar de «Desconectado» cuando el coche está enchufado pero no carga (corte de corriente, deslastre).
- **Corrección: trayectos**: el último trayecto (distancia, duración, salida, llegada) se registra ahora en los vehículos que no transmiten su velocidad instantánea (p. ej. Opel Corsa eléctrico): la detección se basa entonces en el contacto. <!-- UC33 -->
- **Corrección: panel «Mis vehículos»**: nombre del vehículo legible en el tema oscuro; se elimina el aviso informativo sobre OpenStreetMap. <!-- UC32 -->
- **Corrección: órdenes a distancia**: cuando el vehículo rechaza una orden (rechazo «uin.response.ko», hasta ahora mostrado como «Sesión renovada, vuelva a intentarlo»), el plugin la reenvía automáticamente una vez, en menos de un minuto, como hace la herramienta de referencia. Si se rechaza de nuevo, el error se muestra claramente: «el vehículo no ha ejecutado la orden». <!-- UC18 -->
- **Corrección: market**: el enlace de «vídeo» de relleno ya no aparece en la ficha del plugin. <!-- UC82 -->
- **Evolución: ficha del vehículo**: el estado de conexión se muestra ahora con dos iconos, uno para la lectura de datos y otro para el control remoto, tachado mientras el control remoto no esté activado por SMS.
- **Evolución: ficha del vehículo**: el botón de despertar (despertar y actualizar los datos) está ahora a la derecha del título, idéntico al botón de actualización de otros plugins (tamaño, color, posición).
- **Corrección**: el botón de despertar actualiza primero los datos sin despertar el coche y solo lo despierta si esos datos tienen más de 5 minutos (10 minutos en marcha o en carga): se acabó despertar sin necesidad un vehículo en marcha.
- **Evolución: panel «Mis vehículos»**: un único mapa reúne todos sus vehículos, cada uno con su propio color, y su domicilio; una leyenda permite centrar el mapa en un vehículo, el mapa se ajusta automáticamente a todas las posiciones, hace zoom con la rueda del ratón y sigue los desplazamientos en directo. Una nueva casilla en las opciones del plugin permite no mostrar el domicilio en este panel. <!-- UC35 -->
- **Documentación**: descripción del mapa único del panel «Mis vehículos», de su leyenda y del origen de la posición del domicilio. <!-- UC35 -->
- **Corrección**: el mantenimiento muestra ahora « Próxima revisión » (el kilometraje del cuentakilómetros en el que toca la revisión) en lugar de « Distancia hasta la revisión », y la alerta « revisión próxima » se activa ahora según los kilómetros que realmente quedan por recorrer.
- **Evolución**: primera versión estable (1.0). Las novedades se publican ahora primero en la versión beta, con su propio registro de cambios, y se agrupan en la versión estable una vez validadas.

# 08/12/2026

- **Añadido**: nuevo botón « Exportar el diagnóstico » (Ajustes avanzados y solución de problemas): descarga un archivo de texto anonimizado, generado sin ninguna llamada a la API ni al vehículo, para revisarlo y adjuntarlo a una solicitud de ayuda. <!-- UC66 -->
- **Documentación: nueva sección « Pedir ayuda »**: poner los registros en modo debug, reproducir el problema y después exportar, revisar y adjuntar el diagnóstico. <!-- UC66 -->
- **Corrección: el mapa de posición vuelve a mostrarse**: el servicio de mapas que usaba ha desaparecido; ahora lo muestra un mapa interactivo de OpenStreetMap integrado en el plugin (widget, aplicación móvil y panel «Mis vehículos»), actualizado en directo. El número de bastidor (VIN) ya no aparece en claro en los registros de depuración.
- **Corrección**: el estado de carga (cargando, cable enchufado, tiempo restante, potencia, modo y hora de carga diferida) vuelve a mostrarse; el plugin leía estos datos en una ubicación que la API ya no utiliza.
- **Añadido: nuevo mosaico del vehículo en el dashboard**: indicador de batería o de combustible con autonomía, frase de estado, foto, minimapa de la última posición, botones redondos (carga, preacondicionamiento y bloqueo como conmutadores) y secciones Recarga, Climatización, Vehículo y Mantenimiento; la opción del equipo «Usar el widget estándar de Jeedom» restablece la visualización anterior. <!-- UC56 -->
- **Corrección**: los nombres de comando franceses «Nombre d’alertes actives», «État de l’alarme» y «Programmer l’heure de charge (HHMM)» recuperan su apóstrofo. <!-- UC56 -->
- **Documentación**: la documentación describe el nuevo mosaico del vehículo y sus opciones de visualización. <!-- UC56 -->
- **Añadido**: cuando el vehículo no confirma un comando remoto (despertar, carga, preacondicionamiento, bloqueo) en 5 minutos, « Dernier résultat commande » (último resultado de comando) muestra ahora « Sans confirmation du véhicule » (sin confirmación del vehículo) en lugar de quedarse en « Acceptée », la línea de la página Salud pasa a rojo y un mensaje de ayuda explica qué hacer; nunca se reenvía nada automáticamente. <!-- UC80 -->
- **Documentación**: nueva sección « Comando sin confirmación del vehículo » en la parte Supervisión. <!-- UC80 -->
- **Evolución**: el despertar automático ya no despierta el vehículo a horas fijas, sino solo cuando sus datos están desactualizados (umbral que crece hasta 6 h en reposo, 5 min durante una carga activa), y se suspende por debajo de un umbral ajustable de batería de 12 V (60 % por defecto). <!-- UC78 -->
- **Documentación**: nueva sección sobre el despertar automático adaptativo (umbrales, umbral de batería de 12 V, casos en los que no se intenta despertar). <!-- UC78 -->
- **Evolución**: reorganización interna del código del plugin, sin cambios de funcionamiento. <!-- UC91 -->
- **Corrección**: el mapa (widget, ficha del vehículo y panel «Mis vehículos») por fin se muestra: su script estaba bloqueado por la seguridad del servidor web de Jeedom.
- **Evolución**: en los logs Debug, cada consulta muestra los valores de carga devueltos por la API (estado, cable, tiempo restante, potencia, modo), para facilitar el diagnóstico.
- **Corrección**: los títulos y textos de las zonas plegables de la página del plugin vuelven a ser legibles con el tema claro.
- **Evolución: zona de casa**: si no se introducen coordenadas en el plugin, se usan las de Jeedom (Ajustes > Sistema > Configuración); una casilla permite prescindir de ellas.
- **Añadido**: la conexión a la cuenta ya no requiere la consola del navegador: tras iniciar sesión en el sitio de la marca, basta con copiar la dirección de la página «No se puede acceder a este sitio» y pegarla en el plugin; el método anterior sigue disponible mediante un enlace. <!-- UC68 -->
- **Documentación**: documentación de la conexión a la cuenta reescrita en torno a copiar la dirección que muestra el navegador, con el método de la consola como alternativa. <!-- UC68 -->
- **Corrección: despertar automático adaptativo**: durante una carga, el despertar se produce como máximo cada 30 min por defecto (en lugar de 5), para no despertar el vehículo decenas de veces por noche.
- **Evolución**: la distancia al domicilio se expresa ahora en kilómetros (un decimal); recuerde adaptar los escenarios que la comparaban con un valor en metros.
- **Corrección: conexión de la cuenta**: vuelta a la dirección de retorno de la aplicación (el método «localhost» está bloqueado por el sitio de conexión); la página de configuración resume cómo obtener la URL en la consola del navegador, con un enlace al procedimiento detallado.
- **Documentación**: descripción del plugin en el Market actualizada (control remoto, mosaico, panel, varias cuentas).
- **Documentación**: enlaces provisionales «foro» y «vídeo» eliminados de la ficha del plugin.
- **Documentación**: enlace al tema del foro de Jeedom añadido a la ficha del plugin.
- **Evolución: página de configuración**: los pasos de conexión y la obtención de la URL en la consola se reúnen en una sola lista, en la parte superior de la tarjeta de la cuenta.
- **Evolución: página de configuración**: el paso de inicio de sesión menciona ahora la página de consentimiento («Continuar») en lugar de una página de error.
- **Evolución: mosaico del vehículo**: ancho por defecto aumentado a 400 px en el dashboard, para mostrar más información sin desplazarse. Se conserva un ancho ajustado manualmente.
- **Documentación**: nueva nota de solución de problemas cuando el demonio no arranca porque su puerto (55009 por defecto) ya lo usa otro plugin.
- **Corrección: claxon y luces**: un rechazo del fabricante «servicio no disponible para este vehículo» se muestra ahora como tal, en lugar de «sesión renovada, vuelva a intentarlo» seguido de una renovación inútil del token.
- **Corrección: mosaico del vehículo**: el mensaje de error de un comando ya no muestra código HTML, solo la causa del error.
- **Corrección: carga**: la velocidad de carga vale 0 fuera de la carga (la API devolvía un valor durante los trayectos) y ya no se muestra «Programación 00:00» cuando no hay ninguna carga programada.
- **Añadido**: el plugin detecta qué funciones a distancia rechaza el fabricante para cada vehículo (claxon, luces, bloqueo, carga, preacondicionamiento) y quita sus botones; la página del equipo muestra su estado y permite descubrirlas o volver a mostrarlas todas. <!-- UC93 -->
- **Documentación: nueva sección «Funciones a distancia»**: aprendizaje automático, descubrimiento y nueva visualización de las funciones. <!-- UC93 -->
- **Corrección: comando sin confirmación**: una respuesta tardía del vehículo (éxito o error) retira el mensaje de ayuda, para mostrar un solo mensaje. <!-- UC80 -->

# 07/12/2026

- **Añadido**: tres nuevos comandos de información ocultos por vehículo (« État connexion compte » – estado de la conexión de la cuenta, « État pilotage à distance » – estado del control remoto, « Âge dernière synchronisation » – antigüedad de la última sincronización) permiten lanzar un escenario (correo, notificación…) cuando se pierde la conexión con la cuenta o el control remoto, o cuando los datos dejan de actualizarse; aparece una alerta en el centro de mensajes tras 3 h sin sincronización, y la página Salud muestra los mismos estados. <!-- UC79 -->
- **Evolución**: un comando de control remoto se rechaza ahora de inmediato, con un mensaje explícito, cuando el demonio MQTT está detenido, bloqueado o reconectándose (en lugar de enviarse al vacío), y un corte de red durante la renovación del token de control remoto ya no obliga a reactivar el control remoto. <!-- UC79 -->
- **Documentación: nueva sección de documentación sobre supervisión**: recibir un aviso cuando se pierde la conexión. <!-- UC79 -->
- **Corrección**: restaurar una copia de seguridad de autenticación ya no desconecta la cuenta (se conserva la sesión actual en lugar de sustituirla por la caducada de la copia); «Renovar el token remoto» indica ahora la causa real de un fallo (cuota, servidor OTP, dependencias) y ya no borra el dispositivo OTP, lo que obligaba a gastar un SMS de activación.
- **Corrección**: el token de control remoto se renueva solo sin SMS (como máximo 3 veces al día) cuando se revoca, y el dispositivo OTP ya no se desincroniza tras un fallo o una restauración de copia de seguridad
- **Añadido**: ya no es necesario extraer ni introducir el Client ID y el Client Secret: elija la marca y el país de su cuenta y conéctese; estos campos siguen disponibles, opcionales, en « Parámetros avanzados (opcional) », y se muestra un mensaje específico si el fabricante rechaza las credenciales. <!-- UC65 -->
- **Documentación: documentación de la configuración revisada**: la marca y el país bastan, las credenciales OAuth pasan a ser opcionales (extracción automática o manual como alternativa). <!-- UC65 -->
- **Corrección**: la conexión con la cuenta sobrevive ahora a los reinicios y cortes de corriente de la box y al vaciado de la caché de Jeedom, el token de control remoto ya no se pierde ante un error transitorio y se mantiene incluso con el demonio detenido, y los mensajes de reconexión ofrecen un enlace « Abrir la configuración del plugin ». <!-- UC64 -->
- **Documentación**: documentación sobre la conexión con la cuenta, el control remoto y la supervisión actualizada: sesión conservada tras reiniciar, mantenimiento del token con el demonio detenido, alerta solo si falla la renovación automática. <!-- UC64 -->
- **Añadido**: la información básica de un vehículo (puertas, preacondicionamiento, energía, posición, kilometraje) ya no se crea cuando la API nunca devuelve el dato correspondiente para ese vehículo, y un nuevo campo «Bloques de datos detectados» en la página del equipo muestra lo que la API ya ha devuelto; un dato que deja de devolverse nunca elimina un comando ni su historial. <!-- UC55 -->
- **Documentación**: nueva sección «¿Qué comandos se crean para mi vehículo?» que explica por qué la lista de comandos varía de un vehículo a otro y cómo leer el campo «Bloques de datos detectados». <!-- UC55 -->
- **Añadido**: la página de configuración se convierte en un asistente de tres pasos (Conexión, Vehículos, Comandos a distancia) con barra de progreso e indicadores de estado; los ajustes técnicos quedan plegados en «Parámetros avanzados y solución de problemas» y la dirección de retorno mostrada sigue la marca elegida. <!-- UC63 -->
- **Documentación**: la documentación de configuración describe el nuevo recorrido en tres pasos, la dirección de retorno de cada marca y cómo encontrarla en Firefox y Chrome/Edge. <!-- UC63 -->
- **Corrección**: la posición GPS vuelve a actualizarse (se lee en los datos del vehículo en lugar de una llamada aparte que fallaba), lo que también reduce el número de llamadas a la API; la cuota de 6 códigos OTP al día ya no se reinicia al vaciar la caché y su mensaje indica cuándo se libera; la clave API de Jeedom ya no aparece en el registro del demonio en modo depuración; el estado de bloqueo se reconoce sea cual sea el formato que devuelve la API
- **Evolución**: la página Estadísticas de uso muestra el detalle de llamadas por endpoint en una tabla
- **Añadido**: la página de configuración de cada vehículo muestra su imagen (foto del modelo o, si no, el distintivo de la marca) en la parte superior de la pestaña Dispositivo, como en la lista de vehículos. <!-- UC57 -->
- **Documentación**: la documentación explica el origen de la imagen del vehículo (modelo o marca), su actualización y la versión de Jeedom requerida. <!-- UC57 -->

# 05/12/2026

- **Panel «Mis vehículos» — corrección de visualización**: el título de cada tarjeta mostraba código
  HTML en bruto (`<span class="label" …>`) en lugar del nombre del vehículo. Ahora muestra el nombre del
  objeto Jeedom al que está asociado, seguido del nombre del vehículo.

# 22/09/2026

- **Cambio de nombre del plugin**: «Stellantis» pasa a ser **«Stellantis Cars»**, y su identificador
  técnico `stellantis` pasa a ser `stellantiscars`.
  ⚠️ **Cambio incompatible**: Jeedom lo considera un plugin **distinto** (nueva carpeta, nueva
  configuración, nuevos dispositivos). La instalación antigua debe eliminarse y el plugin debe
  reconfigurarse.
- **Migración facilitada**: un archivo de copia de seguridad de la configuración de autenticación
  exportado con el nombre antiguo se **acepta ahora al restaurar**. Recupera sus credenciales, su
  activación OTP y sus tokens **sin consumir otro SMS** (el cupo de 20 activaciones por cuenta es
  definitivo). Recuerde exportar su configuración **antes** de eliminar la instalación antigua.
- Enlaces de documentación y de changelog actualizados; las versiones estable y beta apuntan ahora a la
  misma documentación.

# 21/09/2026

- **Tiempo de carga restante legible**: nueva información «Tiempo restante» que muestra «5 h 55» o
  «45 min», junto a la duración en minutos ya existente (solo vehículos recargables).
- **Batería de 12 V — corrección de unidad**: el valor se expone en **%** y ya no en `V`. El campo que
  devuelve la API es un **porcentaje de carga**, no una tensión.
  ⚠️ Un escenario que comparaba este valor con un umbral expresado en voltios (por ejemplo `< 12`) ya
  comparaba un porcentaje: debe revisarse. El historial existente simplemente se reetiqueta, no se
  pierde nada. Puede ser necesario actualizar la página (F5) para ver la nueva unidad.
- **Alarma y temperatura exterior**: dos nuevas informaciones, «Temperatura exterior» (°C, historizada)
  y «Alarma» (estado del antirrobo del vehículo, cuando el vehículo lo notifica).
- Publicación automática de la documentación en el sitio de documentación.

# 21/07/2026

- **Copia de seguridad y restauración de la configuración de autenticación**: un nuevo bloque de la
  página de configuración permite exportar a un **archivo cifrado** (AES-256-GCM, protegido por una
  frase secreta de al menos 12 caracteres) las credenciales OAuth de cada cuenta, la activación OTP, el
  número de cliente y los parámetros del broker, y luego restaurarlos en una instalación nueva **sin
  volver a consumir SMS de activación**. Un archivo dañado, falsificado o abierto con una frase secreta
  incorrecta se rechaza **sin ninguna escritura**.
- Correcciones: resolución del número de cliente (CID) para el control remoto, estadísticas de llamadas,
  visualización del nombre de la marca, guardado de las casillas del formulario del vehículo.

# 20/07/2026

- Corrección de la autenticación OAuth2.

# 18/07/2026

- **Internacionalización completa**: plugin totalmente traducido al **inglés, alemán y español**
  (interfaz, mensajes, página Salud), descripción del plugin proporcionada en los 4 idiomas.

# 17/07/2026

- **Estadísticas de uso de la API**: nueva página «Estadísticas de uso» (botón en la página del plugin)
  y una línea específica en la página Salud — número de llamadas REST del día, total de 7 días, detalle
  por punto de acceso y desglose por cuenta. Se registra una alerta en caso de desviación anormal.
- **Sincronización selectiva por vehículo**: nueva casilla «Incluir en la actualización automática»
  (marcada por defecto). Un vehículo desmarcado sigue visible con sus últimos valores, pero ya no se
  consulta automáticamente. Un vehículo que desaparece de la cuenta se **desactiva** (nunca se elimina)
  y se **reactiva automáticamente** si reaparece; una desactivación manual siempre se respeta.
- **Documentación de usuario completada**: advertencia sobre la API no oficial, procedimiento de
  activación del control remoto (OTP), cuentas secundarias, límites y buenas prácticas.
- **Pruebas funcionales de aceptación**: lista de comprobación de validación manual que cubre todas las
  funciones.
- Corrección del icono del plugin.

# 16/07/2026

- **Modo «privacy» del vehículo**: cuando se corta el uso compartido de datos en el coche, el plugin lo
  detecta, lo explica con un mensaje específico (no es una avería), expone una información «Modo
  privacy» utilizable en escenarios y **reduce su cadencia de consulta** a unos 30 minutos para ahorrar
  cupo de llamadas — sin dejar de detectar la salida del modo.
- **Alertas de renovación del token**: una sesión caducada o revocada genera ahora un mensaje Jeedom
  explícito (además del banner y de la página Salud), sin bucle de llamadas.
- **Protección de la batería de 12 V — despertar automático adaptativo** (opción, desactivada por
  defecto): el plugin puede despertar el vehículo a una cadencia **adaptada a su estado** (en marcha:
  nunca; en carga: 5 min por defecto; en reposo: 60 min por defecto), respetando estrictamente las
  salvaguardas antibloqueo existentes. ⚠️ Función que debe activarse con conocimiento de causa (riesgo de
  descarga de la batería de 12 V); solo está disponible en la cuenta principal.

# 15/07/2026

- **Multimarca y multicuenta (solo lectura)**: se pueden asociar hasta **3 cuentas** a la misma
  instalación, cada una con su marca. La **cuenta principal** conserva el control remoto; las cuentas
  secundarias son de **solo lectura**. Un bloqueo o un fallo de autenticación en una cuenta ya no afecta
  a las demás.
- **Página Salud completada**: enlace a la documentación, estado del demonio y último resultado de
  comando por vehículo.
- **Protección antibloqueo reforzada**: ya no se consulta a todos los vehículos en el mismo minuto
  (reparto automático), y cualquier bloqueo temporal de la cuenta (HTTP 429) genera ahora una **alerta
  visible**.
- **Imagen del vehículo**: cada dispositivo recibe una miniatura — la foto del modelo cuando la API la
  proporciona, o si no la insignia de la marca. Una imagen establecida manualmente nunca se sobrescribe.

# 14/07/2026

- **Identidad del vehículo**: la etiqueta del vehículo (el apodo definido en la aplicación móvil) se
  muestra en la configuración y se expone como información.
- **Alertas del vehículo**: nueva información «Número de alertas» (historizada, ideal como disparador de
  escenario) y **una información por tipo de alerta encontrado** (AdBlue, líquido limpiaparabrisas,
  testigos, revisión…), creadas automáticamente sobre la marcha.
- **Aperturas detalladas**: estado de cada apertura (puertas delanteras/traseras, maletero, luneta,
  techo solar, capó) y un agregado «Una apertura está abierta» utilizable en escenarios.

# 13/07/2026

- **Alerta de presión de los neumáticos**: nueva información «Alerta de neumáticos». ⚠️ La API para el
  gran público **no proporciona ningún valor numérico de presión** (ni en bar, ni por rueda): solo hay
  disponible un estado de alerta.

# 12/07/2026

- **Kilometraje y mantenimiento**: distancia y plazo hasta la próxima revisión, además de una
  información «Revisión próxima» utilizable en escenarios, con **umbrales de alerta ajustables por
  vehículo** (1000 km / 30 días por defecto). Función disponible según el plan del vehículo.
- **Zona de casa (geofencing)**: una única zona de casa (latitud, longitud, radio) se configura en la
  configuración del plugin y produce, por vehículo, las informaciones «En casa» (disparador de
  escenario) y «Distancia a casa». Las coordenadas de casa se **almacenan cifradas**.
- **Historial de trayectos**: los trayectos se reconstruyen localmente (salida, llegada, distancia,
  duración, posiciones), ya que los puntos de acceso «trayectos» de la API dejaron de ser accesibles.
- **Panel de mapa «Mis vehículos»**: nueva página en el menú de inicio que muestra la posición de cada
  vehículo en un mapa, además de un **widget de mapa** en el panel de control. Las coordenadas, la
  actualidad del dato y un enlace a OpenStreetMap siguen mostrándose aunque la tesela no esté
  disponible.

# 11/07/2026

- **Posición GPS detallada**: latitud, longitud, rumbo, calidad de la señal y marca de tiempo propia de
  la posición, además de la posición «lat,lon».
- **Seguimiento y estadísticas de carga**: al final de cada sesión de carga, energía estimada (kWh),
  duración y coste estimado. Se han añadido dos ajustes por vehículo: **capacidad de la batería** (kWh)
  y **precio del kWh** (€).
- **Combustible y vehículos híbridos**: la autonomía ahora está **separada por energía** — «Autonomía
  eléctrica», «Autonomía de combustible» y «Autonomía total» (híbridos).
  ⚠️ En un vehículo **de combustión** ya descubierto, la antigua información «Autonomía» se oculta en
  favor de «Autonomía de combustible» (no se elimina ningún dato).
- **Programación de la carga**: nuevo comando para fijar la hora de carga diferida (introducida en
  formato `HHMM`, por ejemplo `2030`). ⚠️ Programar una hora **interrumpe una carga inmediata en
  curso**. No se ofrece el ajuste de un umbral de carga en %: la API para el gran público no lo permite.
- **Detalle de batería y carga**: velocidad de carga (km/h), tiempo restante, modo de carga, próxima hora
  de carga programada y batería de 12 V.
- **Resiliencia de la conexión del demonio MQTT**: reconexión con espera progresiva, detención de los
  intentos tras 5 fallos de autenticación consecutivos (el demonio sigue activo y se rearma solo) e
  información del estado de conexión en la página Salud.

# 10/07/2026

- **Retorno de estado de los comandos remotos**: cada comando enviado produce un resultado legible
  («Aceptado», «Correcto», «Vehículo en reposo», «Fallo»…) en una información «Último resultado de
  comando», visible también en la página Salud. Un fallo nunca pasa en silencio.
- **Claxon y luces**: dos nuevos comandos para encontrar su vehículo.

# 09/07/2026

- **Activación del control remoto (OTP)**: procedimiento en dos pasos desde la página de configuración
  (envío de un SMS y luego introducción del código recibido y del código PIN de la aplicación móvil),
  con salvaguardas sobre los cupos estrictos impuestos por el fabricante (6 códigos cada 24 h, 20
  activaciones por SMS por cuenta de por vida). El token remoto se renueva después **sin nuevo SMS**.
- **Despertar / actualización bajo demanda**: comando «Despertar», estrictamente limitado para preservar
  la batería de 12 V (5 minutos como mínimo entre dos despertares de un mismo vehículo, límite global por
  cuenta). La información se actualiza en cuanto se confirma el comando.
- **Carga**: comandos «Iniciar la carga» y «Detener la carga» (vehículos recargables).
- **Preacondicionamiento climático**: comandos «Activar» y «Desactivar» (todos los vehículos, incluidos
  los de combustión — calefacción del habitáculo).
- **Bloqueo / desbloqueo de las puertas**: el **desbloqueo pide confirmación** antes de ejecutarse, para
  evitar cualquier manipulación accidental.

# 08/07/2026

- **Demonio MQTT**: base de comunicación en tiempo real con el fabricante, necesaria para el control
  remoto (dependencia Python `paho-mqtt`).
- **Extracción automática de las credenciales**: un botón de la página de configuración recupera
  automáticamente el `Client ID` y el `Client Secret` desde la aplicación móvil de su marca — ya no hace
  falta ninguna herramienta externa. La extracción manual sigue siendo posible como alternativa.
- **Robustez**: espera antibloqueo al superar el cupo (HTTP 429), reintento acotado del token, modo
  degradado explícito cuando la autenticación falla.
- **Estado de conexión y actualidad de los datos**: banner de estado en la página del plugin, página
  Salud específica e indicador del modo privacy por vehículo.
- Icono del plugin.

# 07/07/2026

- **Actualización periódica**: consulta automática cada 5 minutos por defecto, con una cadencia
  personalizable por vehículo.
- **Telemetría**: batería/SOC, estado y situación de la carga, autonomía, nivel de combustible, posición
  GPS, kilometraje, estado de las puertas y del bloqueo.
- **Creación automática de los dispositivos**: un dispositivo Jeedom por cada vehículo de la cuenta, con
  sincronización.

# 06/07/2026

- **Descubrimiento de los vehículos** de la cuenta.
- **Prueba de conexión** desde la página de configuración.
- **Autenticación OAuth2** (Authorization Code + PKCE) y gestión automática del token de acceso.
- **Cliente HTTP** hacia la API para el gran público.
- **Configuración del plugin**: marca, credenciales, país.

# 25/06/2026

- Inicialización del plugin.
