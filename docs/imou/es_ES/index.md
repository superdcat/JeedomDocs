# Plugin IMOU

El plugin **IMOU** controla sus cámaras IMOU desde Jeedom a través de la **IMOU Open API** (nube), **en PHP nativo**
(sin demonio, sin Python). Según las capacidades de cada cámara: encendido/apagado, vigilancia, PTZ,
foco/sirena, visión nocturna, ajustes de imagen, transmisión en vivo, miniatura, reinicio, batería, timbre
& apertura de puerta, notificación de alarmas, estado de la tarjeta SD y del abono cloud, supervisión.

> La API de IMOU no ofrece notificaciones en tiempo real: el estado de las cámaras se actualiza mediante
> **consulta periódica** (polling). Un cambio realizado desde la aplicación IMOU puede tardar
> algunos minutos en aparecer en Jeedom.

## Requisitos previos

- Una **cuenta de desarrollador IMOU** en [open.imoulife.com](https://open.imoulife.com).
- Una aplicación creada en la consola de desarrollador, que proporciona un **`appId`** y un **`appSecret`**, con
  el modo de integración **`accessType = PaaS`** (necesario para controlar los dispositivos).
- Sus cámaras ya asociadas a esta cuenta mediante la aplicación **IMOU Life**.
- **`ffmpeg`**: instalado **automáticamente** por Jeedom al activar el plugin (pestaña «Dependencias»).
  Se utiliza para extraer imágenes de la transmisión en vivo. En una instalación Docker, verifique que `ffmpeg`
  esté disponible en la imagen.

> ℹ️ **Número de dispositivos controlables (plan gratuito).** En teoría, la cuenta de desarrollador IMOU
> gratuita está limitada a **~5 dispositivos**: por encima de eso, los comandos *deberían* fallar con un
> **error de licencia** devuelto por IMOU (esto no es una limitación del plugin). **En la práctica, IMOU
> parece permitir controlar más cámaras** en el plan gratuito — en nuestras pruebas, todo funciona con
> normalidad más allá de 5. Este comportamiento depende de IMOU y puede cambiar sin previo aviso: si un
> comando acaba devolviendo un error de licencia, es este límite el que se aplica, y entonces se requiere un
> plan IMOU adecuado. En cualquier caso, las cámaras se descubren y se muestran; solo sus comandos se verían
> afectados.

## Configuración del plugin

![Configuración del plugin IMOU: credenciales, cuota y consumo de llamadas](images/imou_screenshot4.png)

1. Active el plugin (Plugins → Gestión de plugins → IMOU) y deje que Jeedom instale las dependencias.
2. En la configuración del plugin, introduzca:
    - **App ID**: el identificador de su aplicación IMOU;
    - **App Secret**: el secreto asociado (**almacenado cifrado**, nunca mostrado en texto claro);
    - **Datacenter**: la región de su cuenta (Europa por defecto).
3. Haga clic en **Probar la conexión** para validar sus credenciales.

### Ajustes avanzados (opcionales)

- **Cuota de llamadas API**: `quotaMensuel` (límite mensual de llamadas a la API, ~30 000 en el plan gratuito),
  umbral de alerta. La cuota se reinicia **el día 1 de cada mes**. El plugin **cuenta sus llamadas** y le
  avisa al acercarse al límite.
- **Regulación automática de la frecuencia**: límites `refreshIntervalMin`/`refreshIntervalMax`. El plugin
  ajusta automáticamente la frecuencia de actualización para mantenerse dentro del presupuesto mensual de llamadas.
- **Transmisiones en directo simultáneas**: `liveMaxConcurrent` (número de transmisiones en vivo mostradas simultáneamente).
- **Estimación del consumo de datos**: `dataQuotaGo` / `dataBitrateKbps` (véase «Cuota y supervisión»).

## Añadir cámaras

![Lista de equipos IMOU tras la sincronización](images/imou_screenshot3.png)

- Haga clic en **Sincronizar las cámaras IMOU**: el plugin recupera las cámaras de la cuenta y crea **un equipo por
  cámara** (uno por canal para los dispositivos multicanal).
- Renombre y organice los equipos en sus objetos como de costumbre: **sus personalizaciones se
  conservan** en las sincronizaciones posteriores.
- **Sincronización selectiva**: cada comando de estado puede excluirse de la actualización automática
  (casilla «Excluir de la actualización automática»), para ahorrar llamadas en lo que no necesita.

> 💡 **Los comandos dependen de las capacidades de la cámara.** El plugin solo crea los comandos
> realmente admitidos por cada modelo. Si un comando (PTZ, sirena, visión nocturna, tarjeta SD…)
> **no aparece**, es que su cámara no declara esa capacidad — es **normal**, no un error.

## Comandos disponibles (según la cámara)

- **Encender / Apagar** la cámara.
- **Vigilancia** (detección de movimiento): activar / desactivar.
- **Foco / luz** y **sirena** (en modelos compatibles, a través del modelo IoT «Things»).
- **PTZ**: almohadilla direccional (arriba/abajo/izquierda/derecha) y zoom en cámaras motorizadas.
- **Preajustes PTZ** (cámaras motorizadas que declaran esta capacidad): **«Ir al preajuste»** (lista de opciones: **visible por defecto**: orienta la cámara a la posición elegida, utilizable en un escenario; una orden = una llamada descontada de la cuota) y **«Guardar la posición actual»** (comando de mensaje, **oculto por defecto**: introduzca el nombre del preajuste). El nombre tiene de **1 a 32** letras, cifras, espacios o los signos `( ) + - . , ' _`; un nombre ya usado se rechaza. También puede crear sus preajustes en la aplicación IMOU. La lista se vuelve a leer **en la sincronización** y **tras un guardado desde Jeedom**, nunca durante las actualizaciones (sin cuota consumida de forma rutinaria); mientras no exista ningún preajuste, la lista muestra «Ningún preajuste». Tras actualizar el plugin, vuelva a lanzar **Sincronizar las cámaras IMOU** para ver estos comandos.
- **Visión nocturna**: modo (automático / infrarrojo / color según el modelo).
- **Ajustes de imagen**: volteo, WDR, superposición de fecha/hora (OSD)… (el indicador LED tiene su propia entrada más abajo).
- **LED, detección humana y seguimiento inteligente** (cámaras clásicas **y** IoT «Things», solo si la cámara declara la capacidad): **«Encender / Apagar el LED del dispositivo»** y su estado **«LED del dispositivo (estado)»**, **«Activar / Desactivar la detección de silueta humana»** y **«Detección de silueta humana (estado)»**, **«Activar / Desactivar el seguimiento inteligente»** y **«Seguimiento inteligente (estado)»** (cámaras motorizadas). Las etiquetas son las mismas en las dos familias de cámaras.
    - **Visibilidad por defecto**: todos estos comandos (acciones y estados) se crean **ocultos**, y los estados están **excluidos de la actualización automática**. Para usarlos, abra la pestaña **Comandos** del equipo y marque «Mostrar»; para seguir un estado, hágalo visible **y** desmarque «Excluir de la actualización automática». Las acciones funcionan en un escenario aunque estén ocultas.
    - **Lugar en el mosaico**: estos comandos no tienen un botón dedicado en el mosaico. Una vez visibles, las acciones aparecen en **«Otros comandos»** y los estados en **«Otra información»**.
    - **Cuota**: una orden enviada = una llamada; cada **estado seguido** (visible y no excluido) cuesta **una llamada por ciclo** de actualización; un estado oculto o excluido no cuesta nada (véase «Actualización, cuota y supervisión»).
    - Tras actualizar el plugin, vuelva a ejecutar **Sincronizar las cámaras IMOU** para ver estos comandos aparecer. Como el LED es un ajuste del dispositivo, en un grabador multicanal solo aparece en el equipo del primer canal en las cámaras clásicas.
- **Transmisión en vivo**: imagen en vivo actualizada, **visualizable a pantalla completa** con un clic
  (en el dashboard, un clic en la imagen del mosaico, véase «El mosaico de cámara (dashboard y móvil)»).
- **Miniatura** de la cámara (fuente a elegir: instantánea del vivo o imagen de portada).
- **Modelo (código)**: código técnico de la cámara, mostrado como **campo de solo lectura** en la
  configuración del equipo (junto al identificador), no como comando.
- **Reinicio** del dispositivo (acción protegida por confirmación).
- **Batería y activación**: nivel de batería (notificado en la supervisión de Salud de Jeedom); los dispositivos
  en reposo se activan para leer su estado.
- **Timbre de video & apertura de puerta** (en cerraduras/timbres compatibles; apertura protegida por
  confirmación).
- **Alarmas y detección**: último evento (movimiento/persona), **sensibilidad** de detección, **planes de
  armado** (preajustes día/noche/permanente), **detección humana / IA**.
- **Tarjeta SD**: presencia, uso, capacidad y **formateo** (acción protegida por confirmación).
- **Grabación en nube**: estado del abono (activo, expiración, plan). **Desactivado por defecto**
  (opción para activar si tiene un abono — véase más abajo).
- **En línea (estado)**: accesibilidad de la cámara, también utilizada para ahorrar llamadas (una cámara
  fuera de línea no se consulta).

### Activar el seguimiento del abono cloud

Los comandos cloud se crean **ocultos y sin consulta** por defecto (la mayoría de las cuentas no tienen
abono). Si tiene un abono cloud: haga visible el comando **Cloud activo** y
desmarque su casilla «Excluir de la actualización automática» para activar el seguimiento (comprobado una vez por hora).

### Ejemplo de escenario: al salir de casa

Objetivo: al salir, encender la cámara, activar la detección humana y orientarla al preajuste «Entrada». Requisitos previos: una cámara motorizada con un preajuste llamado **Entrada** (creado en la aplicación IMOU o con «Guardar la posición actual», y luego **Sincronizar las cámaras IMOU**) y el comando de acción «Activar la detección de silueta humana» (creado oculto, pero utilizable en un escenario).

1. Cree un escenario activado por su salida (presencia, alarma, botón…).
2. Añada un bloque **Acción** y elija el comando **Encender cámara**.
3. Añada una acción **Activar la detección de silueta humana** (si la cámara declara esta capacidad).
4. Añada una acción **Ir al preajuste** y seleccione **Entrada** en la lista.
5. Guarde y ejecute el escenario para probarlo. Cada acción envía una llamada a IMOU (3 llamadas en total).

Para insertar una pausa entre dos acciones, añada una acción **Esperar** de Jeedom.

## El mosaico de cámara (dashboard y móvil)

![Mosaico de cámara IMOU en el dashboard](images/imou_screenshot2.png)

En el dashboard y en móvil, cada cámara se muestra como un **mosaico dedicado** (dashboard: ancho por
defecto de 320 px, un ancho ajustado a mano se respeta; móvil: véase «En móvil»). El título, el cambio de tamaño y el modo de edición siguen siendo los de Jeedom.
Solo se muestran los comandos **visibles**: un comando oculto no aparece, un comando que se hace visible
más tarde aparece solo. De arriba abajo:

1. **Cabecera**: indicador y estado («En línea» / «Fuera de línea»; «Sin conexión o en reposo» en una
    cámara de batería, ya que el plugin no distingue ambos casos), hora de la última actualización
    («Actualizado hace 4 min») y nivel de **batería** si la cámara tiene una. Fuera de línea, un banner
    naranja «Cámara no accesible» lo indica y la imagen se muestra en gris.
2. **Banner de cuota**: «Cuota IMOU agotada — actualización en pausa» cuando el plugin ha puesto en pausa
    las llamadas de fondo (véase Solución de problemas, `OP1013`). Se evalúa al mostrar el mosaico.
3. **Imagen**: la miniatura de la cámara, o el icono del plugin por defecto. **Un clic en la imagen abre la
    transmisión en vivo a pantalla completa.** La transmisión solo se inicia **con ese clic**: mostrar el
    dashboard no inicia ninguna transmisión ni captura, por lo que no consume cuota. Cierre la ventana (cruz,
    tecla Esc o clic fuera) para detener la transmisión. Solo es clicable si el comando de directo es visible. Durante la apertura, la ventana
    indica «Cargando…»; si la transmisión no está lista, muestra «Flujo no disponible — reintentando…» y
    reintenta sola, a intervalos cada vez más espaciados (hasta 30 s), mientras la ventana siga abierta.

    **Cámara desactivada (modo privado).** Si el estado de la cámara registrado por Jeedom es «desactivada»
    (interruptor **Cámara** apagado), el directo no envía ninguna captura a IMOU y muestra **«Cámara
    desactivada»** con el icono de una cámara tachada: ninguna llamada, por tanto ninguna cuota consumida. El
    directo **se reanuda solo** (tras unos segundos, el tiempo que la cámara reinicia su flujo) en cuanto la
    cámara se reactiva, desde Jeedom o un escenario, sin cerrar la ventana. El botón **Reintentar** sirve
    cuando la cámara se ha vuelto a encender **en otro sitio**, por ejemplo desde la aplicación IMOU, y Jeedom
    aún no lo sabe: pide el estado real a IMOU (**una llamada**, como máximo **una vez por minuto** y por
    cámara). Si la cámara está encendida, el estado se actualiza y el directo se reanuda. Si no, un mensaje lo
    indica bajo el botón: «Sigue desactivada» o «No se puede comprobar por el momento» (cámara inaccesible o
    en reposo, cuota, o nuevo intento demasiado próximo). El botón **no aparece** durante la pausa de cuota.
    Esta protección solo afecta al **mosaico**: el widget del directo y el muro de cámaras conservan su
    comportamiento habitual («Flujo no disponible…»). Una cámara cuyo estado nunca se ha recibido conserva
    también el comportamiento anterior.
4. **Controles**: un **botón redondo por pareja encendido/apagado** — Cámara, Vigilancia, Foco — según los
    comandos presentes. El botón sigue el **estado real**; un clic envía la orden inversa. Si el estado es
    **desconocido** (nunca recibido), el botón está **desactivado** (información «Estado desconocido») y no se
    envía nada. La **sirena** pide una **confirmación** antes de enviar (Cancelar no envía nada); aparece un
    botón «Detener» si la cámara lo permite.
    - Respuesta visual: el botón se convierte en un reloj de arena y una línea indica «Enviando…», luego
      «Comando enviado» o «Error: *causa*». El botón muestra el estado **deseado** hasta que vuelve el estado
      real (30 s como máximo; si no, «Sin respuesta» y vuelta al estado real). Un botón nunca queda bloqueado
      más de 60 s.
    - Cámara fuera de línea: los botones siguen siendo utilizables pero se marcan como «no accesible»; un
      éxito mostrado no es entonces prueba de que la cámara haya obedecido.
5. **Eventos**: «Última alarma» (fecha y hora en la zona horaria de Jeedom, guion si no hay ninguna) o
    «Última pulsación del timbre» en un timbre. El tipo de alarma no se muestra en el mosaico.
6. **Control PTZ** (cámaras motorizadas): despliega un panel direccional con zoom. Si la cámara tiene preajustes (y «Ir al preajuste» está visible), el panel desplegado añade una fila con la **lista de preajustes** (nombres tal como en la aplicación IMOU) y un **botón de envío** (mismo aviso visual que las demás acciones); sin preajuste, la fila indica «Ningún preajuste». Si el panel PTZ no está visible, la lista aparece en «Otros comandos». «Guardar la posición actual» **no** está en el mosaico (escenarios y página Comandos).
    **Actualizar**: lanza una lectura real de la cámara (como el cron), con la misma respuesta visual.
    Si las llamadas están en pausa (cuota), el mosaico lo indica en lugar de llamar a IMOU.
7. **Otra información**: lista nombre / valor, de solo lectura, de las informaciones visibles no incluidas
    arriba (por defecto: presencia y ocupación de la tarjeta SD; las demás, como el abono cloud, están
    ocultas por defecto).
8. **Otros comandos**: los comandos de acción visibles no incluidos arriba (reinicio, formateo de SD,
    apertura de puerta, plan de armado, sensibilidad…), con su aspecto habitual de Jeedom. Están **ocultos por
    defecto**: hágalos visibles en la pestaña Comandos del dispositivo para verlos aquí.

Los bloques vacíos no aparecen, ni su título.

**Actualizaciones y cuota.** El mosaico solo muestra los valores **ya almacenados** por Jeedom: abrir o
recargar el dashboard **nunca** llama a IMOU. Solo un clic (interruptor, sirena, Actualizar, directo)
genera llamadas, que se **descuentan de su cuota mensual** (véase
la sección «Actualización, cuota y supervisión» más abajo): una acción envía una llamada a IMOU,
**Actualizar** relanza una lectura de la cámara (una o varias llamadas según sus capacidades) y el **directo**
desencadena una captura de imagen (y consume un poco de la cuota de datos). Desplazarse, redimensionar y la
simple visualización del mosaico no cuestan nada. Cuando cambia un valor (cron, acción, escenario), el mosaico
se actualiza sin recargar la página. El botón **Actualizar** del mosaico **sustituye** al ⟳ de la barra de título (que solo vuelve a
mostrar los valores almacenados): por eso no aparece en el mosaico.

**Solo lectura.** Sin derecho de ejecución sobre el dispositivo, el mosaico no muestra interruptores,
sirena, PTZ, Actualizar ni «Otros comandos»; sigue siendo consultable y el directo se puede abrir.

### En móvil

En la aplicación móvil de Jeedom y en la vista móvil del navegador, el mosaico tiene **el mismo contenido**
que en el dashboard (cabecera, imagen, controles, eventos, Actualizar, etc.), adaptado al tacto:

- **Ancho**: ancho completo en vertical, medio ancho en horizontal (hasta dos mosaicos por fila). Sin
  desplazamiento horizontal.
- **Botones ampliados** (al menos 44 px) para pulsarlos con el dedo.
- **Estado desconocido**: ya no hay información sobre herramientas al tocar. El texto «Estado desconocido»
  se escribe **bajo el botón** afectado; tocar este botón también lo muestra en la línea de estado y no
  envía nada.
- **Sirena**: la confirmación es el cuadro de diálogo nativo del teléfono; Cancelar no envía nada.
- **Directo**: tocar la imagen la abre a pantalla completa (el icono de reproducción está siempre visible).
  Nada se inicia antes de ese toque. El botón **Cerrar** (arriba) o un toque junto a la imagen lo cierra.
- **Gesto o botón Atrás** del teléfono: **cierra el directo y también vuelve a la página anterior** de la
  aplicación. Para cerrar solo el directo, use **Cerrar**.
- **Aplicación móvil, pestaña «dashboard»**: muestra la variante **dashboard** del mosaico (320 px), no la
  variante móvil; solo se aplican las adaptaciones al tacto (icono de reproducción visible, sin hover).
- Como en el dashboard, mostrar el mosaico **nunca llama a IMOU** y el botón ⟳ de la barra de título se
  sustituye por **Actualizar**.

### Volver al widget estándar de Jeedom

En la página del dispositivo, casilla **«Mosaico de cámara»** → **«Usar el widget estándar de Jeedom»**
(desmarcada por defecto): marcada, el dispositivo se muestra con el aspecto estándar de Jeedom (una línea
por comando), **en el dashboard y en móvil**. Los comandos, historiales y escenarios son idénticos en ambos
modos. Guarde: el cambio es visible sin vaciar la caché (en móvil, recargue la página).

- **Jeedom 4.4 y posteriores**: esta casilla es la **inversa** de la casilla nativa «Plantilla de widget» de
  la configuración avanzada del dispositivo (desmarcar «Plantilla de widget» = widget estándar, y
  viceversa); ambas permanecen sincronizadas.
- **Jeedom 4.2**: la personalización avanzada del dispositivo **no está disponible**, ni siquiera en modo
  estándar.
- Si no se puede generar el mosaico (error), Jeedom muestra automáticamente el widget estándar.

### Límites del mosaico

- **Móvil**: el mosaico ocupa todo el ancho en vertical; con muchas cámaras, la página se desplaza más. El
  gesto Atrás cierra el directo **y** sale de la página (véase «En móvil»). Un teléfono muy antiguo (iOS
  anterior a 14.5) puede mostrar botones pegados.
- **Móvil, widget estándar**: en móvil, el aspecto estándar inicia el flujo al mostrarse; el mosaico, nunca.
- En el mosaico, el estado «Sin conexión o en reposo» no se distingue en las cámaras de batería.
- El banner «cuota agotada» se evalúa al mostrarse: recargue la página para actualizarlo.
- «Actualizado hace…» envejece mientras no cambie ningún valor (un valor sin cambios no emite evento).

## El panel «muro de cámaras»

![Panel «muro de cámaras» IMOU](images/imou_screenshot1.png)

El plugin añade una **página dedicada** al menú de Jeedom que muestra una cuadrícula de las transmisiones en vivo de sus cámaras (con
PTZ, sirena, foco según los modelos). Actívela en la **gestión del plugin** (casilla «Mostrar panel desktop»),
y elija por cámara si aparece en el muro (casilla «Visible en el panel de cámaras» del equipo).

## Actualización, cuota y supervisión

El plugin consulta la nube IMOU periódicamente (cron). Hay dos presupuestos **distintos** a conocer:

- **Cuota de LLAMADAS API** (~30 000/mes en el plan gratuito): **contada exactamente** por el plugin. La
  frecuencia de actualización es **regulada automáticamente** para mantenerse dentro de este presupuesto, y se emite una alerta
  al acercarse al límite. Los estados «lentos» (tarjeta SD, abono cloud) se actualizan con
  baja frecuencia (una vez por hora) — y el abono cloud solo se consulta si lo ha activado
  (véase «Activar el seguimiento del abono cloud»).
- **Cuota de DATOS** (volumen de la transmisión en vivo, ~2 GB/mes en el plan gratuito): el plugin proporciona una
  **estimación** (tiempo de visualización × tasa de bits configurada `dataBitrateKbps`, comparada con `dataQuotaGo`).
  Es un **indicador informativo**: el valor **real** es el del **portal de desarrolladores IMOU**,
  que es la fuente oficial. La API de IMOU no expone el consumo de datos real.

En cuanto al control complementario: la **lista de preajustes PTZ** solo se lee en la sincronización (y tras un guardado desde Jeedom), nunca en la actualización; el **estado** del LED, de la detección de silueta humana o del seguimiento inteligente solo se vuelve a leer (una llamada por estado y por ciclo) si es visible y no está excluido de la actualización; cada **orden** enviada (preajuste, ajuste) cuesta una llamada.

La pantalla de **Salud** del plugin resume la accesibilidad de las cámaras, la cuota de llamadas, la frecuencia regulada y
la estimación del consumo de datos.

## Privacidad y localización de los datos

Los **flujos de video** y los **comandos** pasan por los **servidores cloud de IMOU** (centro de datos según su
región — elija «Europa» para Francia). **Ningún video pasa por Jeedom**: el plugin envía
comandos de control y recibe metadatos de estado así como imágenes extraídas de la transmisión en vivo.

## Resolución de problemas

- **La sincronización no encuentra ninguna cámara** → verifique `appId`/`appSecret`/`Datacenter`, el botón
  **Probar la conexión**, y que sus cámaras estén correctamente asociadas a la cuenta en la aplicación IMOU Life.
- **La administración muestra una alerta «Error inesperado: …»** (prueba de conexión, sincronización,
  miniatura) → es un defecto del plugin o de la instalación, no de la cámara. Consulte el registro `imou`:
  la línea de error indica el archivo y la línea afectados. Adjúntela a su reporte.
- **Un comando no existe en mi cámara** → la capacidad no está admitida por este modelo. Es normal.
- **Los comandos LED, detección de silueta humana o seguimiento inteligente no existen** → la cámara no declara la capacidad (normal), o los comandos aún no están creados: vuelva a lanzar **Sincronizar las cámaras IMOU** tras actualizar el plugin. En un grabador multicanal, el LED solo está en el primer canal (cámaras clásicas). Si existen pero no se muestran, están **ocultos por defecto**: marque «Mostrar» en la pestaña Comandos.
- **El estado LED / detección humana / seguimiento inteligente no se actualiza** → el estado está excluido de la actualización por defecto: hágalo visible y desmarque «Excluir de la actualización automática».
- **Un ajuste (LED, detección, seguimiento) se envía sin error pero no cambia nada en mi cámara** → el plugin no puede garantizar el efecto en cada modelo: la cámara aceptó la orden (o IMOU la ignoró). Haga clic en **Actualizar** para releer el estado real, compruebe el ajuste en la aplicación IMOU y consulte los logs `imou` (nivel *debug*). Si la orden se rechaza, se muestra el mensaje de fallo (véase «Error: …»).
- **Un preajuste PTZ no aparece en «Ir al preajuste»** → vuelva a lanzar **Sincronizar las cámaras IMOU**: la lista solo se vuelve a leer en la sincronización y tras un guardado desde Jeedom.
- **«Ningún preajuste conocido para esta cámara…»** → la lista está vacía: vuelva a lanzar la sincronización, o cree un preajuste en la aplicación IMOU o con «Guardar la posición actual».
- **«Preajuste desconocido: vuelva a lanzar la sincronización…»** → el preajuste elegido (por ejemplo en un escenario) ya no está en la lista (eliminado o renombrado en la aplicación IMOU). Vuelva a lanzar la sincronización y selecciónelo de nuevo.
- **«Ya existe un preajuste con este nombre.»** → elija otro nombre para «Guardar la posición actual».
- **«Se ha alcanzado el número máximo de preajustes…»** → elimine un preajuste en la aplicación IMOU.
- **«Nombre de preajuste no válido…»** → el nombre debe tener de 1 a 32 caracteres: letras, cifras, espacios o `( ) + - . , ' _`.
- **La transmisión en vivo no se muestra** → verifique que las **dependencias** del plugin estén instaladas (`ffmpeg`),
  que la cámara esté en línea, y consulte los registros `imou` en nivel *debug*.
- **El dashboard muestra una línea por comando en lugar del mosaico** → la casilla «Usar el widget estándar
  de Jeedom» está marcada en el dispositivo (o «Plantilla de widget» desmarcada en Jeedom 4.4+); la misma
  casilla vale para el móvil. Si no, ha fallado la generación del mosaico: consulte los logs `imou`.
- **En móvil, el mosaico no se adapta tras cambiar un ajuste** → recargue la página móvil.
- **En móvil, el gesto Atrás sale de la página además de cerrar el directo** → es el comportamiento actual;
  use el botón **Cerrar**.
- **Un botón del mosaico está en gris («Estado desconocido»)** → el estado nunca se ha recibido: haga clic en
  **Actualizar** o espere al siguiente ciclo.
- **Un comando no aparece en el mosaico** → está oculto: hágalo visible en la pestaña Comandos del
  dispositivo.
- **El mosaico muestra «Cuota IMOU agotada — actualización en pausa»** → véase la entrada `OP1013` más abajo.
  Recargue la página para que el banner desaparezca una vez restablecida la cuota.
- **El mosaico muestra «Fuera de línea» (banner «Cámara no accesible», imagen en gris)** → IMOU declara la
  cámara inaccesible (alimentación, Wi-Fi o cámara apagada). Los botones siguen siendo utilizables, pero un
  «Comando enviado» no es entonces una prueba de que la cámara haya obedecido. En una cámara de batería, la
  etiqueta es «Sin conexión o en reposo»: el plugin no distingue ambos casos; despierte la cámara y haga clic
  en **Actualizar**.
- **Tras hacer clic en un botón, el mosaico muestra «Sin respuesta»** → la orden se envió pero el estado real
  no cambió en 30 segundos; el botón vuelve al estado real. Haga clic en **Actualizar**: si el estado sigue sin
  cambiar, la cámara no aplicó la orden (fuera de línea, en reposo).
- **Tras un clic, el mosaico muestra «Error: …»** → IMOU o el plugin rechazó la orden; la causa sigue a la
  palabra «Error». Consulte los logs `imou` (nivel *debug*). Causas frecuentes: cuota agotada (véase `OP1013`),
  error de licencia, cámara fuera de línea.
- **El botón Actualizar no llama a nada y el mosaico indica «Cuota IMOU agotada…»** → es lo previsto: las
  llamadas están en pausa, no se envía ninguna llamada a IMOU (véase `OP1013`).
- **En el directo: «Flujo no disponible — reintentando…»** → la transmisión aún no está lista o la cámara no
  responde; el mosaico reintenta solo. Si se prolonga, verifique que la cámara esté en línea y que `ffmpeg`
  esté instalado (véase «La transmisión en vivo no se muestra»).
- **En el directo: «Cámara desactivada»** → el interruptor **Cámara** está apagado (modo privado): el
  mosaico ya no consulta a IMOU y el directo se reanuda solo al reactivarla. Si la cámara se ha vuelto a
  encender desde la aplicación IMOU, haga clic en **Reintentar** (una comprobación por minuto como máximo).
  «Sigue desactivada»: IMOU confirma que está apagada. «No se puede comprobar por el momento»: cámara
  inaccesible o en reposo, cuota, o intento demasiado próximo; reinténtelo más tarde. Sin botón Reintentar
  durante la pausa de cuota (véase `OP1013`).
- **La imagen del mosaico es el icono del plugin en lugar de una miniatura** → aún no se ha recuperado ninguna
  miniatura para esta cámara (o la cámara no proporciona ninguna). Verifique la fuente de miniatura elegida en
  el equipo.
- **El mosaico no está actualizado («Actualizado hace…» antiguo)** → el mosaico solo muestra los valores
  almacenados por Jeedom; la mención envejece mientras no cambie ningún valor. Haga clic en **Actualizar**
  para forzar una lectura y verifique que la cuota no esté en pausa.
- **Los comandos fallan con un error de licencia** → puede que esté alcanzando el límite de dispositivos
  controlables del plan gratuito de IMOU (en teoría ~5, aunque en la práctica IMOU suele permitir más;
  véase Requisitos previos). Entonces se requiere un plan IMOU adecuado — esto no es una limitación del plugin.
- **«Reloj del servidor Jeedom desincronizado» / error de firma** → sincronice el reloj del servidor Jeedom (NTP):
  una desviación de más de 5 minutos hace que IMOU rechace las solicitudes.
- **Un cambio hecho en la app IMOU no aparece de inmediato** → normal, la actualización es
  periódica (sin notificación en tiempo real).
- **Ya no se actualiza nada, el log muestra `OP1013` «Call interface times exceed limit (total)»** → el
  crédito de llamadas de su cuenta IMOU está agotado. El plugin se pone entonces **en pausa** (un intento
  por hora) en lugar de acumular errores. Compruebe el **saldo (Available Balance)** en la consola de
  desarrollador de IMOU: si es **negativo**, aunque sea de 0,01 $, IMOU **no concede** los créditos
  gratuitos del día 1 del mes. **Solución probada**: recargue el saldo (*Recharge* en la consola; **1 $ basta**,
  se acepta PayPal). Los créditos del mes se **conceden de nuevo de inmediato**: compruebe en *My Resources*
  que los contadores *Residue* han vuelto (≈ 30 000 llamadas, 2 GB de flujo). El plugin se reanuda solo en
  menos de una hora.

## Limitaciones conocidas

- **Sin alarmas en tiempo real (push)**: los eventos se notifican por consulta periódica, no
  por notificación instantánea.
- **Sin reproducción de grabaciones**: la API de IMOU no expone URLs de reproducción para videos grabados
  (SD o nube); la reproducción se realiza en la aplicación IMOU.
- **Sin nombre comercial del modelo**: solo se muestra el código técnico del modelo (no existe una base de datos
  fiable de correspondencia código → nombre comercial).
- **Zonas de detección, actualizaciones de firmware, asociación/renombrado del lado IMOU**: no gestionados.
- **Preajustes PTZ**: un preajuste creado o eliminado en la aplicación IMOU solo aparece (o desaparece) en Jeedom tras una **sincronización**; la lista no se vuelve a leer en cada actualización, para no consumir cuota. **Renombrar o eliminar** un preajuste se hace en la aplicación IMOU, no en Jeedom. Fuera del mosaico (escenario, página Comandos), los caracteres `< > " & ; | #` de un nombre se muestran como equivalentes de ancho completo (por ejemplo `＜` para `<`); el mosaico muestra el nombre tal cual. El funcionamiento en las cámaras IoT «Things» está **por confirmar**: si se rechaza la orden, la lista puede quedar vacía.

## Desinstalación

Desactivar y luego eliminar el plugin en Jeedom elimina los equipos y sus comandos. Sus
**credenciales IMOU** (`appId`/`appSecret`) siguen siendo **válidas** en su cuenta de desarrollador IMOU y pueden
reutilizarse; no se eliminan del lado IMOU por esta operación.
