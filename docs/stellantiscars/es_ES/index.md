# Plugin Stellantis Cars

Este plugin conecta sus vehículos **Stellantis / antiguo Grupo PSA** (Peugeot, Citroën, DS, Opel, Vauxhall)
con Jeedom: obtención de la telemetría (batería, carga, autonomía, combustible, posición GPS,
kilometraje, puertas/aperturas, presión de neumáticos, mantenimiento…) y, una vez activado el control
remoto, **comandos remotos** (despertar, carga, preacondicionamiento, bloqueo, claxon, luces) — a
través de la API «connected car» utilizada por las aplicaciones móviles oficiales (MyPeugeot,
MyCitroën, MyDS, MyOpel, MyVauxhall).

> Los nombres y colores de las marcas (Peugeot, Citroën, DS, Opel, Vauxhall) se citan únicamente a
> título identificativo; este plugin no está afiliado ni respaldado por los fabricantes.

## Aviso — API no oficial y riesgos (condiciones de uso)

> ⚠️ **Leer antes de cualquier uso.**

Este plugin se basa en la API **de consumidor** de Stellantis — la misma que utilizan las
aplicaciones móviles — y no en una API oficial para desarrolladores: Stellantis no la proporciona a
particulares. Esta API ha sido objeto de **ingeniería inversa** por parte de la comunidad (en
particular el proyecto [`psa_car_controller`](https://github.com/flobz/psa_car_controller), del que
este plugin reutiliza algunos elementos bajo licencia GPL-3, y cuyo comportamiento observado sirve de
referencia).

Consecuencias que debe conocer antes de activar el plugin:

- Puede **dejar de funcionar sin previo aviso**, total o parcialmente, a raíz de un cambio decidido
  por Stellantis (sin garantía de continuidad ni de plazo de corrección).
- Su uso se realiza **bajo el propio riesgo del usuario**, incluidos los riesgos **legales y
  contractuales**: le corresponde a usted comprobar que este uso sigue siendo compatible con las
  condiciones de uso de su cuenta de marca.
- El plugin se proporciona **sin ninguna garantía**, de conformidad con la licencia **GPL-3** que lo
  rige.
- Para cada marca, el plugin incluye los **identificadores OAuth (Client ID / Client Secret) de las
  aplicaciones móviles oficiales**. Stellantis no se los proporciona: su uso, al igual que la extracción
  o la introducción de los suyos (automática o manual), se realiza **bajo su exclusiva
  responsabilidad**. El fabricante puede modificarlos en cualquier momento (véase «Identificadores
  OAuth»).

## Configuración del plugin

Vaya a `Plugins → Gestión de plugins → Stellantis Cars → Configuración`. Los parámetros del
fieldset «Cuenta principal (control remoto)» son comunes a todos los vehículos de esta cuenta.
**Solo la marca y el país son necesarios**: el Client ID y el Client Secret son opcionales.

| Campo | Descripción |
|---|---|
| **Marca** | La marca de sus vehículos (Peugeot, Citroën, DS, Opel o Vauxhall). **Obligatoria**: la lista empieza en «Elija su marca». Determina el servidor de autenticación, el dominio y los identificadores integrados utilizados. |
| **País** | Código de país de 2 letras (p. ej. `fr`). Sirve para construir la URL de redirección por defecto, para elegir los identificadores integrados adecuados a su país y para la extracción automática. |
| **URL de redirección** | `redirect_uri` OAuth2 de la aplicación móvil (p. ej. `mymap://oauth2redirect/fr`). Déjelo vacío para usar el valor por defecto de la marca. |
| **Client ID** y **Client Secret** (opcionales) | En la zona plegable **«Parámetros avanzados (opcional)»**. Déjelos vacíos en condiciones normales: el plugin usa los identificadores integrados. Véase «Identificadores OAuth» a continuación. El secreto se **almacena cifrado** en Jeedom y nunca aparece en los registros. |

Bajo «Parámetros avanzados», una línea indica los identificadores en uso: «Identificadores utilizados:
integrados en el plugin», «personalizados (introducidos o extraídos)» o «ninguno».

Mientras no se elija ninguna marca, la página muestra un aviso «Plugin no configurado» y las demás
funciones del plugin permanecen inactivas. Elija la marca y guarde.

## Identificadores OAuth (Client ID / Client Secret)

Las credenciales **no** son distribuidas por Stellantis: están incrustadas en el APK de la aplicación
móvil de cada marca (en un archivo interno `parameters.json`, bajo las claves `cvsClientId` y
`cvsSecret`), y dependen de la **marca** y del **país** de su cuenta. El plugin incluye los de las
aplicaciones oficiales: **en la mayoría de los casos, no tiene que hacer nada**. Los métodos 2 y 3
solo sirven si el fabricante los cambia.

### Método 1 (por defecto): nada que hacer, identificadores integrados

Elija la **marca** y el **país**, guarde y pase a «Conexión de la cuenta»: el plugin usa los
identificadores integrados de la marca (y del país) elegidos. Deje vacíos los campos **Client ID** y
**Client Secret**.

- **Una entrada completa sigue siendo prioritaria.** Si ambos campos están rellenados (entrada manual
  o extracción), el plugin usa su par, nunca una mezcla con el par integrado.
- **Para volver a los identificadores integrados, vacíe AMBOS campos.** Rellene **ambos o ninguno**:
  vaciar un solo campo no tiene el efecto deseado (el plugin usa entonces el par integrado) y provoca
  una **reconexión** a su cuenta.
- **Instalación existente: no cambie nada.** Sus identificadores ya guardados siguen utilizándose. No
  vacíe sus campos «para dejarlo limpio»: si sus valores difieren de los identificadores integrados,
  tendrá que volver a conectarse a la cuenta y, en la cuenta principal, **reactivar el control remoto
  por SMS** (que consume la cuota de por vida, véase «Control remoto»).
- **¿Cuándo intervenir?** Solo si el fabricante ha modificado sus identificadores. Dos señales:
  - un mensaje **«identificadores OAuth … rechazados por el fabricante (invalid_client)»** (página del
    plugin, centro de mensajes, página de Salud);
  - la **página de inicio de sesión de la marca** (paso 2 de «Conexión de la cuenta») muestra un error
    del tipo «cliente desconocido».

  En ese caso, actualice el plugin (una nueva versión puede incluir nuevos identificadores); si no,
  use el método 2 y luego el método 3.
- **Es inútil extraer mientras la conexión funcione.**

### Método 2 (si se rechazan los identificadores integrados): extracción automática en Jeedom

El propio plugin puede descargar la aplicación móvil de su marca y extraer las credenciales, sin
necesidad de instalar ninguna herramienta externa. El botón se encuentra en la zona plegable
**«Parámetros avanzados (opcional)»**:

1. En la configuración del plugin, seleccione la **Marca** e introduzca el **País** (p. ej. `fr`) y
   luego despliegue **Parámetros avanzados (opcional)**.
2. Haga clic en el botón **Extraer automáticamente**.
3. Confirme el aviso mostrado («Esta API no es oficial. ¿Continuar?»): comienza la descarga de la
   aplicación (~100 MB), alojada en un repositorio comunitario de terceros.
4. Espere a que finalicen la descarga y la extracción. Si tiene éxito, los campos **Client ID** y
   **Client Secret** se rellenan automáticamente.

> ℹ️ **Dónde se ejecuta esto y cuándo preferir el otro método.** Esta extracción se realiza **en la
> propia caja Jeedom**: reutiliza el intérprete **Python 3** ya instalado para el demonio de control
> remoto, y descarga directamente en la caja el archivo de la aplicación móvil (**~100 MB**). En una
> **Raspberry Pi con tarjeta SD** (donde conviene ahorrar espacio y escrituras) — o **en caso de
> fallo** — prefiera el **Método 3** siguiente, que debe realizarse en un ordenador.

El campo avanzado **URL de la aplicación móvil (avanzado)** (`apk_url`) permite indicar otra URL de
archivo `.apk.bz2` si el repositorio comunitario por defecto no está disponible o se ha trasladado;
déjelo vacío en el caso general.

### Método 3 (alternativa): extracción manual en un ordenador

Este método obtiene **únicamente** el Client ID y el Client Secret, en una máquina de su elección con
**Python 3.11 o más reciente** (normalmente su PC); la conexión a su cuenta se realizará después en
Jeedom (sección «Conexión de la cuenta» siguiente), por lo que no es necesario iniciar sesión aquí:

```bash
# 1. Instalar la herramienta de extracción (incluye también su dependencia «androguard»)
pip3 install psa-car-controller

# 2. Descargar y descomprimir el APK de SU marca
#    (ejemplo Peugeot; sustituya por mycitroen / myds / myopel / myvauxhall)
curl -L -o app.apk.bz2 https://github.com/flobz/psa_apk/raw/main/mypeugeot.apk.bz2
bunzip2 app.apk.bz2      # produce el archivo app.apk

# 3. Extraer las credenciales (sustituya FR por el código de país de SU cuenta)
python3 - <<'PY'
from psa_car_controller.psa.setup.apk_parser import ApkParser
p = ApkParser("app.apk", "FR")
p.retrieve_content_from_apk()
print("Client ID     =", p.client_id)
print("Client Secret =", p.client_secret)
PY
```

Copie los dos valores mostrados en los campos **Client ID** y **Client Secret** de «Parámetros
avanzados (opcional)» y seleccione la marca correspondiente al APK utilizado.

APK por marca (repositorio [flobz/psa_apk](https://github.com/flobz/psa_apk), que archiva versiones
que se sabe que funcionan):

| Marca | Archivo a descargar |
|---|---|
| Peugeot | `mypeugeot.apk.bz2` |
| Citroën | `mycitroen.apk.bz2` |
| DS | `myds.apk.bz2` |
| Opel | `myopel.apk.bz2` |
| Vauxhall | `myvauxhall.apk.bz2` |

> **Variante: asistente gráfico de `psa_car_controller`.** Si prefiere una interfaz web a la línea de
> comandos, `pip3 install psa-car-controller` y luego `psa-car-controller -l 0.0.0.0 --web-conf` abre
> un asistente (`http://<dirección-de-la-máquina>:5000`) que descarga el APK y extrae las credenciales
> automáticamente — pero le obliga a completar una conexión **OAuth** completa (el mismo
> procedimiento que «Conexión de la cuenta» a continuación) antes de escribir un archivo `config.json`
> cuyos valores `client_id`/`client_secret` tendría que copiar. Este asistente instala y ejecuta una
> segunda herramienta, y le hace iniciar sesión dos veces (una allí, otra en Jeedom): por ello, la
> línea de comandos anterior es preferible en el caso general.

## Conexión de la cuenta

Una vez guardada la configuración, conecte el plugin a su cuenta (sección «Conexión de la cuenta» de
la página de configuración). Esta conexión se realiza preferentemente desde un **ordenador con un
navegador que disponga de herramientas de desarrollo**:

1. Haga clic en **Generar URL de autorización** y luego abra el enlace mostrado en su navegador.
2. Inicie sesión con las credenciales de la aplicación móvil de su marca (correo electrónico +
   contraseña).
   > ⚠️ Las cuentas PSA limitan la **contraseña a 16 caracteres**: si la suya es más larga, el inicio
   > de sesión puede fallar en el sitio web de la marca.
3. Tras iniciar sesión, el navegador intenta abrir la aplicación móvil (dirección que empieza por
   `mymap://…`, `mymacsdk://…` según la marca) y muestra una **página de error: esto es normal**, el
   navegador no sabe abrir este tipo de dirección.
   - **Caso sencillo**: la barra de direcciones contiene la URL completa `…://oauth2redirect/…?code=…`.
     Cópiela **entera**.
   - **Si la barra de direcciones no muestra nada aprovechable**: abra las herramientas de desarrollo
     (**F12**) → pestaña **Red (Network)** y luego provoque la redirección. Localice la línea cuya
     dirección empieza por el esquema de su marca (`mymap://…`) y copie el valor del parámetro
     **`code`** (una cadena de **36 caracteres**).
4. Pegue la URL completa (o, en su defecto, solo el `code`) en el campo **Código de autorización** y
   haga clic en **Validar el código** **sin esperar**: el código solo es válido unos instantes y es de
   un solo uso.
   > Si aparece un mensaje de **código rechazado (no válido, caducado o ya utilizado)** o de que se
   > **requiere una nueva conexión**, regenere la URL (paso 1) y pegue la nueva URL rápidamente. Un
   > mensaje que mencione el *realm* significa que la **marca seleccionada no corresponde a la
   > cuenta**.
   >
   > Si el mensaje indica **identificadores OAuth rechazados por el fabricante (`invalid_client`)**, no
   > se trata de un código caducado: los identificadores utilizados (integrados o personalizados) ya no
   > se aceptan. Regenerar la URL no cambiará nada. Siga «Identificadores OAuth»: actualice el plugin o
   > use **Extraer automáticamente** (método 2); si había introducido sus propios identificadores,
   > compruébelos o vacíe ambos campos para usar los integrados. Del mismo modo, si la **página de
   > inicio de sesión de la marca** (paso 2) muestra un error «cliente desconocido», hay que revisar los
   > identificadores de la misma manera.

El estado pasa a «Conectado a la cuenta». Puede comprobar en cualquier momento su correcto
funcionamiento mediante el botón **Probar la conexión** de la página del plugin (`Plugins → Objetos
conectados → Stellantis Cars`), que muestra el número de vehículos encontrados en la cuenta. A
partir de entonces, el plugin gestiona por sí solo la renovación del token de acceso. Su sesión se **conserva en la base
de datos (cifrada)**: sobrevive al reinicio de la caja, incluso tras un corte de corriente, y al
vaciado de la caché de Jeedom. Solo deberá repetir este procedimiento si la conexión es revocada por
el fabricante, tras un cambio de marca o de credenciales, o tras **restaurar una copia de seguridad
antigua de Jeedom** (la sesión que contiene puede dejar de ser válida). En esos casos, un mensaje
indica que se requiere una reconexión, en la página del plugin y en los mensajes de Jeedom; incluye un
enlace **«Abrir la configuración del plugin»**.

## Control remoto — activación OTP

La simple conexión de su cuenta (sección anterior) solo es suficiente para la **lectura** de la
telemetría. Para desbloquear los **comandos remotos** (despertar, iniciar/detener la carga,
programación de la carga, preacondicionamiento, bloqueo/desbloqueo, claxon, luces), es necesaria una
activación adicional: se realiza en el fieldset **«Control remoto (activación OTP)»** de la página de
configuración.

> **Requisito previo**: la cuenta principal ya debe estar **conectada** (sección «Conexión de la
> cuenta» anterior) — el número de teléfono asociado a esta cuenta se utiliza para recibir el SMS de
> activación.

Procedimiento en 3 pasos:

1. Haga clic en **Enviar el SMS de activación** («1. Recibir el SMS») y confirme: se envía un SMS con
   un código al número asociado a su cuenta de marca.
2. Introduzca este código en el campo **Código recibido por SMS** («2. Código recibido por SMS»).
3. Introduzca su **Código PIN de la aplicación** («3. Código PIN de la aplicación» — el código de 4
   cifras que utiliza en la aplicación móvil de su marca), y luego haga clic en **Activar el control
   remoto**.

El estado mostrado pasa a «Activado».

> ⚠️ **Cuotas estrictas y definitivas por parte de Stellantis**: **6 códigos por 24 h** y **20
> activaciones por SMS por cuenta, de por vida** — estos contadores **nunca se reinician**. Utilice
> esta activación solo cuando esté dispuesto a llevarla a cabo hasta el final, y evite repetirla sin
> motivo.

El token remoto tiene una vida técnica muy corta (**~15 minutos**). El plugin lo **renueva de forma
automática y silenciosa en cada paso del cron**, mediante una simple renovación — **sin código OTP ni
SMS** — mientras esta cadena de renovación siga funcionando: normalmente **nunca debería tener que
intervenir usted mismo**. Este token también se **mantiene con el demonio detenido** (aproximadamente
cada 8 h, sin código OTP), para estar listo al reiniciarse el demonio.

Si esta actualización es **rechazada** (token de renovación remoto revocado o caducado — puede ocurrir
varias veces al día, por ejemplo si también usa la aplicación móvil), el plugin **genera él mismo un
código OTP** con el dispositivo ya registrado, **sin SMS**: como máximo **3 veces cada 24 h**, con al
menos una hora de separación, para dejar margen en la cuota de 6 códigos. Si el servidor OTP rechaza
el dispositivo, esta renovación automática se detiene para no arriesgar un bloqueo de la cuenta, y el
estado pasa a «Caducado — renovación necesaria».

Esta renovación automática por código (sin SMS) solo se realiza **con el demonio en marcha**. La alerta
«token de control remoto caducado» solo aparece si la renovación automática ha **fallado o ya no es
posible**. Con el demonio detenido, **no se emite ninguna alerta**: la renovación se hará al reiniciar
el demonio. El mensaje de alerta incluye un enlace **«Abrir la configuración del plugin»**.

En ese caso, haga clic en **Renovar el token remoto**: reutiliza el dispositivo OTP registrado, **sin
nuevo SMS**, y **consume 1 unidad de la cuota de 6 códigos / 24 h**. Repita la activación completa en
3 pasos solo si esta renovación también falla, y **haga enseguida una nueva copia de seguridad**: el
dispositivo OTP cambia con cada código generado, por lo que una copia ya no puede repararlo en cuanto
se ha generado un código después de ella. Además, la restauración nunca sobrescribe el dispositivo
actual: el de la copia solo se prueba si marca la casilla de reactivación del control remoto.

> El control remoto (OTP, comandos) solo está disponible en la **cuenta principal** (la primera
> cuenta configurada) — las cuentas secundarias (sección siguiente) permanecen de solo lectura.

## Cuentas secundarias (multi-marca, solo lectura)

Puede vincular hasta dos cuentas/marcas adicionales (secciones plegables «Cuenta secundaria 2»/«Cuenta
secundaria 3», visibles una vez configurada la cuenta principal): elija la **marca**, guarde y
realice después la conexión descrita anteriormente — **la marca y la conexión bastan**, se usan los
identificadores integrados (los «Parámetros avanzados (opcional)» funcionan como en la cuenta
principal). Estas cuentas permanecen de **solo lectura** (únicamente telemetría) — no hay activación
OTP ni comando remoto disponible en ellas.

Para **desactivar** una cuenta secundaria, vacíe su **marca Y sus identificadores** (Client ID y Client
Secret): vaciar solo la marca no basta si todavía hay un par de identificadores introducido.

## Funciones disponibles

- **Telemetría**: batería/estado de carga, autonomía (eléctrica, combustible, total), posición GPS,
  kilometraje, estado de puertas/aperturas (puertas, maletero, capó…), presión de neumáticos (alerta),
  mantenimiento (fecha de revisión), temperatura exterior, estado de la alarma (si su vehículo
  proporciona esta información).
- **Comandos remotos** (cuenta principal, tras la activación OTP): despertar, iniciar/detener la
  carga y programación de horario, preacondicionamiento climático, bloqueo/desbloqueo, claxon, luces.
- **Panel de mapa «Mis vehículos»**: vista general de la posición de sus vehículos, accesible desde el
  menú de inicio de Jeedom. Cada tarjeta lleva el nombre del vehículo, precedido del objeto Jeedom al
  que está asociado.
- **Geofencing / zona del domicilio**: detección «en casa» / distancia al domicilio, a partir de una
  única zona del domicilio configurada para el hogar.
- **Alertas del vehículo**: notificación genérica de las alertas del fabricante (neumáticos, AdBlue,
  lavaparabrisas, testigos…) en forma de comandos utilizables en escenarios.
- **Estadísticas de carga**: detección de sesiones de carga, energía/duración/coste estimados.

- **Supervisión con escenarios**: tres comandos de estado (conexión a la cuenta, control remoto,
  antigüedad de la última sincronización) para recibir un aviso ante una pérdida de conexión (véase
  la sección siguiente).

### ¿Qué comandos se crean para mi vehículo?

Dos vehículos no tienen la misma lista de comandos, y es normal: depende de lo que la API devuelva realmente para **su** vehículo.

- **Información básica** (puertas bloqueadas, estado del preacondicionamiento, energía / batería / combustible, posición, kilometraje): un comando solo se crea si la API **ya ha devuelto** el dato correspondiente para este vehículo.
- **Antes de la primera lectura correcta**, estos comandos se crean según la motorización (eléctrica, híbrida, térmica), como antes.
- **Un dato que aparece más tarde** (suscripción activada, actualización del vehículo) crea su comando automáticamente en la siguiente actualización.
- **Un dato que deja de devolverse nunca elimina** el comando ni su historial: sus escenarios permanecen intactos.
- **Equipos existentes**: la actualización del plugin no les quita ningún comando.
- **Comandos de control remoto** (despertar, carga, bloqueo...): no afectados, su creación no depende de estos datos.

Para entender por qué no existe un comando, abra la página del equipo y consulte el campo de solo lectura **Bloques de datos detectados** (bajo «Motorización»). Enumera los bloques que la API ya ha devuelto para este vehículo: `energy`, `precondition`, `doors`, `alarm`, `lighting`, `battery12v`, `position`, `odometer`. Permanece **vacío mientras no se haya producido ninguna actualización**. Un bloque ausente de la lista significa que la API nunca lo ha devuelto: el comando correspondiente no se crea.

## Supervisión: recibir un aviso ante una pérdida de conexión

Cada vehículo dispone de tres comandos **info**, **ocultos en el widget** pero visibles en la pestaña
**Comandos** del equipo. Utilícelos como **disparadores de escenario** para recibir un aviso cuando se
pierde la conexión.

| Comando | Identificador | Contenido |
|---|---|---|
| Estado conexión cuenta | `connection_status` | Estado de la conexión a la cuenta del fabricante (lectura de datos). |
| Estado control remoto | `remote_status` | Estado del control remoto (activación OTP + demonio MQTT). |
| Antigüedad de la última sincronización | `last_sync_age` | Minutos transcurridos desde la última sincronización **correcta** del plugin. |

### Valores de los estados

Los valores son códigos fijos, **nunca traducidos**: escríbalos tal cual en sus escenarios.

| Valor | Significado |
|---|---|
| `OK` | La conexión funciona (o sufre un incidente pasajero aún tolerado, véase más abajo). |
| `EXPIRED` | Se necesita una acción por su parte: **reconexión manual** de la cuenta, o **reactivación / renovación** del control remoto. |
| `ERROR` | La conexión ha fallado: incidente prolongado, o demonio MQTT rechazado por el broker. |
| `UNKNOWN` | Cuenta no configurada: no se puede determinar el estado. |
| `UNCONFIGURED` | Control remoto no activado, o vehículo de una **cuenta secundaria** (el control remoto está reservado a la cuenta principal). Valor propio de `remote_status`. |

**Gracia de 1 hora**: un incidente pasajero de red o de servidor deja el estado en `OK`. Solo pasa a
`ERROR` si dura **más de 1 hora**. En cambio, `EXPIRED` se publica **inmediatamente** cuando se
requiere una reconexión manual (cuenta) o cuando hay que reactivar el control remoto, y `ERROR` se
publica **inmediatamente** si el broker rechaza el demonio (fallos de autenticación repetidos).

### Antigüedad de la última sincronización

`last_sync_age` cuenta los **minutos desde la última sincronización correcta del plugin**. Es
distinto del comando «Última actualización», que es la fecha del dato en el lado del vehículo (un
vehículo aparcado en reposo puede tener un dato antiguo aunque la sincronización funcione). Con la
cadencia normal, el valor se mantiene cerca de 0; en **modo privacy**, puede subir hasta ~30 minutos.

### Alerta «fallo de sincronización»

Si ninguna sincronización ha tenido éxito en **3 horas** mientras la conexión a la cuenta está en
`OK`, el plugin publica una alerta «Fallo de sincronización» en el **centro de mensajes**. No se emite
en **modo privacy**, si la **actualización automática está desactivada** para el vehículo o si ha
configurado una **cadencia personalizada**. Se **retira automáticamente** al reanudarse.

### Ejemplos de disparadores de escenario

- Pérdida de conexión a la cuenta: `#[Objeto][Vehículo][Estado conexión cuenta]# != "OK"`
- Control remoto por reactivar: `#[Objeto][Vehículo][Estado control remoto]# == "EXPIRED"`
- Sincronización congelada: `#[Objeto][Vehículo][Antigüedad de la última sincronización]# > 180`

Consejo: `last_sync_age` cambia muy a menudo. Para no recibir avisos en bucle, active la opción de
repetición del escenario en «no repetir», o utilice mejor los estados `connection_status` /
`remote_status`, que solo cambian durante un incidente.

### Página Salud

La página **Salud** de Jeedom muestra los mismos códigos. Durante el periodo de gracia, añade la
mención «degradación transitoria en curso»: el estado sigue en `OK`, pero hay un incidente en curso.

### Comportamientos que conviene conocer

- Un comando de control es **rechazado inmediatamente**, con un mensaje explícito, cuando el demonio
  MQTT está detenido, bloqueado o reconectándose: ya no se envía al vacío. Consulte la página Salud y
  vuelva a intentarlo cuando el demonio se haya reconectado.
- Un incidente de red durante la renovación del token de control remoto **ya no fuerza una
  reactivación**: el token se conserva y se reintenta la renovación.
- `remote_status` en `EXPIRED` puede **resolverse solo en menos de 1 h** cuando hay una renovación
  automática programada (demonio en marcha): no hace falta intervenir de inmediato, salvo que el
  estado persista o que la alerta pida una acción.
- La opción nativa de Jeedom **«Retardo máximo permitido entre 2 mensajes»** del equipo **ya no se
  activa**: los estados se reescriben regularmente. Utilice `last_sync_age` en su lugar.

### Límites de la supervisión

- Los umbrales (1 h de gracia, 3 h para la alerta) podrán ajustarse en una versión futura.
- Tras un **vaciado de la caché de Jeedom**, `last_sync_age` permanece congelado hasta la próxima
  sincronización correcta.

## Límites y buenas prácticas

- **Actualidad de los datos**: la telemetría se obtiene mediante **consultas periódicas** (~5 minutos
  por defecto) — la API de Stellantis no ofrece notificaciones en tiempo real («push»). La
  información mostrada puede, por tanto, tener unos minutos de retraso.
- **Batería de 12 V**: despertar un vehículo (manualmente o mediante el despertar automático
  adaptativo, desactivado por defecto) consume la batería auxiliar de 12 V. Un despertar demasiado
  frecuente puede debilitarla; mantenga la cadencia por defecto salvo necesidad real. El valor que el
  plugin obtiene para esta batería (comando «Batería de 12 V») es un **porcentaje** de carga, y no
  una tensión, a pesar del nombre del campo proporcionado por la API del fabricante.
- **Protección anti-bloqueo**: el plugin aplica deliberadamente cuotas y demoras (cooldowns) en las
  llamadas a la API y en los comandos, para limitar el riesgo de un bloqueo temporal de la cuenta por
  parte de Stellantis. No intente forzar actualizaciones repetidas más allá de lo que ofrece la
  interfaz.
- **Modo privacidad**: si el uso compartido de datos/localización se ha desactivado desde el vehículo
  (ajuste de privacidad de la aplicación móvil), el plugin pasa automáticamente a un modo de menos
  consultas para ese vehículo y señala la situación — **esto no es un fallo del plugin**.
- **Control remoto de una sola cuenta**: los comandos remotos solo funcionan en la cuenta principal;
  las cuentas secundarias permanecen de solo lectura (véase más arriba).
- **Supervisión**: para recibir un aviso ante una pérdida de conexión, base sus escenarios en los
  comandos de estado (sección «Supervisión») en lugar de en el retardo máximo nativo de Jeedom, que ha
  quedado inoperante.
- **API no oficial**: como se ha indicado anteriormente, esta integración puede dejar de funcionar sin
  previo aviso en caso de un cambio por parte de Stellantis.
