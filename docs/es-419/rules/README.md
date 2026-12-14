# Manual de reglas

[Inicio](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

La regla es un objeto JSON. No guarda contenido, sino que ahorra el método de obtener contenido: dirección, modo de solicitud, nodos de lista, selección de campo, enlaces de página y JavaScript necesario.

## Cuatro fases de página a contenido

| Fase | Address Fields | Lista de campos | Producto clave |
| --- | --- | --- | --- |
| Búsqueda | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Found | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Recomendación de juego corto. | `recommendUrl` | `recommendFeed.list` o `discoverList` | Producciones, dramas y fuentes de distribución |
| Índice | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Texto | `contentUrl` | No hay campo de lista separada | `contentItems` |

Los resultados de la fase anterior serán introducidos en la fase posterior:

- Búsqueda/descubrimiento `*Result` Por lo general los detalles del trabajo son las direcciones. `itemOpenMode: "directContent"` , o una dirección de capítulo directa o enlace de medios.
- La fase de directorio se puede utilizar para esta dirección en `chapterUrl` ; dejar en blanco `chapterUrl` lo solicita directamente.
- `chapterResult` es el resultado de un capítulo que se disecciona por cada nodo de capítulo y puede ser una dirección, un ID o una cadena estructurada para su uso por `contentUrl`.
- `chapterPayload` Los datos de texto originales que han regresado con la respuesta del directorio pueden extraerse del nodo actual del capítulo.
- Si `chapterPayload` es válido, TaleMix omite la solicitud de contenido y lo analiza con `contentItems`. Si no, solicita la dirección de `contentUrl` o usa `chapterResult` directamente cuando ese campo está vacío.

## Tres tipos de expresión de reglas

### 1. Abordar las reglas

devuelve URL , o salta o salta peticiones en las palabras `searchUrl` , `chapterUrl` , `contentUrl` .

```text
/search?q=$keyword&page=$page
```

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

Para más detalles. [Reglas de consulta y solicitud](02-address-and-request.md)。

### Reglas para elementos de extracción

Devuelve elementos o una lista de JSON nodos en campos de lista como `searchList` , `discoverList` , `chapterList` .

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. Normas de valor

Devuelve texto, atributos, HTML, URL , lista o objeto estructurado en las palabras `searchName` , `chapterResult` , `contentItems` .

```text
.title@text
a@href
#content@html
$.data.name
```

Para más detalles. [Selector " Valores](03-selectors-and-values.md)。

## El El Elegidor es relativo a quien lo ejecuta.

- `searchList` / `discoverList` / `chapterList` respondió a la implementación en su conjunto.
- `searchName` , `searchAuthor` , `searchResult` , etc., actualmente están realizando `searchList` elementos.
- `discover*` campos se ejecutan en relación con el actual elemento `discoverList`.
- `chapterName` , `chapterResult` , `chapterPayload` , `chapterLock` , en lugar de la actual ejecución de elementos `chapterList`; `chapterResult` y `chapterPayload` , por lo menos uno completado.
- `contentItems` Responder a la ejecución en relación con el texto; donde hay `chapterPayload`, en relación con los resultados.
- Seleccione el valor de `@js:` en la cadena trasera del selector para ser ejecutado por separado por cada valor devuelto en la etapa anterior.

## Ruta de aprendizaje

- Sólo empieza a escribir las reglas:[Diccionario de campo](01-fields.md) → [Selector](03-selectors-and-values.md) → [Ejemplo completo](07-examples.md)。
- La canción, podcast o audiolibro:[Audio Play Resource](01-fields.md#audio-playback)。
- Video corto, vista previa o juego completo:[La recomendación del juego corto.](11-short-drama-recommendations.md)。
- POST , encabezado o GBK requerido:[Direcciones y peticiones](02-address-and-request.md)。
- Se requiere cálculos, descifrados o montaje API:[Regla JavaScript](04-javascript.md)。
- El texto de búsqueda/catalogo/cuerpo tiene la siguiente página:[Sesión de clausura de la página](05-pagination-and-session.md)。
- Las imágenes cómicas necesitan referenciar o descifrar AES:[Fotos y Transformaciones](06-images-and-transforms.md)。
- Hay muchas camas de dibujo o diferentes dibujos en la misma página:[Líneas y dibujos cómicos-foto](06-images-and-transforms.md#manga-image-lines)。
- _Otros organizadores[Errores y búsqueda frecuentes](08-troubleshooting.md)。

## Recomendado y compatible

El documento utiliza dos etiquetas:

- ** Recomendado**: Claridad del motor de regla de tipología actual, por ejemplo, objeto estructurado, objeto estructurado.
- ** La versión antigua es compatible **: La escritura retenida para la importación de la antigua regla ESO /Ikan, e. g. `@headers{...}` sufijo de imagen, `searchKey` , `searchPage` . La nueva regla se puede utilizar, pero no se recomienda seguir ampliando estos protocolos de cadena.


## Solicitudes de acceso y acceso

Fuente de inicio de sesión: Leer [Armonizar la configuración de autenticación](09-authentication.md). La nueva regla utiliza `auth` ; el sitio web del código de autenticación puede utilizar `webview` + `cookieMode: "all"` para declarar qué operaciones requieren login por `requiredFor` . La prueba real es mantenerlo independientemente en el lado cliente, capítulo `chapterLock` mantiene la sintaxis original.


Configuración de dominio de respaldo Ver [backupHosts : restricciones de ubicación conjunta y autenticación](10-backup-hosts.md)。
