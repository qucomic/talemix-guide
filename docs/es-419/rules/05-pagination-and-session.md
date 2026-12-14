# Paginación y sesiones

Las reglas tienen cuatro páginas diferentes: un descanso de búsqueda, un descanso de descubrimiento, una tabla de contenidos de capítulo y un descanso de página para la parte principal del mismo capítulo. No son exactamente el mismo tipo de entrada, desencadenar y detener las condiciones.

## Páginas de búsqueda

### Modo I: `searchUrl` Tome su propio `$page`

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` Si `searchUrl` contiene `$page` o `searchPage` , el motor reevaluará `searchUrl` cuando el usuario solicite la siguiente página.

### Modo 2: Tome la siguiente página de la respuesta actual

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` Responde a la página actual cuando se parece a la regla CSS / XPath / JSONPath / JS. El enlace relativo es `baseUrl` como la página de búsqueda actual:

```html
<a class="next" href="page-2.html">下一页</a>
```

La página actual es `https://example.com/search/index.html` y la página siguiente es `https://example.com/search/page-2.html` .

Si el Selector devuelve múltiples valores, el motor sólo utilizará la primera no vacía URL . El Selector debe golpear precisamente la página siguiente y no golpear enlaces como la página anterior al mismo tiempo.

El `@js:` de `searchNextUrl` pertenece a la regla de extracción de página. La siguiente página URL cadena debe ser devuelta y el objeto solicitado no debe ser devuelto.

### Modo tres: `searchNextUrl` es la plantilla

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

Cuando no parezca un selector, hazlo con una plantilla de dirección.

## Descanso de página de descubrimiento

Se encontró que el descanso de la página era similar a la página de búsqueda:

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` Vacío y Categoría actual URL Ham `$page` / `searchPage` / `{{page}}` , reevaluar la clasificación en la siguiente página URL .
- `discoverNextUrl` se extrae de la respuesta actual encontrada cuando se realiza la selección.
- La primera página estructurada puede ser POST , y la siguiente página todavía se puede convertir a GET con enlaces de la página.
- El `@js:` de `discoverNextUrl` debe devolver la cadena URL y no devolver el objeto solicitado.

## `@js:` Clases encontradas

`discoverUrl` Al comenzar con `@js:` , primero ejecutará JS, luego convertir el valor de retorno en una lista de categorías, y luego resolverlo por lgacy `::` :

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

Permitir el retorno:

- Una sola cuerda;
- a) Una lista anida de cadenas/objetos;
- a) Objeto estructurado de la solicitud (el valor solicitado se guardará como categoría);
- `null` indica que no hay clasificación.

El viejo acto equivocado es dividir el código fuente por `::` antes de ejecutar la JS. El clasificador actual primero comprueba `@@DiscoverRule:` , luego comienza con `@js:` , y por último deja la cadena heredada.

## La nueva edición encontró cascadas, `@@DiscoverRule:` .

Generar direcciones de combinación con filtros multilíneas:

```javascript
@js:
`${host}/booklist?${params.join("&")}`
@@DiscoverRule:
{
  "rules": [
    {
      "name": "分类",
      "key": "category",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

La expresión de la dirección de la cascada se puede utilizar:

- `host` : Nombre de dominio en regla;
- `rules` : `{name,key,option,value}` actualmente seleccionado para cada línea;
- `values.筛选键` : Pulse `key` para leer el valor seleccionado actualmente de la línea, e. g.
  `values.area`、`values.year`；
- `params` : Lista de parámetros como `key=value` .

También puede devolver una cadena de URL o una persona con una solicitud de `url` / `headers` . La configuración de cascada de JSON es `rules` , también compatible con alias `list` .

La expresión actual de la cascada puede utilizar un número de página dinámico directamente. La aplicación mantendrá la expresión de la página romper cuando realmente envía una solicitud
Basado en la página actual, las páginas del cuerpo GET URL y POST se pueden entregar automáticamente:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

Se admiten las siguientes interrupciones de página:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- Los algoritmos limitados también soportan enteros, corchetes y `+ - * / %` y no hacen cumplir arbitraria JavaScript .

Por ejemplo, la interfaz POST JSON a partir de 0 y utilizando offsets:

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` cuando se deja en blanco, la aplicación actual se utilizará mientras la solicitud combo contenga una expresión de rotura de página
Grupos de agrupación y filtrado generan una solicitud completa para la siguiente página. Si el sitio web devuelve el siguiente enlace respondiendo, o la siguiente página
Los algoritmos no pueden describirse en la expresión número de página y luego se llenan en `discoverNextUrl`; todavía tienen mayor prioridad cuando no están vacíos.

### Grupo Filtro

Cuando los canales de primer nivel, como películas, programas de televisión, animaciones, etc., necesitan ser analizados independientemente, estarán en la planta superior.
Para `rules` leer `groups` . Cada subgrupo tiene su propio `rules` :

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

Las expresiones de agrupación pueden utilizarse además de `host` , `rules` , `params` :

- `group.id` : Estabilización del canal de nivel actual I;
- `group.name` : El nivel actual del canal I muestra el nombre;
- `group.path` : Camino del Canal en el ejemplo;
- `group.自定义字段` : Pendientes o campos numéricos en racimos de objetos distintos a `rules` / `list` .

Cuando el sitio utiliza parámetros de posición fijos en lugar de parámetros de consulta, el valor seleccionado puede ser seleccionado por `values.筛选键`
_Otros organizadores

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

Aplicar para mostrar el canal uno en la primera fila, sólo la línea de filtro del canal actual, y mantener cada uno por separado
Canal de la última combinación seleccionada. La agrupación individual original de `rules` en el nivel superior sigue siendo compatible.

## El corto juego recomienda la renovación.

Sólo `recommendUrl` se configura para continuar con `discoverNextUrl` , que puede utilizar la plantilla de rotura de entrada cuando está vacía. Cuando está configurado `recommendFeed` , la siguiente solicitud es generada por un `nextRequest` independiente y sólo la primera solicitud se hace cuando está vacía. [El corto juego recomienda la renovación.](11-short-drama-recommendations.md#recommendation-pagination)。

## Capítulo Catálogo Page Break

```json
"chapterNextUrl": ".right>a@href"
```

Proceso de carga del directorio:

1. Página 1.
2. Paseando y añadiendo el capítulo actual de la página inmediatamente.
3. Notificar UI de la lista de páginas cargadas y secciones actuales.
4. Utilice `chapterNextUrl` para encontrar la siguiente página de la página actual.
5. Mientras la siguiente página no esté vacía y no haya sido visitada, continuará.

** La lista de capítulos no tiene un límite fijo de 20 páginas**. Detiene el ciclo visitando la colección URL y es pesada por el capítulo URL.

Si cada página del sitio y entre páginas regresa por "el último capítulo antes de ", establece:

```json
"chapterSourceOrder": "desc"
```

La aplicación conservará el orden de origen en la carga y convertirá todo el directorio al nuevo orden de lectura estándar después de la carga.
`@css:...@[-1:0]` Revierte sólo una selección en una página y no expresa una reordenación completa de la página cruzada del directorio.

`chapterNextUrl` también puede ser una plantilla de dirección:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

Pero si el sitio devuelve duplicados de cualquier número de página a un URL diferente en la última página, la plantilla pura `$page` no sabe automáticamente cuando termina. La prioridad se da al verdadero " Siguiente página " enlace.

Cuando `chapterNextUrl` es CSS , XPath , JSONPath o `@js:` , responde a la tabla actual de la página de contenidos; el enlace relativo se analiza con la dirección actual de la página del directorio en `baseUrl` . Sólo el primer no vacío URL se utiliza cuando se devuelven varios valores.

## Parte del texto

Página web para “capítulos divididos en 1_2.html, 1_3.html”:

La página normal le permite leer la siguiente página directamente desde CSS :

```json
"contentNextUrl": "a.next@href"
```

JavaScript debe ser juzgado según el texto del enlace o la estructura de la página:

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS , XPath , JSONPath y `@js:` están respondiendo a la ruptura del texto actual. Enlaces relativos se descifran con la dirección de ruptura de la página actual `baseUrl` ; si se devuelven múltiples valores, se utiliza la primera no vacía URL. Aquí JS `result` es HTML , `baseUrl` es la hora actual y `page` es el número de la página a solicitar.

Condiciones actuales de protección:

- `contentNextUrl` Se detiene al devolver `null` / cadena vacía;
- La siguiente página URL se detiene al mismo tiempo que la página actual URL ;
- Nueva página `contentItems` para parar cuando está vacía;
- ** El máximo actual de 20 páginas leído en la parte principal del mismo capítulo.** Este es el límite máximo de protección para la parte principal del capítulo, no el límite de página para el directorio del capítulo.

## Prótesis de página

Search and Discovery Stream registra la firma solicitada, que incluye método, URL y cuerpo. Si la siguiente página produce solicitudes idénticas, `paginationCycle` se informará en lugar de una retry ilimitada.

La página del directorio detiene el ciclo con acceso a URL . La rotura de la página debe realmente crear la siguiente dirección de la página.

## `result` y `lastResult`

Principio de Entendimiento:

- **Regla de la adición**: `result` es generalmente el resultado de una fase anterior URL .
- ** Regla de parsing**: `result` es el único valor de la respuesta actual, el nodo de lista actual o la parte superior de la cadena.
- `lastResult` Retener los resultados del proceso aguas arriba para que las reglas actuales incluso si `result` Cambiarlo a HTML / Subnodo, dirección de arriba todavía disponible.

Por ejemplo, las páginas de capítulo pueden contener contenido "leer inmediatamente" y el siguiente nivel de enlace, y `contentItems` puede seleccionar el actual `result` o `lastResult` de la página.

## JS Session Range

- `loadJs` se realiza una vez en sesión inicial.
- Antes de que cada regla se implemente, se actualizará la variable global.
- Se puede cargar un directorio de obras y el cuerpo puede ser cargado para compartir sesiones de flujo de trabajo visibles, por lo que las variables globales establecidas por la JS pueden ser utilizadas por la JS posterior.
- Diferentes reglas y procesos simultáneos no comparten objetos globales.
- La sesión será destruida cuando salga del proceso correspondiente. No guarde la información de inicio de sesión permanente con una variable global de la JS. La sesión de inicio de sesión debe ser gestionada por la sesión de cookies.
