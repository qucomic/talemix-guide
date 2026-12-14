# Autenticación de reglas v1

Este protocolo se utiliza para la cuenta del sitio, no para el sistema de cuenta iKan. Sólo una sesión actual se guarda para cada regla; la contraseña es predeterminada y sólo se encripta después de que el usuario la haya abierto por iniciativa propia. El nuevo certificado está escrito a la Plataforma de Almacenamiento Seguro, Regla JSON sólo guarda el método de autenticación.

## Ubicación del editor

Tanto el teléfono móvil como el extremo de escritorio pueden editar el objeto de autenticación completo en " Editar reglas login " , configuración de certificador (JSON) " ; el botón de ayuda para explicar el campo de protocolo. `auth` se traerá automáticamente, excepto con la edición 'JSON 'y dejar vacío o llenar `{}` para eliminar la configuración. JSON, no objeto, versión sin soporte del protocolo y la estructura superior incorrecta evitará que la regla original sea salvada y preservada.

Sólo el método de autenticación se llena aquí, sin la contraseña real o Token; la prueba real se mantiene independientemente a través de las Reglas de Acceso.

## Inicia sesión mínima API

A continuación, `auth` Objeto se puede colocar en la regla iKan normal. Ejemplo utiliza ejemplo.com, donde la dirección actual debe ser configurada de acuerdo con el sitio de destino.

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` Apoyo actual único `1`, otras versiones claramente reportan errores. La entrada es `api`、`manual`、`webview`; varios puntos de acceso son seleccionados por el usuario.API No es necesario para iniciar sesión `loginUrl`，`fields` Es... `name` es el nombre del campo de presentación. La solicitud de inicio de sesión fusiona el campo de mesa después del cálculo del encabezado dinámico a JSON Sumisión de codificación; visible Content-Type conserva los valores originales y se llena de tipo predeterminado sólo cuando falta (algunos sitios verifican el caso charset);`encoding: "form"` Cambio UTF-8 Código de formulario, mantener las citas,`&`, chino, etc.`request` Uso existente URL / objeto de petición / `@js:` Sintaxis de direcciones, soporte `loadJs` y CryptoJS. No deletree una cadena de contraseña en la JS.

## Ripping and pre-requesting

El artículo de extracto es compatible con un certificado interno de identificación, `name` y el predeterminado para `required` es `true` . `persist: false` indica que se utiliza sólo para este proceso; el predeterminado para la retirada de inicio de sesión regular es permanente y la pre-requisición es ad hoc.

| `source` | Configuración | Fuente |
| --- | --- | --- |
| `body` | `path` | JSON respuesta a petición de autenticación del cliente |
| `header` | `key` , opcional `path` | Cabecera de respuesta de autenticación del cliente, el nombre no es sensible al caso; `path` cabecera de pares JSON |
| `cookie` | `key` | API Responde a Set-Cookie, o controlado WebView a la fuente actualmente permitida Cookie |
| `localStorage` | `key` , opcional `path` | Controlado WebView Fuente permitida actual |
| `sessionStorage` | `key` , opcional `path` | Controlado WebView Fuente permitida actual |
| `manual` | `name` Campos correspondientes | Computación manual de interfaz nativa |

`path` Sendero de punto de soporte (%1) `data.token` y JSONPath ( `$.data.token` . El valor de almacenamiento es JSON Primera lectura de la cadena `key` Otra vez. `path` El campo interno debe ser una prueba de que está vacío y no se le permite iniciar sesión.

El nivel superior `prepare` es un máximo de cinco solicitudes secuenciales: cada una contiene `request` , opcional `success` y `extract` . La cookie pre-requisada ahorra en la sesión de reglas correspondiente y el valor provisional extraído de CSRF se puede inyectar en la cabeza o el cuerpo de la siguiente solicitud por `{{csrfToken}}` . La referencia es reemplazada por el cliente al final del script y no se proporciona como una auténtica variable global JS.

`manual` Declaración de entrada `fields` y `extract`Por ejemplo, uno `name: "accessToken"` . La caja de entrada tipo contraseña y la entrada de extracto con el mismo nombre.`webview` Declaración de entrada `url`Exacto `origins` con la entrada del extracto; el usuario haga clic en " Finalizar Iniciar sesión " para activar la extracción.WebView Lea dentro de la fuente permitida para evitar el salto a fuente no declarada. Diferentes reglas utilizan sesiones de navegador temporales aisladas.iOS/macOS Desde el Privado actual WebView No se puede abrir mensaje HttpOnly;Android/Windows actualmente lee sólo la página actual en Cookie, no extraíble HttpOnly. El cliente no regresa al repositorio global de cookies. El navegador externo del sistema y la página web de terceros son gratuitos.XHR El mensaje de texto, el escaneo y el código de autenticación del sitio web pueden ser consultados por el usuario en el sitio web. API El desafío de varios pasos está fuera del alcance del período actual.

## Entrada de registro opcional y contraseña de cuenta

Configurar la opción `registration` en `auth` , separada de la entrada `entries` :

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

Cuando se configura válida, la página de inicio de sesión muestra un "número de cuenta de registro" ; se oculta cuando no se configura. URL debe ser un absoluto HTTPS dirección dentro de la fuente permitida; `origins` contiene protocolos, nombres de dominio y puertos con precisión, y no se puede rellenar en ningún camino. Una lista visible de fuentes es necesaria cuando se requiere verificación de recursos cruzados. WebView, limitando la navegación de la página, prohibiendo nuevas ventanas y no inyectando documentos de inicio de sesión existentes; no intercepta ni extrae una respuesta de red de registro, no lee la contraseña de registro, no determina automáticamente el éxito, no inicia sesión, y el usuario vuelve a iniciar sesión después de la terminación. Esta configuración no incluye la fuente registrada en el rango de inyección de Token. Cuando una página web registrada no se confirma, no crea un enlace registrado.

API El formulario original proporciona dos conmutadores de fin de cliente sin añadir campos de regla: Recuerde la apertura predeterminada de la cuenta y el cierre predeterminado de la contraseña. Sólo después de la entrada es exitoso ahorra el campo marcado; la contraseña se oculta y no se presenta automáticamente la próxima vez sólo prefijos. Los cambios de conmutación pueden eliminar inmediatamente el campo guardado y no capturar la entrada pendiente. `login-forms` Almacenamiento seguro de espacios de nominación, separa la entrada de inicio de sesión de la entrada y une el objetivo de inicio de sesión; no aparece en las reglas, archivos de exportación, scripts o registros. Salida de inicio de sesión y eliminación de las reglas limpia todas las formas de memoria de la regla. La página web, entrada manual Token no muestra los dos interruptores.

El acuerdo por defecto de contraseña sigue siendo válido, y la única nueva excepción es la iniciativa del usuario para abrir la contraseña Recordar; el archivo de página cambiará con el interruptor. La ayuda del editor de reglas de autenticación sincroniza estos campos. Después de cargar el código actualizado, vuelva a introducir la página de inicio de sesión para inicializar el nuevo formulario.

## Uso y refresco de certificados

`inject` Para cada solicitud especificada, `header` , `template` , HTTPS `origins` y opcional `pathPrefix` . El valor original es `{{accessToken}}` , Bearer utiliza `Bearer {{accessToken}}` , Cookie puede utilizar `header: "cookie"` y la plantilla `sid={{sessionId}}; csrf={{csrfToken}}` . Múltiples certificados se pueden combinar en una plantilla. Sólo se envía dentro del protocolo declarado, nombre de dominio, puerto y rango de ruta se permite, y CDN es necesario configuración de reinicio.

El orden de ejecución es " Generar solicitudes reales y firmas dinámicas. Cliente inyecta la prueba para enviar. La cabeza dinámica se niega a enviar cuando el cabezal de autenticación es el mismo que el cabezal de autenticación, previniendo la superposición silenciosa. Contenido regular/autenticación HTTP no redirige automáticamente (incluidos los co-fuentes) cuando solicitan llevar el cabezal de autenticación, las reglas deben proporcionar un final HTTPS dirección; salto no autentificado de fuente cruzada elimina la cabeza de la solicitud original. Búsqueda, descubrimiento, directorio, texto corporal y imagen utiliza el UACP canal; el objeto de la imagen sólo declarará la cabeza independiente que la imagen realmente necesita y no copiará API autorización.

`check` consta de `request` , `success` ; sólo se guarda mediante la prueba después de la extracción de un certificado. Condiciones se pueden especificar como HTTP `status` o como respuesta `path` + `equals` / `nonEmpty` . HTTP non-2x siempre ha fallado. `expired` utiliza el mismo formato de condición y se considera inválido sólo si se combina claramente; no define todos los 403 o persing errores como no .

Facultativo `refresh` También incluye `request`、`success`、`extract`. La misma regla se comparte con una solicitud de una respuesta token refrescante y tardía con certificados actualizados. Repeticiones automáticas hasta un máximo, sólo una vez GET/HEAD；POST Los efectos secundarios de inicio de sesión, compra, etc. no se restablecen automáticamente. `retryRequest`, es una norma de dirección de solicitud que revaloriza;`result` Es la petición original. `{url, method, headers, body}`, el tiempo/nonce/signature debe ser recreado. Se pide al llamante que regrese cuando no se proporciona la entrada de re-signación. Refresh no retrace; error de red no elimina directamente el documento.

Vídeo original autenticación de acceso en línea a través CIRL: El jugador recibe sólo direcciones de capacidad aleatorias y no recibe prueba de estación. Los medios de comunicación de enlace directo de la gama / Si-Range, HEAD e información sobre el estado por transmisión; HLS master lists, sublists, fractions, initialization resources and keys URL son reescribidos al agente para resolver el camino relativo con la dirección final de la lista. Cada recurso real y cada redirección se re-apoya de acuerdo con un rango de fuente claro; HTTPS las bajas se niegan a través de las fuentes. El canal no escribe Token a los medios URL, descargar las descripciones de curriculum vitae o los índices de caché, y cerrar el agente cuando el jugador destruye, cambia la fuente o no se inicializa. HLS list cap 2 MiB, cada sesión de radiodifusión tiene un máximo de 16384 recursos; no hay soporte para el protocolo de reproductor adicional DRM.

Descarga de enlace recto, HLS lista/score/key download and online play of proxy common resources autentication tube lines. Streaming resources are based only on a clear HTTP,`expired.status` activar para refrescar y no leer el código de negocio de juicio de texto binario; la configuración de fallos con las condiciones de texto no activa refrescante en este canal. GET/HEAD, que es refrescante y reinterpretado al máximo una vez, y Range; POST Las firmas dinámicas siguen sujetas a reglas que proporcionan la lógica de las solicitudes que pueden ser reclamadas y no pueden ser selladas a la cabeza de los medios.

`logout` Configura las solicitudes de salida remota. La salida primero elimina los certificados locales, corresponde a las cookies y las sesiones de la página web, cancela el inicio de sesión / refrescante hacia atrás, e intenta salir en un extremo remoto; el fracaso sugiere que las sesiones remotas no pueden ser revocadas. Eliminar reglas también limpiar evidencia. El almacenamiento seguro puede reanudar las sesiones después de reiniciar.

## Reglas antiguas y exportación

El viejo `cookies` todavía puede ser importado y utilizado para las viejas reglas, y los campos compatibles se mantienen con códigos de base. Cookie de la nueva web login se guarda en una sesión de seguridad independiente y no más se escribe en las reglas. Utilice una marca de retiro visible después de la salida para evitar que la vieja preset Cookie se vuelva a activar automáticamente. Las reglas orientadas al usuario exportan la eliminación predeterminada del viejo `cookies` , así que el archivo compartido no lleva el código gráfico antiguo

No registre la respuesta original de autenticación, cuerpo de solicitud, cookie, autenticación o prueba manual en el registro. La autenticación no indicaba el uso de la información controlada y no mostraba el texto original de final de servicio de la posible contraseña de eco/Token.

### Declara que se requiere el login

`auth.requiredFor` es un array de cadena opcional. Por ejemplo, limitar la búsqueda a:

```json
{"version": 1, "requiredFor": ["search"]}
```

Apoyos `discover` (descubrimiento), `search` (búsqueda), `detail` (detalles) `chapter` (catalogo), `content` (texto corporal) y `all` (todas). Múltiples operaciones se pueden combinar. Las omisiones o los arrays vacíos continúan con el comportamiento antiguo y no serán interceptados activamente. Los detalles se cargan actualmente a través de solicitudes de directorio, por lo que las solicitudes del directorio satisfacen tanto los detalles como las solicitudes del capítulo. `lock` no se añade VIP a la presentación.

Configurar simultáneamente `auth.entries` O viejo. `loginUrl` Como punto de entrada para el login. La antigua página web sólo puede ser declarada `auth.version` , `requiredFor` y opcional `registration` , Cookie continúa siendo guardada independientemente por el cliente. El cliente insinúa actualizar las reglas cuando se solicita el login pero el acceso está desaparecido.

El cliente comprueba los documentos de inicio de sesión local antes de la solicitud; "ir login" se muestra cuando no hay prueba, y " login" se muestra cuando hay una vuelta clara. Cuando el login es exitoso, volver a la página original y probar de nuevo, y cancelar no activa una reingresación. Las búsquedas multifunción sólo indican la fuente afectada, y otros resultados continúan mostrando. Ellos no serán genéricos 403 o más VIP bloqueo para asumir que el inicio de sesión es inválido; configurado `expired` La condición todavía se utiliza para reconocer el período de sesiones como inválido.


### Unified web login a auth

La nueva regla ya no configura el nivel superior `loginUrl` . El sitio de código de autenticación utiliza la sesión completa de cookies:

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` y `extract` Crowding cruzado; no llenando la cookie real. HTTPS saltos de página web se pueden preservar; los recursos cruzados o las rebajas no se permiten llevar sesiones de inicio de sesión. Nombre normal es Cookie/ localStorage El método de retiro sigue siendo el mismo.

Viejo. `loginUrl` clasificado automáticamente `auth.entries` en materia de importación, lectura y edición de bases de datos; `entries` se ha dado prioridad, y la migración no cambia su configuración o el rango de almacenamiento Token. Cookie puede seguir siendo utilizado directamente en la página de inicio de sesión en el antiguo almacenamiento seguro. La antigua regla presets Cookie 's primer uso para transferir almacenamiento seguro, y los datos compatibles internos se mantiene para evitar que la migración se pierda; la prioridad de la etiqueta de salida se da y nunca entra en la exportación pública. URL o cajas de entrada de cookies.


### Valores predeterminados del formulario de inicio de sesión por API

`auth.entries[].fields[].defaultValue` es una cadena opcional usada sólo para el prefilado inicial de formularios de inicio de sesión para API :

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

Los segmentos de tabla anteriores en el portal todavía requieren que las reglas reales sean configuradas. La contraseña de la cuenta predeterminada es información que se comparte públicamente con las reglas y se utiliza sólo para cuentas compartidas que el autor pretendía proporcionar; `secret` esconde sólo cajas de entrada y no cifra el contenido de las reglas. El cliente muestra "una cuenta compartida proporcionada por la fuente, modificada por sí mismo" y el usuario puede modificar o vaciarla, y debe hacer clic automáticamente en el acceso.

Las formas personales guardadas o los conmutadores de memoria establecen prioridad: la contraseña se mantiene vacía sólo cuando se guarda el número de cuenta, y la contraseña compartida no se mezcla; ni reingrese ni rellene el valor predeterminado después de que se cierra la memoria. Ni cambios, vacíos o cambios en la configuración de memoria en la página actual activan la refilización. Los autores añaden o modifican defaultValue no invalidan las formas personales existentes o los documentos de autención.
