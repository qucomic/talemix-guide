# Referencia de campos

Esta página enumera los campos del actual modelo `Rule` por fase de implementación. Una cadena vacía usualmente indica que la capacidad no está activada o que el valor predeterminado no se utiliza.

## Campos básicos

| Campos | Tipo | Función |
| --- | --- | --- |
| `id` | String | El único identificador de reglas debe ser rellenado. La regla existente puede ser anulada por la misma importación de ID. |
| `name` | String | Las reglas muestran el nombre, que debe ser rellenado. |
| `author` | String | Autor de las reglas. |
| `host` | String | La dirección raíz del sitio es también una de las bases para el relativo URL . Se recomienda completar por `https://...` . |
| `backupHosts` | Los mismos arrays de fuente de espejo, con un máximo de 8. Soporte co-detección, cache, recheck de fallo y fijación manual; no compartimiento automático del modo de inicio de sesión. [Nombre del dominio](10-backup-hosts.md)。 |
| `icon` | String | regla icono URL , que puede ser una dirección relativa. |
| `group` | String | Grupo de reglas. |
| `contentType` | Int/string | El tipo de contenido se muestra en la tabla siguiente. |
| `enabled` | Bool | Si la regla está habilitada, por defecto `true` . |
| `createTime` | Int | Crea metadatos de tiempo. |
| `modifiedTime` | Int | Modifica los metadatos de tiempo. |
| `sort` | Int | El pedido predeterminado para la primera importación sigue la vieja semántica: cuanto mayor es el valor, mayor es. El pedido posterior es ajustado por el usuario en la parte superior de la página de gestión de reglas o por arrastrar. Repetir la actualización de importación y suscripción no sobreescribir el orden local. |
| `viewStyle` | Int | El estilo de visualización predeterminado para la primera importación. Después de que el usuario ajuste la aplicación, las actualizaciones de importación y suscripción repetidas no sobrescriben la selección local. |
| `postScript` | String | Notas/metadatos compatibles; no se ejecuta actualmente como un back-script para el proceso de resolución maestro. |
| `subscriptionId` | String | El valor de correlación interna de la suscripción a la que pertenece la regla. |
| `editProtection` | Asunto | La regla edita información protegida, generada por la aplicación y no se recomienda para la escritura escrita a mano. |
| `itemOpenMode` | String | `detail` (por defecto) entra en detalles; `directContent` abre el lector o el reproductor directamente de búsqueda o descubrimiento y salta el directorio. |

### `contentType`

| Números | String | Índice |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | Fotos cómicas |
| `1` | `novel` / `文字` | Novela. |
| `2` | `video` / `视频` | Video |
| `3` | `audio` / `音频` | Audio |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | Contenido mixto |

## Solicitud mundial contra JavaScript

| Campos | Función |
| --- | --- |
| `userAgent` | Esta regla HTTP solicita a Usuario-Agent. Usted puede llenar la cadena UA normal; también puede llenar la cadena de objetos JSON cuando usted es compatible con la antigua regla como el encabezado de solicitud global para todas las solicitudes de la regla, que está cubierto por el mismo nombre del objeto solicitado `headers` . |
| `cookies` | Únicamente compatible con las viejas reglas; actual Cookie guarda en la gestión de inicio de sesión del cliente y las páginas de edición normales y reglas de intercambio ya no se utilizan. |
| `auth` | Configuración de autenticación armonizada; las direcciones de acceso web se configuran en el portal `webview` en `entries` . Ver más detalles. [Configuración de autenticación](09-authentication.md)。 |
| `loginUrl` | Campo antiguo, sólo importa compatible; asignado automáticamente a `auth.entries` y la nueva regla ya no se genera. |
| `fetchMode` | `http` o `webview` . `webview` utiliza una sesión del navegador para obtener la renderización de HTML , que conserva la autenticación/Cookie. |
| `useCryptoJS` | Sí. `true` Tiempo de precarga de contenidos CryptoJS . El campo ejecutable común aparece `CryptoJS` Siempre es automático, pero las nuevas reglas dependen de él. CryptoJS Debe ser claramente definido como `true` . |
| `loadJs` | Código JavaScript que se ejecuta una vez al iniciar la sesión de la regla para definir funciones y constantes compartidas. |

`fetchMode: webview` Actualmente solo se admite la navegación GET, y POST / PUT con cuerpo no es compatible. [Modo WebView](02-address-and-request.md#webview-mode)。

## Campo de búsqueda

| Campos | Función |
| --- | --- |
| `enableSearch` | Ya sea para habilitar la búsqueda, por defecto `true` . |
| `searchUrl` | Búsqueda de reglas de la dirección en la primera página, común `keyword` y `page` . |
| `searchNextUrl` | Búsquedas para la siguiente página. Puede ser un selector de enlaces en la página o una plantilla de dirección. |
| `searchList` | Tome una lista de los nodos de trabajo de la respuesta de búsqueda. |
| `searchName` | Nombre del trabajo, necesario. |
| `searchResult` | La dirección de la página del trabajo, que también puede ser una dirección de capítulo o un enlace multimedia en modo directo, es necesario. |
| `searchTags` | lista de fichas. |
| `searchCover` | Busca portada. Puedes devolver objetos normales URL , `URL + headers` , original AES , o un recurso de imagen JS. |
| `searchAuthor` | Autor. |
| `searchStatus` | Estado de serialización/terminación, etc. |
| `searchChapter` | El nombre más reciente del capítulo. |
| `searchDescription` | Introducción. |

## Found Fields

Las reglas para tomar valores para `discover*` son compatibles con el mismo nombre `search*` campos.

| Campos | Función |
| --- | --- |
| `enableDiscover` | Ya sea para habilitar encontrado, por defecto `true` . |
| `discoverUrl` | Las reglas de clasificación y dirección se encontraron para apoyar la selección de grupo del legado `::` , `@js:` , `@@DiscoverRule:` y la selección de grupo de `@@DiscoverRule:` + `groups` . |
| `recommendUrl` | Seleccione el corto juego para recomendar la primera solicitud y aceptar URL , el objeto de la solicitud o la JS. Se da prioridad a la entrada de clase predeterminada. |
| `recommendFeed` | Opcionalmente, puede recomendar de forma independiente resolución, obras de mapa, vista previa, conjunto completo y cursor. Sólo las entradas de configuración se utilizarán para `discover*` . Ver más. [La recomendación del juego corto.](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | Encuentra la siguiente página del Selector de Enlace o plantilla de dirección. |
| `discoverList` | Lista de nodos de obras. |
| `discoverName` | Nombre del trabajo, necesario. |
| `discoverResult` | La dirección de la página del trabajo, que también puede ser una dirección de capítulo o un enlace multimedia en modo directo, es necesario. |
| `discoverTags` | lista de fichas. |
| `discoverCover` | Encontramos la cubierta. Utilice el mismo protocolo de recurso fotográfico como `searchCover` . |
| `discoverAuthor` | Autor. |
| `discoverStatus` | Estado. |
| `discoverChapter` | El nombre más reciente del capítulo. |
| `discoverDescription` | Introducción. |

### Formato Legado para `discoverUrl`

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

El formato de dos párrafos `频道::URL` también está disponible, en cuyo punto el nombre de clase es predeterminado para ser " Todos " . Múltiples líneas están rotas o separadas por el legado `&&` .

## Directorio de campos

| Campos | Función |
| --- | --- |
| `enableMultiRoads` | Ya sea para habilitar o no un directorio multilineal. |
| `chapterUrl` | La dirección de la página del directorio. |
| `chapterNextUrl` | La siguiente página del selector del directorio o plantilla de dirección. |
| `chapterList` | lista de nodos del capítulo. |
| `chapterSourceOrder` | El orden original del directorio completo del sitio: `asc` (por defecto, viejo a nuevo) o `desc` (nuevo a viejo). Aplicar para convertir a la sintaxis de lectura correcta cuando se carga el directorio. |
| `chapterName` | Nombre del capítulo, necesario. |
| `chapterResult` | puede devolver la dirección, ID o cadena estructurada para `contentUrl` ; al menos uno con `chapterPayload` . |
| `chapterPayload` | Capitulo de datos incrustados. Utilice la respuesta del directorio a una situación que ya contiene el cuerpo, lista de fotos o la información de juego; y `chapterResult` Al menos uno. |
| `chapterLock` | capítulo bloquea la cadena de estado. |
| `chapterRoads` | Lista de nodos multilínea. |
| `chapterRoadName` | Nombre de línea actual. |
| `chapterCover` | El mismo protocolo de recurso fotográfico se utiliza para buscar / descubrir la cubierta, y para encontrar el cuerpo de cómics. |
| `chapterTime` | Mantiene/campos compatibles; el mapa del directorio maestro actual no consume ese valor. |

Cuando se abren múltiples líneas, se obtiene cada línea primero con `chapterRoads` , y luego se implementa `chapterRoadName` y reglas de capítulo dentro de la línea actual.

`chapterSourceOrder` Describe el orden fuente de todo el directorio (incluyendo todas las páginas). No utilice
`@css:...@[-1:0]` Lo reemplaza: Esta operación sólo revierte los nodos obtenidos por el primer elegidor actual y en el directorio breakout se convierte en "por página en reversa y entre páginas en el mismo orden".

## Segmento de texto positivo

| Campos | Función |
| --- | --- |
| `contentUrl` | El texto solicita la dirección. Sólo si `chapterPayload` no tiene un resultado válido; el blanco es utilizado directamente por `chapterResult` . Devoluciones `null` o `{skip:true}` pueden saltar la solicitud. |
| `contentNextUrl` | La siguiente dirección en el cuerpo es para el caso en que el mismo capítulo se divide en múltiples páginas. |
| `contentItems` | Novel devuelve la lista de texto, cómics devuelve imágenes por página URL /foto objetos, ver[Líneas y dibujos cómicos-foto](06-images-and-transforms.md#manga-image-lines), el vídeo devuelve la dirección de juego, el objeto de recurso de vídeo o la matriz de recursos, ver[Recursos de vídeo y claridad](#video-resources); Audiencias[Audio Play Resource](#audio-playback)。 |
| `mangaQualityLines` | Los cómics opcionales se pueden mapear. La primera prioridad se da mediante el uso de `smooth` y `clear` , respectivamente, para citar las imágenes ordenadas `line` ID. |

La entrada de texto se determina en el siguiente orden:

1. `chapterPayload` Resultado eficaz: Pasar la solicitud de texto como `result` de `contentItems` ;
2. De lo contrario, `contentUrl` no vacío: ejecución de la solicitud de texto;
3. De lo contrario, `chapterResult` , mantener las viejas reglas compatibles.

<a name="audio-playback"></a>
## Audio Play Resource

En el lado móvil, puede reproducir canciones, podcasts y libros de sonido con `contentType: "audio"` . Conjuntos de audio individuales `itemOpenMode: "directContent"` . Cuando `contentUrl` y `contentItems` quedan vacíos, la dirección de resultado de la lista o `chapterResult` se utiliza directamente como la dirección de los medios. Los multisets utilizan el modo predeterminado `detail` y generan la lista con los campos de capítulo existentes.

`contentItems` Devoluciones URL cuerda o `{url, headers}` objeto, e. g. `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}`, si necesita descifrar el audio de una página o interfaz. La dirección relativa se basa en la dirección solicitada para descifrar el recurso, y la primera válida HTTP (S) dirección por conjunto se muestra por defecto. Cuando usted devuelve múltiples direcciones, puede rellenar `line`Por ejemplo. `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]`, el extremo móvil proporciona un interruptor de sonido. El objeto de recurso también puede regresar `cover` (descubrimiento) URL) y `lyrics` (LRC o texto llano). Estos atributos vuelven con recursos de audio.

- `line` es el nombre de sonido, rellenado por el audio realmente devuelto desde el sitio. El vídeo 's `qualityHeight` se utiliza para la resolución de píxeles y no participa en la selección de sonido de audio.
- `headers` es el jefe de la solicitud de medios. `cover` se puede utilizar para abordar el texto de la letra `lyrics` .
- Los juegos de caches y descargas sin conexión son gestionados por un extremo móvil, y la regla no requiere la declaración del campo correspondiente. El extremo de escritorio actualmente proporciona sólo consejos de entrada de audio.

## Campos abandonados

De las antiguas reglas `enableUpload` , `searchItems` , `discoverItems` y
`chapterItems` será ignorado silenciosamente cuando se importa, y estas claves no serán incluidas cuando se exporten las nuevas reglas.
Utilice la lista de nodos descriptivos para `searchList` , `discoverList` y `chapterList` , respectivamente.

Ejemplos de texto en línea:

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

La variable para la fase de texto está acordada: `result` es el resultado de `chapterPayload` , `lastResult` es
`chapterResult` , `baseUrl` es la dirección de la tabla de contenidos que dio lugar al capítulo. `chapterPayload` proporciona sólo la entrada de desciframiento.
Ninguna regla `contentItems` será cubierta o reescrita.

Cuando `chapterResult` está vacío y `chapterPayload` tiene un valor, aplicar la cadena de estabilidad de Payload como
Compatibilidad de los resultados del capítulo, por lo tanto la fase de texto `lastResult` También se puede leer la cadena. Se sugiere que la carga útil sigue siendo adicional cuando es grande
Proporciona un corto, estable y sólo `chapterResult` para facilitar la lectura de los registros y el índice de caché.

<a name="video-resources"></a>
### Recursos de vídeo y claridad

`contentItems` de las reglas de vídeo ( `contentType: 2` ) puede devolver URL , `URL@headers{...}` , objetos de vídeo con `url` , o conjuntos de estos valores. La dirección relativa es analizada por el motor según la fuente actual del cuerpo. Las reglas para devolver sólo una dirección se pueden seguir.

Cuando hay varias direcciones de juego en el mismo set en la misma línea, dejar `contentItems` . Ejemplo: JavaScript Expresión, reglas completas JSON Medium `contentItems` El valor es una cadena.

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- `qualityHeight` es el número entero positivo de cada recurso de vídeo en píxeles. El cliente muestra `720` , `1080` como `720P` , `1080P` . Utilice la resolución realmente proporcionada por el sitio.
- El primero de los arrays es la dirección de juego predeterminada. El cliente mayor que ya soporta el array de recursos de vídeo leerá el primero, según el cual puede organizar una dirección predeterminada mejor compatible.
- Cada dirección tiene su propio. `headers` , `format` , `variant` o `transform` . Si está disponible `variant` , la misma versión media del mismo conjunto debe ser firmada con un signo estable URL El marcador también se seguirá utilizando cuando se actualice.
- Multi-líneas se pueden utilizar para cambiar a un directorio de playbook independiente. Diferentes resoluciones del mismo conjunto se devuelven de `contentItems` , y secciones, líneas y campos de nivel superior regla pueden seguir la configuración.
- Una sola dirección de HLS Master puede ser devuelta y la pista interna puede ser leída por el jugador. Si múltiples ranuras tienen direcciones separadas, utilice la matriz de recursos. Puede seleccionar la ranura de la dirección primero, y la dirección seleccionada es HLS Master antes de elegir la pista interna.

### Recursos de foto

`searchCover` , `discoverCover` , `chapterCover` y cómics `contentItems` formatos compartidos de objetos de imagen básicos, todos los soportes:

- General URL ;
- `{url, headers}` Jefe de la solicitud independiente;
- `{url, headers, transform: {type: "aes", ...}}` Native AES ;
- `{url, headers, transform: {type: "js", handler, args}}` Nombrada JS.

El campo de cobertura sólo toma el primer recurso de imagen válido en el resultado de la regla; cómics `contentItems` conserva todos los recursos y secuencias de imagen. [Photo Request, AES Decrypt and Named JS](06-images-and-transforms.md)。

## Puntos de sucesión sobre el terreno

- `chapterUrl == ""` no es un error: el directorio predetermina los detalles del trabajo.
- `contentUrl == ""` no es un error: el texto hereda implícitamente la dirección del capítulo.
- `result` de las reglas de dirección se refiere a la dirección del proceso actual; `result` de las reglas de despegue se refiere a la respuesta actual o al valor actualmente seleccionado.
