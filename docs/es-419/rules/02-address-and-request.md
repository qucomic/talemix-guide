# Direcciones y solicitudes

Las reglas de la dirección se utilizan en `searchUrl` , `searchNextUrl` , `recommendUrl` , `discoverNextUrl` , `chapterUrl` , `contentUrl` y parte de la pausa de la página. Su tarea no es sólo para volver a un URL , sino también para describir el método, encabezados, cuerpo y código.

## Plantillas normales URL

La dirección más simple es una cadena:

```text
/search?q=$keyword&page=$page
```

Variables de plantilla compatibles:

| Recomendado | Compatibilidad | Significado |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Buscar palabras |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Número de página actual, empezando por 1 |
| `$pageSize` | `${pageSize}` | Contexto del tamaño de página, la corriente actual de reglas es generalmente 20 |
| `$result` | `${result}` | resultados preliminares, por ejemplo, detalles o direcciones de capítulo |
| `$lastResult` | `${lastResult}` | Plantilla de dirección corresponde a los resultados preliminares |
| `$host` | `${host}`、`{{host}}` | Regla `host` |
| `$baseUrl` | `${baseUrl}` | Página actual |

La plantilla se reemplaza una sola vez. Si `keyword` es una cadena `$page` , no será reemplazada como una variable número de página.

### Relativo URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` se resuelve desde la raíz del dominio actual.
- `../page/2.html` se resuelve con respecto al directorio de la página actual.
- `//cdn...` es la dirección relativa del protocolo, y los recursos fotográficos serán unificados según HTTPS ; la dirección de la página sugiere un texto completo de `https://` .

## Objeto requerido estructurado

**Recomendado **Recomendado a volver al objeto cuando POST , cabecera o código es requerido:

```javascript
@js:
(() => {
  return {
    url: "/api/search",
    method: "post",
    headers: {
      "Referer": host,
      "X-Requested-With": "XMLHttpRequest"
    },
    body: {
      keyword: keyword,
      page: page
    },
    requestEncoding: "utf-8",
    responseEncoding: "utf-8"
  };
})()
```

| Propiedades | Tipo | Anotaciones |
| --- | --- | --- |
| `url` | String | Se llenará. Puede ser relativo URL . |
| `method` | String | Predeterminado `GET` , que se convierte en mayúscula. |
| `headers` | Asunto | El valor clave se convertirá en una cadena, y el nombre del encabezado será manejado por caso por caso. |
| `body` | Primavera/Objeto/ Lista/ JSON | Cuerpo de solicitud. Las cuerdas se envían por texto, otros valores se utilizan como JSON Conservación de datos. |
| `requestEncoding` | String | URL / Solicitud de codificación, Soporte UTFAnd ... GBK Serie. |
| `encoding` | String | ** Versión vieja compatible **: `requestEncoding` alias, que no equivalen a un decodificador de respuesta. |
| `responseEncoding` | String | Respuesta forzada a la decodificación de texto, e. g. `gbk` . |
| `skip` | Bool | `true` indica que la solicitud actual se ha superado considerablemente. |

JavaScript cuerda devuelta URL o objeto ya no es reemplazado por `$page` / `${keyword}` plantilla. La cadena de plantilla debe ser utilizada directamente en la JS para calcular:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Static JSON objeto solicitado

No necesita JavaScript o escribir una cadena de JSON en el campo de la dirección:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

La cadena de Static JSON se devolverá al reemplazo de plantillas heredadas ejecutivas; JS devuelve el objeto.

## Solicitud

Los siguientes valores de retorno crean una "bajo petición":

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

La regla `""` no significa exactamente lo mismo que la devolución `null` : un campo en blanco generalmente significa una dirección predeterminada utilizando el proceso; una regla visible `null` significa que una solicitud no se envía.

## GBK Solicitudes y respuestas

```javascript
@js:
({
  url: `/search.php?key=${keyword}`,
  method: "post",
  body: { searchkey: keyword },
  requestEncoding: "gbk",
  responseEncoding: "gbk"
})
```

- `requestEncoding: "gbk"` Para el parámetro chino URL y solicitar codificación.
- El cuerpo objeto bajo GBK será enviado por `application/x-www-form-urlencoded; charset=gbk` .
- `responseEncoding: "gbk"` se utiliza para responder a la decodificación. Las aplicaciones que no se rellenan se refieren a HTTP charset, HTML / XML declaración de charset, UTF - 8 validez, último intento GBK .
- ** La antigua versión `encoding: "gbk"` sólo mapea el código de solicitud**. Si la respuesta también debe ser GBK , escriba `responseEncoding` claramente.

<a name="webview-mode"></a>
## Modo WebView

Nivel superior de la regla:

```json
"fetchMode": "webview"
```

Este modo utiliza una sesión visual del navegador para cargar la página y volver a la renderización HTMLThat 's lo que necesito. JavaScript Rendering, Login Cookie o Site Validation GET página.

Vinculación:

- Sólo se admite la navegación GET.
- No podía cerrar la carpeta temporal: %s
- No retroceda a HTTP cuando WebView no puede expresar POST porque perderá la sesión validada del navegador.
- No escriba `@webview:` . El actual evaluador de direcciones rechaza expresamente los prefijos de `@webview:` , `@web:` , `@http:` y `@hetu:` .

## Cookie & Iniciar sesión Sesión

- HTTP, en respuesta a `Set-Cookie`, entrará en el período de sesiones del reglamento.
- Cookie está separada por reglas, nombres de dominio, caminos y Secure y no envía nombres de dominio no relacionados.
- WebView Sesiones mantener el navegador Cookie y estado de autenticación.
- El `http.*` en la JS también pasa por el mismo nivel de solicitud controlada y no es una red inactiva independiente.

<a name="javascript-requests"></a>
## JS Central Request

```javascript
const text = await http.get("/api/list");
const posted = await http.post("/api/search", { q: keyword }, {
  "X-Requested-With": "XMLHttpRequest"
});
const response = await http.request({
  url: "/api/detail",
  method: "GET",
  headers: { "Referer": host },
  encoding: "gbk"
});
```

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` devuelve el texto de respuesta.
- `http.request(options)` devuelve `{status, url, headers, body, bytes}` .
- `httpByte(url, headers)` devuelve arrays byte. Las reglas estándar no lo utilizan para procesar imágenes. Desencriptación de imágenes debe ser utilizado [Transformación de imagen estructurada](06-images-and-transforms.md)。

## Errores comunes

- `url` No citado: `var url = https://...` no es la JS legal y debe ser escrito `var url = "https://..."` .
- Hacer el enlace de marcado un URL : `[https://a.com](https://a.com)` no válido `host` ; sólo `https://a.com` debe ser retenido.
- En la JS `$keyword` : JS variable `keyword` , `$keyword` es sólo una plantilla de dirección normal.
- El código de dirección. `@js:` Fuente URL : Esto indica generalmente que el campo no entra en el proceso de evaluación de direcciones o que el selector de página está escrito erróneamente al campo de dirección.
