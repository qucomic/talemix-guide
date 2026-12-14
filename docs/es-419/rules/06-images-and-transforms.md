# Imágenes y transformaciones

`discoverCover` , `searchCover` , `chapterCover` y cómics `contentItems` utilizan el mismo conjunto de protocolos de recursos fotográficos. Pueden volver a las imágenes normales URL o a los recursos de imagen estructurados. Los recursos estructurados se mostrarán por separado por "Dirección de fotos", "cabeza independiente de la imagen" y "Bytes después de descargar".

## Número de campos y resultados aplicados

| Campos | Uso de los resultados |
| --- | --- |
| `discoverCover` | El primer recurso de foto eficaz para descubrir un trabajo en este momento |
| `searchCover` | El primer recurso de foto válido de la búsqueda actual de obras |
| `chapterCover` | Primer recurso de imagen válido para el capítulo actual |
| Cómics `contentItems` | Todos los recursos fotográficos, volver en el orden según la regla |

Los cuatro campos apoyaron las siguientes cinco formas:

1. Normal URL cuerda;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

Las reglas de la cadena (por ejemplo, `img@src@js:...` ) se ejecutarán por separado para cada resultado seleccionado JavaScript * Así que uno de ellos `result` Es soltero. URL . El campo de la portada finalmente toma el primer objeto válido, y el texto del cómic mantiene todos los objetos.

## Cubierta izquierda/derecha

Añadiendo soporte adicional al cliente le permitirá volver con `discoverCover` , `searchCover` , `chapterCover`
`{"compose": [左图, 右图]}` objetos. La matriz se fija a dos posiciones, cada una recibiendo una imagen URL ,
Incluido la independencia `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`relativo. URL Separación
Parsing with the current response address. The normal array still uses the original cover semantic of the value, and the list of cómics is unchanged.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

La síntesis local del cliente es transparente PNG , con iguales de izquierda a derecha e iguales mostrados en pleno y espacio.
Mostrar otro, ambos fallan con el gráfico original de biting. La colección y la historia guardan la descripción completa de los recursos de ambos.
Las imágenes se utilizan por separado para los caches existentes; los procesos de descarga que soportan las cubiertas fuera de línea se guardan para sintetizar PNG .
Un nuevo cliente alcanzado por la cubierta de grupo no es compatible con la versión antigua.

## Procesos

1. Los campos de imágenes extraen fotos del actual nodo de trabajo, capítulo nodo o respuesta de texto URL .
2. Alinea la correspondiente página de respuesta URL al campo actual.
3. Aplicar `headers` para descargar bytes originales utilizando un objeto de imagen.
4. Las descargas son procesadas explícitamente por **binary** y no están codificadas para el texto UTF -8/ GBK.
5. Enforcement `transform` : Untreated, Native Base64, Native AES or Named JS.
6. Decodificar y mostrar los bytes del manipulador como una imagen.

Este orden es importante. Los bytes cifrados son binarios aleatorios. Si usted decodificado por GBK o UTF -8 antes de AES , habrá `Bad GBK encoding 0x...` o daño de datos.

## Caché de resultados del proceso

La respuesta original debe ser descargada y la Base64, AES o llamada procesamiento JS se realiza cuando una imagen con `transform` se muestra por primera vez. El byte final de una imagen exitosa entra en el caché de memoria compartido y el caché de disco fotográfico, de modo que páginas, páginas de búsqueda, páginas detalladas, portada de capítulos y páginas de lectura de cómics se pueden utilizar de nuevo, sin descargar el código de nuevo como resultado de páginas de conmutación.

Las teclas de caché contienen reglas ID, tiempo de cambio de reglas, contenido `loadJs` y recursos fotográficos completos ( URL , cabeceras, transformados y args). Los cambios a las reglas o procesos utilizarán automáticamente las nuevas teclas de caché. El resultado del procesamiento fallido no será grabado, y el clic en la entrada será requerido. El "Clean Picture Cache" y "Clean All Caches" en la imagen al mismo tiempo.

## Normal

```json
"contentItems": ".content-img@src"
```

CSS El resultado final de `contentItems` es una lista de imágenes cuando usted regresa más de `src` .

La cubierta es de la misma manera:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## Photo Independence Request Header

** Recomendado: objeto estructurado**

```javascript
.manga-img@src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  }
})
```

Chain JS ejecutado por separado por cada `src` , en cuyo momento `result` fue un solo URL .

Formato de objetos:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** Compatibilidad con la versión antigua: sufijo de cadena `@headers`**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

La nueva regla no recomienda el acuerdo de cadena de nuevo, ya que el objeto es más fácil de validar y expandir.

El mismo objeto se puede utilizar directamente en la cubierta. Por ejemplo, la búsqueda de la cubierta requiere un Referererer independiente:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Native Base64 Decodificación (Recomendado)

Si el contestador regresó de la dirección de la foto no era binario de la foto, pero no
`data:image/...;base64,` prefijo texto Base64, uso original `base64`
Se decodifica directamente en el nivel Dart, no comienza QJS y no pasa toda la imagen a través del puente JS:

```javascript
$.id@js:
({
  url: `https://c2.2thewash.com/comic/${result}/cover.jpg`,
  headers: {
    "Referer": host
  },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

El texto de la caricatura está escrito de la misma manera:

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: { "Referer": host },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

`base64` ignorará los caracteres en blanco en el texto de respuesta y aceptará los datos Base64 completos
URL . `outputMime` se puede omitir, en cuyo momento la aplicación dará prioridad a MIME de los datos URL , seguido de un formato de reconocimiento de byte foto decodificado.

No escriba `decodeBase64Image` nombres para este recurso de nuevo. El nombre JS es adecuado para un algoritmo de byte personalizado, que simplemente Base64 decodifica con él producirá obvios costos de serialización y memoria.

<a name="aes-images"></a>
## Original AES Decrypt (recomendado)

Estándar AES - CBC / ECB no requiere CryptoJS y `httpByte` . Retorno:

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  },
  transform: {
    type: "aes",
    mode: "cbc",
    key: "mysecret789",
    iv: "mysecret789",
    keyEncoding: "utf8",
    ivEncoding: "utf8",
    padding: "pkcs7",
    outputMime: "image/webp"
  }
})
```

### AES Parámetros

| Parámetros | Permitir valores | Anotaciones |
| --- | --- | --- |
| `type` | `aes` | llenará |
| `mode` | `cbc` / `ecb` | Predeterminado `cbc` |
| `key` | String | Para ser rellenado, decodificado debe ser de 16, 24 o 32 bytes |
| `iv` | String | CBC debe ser rellenado y decodificado a 16 bytes; ECB puede ser omitido |
| `keyEncoding` | `utf8` / `hex` / `base64` | Predeterminado `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Default Follow `keyEncoding` |
| `padding` | `pkcs7` / `none` | Predeterminado `pkcs7` |
| `outputMime` | MIME String | Recomendado para escritura explícita `image/webp` , `image/jpeg` o `image/png` |

Nota:

- La longitud del texto debe ser un múltiplo de AES tamaño del bloque (16 bytes).
- `pkcs7` valida y elimina el final del pedding; los errores de mantenimiento/iv se muestran a menudo como el pedding es inválido o desclasificado y no es una imagen.
- No desvíes la cadena secreta primero, y no dejes que la JS devuelva el texto.

### La lista completa de la generación JS de imágenes objetos

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-r-src");
  return urls.map(url => ({
    url,
    headers: { Referer: host },
    transform: {
      type: "aes",
      mode: "cbc",
      key: "mysecret789",
      iv: "mysecret789",
      padding: "pkcs7",
      outputMime: "image/webp"
    }
  }));
})()
```

<a name="named-javascript-image-transforms"></a>
## Nombre JavaScript Transformación de imagen

Úsalo sólo cuando el nativo AES no se puede utilizar para expresar algoritmos del sitio, como bytes, rebanadas de versiones, XOR o múltiples etapas.

### 1. Definir una función de nombre en `loadJs`

```javascript
function decodeMangaImage(context) {
  const bytes = new Uint8Array(context.bytes);
  const key = context.args.xorKey;

  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = bytes[i] ^ key;
  }

  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

### 2. Nombre de la función de referencia del campo de imagen

```javascript
.content-img@data-src@js:
({
  url: result,
  headers: { Referer: host },
  transform: {
    type: "js",
    handler: "decodeMangaImage",
    args: { xorKey: 23 }
  }
})
```

`handler` debe ser un identificador válido JavaScript y una función debe ser encontrada en `globalThis` . Un código fuente JS completo no se puede escribir a `handler` .

El mismo objeto `transform` puede ser devuelto por `discoverCover` , `searchCover` o `chapterCover` , sin la necesidad de otra sintaxis de cubierta.

### `context` Parámetros

| Campos | Índice |
| --- | --- |
| `context.url` | Imagen actual es absoluta URL |
| `context.bytes` | Aplicar bytes originales descargados |
| `context.response.status` | HTTP Código de estado |
| `context.response.url` | Respuesta final URL |
| `context.response.headers` | Responder Header Object |
| `context.response.mimeType` | Respuesta MIME , probablemente `null` o no exacta |
| `context.args` | JSON Argumentos en `transform.args` |

función devuelve:

- `Array<number>` , cada número debe ser 0,25;
- `Uint8Array`；
- Datos URL, por ejemplo `data:image/webp;base64,...`;
- `{bytes, mimeType}` o `{data, mimeType}` .

** Recomienda la devolución `{bytes: Array.from(bytes), mimeType: "image/webp"}` .**

El procesador de imagen de nombre no necesita llamar a `httpByte` . Solicitudes de red, encabezados de solicitud, transferencias binarias, retrying fallido y caches son procesados por aplicación.

### Reuniones y acuerdos de durabilidad

- `handler` debe definirse en la regla `loadJs`, no sólo en una búsqueda o descubrimiento temporal de la JS.
- La configuración dinámica necesaria para el procesamiento debe ser escrita a `transform.args`, en lugar de depender de variables globales que estén escritas temporalmente en la etapa de búsqueda/descubrimiento.
- Nombre del cuadro JS utiliza una sesión exclusiva de fotos, que no repite el descubrimiento, búsqueda, detalles o sesión de resolución de texto; el interruptor de página no libera una sesión de fotos de trabajo con antelación.
- La colección guarda completa URL , cabezas y transformas; la antigua colección sigue siendo legible sólo cuando URL .
- Recrea el período de sesiones para garantizar que sólo el manejador de `loadJs` y el resistente `transform.args` estén disponibles, y que no se garantice el estado temporal mundial del proceso anterior.

## Crucigrama de error

### Esparciendo la cadena "Second JS" en `contentItems`

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

debe leer `{url, transform}` objetos.

### Malentendido `httpByte` Valor de retorno

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

### `Bad GBK encoding 0x...`

Esto significa que el binario cifrado es decodificado erróneamente como texto. Imágenes estructuradas `transform` La respuesta binaria es obligatoria, por lo que por favor confirme:

- `contentType` es `0` / `manga` ;
- `contentItems` realmente devuelve `{url, transform}` en lugar del resultado de la cuerda del objeto;
- Aplique re-compilado/restarted, utilizando nuevos códigos que contienen solicitudes binarias.

## Orden recomendado para depurar AES

1. Guarda un archivo secreto original devuelto por el servidor primero.
2. Decrypt con la misma clave/ iv/mode/padding en la herramienta de escritorio para confirmar que puede ser válida PNG / JPEG /WebP.
3. `utf8` , `hex` o `base64` de acuerdo con la expresión real clave/iv.
4. Compruebe si las solicitudes de fotos requieren Referer/User-Agent/Cookie.
5. Por último, compruebe `outputMime` . MIME errores no suelen cambiar bytes de desciframiento, pero afectan el decodificación y los caches.

<a name="manga-image-lines"></a>
## Líneas y dibujos cómicos-foto

Cada uno de los cómics `contentItems` sigue correspondiendo a una página. La misma página puede grabar la imagen predeterminada en la parte superior de la página.
`line` y proporcionar otras líneas en `lines` . No se utilizan imágenes predeterminadas declaradas para `line`
`default` . Imágenes normales URL y objetos de recurso único siguen siendo válidos.

```json
{
  "url": "https://cdn1.example.org/photos/123/01.jpg",
  "line": "cdn1",
  "headers": {"Referer": "https://example.org/"},
  "lines": [
    {"line": "cdn2", "url": "https://cdn2.example.org/photos/123/01.jpg"},
    {"line": "cdn3", "url": "https://cdn3.example.org/photos/123/01.jpg"},
    {"line": "cdn4", "url": "https://cdn4.example.org/photos/123/01.jpg"}
  ]
}
```

Los recursos de copia de seguridad se analizan por separado por URL . El por defecto `headers` o `transform` seguirá la configuración correspondiente del mapa por defecto.
`"headers": {}` Limpiar el jefe de la solicitud de sucesión, `"transform": null` Limpiar la imagen de la herencia.
La misma página utiliza un ID de línea única. El lado móvil proporciona "más" en la esquina superior derecha de la página de lectura.

Si la línea corresponde a diferentes dibujos, puede configurar `mangaQualityLines` en la parte superior de las reglas:

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

El array utiliza el recurso 's `line` valor, en orden de prioridad por página de solicitudes. El recurso para la ranura seleccionada falta o
Cuando todo falla, la página vuelve a la imagen predeterminada. Sólo la configuración `lines` es necesaria para proporcionar espejos para la misma imagen.
Las descargas sin conexión utilizan el recurso predeterminado por página.
