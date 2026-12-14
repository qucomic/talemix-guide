# Solución de problemas

El error de la regla debe ser comprobado en la etapa de implementación, en lugar de ser reelegido repetidamente cuando se observa la “falificación de carga”.

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## Cinco pruebas primero.

1. `host` es puro URL , no el enlace de marcado .
2. La solicitud de dirección eventualmente llega a la página esperada y se redirige a iniciar sesión, autenticar o 404 páginas.
3. `*List` Ya sea para encontrar nodos o no.
4. En un solo nodo, `*Name` y `*Result` no están vacíos. Los motores descartarán nombres o artículos de URL que estén vacíos.
5. Ya sea un pariente URL debe ser relativo a la página actual, en lugar de una simple cadena deletreada `host` .

## Clasificación encontrada que muestra código fuente JS o `${theme.name}`

La razón es generalmente `discoverUrl` no entrar en la aplicación de la JS primero, o las reglas realmente no comienzan con `@js:` .

Inspección:

- Si sólo hay una brecha antes de `@js:` ;
- Si está escrito erróneamente como `@js` / `@JS ` / impresión de ángulo completo;
- En última instancia, la JS devuelve `频道::分类::URL` cadena o lista;
- Ya sea que el `theme` indefinido está siendo utilizado incorrectamente en una cadena.

El orden actual de clasificación es: `@@DiscoverRule:` → al principio `@js:` → legado `::` .

## `FormatException: Unexpected character ... (async() => {`

Esto significa que el código fuente JavaScript se envía al solucionador JSON en lugar de la hora de funcionamiento de la JS.

Causas comunes:

- El campo no admite JavaScript y devuelve el código fuente como texto;
- Debe ser escrito en `@js:` sin prefijo.
- El código que llama vuelve a convertir en texto o analizar el objeto devuelto por JavaScript.

## `Converting object to an encodable object failed: Instance of 'Element'`

Significa que HTML , `Element` objetos se envían directamente al límite JSON. Cruzar el límite JS debe pasar cadenas, arrays o JSON objetos sin el Dart/ HTML DOM objetos.

Uso prioritario:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

o antes de la JS `@text` / `@html` / `@outerHtml` / `@href` convierte un nodo en una cadena.

## `ReferenceError: 'xxx' is not defined`

Comprobar el dominio JS primero:

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

Mueva la declaración variable fuera de `if` . Si una función no existe, compruebe que `loadJs` se inicializa con éxito y que el nombre de la función es consistente.

## `TypeError: not a function`

Causas comunes:

- Olvídate de `await css(...)` , llamada Promesa `.join()` / `.map()` ;
- Llamar a la función `loadJs` indefinida;
- Considere los arrays devueltos por `httpByte` como objetos de `{bytes}` ;
- `result` de la cadena JS es una única cadena, para la cual sólo se llaman funciones empresariales basadas en array.

## `SyntaxError: unexpected token '<'`

Comúnmente:

```javascript
JSON.parse(result)
```

Sin embargo, `result` es en realidad la página incorrecta / página de entrada a principios de `<!DOCTYPE html>` . Solicitudes de comprobación URL , HTTP , Cookie, Refererer, User-Agent y `fetchMode` .

## HTTP 404. Está en la dirección. `%40js%3A...`.

Esto significa que todo un párrafo `@js:` se utiliza como una cadena URL y se codifica URL .

Inspección:

- La JS está escrita en el campo de dirección (e. g.) `contentNextUrl` ) en lugar del campo de atributos normal;
- Si realmente comienza con `@js:` ;
- Ya sea para usar o no la nueva versión del motor de reglas que ya soporta la dirección JS.

## La lista no coincide, pero la versión antigua sí.

Por ejemplo:

```text
.newbook_list&&.articlegeneral
```

Soporte actual para `&&` combinado. Si no hay resultado:

1. Comprueba si la respuesta actual realmente contiene ambos nodos.
2. Compruebe si obtiene una página de escritorio y las reglas son un selector de versión móvil, o viceversa.
3. Chequee Usuario-Agente, Cookie y el final URL .
4. Se prueba por separado `.newbook_list` y `.articlegeneral` .

## Hay nodos de lista, pero la página aún no dice contenido

La lista de obras requiere `name` y `result` para ser efectiva al mismo tiempo; el capítulo requiere `chapterName` , y `chapterResult` o `chapterPayload` tiene por lo menos una validez.

Prueba única:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

La lista es la misma.

## `chapterUrl` No queda capítulo.

`chapterUrl` Si usted deja un espacio, usted normalmente heredará los detalles de su trabajo.

- `searchResult` / `discoverResult` no apunta a la tabla de contenidos página;
- `chapterList` es la estructura errónea de la página;
- Capítulo API u otro URL en el que se requiere `chapterUrl`;
- Page requiere WebView sesiones de renderización o login.

## La página del directorio siempre está cargada

El directorio continuará mientras `chapterNextUrl` devuelva el nuevo no previsto URL . Si se utiliza una plantilla de `$page` puro, el servidor devuelve una página duplicada para números supergrandes, URL ha sido diferente y el motor no se puede juzgar para terminar por URL .

Sugiere un enlace real de la página a la siguiente página:

```json
"chapterNextUrl": ".next@href"
```

La última página no para de forma natural en `.next` .

## `paginationCycle`

El método + URL + cuerpo es exactamente el mismo que la página solicitada. Comprueba si `$page` está realmente involucrado en el cálculo del cuerpo URL / o si el siguiente selector de página está equivocado acerca del enlace de la página actual.

## Solicitar tiempo de salida, detalles de retorno página más exitoso

Timeout es una solicitud fallida, no un error gramatical basado en reglas. Hacer clic en las páginas y los detalles debe utilizar la misma sesión de reglas y el proveedor de contenido de capítulo retrátrico.

El autor de la regla debe seguir examinando:

- b) Si el sitio es limitado en velocidad;
- Si Referer/Cookie/User-Agent se mantiene en la solicitud de selección cruzada;
- La JS no tiene un ciclo de espera o ilimitado durante más de cinco segundos.

## Chino Spectrum

Las discrepancias se produjeron durante la fase de decodificación de la respuesta, no relacionada con CSS / XPath .

Orden de procesamiento:

1. Comprobación HTTP `Content-Type` charset.
2. Comprobar HTML `<meta charset="gbk">` o XML codificación.
3. Escribir explícitamente `responseEncoding: "gbk"` en la solicitud estructurada.
4. Si la palabra de búsqueda es también GBK , escriba `requestEncoding: "gbk"` .

No sólo escriba el legado `encoding: "gbk"` sino que asuma que la respuesta debe ser decodificada por GBK; es un alias de código de solicitud.

## Imagen Mostrar la carga Failed

Tres niveles de inspección:

1. URL Extracto: `contentItems` Regresar correctamente URL o `{url,...}` .
2. Solicitud de foto: Se necesita o no Refererer, User-Agent, Cookie, HTTP.
3. Procesamiento/Decodificación: Si los bytes normales son realmente imágenes; Si AES clave/ iv/ Mode/ padding es correcto; Si el nombre JS devuelve los bytes válidos y MIME .

### `Bad GBK encoding 0x...`

Esto no es un error gramatical de AES , pero el texto secreto entra en el decodificador de texto antes de la descifración. Después de usar la estructura `{url, transform}` , el solucionador de la imagen solicita una respuesta binaria. [Solicitud de imagen y cambio](06-images-and-transforms.md)。

### AES no se puede mostrar después

- Clave UTF -8 texto o hex/base64?
- ¿La clave decodificada 16/24/32 bytes?
- CBC IV es 16 bytes?
- ¿Estación PKCS7 o nada?
- ¿El texto secreto contiene un cabezal/prefijo personalizado que necesita ser eliminado? Si necesita ser manejado antes de que se defina la definición, debe ser nombrado JS.

## WebView No soportado POST /cuerpo

Esta es una limitación clara, no un problema de red. `fetchMode: webview` sólo admite la navegación GET. Si una búsqueda debe ser POST , necesita:

- Reemplazar toda la regla con `fetchMode: http` y cumplir con el sitio a través de HTTP Cookie/request header; o
- Utilice el sitio GET para buscar acceso.

No utilice `@webview:` para intentar cambiar una sola dirección, el prefijo no es compatible.

## ¿Cómo juzgar si es una regla o una estación?

- El mismo URL no puede ser accedido bajo el actual User-Agent/Cookie: diríjase primero al sitio web/network/certification.
- La solicitud tuvo éxito y la respuesta fue apuntada, pero `*List` estaba vacía: la selección es una pregunta.
- `*List` tiene elementos, pero todos los artículos han sido descartados: `*Name` o `*Result` .
- Toda la sección de la dirección es la JS o `%40js`: la fase de evaluación de la dirección es problemática.
- JS stock track points to `analyzer.js` : View JS line number, field, Promise and return type.
- Imagen URL es accesible pero la imagen decodificada falló: compruebe si está encriptada, HTML respuesta a cadenas inseguras o error MIME.
