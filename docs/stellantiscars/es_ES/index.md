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

![Página de configuración del plugin, los tres pasos completados](images/config-3-cartes.png)

Vaya a `Plugins → Gestión de plugins → Stellantis Cars → Configuración`. La página es un **asistente
guiado**: una barra de progreso en la parte superior indica dónde se encuentra y a continuación se
suceden tres tarjetas. **Solo la marca y el país son necesarios** para empezar: los identificadores
OAuth están integrados en el plugin.

La barra de progreso muestra tres pasos: **Conexión → Vehículos → Comandos remotos**. Un paso
terminado se pone en verde con una marca de verificación; el paso en curso se resalta. Cada tarjeta
lleva una **insignia** de estado. Una tarjeta cuyo paso está terminado se **pliega sola** (un clic la
vuelve a abrir); una tarjeta «Conexión» con error permanece siempre abierta.

Si modifica la marca, el país o un identificador sin **guardar**, la página muestra «Guarde primero la
configuración»: haga clic en **Guardar** antes de continuar.

### Tarjeta 1 — Conecte su cuenta

El título retoma la marca elegida («Conecte su cuenta Peugeot»…). Insignias: **Conectado**, **No
conectado**, **Error de conexión** (existe un token pero el fabricante rechaza la conexión; la causa
se escribe bajo la insignia, por ejemplo identificadores rechazados).

| Campo / botón | Descripción |
|---|---|
| **Marca** | Peugeot, Citroën, DS, Opel o Vauxhall. **Obligatoria**: la lista empieza en «Elija su marca». Determina el servidor de conexión y los identificadores integrados. |
| **País** | Código de país de 2 letras (p. ej. `fr`). Sirve para construir la URL de retorno por defecto y para elegir los identificadores integrados. |
| **1. Preparar la conexión** | Genera el enlace de conexión. Guarde primero la configuración. |
| **2. Abrir …** | Abre la página de inicio de sesión de su marca en una pestaña nueva (en gris mientras no se haya usado el botón 1). La URL de retorno esperada se muestra debajo. |
| **3. Código o URL de retorno** | Zona donde pegar la dirección de la página de error que aparece tras la conexión (recomendado), o solo el código. |
| **4. Validar la conexión** | Intercambia el código por el acceso a su cuenta. |

El procedimiento completo se describe en «Conexión de la cuenta». En la parte superior de la
tarjeta, los pasos a seguir resumen también cómo obtener esta URL en la consola del navegador.

#### Esquemas de URL de retorno por marca

Tras la conexión, la dirección de la página de error empieza por el *esquema* de su marca. La página
lo muestra (campo «URL de retorno esperada», parámetro «Scheme de retorno»).

| Marca | Dirección de retorno por defecto (ejemplo `fr`) |
|---|---|
| Peugeot | `mymap://oauth2redirect/fr` |
| Citroën | `mymacsdk://oauth2redirect/fr` |
| DS | `mymdssdk://oauth2redirect/fr` |
| Opel | `mymopsdk://oauth2redirect/fr` |
| Vauxhall | `mymvxsdk://oauth2redirect/fr` |

### Tarjeta 2 — Recupere sus vehículos

Haga clic en **Sincronizar los vehículos**: el plugin consulta su cuenta y crea un dispositivo por
cada vehículo encontrado. La insignia indica el número de vehículos («2 vehículo(s)») y debajo se
muestra la lista de vehículos («(desactivado)» para un dispositivo desactivado). La página no se
recarga: si se crean nuevos dispositivos, recárguela para verlos.

### Tarjeta 3 — Active los comandos remotos

![Tarjeta 3: activación del control remoto](images/otp-activation.png)

Esta tarjeta desbloquea el control remoto (despertar, carga, bloqueo…). Requiere una activación única
por SMS con el PIN de su aplicación móvil, detallada en «Control remoto». Insignias: **Activo**,
**Caducado**, **SMS enviado — a la espera de activación**, **No configurado**.

Una línea recuerda permanentemente la cuota: «20 SMS de activación de por vida por cuenta (usados:
X / 20) y 6 códigos cada 24 h». Los pasos son:

1. **A. Recibir el SMS**: botón «Enviar el SMS de activación» (se pide confirmación).
2. **B. Introducir el código recibido y el PIN**: «Código recibido por SMS» y «Código PIN de 4
   cifras».
3. **C. Activar**: botón «Activar el control remoto».

Cuando el control remoto ya está activo, la tarjeta indica que una nueva activación solo es útil tras
la caducidad. Cuando está **Caducado**, aparece un botón **Renovar el token remoto** (sin SMS).

### Secciones plegadas

Bajo las tarjetas, tres secciones están **plegadas por defecto**; su título recuerda lo esencial.

| Sección | Contenido |
|---|---|
| **Cuentas secundarias** | Resumen: «ninguno» o «N cuenta(s) configurada(s)». Véase «Cuentas secundarias». Visible una vez configurada la cuenta principal; si no, la página pide configurarla primero (y luego recargar la página). |
| **Opciones** | **Zona del domicilio (geofencing)**: latitud, longitud y radio en metros (150 m por defecto). El resumen indica «Zona de domicilio: definida» o «no definida». Si se dejan vacías, se usan las coordenadas de Jeedom (Ajustes > Sistema > Configuración > Información); marque «No usar las coordenadas de Jeedom» para desactivar. **No mostrar el domicilio en el panel**: oculta el icono de casa del panel «Mis vehículos», visible para los usuarios no administradores. |
| **Parámetros avanzados y solución de problemas** | Véase más abajo. El título recuerda los identificadores en uso: «integrados en el plugin», «personalizados (introducidos o extraídos)» o «ninguno». |

#### Parámetros avanzados y solución de problemas

![Sección «Parámetros avanzados y solución de problemas» desplegada](images/parametres-avances.png)

![Copia de seguridad y restauración de la autenticación](images/parametres-avances-sauvegarde.png)

- **Credenciales OAuth** (bloque «Identificadores OAuth»): Client ID, Client Secret, botón **Extraer
  automáticamente** (véase «Identificadores OAuth»). Nada que rellenar en condiciones normales.
- **Servidores y direcciones**: **URL de redirección** (vacío = valor por defecto de la marca, en
  gris), **URL de la aplicación móvil (avanzado)**, **Host del broker MQTT (avanzado)** y **Puerto del
  demonio (avanzado)**. Déjelos vacíos salvo necesidad concreta.
- **Parámetros técnicos (solo lectura)**: URL de la API, URL de autorización, URL del token, Realm,
  Scheme de retorno, Scope y **Customer ID**. Siguen la marca elegida. El Customer ID se muestra
  **truncado** (solo el principio y el final): basta para comprobar que se ha obtenido. Se recupera
  automáticamente al activar los comandos remotos; antes, la página indica «Aún no obtenido».
- **Solución de problemas**: **Probar la conexión** comprueba el acceso a su cuenta sin crear ningún
  dispositivo y muestra el resultado. Un bloque **Copia de seguridad y restauración de la
  autenticación** permite exportar y luego restaurar su conexión en un archivo cifrado con una frase
  de contraseña (12 caracteres como mínimo, nunca almacenada). Tras una restauración correcta, la
  página se recarga sola. El botón **Exportar el diagnóstico** se describe en «Pedir ayuda».

> **El demonio no arranca: puerto ya en uso.** El demonio escucha en un puerto local, **55009** por
> defecto. Si otro plugin ya usa este puerto, el demonio del plugin que arranca en segundo lugar se
> detiene enseguida: su estado sigue en **NOK** y el log `stellantiscarsd` contiene «Erreur fatale»
> seguido de «Address already in use». Introduzca entonces un puerto libre en **Puerto del demonio
> (avanzado)** (por ejemplo 55019), guarde y reinicie el demonio. El control remoto no funciona
> mientras el demonio está detenido; la lectura de datos no depende de él.

## Identificadores OAuth (Client ID / Client Secret)

Las credenciales **no** son distribuidas por Stellantis: están incrustadas en el APK de la aplicación
móvil de cada marca (en un archivo interno `parameters.json`, bajo las claves `cvsClientId` y
`cvsSecret`), y dependen de la **marca** y del **país** de su cuenta. El plugin incluye los de las
aplicaciones oficiales: **en la mayoría de los casos, no tiene que hacer nada**. Los métodos 2 y 3
solo sirven si el fabricante los cambia.

### Método 1 (por defecto): nada que hacer, identificadores integrados

Elija la **marca** y el **país** (tarjeta 1), guarde y pase a «Conexión de la cuenta»: el plugin usa los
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
necesidad de instalar ninguna herramienta externa. El botón se encuentra en la sección plegada **«Parámetros avanzados y solución de problemas»** (bloque «Identificadores OAuth»):

1. En la configuración del plugin, seleccione la **Marca** e introduzca el **País** (p. ej. `fr`) y
   luego despliegue **Parámetros avanzados y solución de problemas**.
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

El campo **URL de la aplicación móvil (avanzado)** (sección «Parámetros avanzados y solución de problemas», bloque «Servidores y direcciones») permite indicar otra URL de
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

Copie los dos valores mostrados en los campos **Client ID** y **Client Secret** de «Parámetros avanzados y solución de problemas» y seleccione la marca correspondiente al APK utilizado.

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

Una vez guardados la marca y el país, conecte el plugin a su cuenta (**tarjeta 1 — «Conecte su
cuenta»** de la página de configuración). Esta conexión se realiza preferentemente desde un
**ordenador con un navegador que disponga de herramientas de desarrollo**:

1. Haga clic en **1. Preparar la conexión** y luego en **2. Abrir …** (el botón está en gris mientras
   no se haya usado el 1): la página de inicio de sesión de su marca se abre en una pestaña nueva. La
   **URL de retorno esperada** se muestra bajo los botones.
2. Inicie sesión con las credenciales de la aplicación móvil de su marca (correo + contraseña).
   > ⚠️ Las cuentas PSA limitan la **contraseña a 16 caracteres**: si la suya es más larga, la
   > conexión puede fallar en el sitio de la marca.
3. Tras iniciar sesión, el navegador intenta abrir la aplicación móvil (dirección que empieza por el
   *esquema* de su marca, véase la tabla «Esquemas de URL de retorno por marca») y muestra una
   **página de error: es normal**, el navegador no sabe abrir este tipo de dirección. Su dirección
   (que contiene `code=`) no se muestra: obténgala en las herramientas de desarrollo, véase
   «Obtener la URL de retorno en la consola» más abajo.
4. Péguela en el campo **3. Código o URL de retorno** (en su defecto, pegue solo el `code`, 36
   caracteres) y luego haga clic en **4. Validar la conexión** **sin esperar**: el código solo es
   válido unos instantes y es de un solo uso.

<a id="url-retour-console"></a>

### Obtener la URL de retorno en la consola

El navegador no sabe abrir la dirección `my…://oauth2redirect/…?code=…` a la que le redirige el sitio de
la marca: la página no cambia, o muestra un error, y la dirección no aparece. Se encuentra en la pestaña
**Red** de las herramientas de desarrollo. Hay un resumen de este procedimiento en la página de
configuración, en la parte superior de la tarjeta de la cuenta.

**Chrome, Edge (y navegadores basados en Chromium)**

1. Haga clic en **1. Preparar la conexión** y luego en **2. Abrir …**: la página de conexión se abre en
   una pestaña nueva. **No inicie sesión todavía.**
2. En esa pestaña, pulse **F12** (o clic derecho › **Inspeccionar**) y elija la pestaña **Red**
   (*Network*). Marque **Conservar registro** (*Preserve log*).
3. Inicie sesión con normalidad (correo, contraseña) y haga clic en **Continuar** si aparece una página
   de consentimiento.
4. En el campo **Filtro** de la pestaña Red, escriba `oauth2redirect`. Queda una línea en rojo
   (fallida): su nombre empieza por el *esquema* de su marca (por ejemplo `mymopsdk://…`).
5. Clic derecho en esa línea › **Copiar** › **Copiar URL**.
6. Vuelva a Jeedom, péguela en el campo **3. Código o URL de retorno** y haga clic **enseguida** en
   **4. Validar la conexión**.

![Obtención de la URL de retorno en la pestaña Red de Chrome](images/recuperation-url.png)

*Marcas: 1 pestaña Red, 2 Conservar registro, 3 filtro `oauth2redirect`, 4 botón «Continuar» de la
página de consentimiento, 5 línea en error, 6 y 7 clic derecho › Copiar › Copiar URL.*

**Firefox**

1. Mismo inicio: botones 1 y 2, luego **F12** en la pestaña de conexión, pestaña **Red**.
2. En la rueda dentada de la pestaña Red, marque **Conservar registros** (*Persist Logs*).
3. Inicie sesión, filtre por `oauth2redirect` y luego clic derecho en la línea › **Copiar valor** ›
   **Copiar URL**.
4. Péguela en Jeedom y valide enseguida.

**¿No aparece nada con el filtro?** Filtre por `authorize` y seleccione la **última** línea con estado
**302**. En **Encabezados** › **Encabezados de respuesta**, el valor de **Location** es la URL de
retorno: cópielo entero.

**A tener en cuenta**

- El código es **de un solo uso y caduca en pocos minutos**: péguelo y valide enseguida. Si se rechaza
  («código no válido o caducado»), vuelva a empezar desde el botón 1.
- También puede pegar solo el valor del parámetro `code` (36 caracteres), pero es preferible la URL
  completa.
- En el móvil no hay herramientas de desarrollo: haga este paso desde un ordenador.

> Si un mensaje indica un **código rechazado (inválido, caducado o ya utilizado)** o que es necesaria
> una **nueva conexión**, vuelva a lanzar los botones 1 y 2 y pegue rápidamente la nueva URL. Un
> mensaje que mencione el *realm* significa que la **marca elegida no corresponde a la cuenta**.
>
> Si el mensaje indica **credenciales OAuth rechazadas por el fabricante (`invalid_client`)**, no se
> trata de un código caducado: las credenciales utilizadas (integradas o personalizadas) ya no son
> aceptadas. Relanzar la conexión no cambiará nada. Siga «Identificadores OAuth»: actualice el plugin o
> utilice **Extraer automáticamente** (método 2); si había introducido sus propias credenciales,
> compruébelas o vacíe los dos campos. La sección «Parámetros avanzados y solución de problemas» se
> abre entonces sola. Del mismo modo, si la **página de inicio de sesión de la marca** (paso 2) muestra
> un error «cliente desconocido», las credenciales deben revisarse de la misma manera.

La insignia de la tarjeta pasa a «Conectado». Puede comprobar el buen funcionamiento en cualquier
momento mediante el botón **Probar la conexión** de la sección «Parámetros avanzados y solución de
problemas», que muestra el resultado sin crear ningún dispositivo. Después, la **tarjeta 2**
(«Sincronizar los vehículos») crea sus dispositivos. A partir de entonces, el plugin gestiona por sí
solo la renovación del token de acceso. Su sesión se **conserva en la base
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
activación adicional: se realiza en la **tarjeta 3 — «Active los comandos remotos»** de la página de
configuración.

> **Requisito previo**: la cuenta principal ya debe estar **conectada** (sección «Conexión de la
> cuenta» anterior) — el número de teléfono asociado a esta cuenta se utiliza para recibir el SMS de
> activación.

Procedimiento en 3 pasos:

1. Paso **A. Recibir el SMS**: haga clic en **Enviar el SMS de activación** y confirme: se envía un
   SMS con un código al número asociado a su cuenta de marca.
2. Paso **B. Introducir el código recibido y el PIN**: introduzca el código en **Código recibido por
   SMS** y luego su **Código PIN de 4 cifras** (el que utiliza en la aplicación móvil de su marca).
3. Paso **C. Activar**: haga clic en **Activar el control remoto**.

La insignia de la tarjeta pasa a «Activo». La tarjeta recuerda permanentemente su consumo de la cuota
(«usados: X / 20»).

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

En ese caso, la insignia indica «Caducado»: haga clic en **Renovar el token remoto** (botón visible solo en este estado): reutiliza el dispositivo OTP registrado, **sin
nuevo SMS**, y **consume 1 unidad de la cuota de 6 códigos / 24 h**. Repita la activación completa en
3 pasos solo si esta renovación también falla, y **haga enseguida una nueva copia de seguridad**: el
dispositivo OTP cambia con cada código generado, por lo que una copia ya no puede repararlo en cuanto
se ha generado un código después de ella. Además, la restauración nunca sobrescribe el dispositivo
actual: el de la copia solo se prueba si marca la casilla de reactivación del control remoto.

> El control remoto (OTP, comandos) solo está disponible en la **cuenta principal** (la primera
> cuenta configurada) — las cuentas secundarias (sección siguiente) permanecen de solo lectura.

## Cuentas secundarias (multi-marca, solo lectura)

Puede vincular hasta dos cuentas/marcas adicionales, en la sección plegada **«Cuentas secundarias»**
(visible una vez configurada la cuenta principal; si no, recargue la página tras configurarla). Cada
cuenta tiene sus propias tarjetas «Conexión» y «Vehículos»: elija la **marca**, guarde y realice
después la conexión descrita anteriormente — **la marca y la conexión bastan**, se usan los
identificadores integrados. Su zona plegable **«Parámetros avanzados (opcional)»** (identificadores,
URL de redirección, Probar la conexión) funciona como la de la cuenta principal. Estas cuentas
permanecen de **solo lectura** (únicamente telemetría) — no hay activación OTP ni comando remoto
disponible en ellas.

Para **desactivar** una cuenta secundaria, vacíe su **marca Y sus identificadores** (Client ID y Client
Secret): vaciar solo la marca no basta si todavía hay un par de identificadores introducido.

## Funciones disponibles

- **Telemetría**: batería/estado de carga, autonomía (eléctrica, combustible, total), posición GPS,
  kilometraje, estado de puertas/aperturas (puertas, maletero, capó…), presión de neumáticos (alerta),
  mantenimiento (fecha de revisión), temperatura exterior, estado de la alarma (si su vehículo
  proporciona esta información).
- **Comandos remotos** (cuenta principal, tras la activación OTP): despertar, iniciar/detener la
  carga y programación de horario, preacondicionamiento climático, bloqueo/desbloqueo, claxon, luces.
  Según el modelo o la suscripción, Stellantis puede no habilitar algunos servicios (a menudo el claxon
  y las luces): el comando se rechaza y el último comando indica «servicio no disponible para este
  vehículo». El plugin recuerda este rechazo y retira la función de la tarjeta y del dashboard
  (véase [Funciones a distancia](#funciones-a-distancia)).
- **Mapa de posición**: en el dashboard y en la aplicación móvil, el comando «Posición» se muestra como
  un pequeño mapa de OpenStreetMap con un marcador, actualizado con cada nueva posición, y un enlace
  «Ver en el mapa» hacia el mapa completo. Sin posición conocida (nunca recibida, o modo privacidad), el
  mapa se sustituye por «Posición no disponible».
- **Panel de mapa «Mis vehículos»**: un único mapa, accesible desde el menú de inicio de Jeedom, que
  reúne todos sus vehículos.
  - Cada vehículo tiene un color estable (8 colores, repetidos a partir de 8 vehículos). Eliminar un
    vehículo puede desplazar los colores de los siguientes.
  - Un icono de casa marca el domicilio: coordenadas de la sección Opciones > Zona de domicilio, o en su
    defecto las de Jeedom. Marque «No mostrar el domicilio en el panel» para ocultarlo.
  - La leyenda lista los vehículos: un clic centra el mapa en el vehículo y abre su globo. Un vehículo en
    modo privacidad o sin localizar aparece en gris, con «Posición no disponible».
  - El mapa se encuadra automáticamente al abrirse; amplíe con la rueda del ratón.
  - El globo muestra el nombre, las coordenadas, la hora de actualización y los enlaces «Ver en el mapa»
    y geo: (aplicación de mapas del teléfono).
  - El seguimiento es en directo: las posiciones se actualizan sin reencuadrar el mapa.
  - El panel es visible para los usuarios no administradores con derecho de lectura sobre un vehículo.
- **Sobre los mapas**: los fondos de mapa los carga su navegador desde los servidores de OpenStreetMap
  Francia, sin clave ni cuenta. El dispositivo que muestra Jeedom necesita por tanto acceso a Internet,
  y esos servidores reciben la zona mostrada. Si su instalación bloquea las imágenes externas, solo
  quedan visibles las coordenadas y el enlace «Ver en el mapa».
- **Foto del vehículo**: cada vehículo se ilustra, en la lista de dispositivos y en la parte superior
  de su página de configuración (pestaña Dispositivo), con la foto de su modelo cuando la API la
  proporciona, y si no con una insignia con los colores de su marca. Se actualiza en cada
  «Sincronizar los vehículos» (la nueva foto aparece al volver a abrir el vehículo). Una imagen
  colocada manualmente nunca se sustituye. Se requiere Jeedom 4.5 o superior: de lo contrario, se
  muestra el icono del plugin.
- **Geofencing / zona del domicilio**: detección «en casa» / distancia al domicilio (en km), a partir de una
  única zona del domicilio configurada para el hogar.
- **Alertas del vehículo**: notificación genérica de las alertas del fabricante (neumáticos, AdBlue,
  lavaparabrisas, testigos…) en forma de comandos utilizables en escenarios.
- **Estadísticas de carga**: detección de sesiones de carga, energía/duración/coste estimados.

- **Supervisión con escenarios**: tres comandos de estado (conexión a la cuenta, control remoto,
  antigüedad de la última sincronización) para recibir un aviso ante una pérdida de conexión (véase
  la sección siguiente).

![Panel «Mis vehículos»](images/panneau-mes-vehicules.png)

### Tarjeta del vehículo (dashboard y móvil)

![Ficha del vehículo en el dashboard](images/tuile-dashboard.png) ![Ficha del vehículo en móvil](images/tuile-mobile.png)

![Página del equipo: opciones de la ficha y del despertar automático](images/equipement-page.png)

En el dashboard y en la aplicación móvil, cada vehículo se muestra como una **tarjeta** propia del
plugin, en lugar de la lista de comandos habitual de Jeedom. Reúne:

- **Indicador de batería o de combustible** con la autonomía (dos indicadores para un híbrido).
- **Frase de estado** con la frescura del dato, y dos pictogramas de **estado de conexión** en la
  cabecera: la nube con flecha hacia abajo para la **lectura de datos** (cuenta), la nube con flecha hacia
  arriba para el **control remoto** (comandos). Verde = funciona, naranja = incidencia, rojo = reconexión
  necesaria; un pictograma **tachado** indica un canal inutilizable (control remoto no activado por SMS,
  por renovar o reservado a la cuenta principal). Páselo por encima con el ratón para ver el detalle.
- **Foto** del vehículo y **minimapa** de su última posición, con un enlace al mapa completo. El
  minimapa no aparece cuando no se conoce ninguna posición o en modo privacidad.
- **Botón de despertar** (flechas circulares) a la derecha del título: despierta el vehículo y
  actualiza sus datos.
- **Fila de botones redondos**: carga, preacondicionamiento, bloqueo (botón de
  alternancia), claxon, luces. Un botón de alternancia con estado desconocido aparece en gris. **El
  desbloqueo pide confirmación** («¿Desbloquear el vehículo?»). Una línea muestra el **resultado del
  último comando**.
- **Secciones** Recarga, Climatización, Vehículo y Mantenimiento. Mantenimiento se resalta cuando se
  acerca una revisión o hay una alerta activa.

En una **cuenta secundaria** (solo lectura), la tarjeta no tiene botones.

**Opciones por vehículo** (página del equipo, pestaña Equipo):

| Opción | Efecto |
|---|---|
| Ocultar la foto en la tarjeta | Quita la foto de la tarjeta. |
| Ocultar el minimapa en la tarjeta | Quita el minimapa de la tarjeta. |
| Usar el widget estándar de Jeedom | Vuelve al aspecto genérico de Jeedom (una línea por comando). |

En todos los casos, **todos los comandos siguen visibles en la página del equipo y utilizables en
escenarios**: la tarjeta es solo una visualización.

Limitaciones conocidas:

- En Jeedom 4.2 a 4.4, la foto de la tarjeta es el icono del plugin (la foto del modelo requiere
  Jeedom 4.5 o superior).
- Al salir del modo privacidad, el minimapa reaparece en el siguiente cambio de posición o tras
  recargar la página.

### Funciones a distancia

No todos los vehículos abren los mismos servicios a distancia (a menudo el claxon y las luces).
El plugin mantiene para cada vehículo un estado por función: **disponible**, **no disponible** o
**desconocido** (estado inicial).

**Aprendizaje automático**:

- El fabricante rechaza un comando porque el «servicio no está abierto»: la función pasa a
  **no disponible**.
- Se acepta un comando: la función pasa a **disponible**.
- Cualquier otro fallo (cuota, red, demonio detenido, vehículo que no responde...) **no cambia nada**.
- Mientras una función sea **desconocida**, sus botones siguen mostrándose.

**Efecto de una función no disponible**:

- Sus botones se **retiran de la tarjeta**.
- Sus comandos se **ocultan del dashboard**, pero **nunca se eliminan**: siguen siendo utilizables
  en escenarios y visibles en la pestaña Comandos.
- Su ejecución se rechaza con el mensaje «Función no disponible para este vehículo...», **sin enviar
  nada al vehículo ni consumir cuota**.

**Sección «Funciones a distancia»** (página del equipo, pestaña Equipo): muestra el estado de cada
función y ofrece tres botones.

| Botón | Efecto |
|---|---|
| Descubrir las funciones | Prueba el vehículo sin esperar a que use los comandos (véase más abajo). |
| Volver a mostrar todas las funciones | Restablece **todas** las funciones a «desconocido» y vuelve a mostrar los comandos ocultados por el plugin. Ninguna llamada al vehículo. |
| Actualizar | Vuelve a leer el estado de las funciones. |

**Descubrir las funciones**:

- Se pide una **confirmación**: durante el descubrimiento, el vehículo puede **tocar el claxon, hacer
  parpadear las luces y bloquearse**.
- Solo se prueban el **claxon**, las **luces** y el **bloqueo**. El desbloqueo, la carga y el
  preacondicionamiento **nunca** se prueban: se aprenden con el uso.
- **Cada sonda cuenta en la cuota de comandos de la cuenta** (5 cada 20 minutos).
- Una función marcada como **«no probada (cuota)»** no se ha intentado: cuota de la cuenta alcanzada, o
  plazo mínimo entre dos comandos del mismo tipo. Vuelva a lanzar el descubrimiento más tarde.
- Los resultados llegan **en unos segundos**: haga clic en **Actualizar**.

**Condiciones**:

- **Solo la cuenta principal**: una cuenta secundaria (solo lectura) no puede lanzar el descubrimiento.
- Si el **demonio está detenido** o el **control remoto no está activo** (activación OTP), los botones
  están desactivados y se muestra el motivo. Tras iniciar el demonio, **recargue la página**.

**Dos consejos**:

- Tras un descubrimiento, haga clic en **Actualizar antes de guardar** el equipo: de lo contrario, la
  pestaña Comandos mostrada puede volver a mostrar un comando que el plugin acaba de ocultar en el dashboard.
- Un comando que haya **ocultado a mano** en la pestaña Comandos sigue oculto: el plugin respeta su
  elección.

### Despertar automático adaptativo

Opción de la página del equipo (pestaña Equipo), **desactivada por defecto**, reservada a la **cuenta
principal** y que requiere la **activación del OTP** (control remoto). El plugin despierta entonces el
vehículo **solo cuando sus datos no se han actualizado desde hace cierto tiempo**, y ya no según un
reloj fijo.

- **Parado**: despertar tras **1 h** sin actualización. Tras cada despertar sin trayecto ni carga,
  el umbral se **duplica** (2 h, 4 h, como máximo 6 h, o el valor introducido si es mayor). Vuelve a
  su valor base en cuanto el vehículo circula o se carga. Un vehículo aparcado pasa así de unos
  24 despertares al día a unos 4.
- **Con carga activa**: como máximo **cada 30 min** por defecto (ajustable, mínimo 5). Un vehículo enchufado cuya carga ha terminado se
  trata como si estuviera parado.
- **Mínimo de la batería de 12 V**: ningún despertar automático por debajo de este nivel. Un único
  mensaje le avisa; el despertar automático **se reanuda solo** cuando la batería sube 5 puntos por
  encima del mínimo (tras un trayecto o una carga). Sin efecto si el vehículo no informa del nivel de
  su batería de 12 V. El **despertar manual siempre sigue siendo posible**.
- **Ningún despertar automático** en modo privacidad, cuando la sincronización lleva fallando más de
  3 h, ni cuando el control remoto (OTP / demonio) no está disponible.

| Campo | Por defecto | Función |
|---|---|---|
| Umbral de despertar en carga (min) | 30 | Antigüedad máxima de los datos durante una carga activa (mínimo 5). Sin efecto en un vehículo térmico. |
| Umbral de despertar en parada (min) | 60 | Antigüedad de los datos a partir de la cual se despierta un vehículo parado (base de la duplicación). |
| Mínimo de la batería de 12 V (%) | 60 | Nivel por debajo del cual se suspende el despertar automático. |

Deje un campo vacío para usar el valor por defecto.

Las cuotas anti-bloqueo no cambian: **5 despertares por 20 min y por cuenta**, **5 min entre dos
despertares de un mismo vehículo**. Durante una carga activa, el despertar automático puede consumir
gran parte de esta cuota y **hacer que se rechace temporalmente un comando manual**: vuelva a
intentarlo unos minutos más tarde.

### ¿Qué comandos se crean para mi vehículo?

![Pestaña Comandos de un vehículo](images/equipement-commandes.png)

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

### Comando sin confirmación del vehículo

Tras un comando remoto (**despertar manual**, **carga**, **programación de carga**, **preacondicionamiento**,
**bloqueo / desbloqueo**), el vehículo debe confirmar el resultado. Si **no llega ninguna confirmación
final** en unos **5 minutos**, el comando «Último resultado del comando» muestra:

`Sin confirmación del vehículo (comando enviado a las HH:MM)`

en lugar de quedarse indefinidamente en «Aceptado por el vehículo».

- **No es necesariamente una avería.** Un vehículo en reposo profundo a veces ignora comandos; la aplicación
  oficial del fabricante se comporta igual.
- **¿Qué hacer?** Despierte el vehículo (comando «Despertar») y **vuelva a enviar el comando**.
- **Nunca se reenvía nada automáticamente**: solo una acción suya relanza un comando.
- **Confirmación tardía**: si el vehículo responde después, su respuesta **final** (éxito o fallo) **sustituye** el resultado mostrado.
- **Mensaje de ayuda**: aparece un mensaje en el centro de mensajes al **inicio** de una serie de comandos
  sin confirmación. **No se repite** mientras ningún comando haya tenido éxito, y **como máximo una vez cada
  24 h**. **Desaparece** en cuanto un comando tiene éxito.
- **Página Salud**: la línea «Último comando» pasa a **rojo**, con un consejo.
- **No supervisados**: la **bocina** y las **luces** (sin seguimiento de respuesta), así como el **despertar
  automático**. No se muestra ningún resultado «sin confirmación» para ellos.

### Ejemplos de disparadores de escenario

- Pérdida de conexión a la cuenta: `#[Objeto][Vehículo][Estado conexión cuenta]# != "OK"`
- Control remoto por reactivar: `#[Objeto][Vehículo][Estado control remoto]# == "EXPIRED"`
- Sincronización congelada: `#[Objeto][Vehículo][Antigüedad de la última sincronización]# > 180`

Consejo: `last_sync_age` cambia muy a menudo. Para no recibir avisos en bucle, active la opción de
repetición del escenario en «no repetir», o utilice mejor los estados `connection_status` /
`remote_status`, que solo cambian durante un incidente.

### Página Salud

![Página Salud de Jeedom, fila del plugin](images/sante.png)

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
- El plazo de **5 minutos** antes de «Sin confirmación del vehículo» es un valor inicial, que podrá
  ajustarse en una versión futura.
- Tras un **vaciado de la caché de Jeedom**, `last_sync_age` permanece congelado hasta la próxima
  sincronización correcta.

## Pedir ayuda

Para que puedan ayudarle en el foro o en GitHub, adjunte un **diagnóstico**: un archivo de texto anonimizado generado por el plugin. Siga estos pasos en orden.

1. **Ponga el log del plugin en Debug**: página del plugin (Plugins → Gestión de plugins → Stellantis Cars), recuadro «Logs», nivel Debug, y luego Guardar. Después **reinicie el demonio**: solo lee su nivel de log al arrancar.
2. **Reproduzca el problema** y **anote la hora**. Si el plugin acaba de actualizarse, espere a una actualización (hasta 5 minutos): sin ella, la última respuesta del vehículo aún no está disponible en el diagnóstico.
3. **Exporte justo después**: Configuración del plugin → **Parámetros avanzados y solución de problemas** → **Solución de problemas** → **Exportar el diagnóstico**. Solo se copian las **últimas 400 líneas** del log del plugin y las **últimas 200** del demonio: exportar tarde hace perder el incidente.
4. **Revise el archivo** antes de enviarlo. El enmascarado es automático pero heurístico: puede dejar pasar información que usted considere personal.
5. **Adjúntelo a su mensaje** con la descripción del problema y la **hora** anotada en el paso 2.
6. **Restablezca el nivel de log por defecto** (el modo Debug sobrecarga los logs).

| Enmascarado | Conservado |
|---|---|
| Tokens y secretos, correo electrónico, teléfono, Customer ID | Estados, horarios, versiones |
| VIN (solo permanecen los 4 últimos caracteres) | Códigos de error |
| Coordenadas GPS y zona de casa | |
| Nombre del vehículo (sustituido por «Vehículo #n») | |

Garantías: no se envía nada automáticamente, el plugin no llama ni a la API ni al vehículo para construir el archivo, y no se conserva nada en el servidor. El botón está reservado al administrador.

## Límites y buenas prácticas

- **Actualidad de los datos**: la telemetría se obtiene mediante **consultas periódicas** (~5 minutos
  por defecto) — la API de Stellantis no ofrece notificaciones en tiempo real («push»). La
  información mostrada puede, por tanto, tener unos minutos de retraso.
- **Batería de 12 V**: despertar un vehículo (manualmente o mediante el despertar automático
  adaptativo, desactivado por defecto) consume la batería auxiliar de 12 V. Un despertar demasiado
  frecuente puede debilitarla; mantenga los umbrales por defecto salvo necesidad real. El despertar automático solo se activa si
  los datos están obsoletos y **nunca por debajo del mínimo de la batería de 12 V** (60 % por
  defecto, véase «Despertar automático adaptativo»). El valor que el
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
