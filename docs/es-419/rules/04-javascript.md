# JavaScript

JavaScript se utiliza para cálculos, direcciones dinámicas, firmas, números enteros de datos y bytes personalizados que no pueden ser expresados por el selector. El final móvil actual utiliza el script de reglas de funcionamiento QuickJS.

## Básica

```javascript
@js:
(() => {
  return result.trim();
})()
```

Código de paso:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

Las normas de la JS pueden ser devueltas:

- `string` / `number` / `boolean`
- `null`
- JSON Objeto
- Array (incluye los valores anteriores)
- Promesa, incluidos los resultados de `async` IIFE

Campos de dirección (incluyendo direcciones de `recommendUrl` y `recommendFeed.nextRequest` JS) sólo aceptan URL cuerdas, objetos solicitados, o `null` . Se encontró que `discoverUrl` JS puede devolver cadenas, listas o objetos solicitados. Comic `contentItems` devuelve imágenes URL o objetos estructurados por página. La cama de dibujo alternativa en la misma página está en la serie `lines` de objetos en la misma página y se presenta en su totalidad.[Líneas y dibujos cómicos-foto](06-images-and-transforms.md#manga-image-lines). El vídeo `contentItems` puede devolver URL o[Objetos de recursos de vídeo y sus arrays](01-fields.md#video-resources)。

## Mantener variables globales

Las siguientes variables se actualizan antes de cada implementación:

| Variables | Significado |
| --- | --- |
| `result` | Entrada actual. La regla de la dirección es generalmente un resultado ascendente; la regla de absorción es la respuesta actual o el valor actual de la cadena. |
| `lastResult` | Resultado de la fase inicial. Por ejemplo, se puede analizar el texto corporal para preservar la entrada del capítulo. |
| `baseUrl` | Página actual dirección completa. |
| `host` | Regla `host` . |
| `page` | Número de página actual, empezando por 1. |
| `pageSize` | Tamaño actual de la página en contexto. |
| `cookie` | Regla contexto de cookies. |
| `keyword` | Palabras de búsqueda; la etapa de no investigación es generalmente una cadena vacía. |

Nota:

- JS `keyword` , `page` , `result` , not `$keyword` , `$page` , `$result` .
- No autocubrir estas reservas como un estado global permanente, y serán actualizadas antes de la próxima implementación.
- El tipo `result` depende de la ubicación de la ejecución, que puede ser una cadena, JSON , array o conjunto de byte. Si usted necesita utilizar `Array.isArray(result)` o `typeof result` primero.

## JavaScript encadenado e independiente

### JavaScript encadenado: ejecución por cada valor

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS Primero obtener una foto URL lista, JS ejecuta cada URL una vez, cada vez `result` es una única cadena.

### JavaScript independiente: generación de la lista

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

En este punto, la JS ejecuta sólo una vez, `result` es toda la respuesta actual de la página.

### Continuar el análisis después de JavaScript

La versión antigua de las reglas permite la adición de JSONPath , CSS o XPath después de la JS. La nueva versión también conserva esta aplicación multietapa:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

Este no es un `@json:` como JavaScript . El motor comenzará con la JS en frente, luego el valor de retorno.
Siguiente etapa `result` . La JS debe por lo tanto devolver la cadena, objeto o lista que el sucesor puede leer.

## Selector API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | Atrás |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

Estos APIs son caminantes y deben ser `await` . Error:

```javascript
const title = css(result, ".title@text").join("");
```

Correctamente:

```javascript
const title = (await css(result, ".title@text")).join("");
```

## HTTP API

```javascript
const text = await http.get("/api/data");
const text2 = await http.post("/api/search", {q: keyword}, {Referer: host});
const response = await http.request({
  url: "/api/data",
  method: "GET",
  headers: {Referer: host},
  encoding: "gbk"
});
const bytes = await httpByte("/binary/file", {Referer: host});
```

API para valores detallados de retorno [Direcciones y peticiones](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` se realiza una vez en la inicialización de una sesión de aplicación de las normas, adecuada para las funciones públicas:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

Otros campos se llaman directamente:

```javascript
@js:normalizeTitle(result)
```

Han acordado:

- `loadJs` define sólo funciones y constantes necesarias y no envía solicitudes relacionadas con la página actual en la etapa de inicialización.
- Las variables globales compartidas sólo son visibles en la misma secuencia de reglas visibles/sesión, y diferentes reglas no comparten objetos globales de la JS.
- Búsquedas, descubrimientos y detalles del trabajo cada uno tiene una sesión gestionada; el catálogo del trabajo y el cuerpo del trabajo comparten el mismo flujo de trabajo.
- La sesión se publica después de la salida del proceso correspondiente y no puede considerarse una base de datos permanente.

## CryptoJS

Hay dos opciones disponibles:

```json
"useCryptoJS": true
```

o utilizar `CryptoJS` directamente en las reglas. Uso común:

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Estándar AES - CBC / ECB para el descifrado de imágenes cómicas, no recomienda la transmisión manual de un gran número de bytes a través del puente en la JS, por favor utilice [Transformación de imagen original AES](06-images-and-transforms.md#aes-images)。

## Named JS Image Processor

Este es un acuerdo de cambio de bytes especial para las imágenes, no un selector ordinario JS. Define una función nombrada en `loadJs` :

```javascript
function decodeImage(context) {
  const bytes = new Uint8Array(context.bytes);
  // 按站点算法修改 bytes
  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

`contentItems` devuelve los nombres de las funciones y los parámetros solamente:

```javascript
img@data-src@js:({
  url: result,
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {version: 1}
  }
})
```

Te veré al final del trato. [Nombre JavaScript Transformación de imagen](06-images-and-transforms.md#named-javascript-image-transforms)。

## La seguridad y las limitaciones de recursos

- La JS predeterminada ejecuta alrededor de 5 segundos de horas extras. La ejecución será terminada después de que el tiempo haya transcurrido y no continuará corriendo en el fondo.
- Hay un límite superior en el número de memoria, pilas, puentes y llamadas prometidas sin completar.
- No se proporciona capacidad de lectura del sistema.
- Se prohíben las importaciones de módulos externos relativos, absolutos, `file:` , HTTP / HTTPS y dinámicos.
- No confíe en un temporizador o salida de la actual tarea de backstage de la Promesa.

## Common JS Errores

### `ReferenceError: content is not defined`

Las variables son válidas sólo en bloques donde se declaran:

```javascript
// 错误
if (title) {
  let content = await css(result, "a@href");
}
return content;
```

```javascript
// 正确
let content;
if (title) {
  content = await css(result, "a@href");
} else {
  content = await css(result, "html");
}
return content;
```

### `TypeError: not a function`

Por lo general:

- No `await css(...)`;
- Funciones de llamadas no definidas en `loadJs` ;
- Considere los bytes devueltos por `httpByte` como objetos de `{bytes: ...}` .

### `Unexpected token '<'`

El código fuente JS no suele ser `<` , pero la respuesta HTML se transmite a `JSON.parse` . Comprueba primero si HTTP está en un estado, cuál es la respuesta y si la página validada / etiquetada es redireccionada.
