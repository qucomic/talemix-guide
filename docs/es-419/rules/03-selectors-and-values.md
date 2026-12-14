# Selectores y valores

Las reglas de extracción soportan CSS , XPath , JSONPath , regular, JavaScript , plantilla, resultado fusión y salida alternativa. El motor compila toda la expresión, y no hace simplemente un global `split("||")` para el código fuente JS.

## CSS

```text
@css:.book-item
.book-item
```

`@css:` puede omitirse. Cuando las reglas no comienzan con `//` , `$.` u otros prefijos explícitos, el tratamiento predeterminado es CSS .

### Toma Fields

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| Postfix | Resultado |
| --- | --- |
| `@text` | Texto del nodo, por defecto |
| `@html` | Convertir nodo HTML en texto legible elimina scripts e interferencia de etiquetas puras |
| `@outerHtml` | Nodo original HTML |
| `@href`、`@src`、`@data-src` | Propiedades corresponsales |
| `@abs:href` | **Sintaxis compatible**: La resolución actual es el atributo `href`, verdadero absoluto URL estandarizado por el proceso de dirección/recurso posterior |

### Lección de texto directo

Al distinguir el nodo 's propio texto de la de las generaciones futuras, utilice el visible `@css:` :

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` devuelve el texto directo del elemento mismo, que no contiene el texto de los subelementos.
- `@textNodes` devuelve el nodo de texto directo del elemento; los resultados de los múltiples elementos coincidentes se fusionan según las reglas de la lista normal.

### CSS Resultados de la consulta Establecer la operación

Los resultados se escriben después del selector completo CSS y antes del lector:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- Seleccione un resultado para un solo número, y los números negativos se cuentan al final.
- `start:end` es un rango de dos extremos que se puede añadir a `step` .
- `!` Excluye índices o rangos especificados.
- `[-1:0]` Reordenar los resultados.
- La operación fue ejecutada para el resultado de la consulta completa y por lo tanto no se puede escribir como `@css:.group@[1]>a` .

CSS se puede utilizar para subselectores relativos:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

Cuando los campos se ejecutan en relación con el nodo de la lista actual, la selección comienza con `>` que significa que sólo los subelementos directos del nodo actual son emparejados, lo que significa el equivalente de `:scope > ...` en el dominio del nodo actual:

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` pide cualquier descendencia futura a cualquier profundidad dentro del nodo actual `a` .
- `>a@text` Query sólo los subelementos directos del nodo actual `a` .
- Prefacio `>` Las extensiones relativas de Ikan CSS; entre selectores `>` Todavía normal. CSS Subconjunto directo.

### El nodo de la lista actual toma valor

Las frases `searchName` , `discoverName` , `chapterName` se ejecutan en relación con los nodos de la lista actual.
La escritura depende de si el selector de lista ha seleccionado el elemento objetivo.

Cuando los nodos de la lista son embalajes/envases exteriores, los elementos internos deben continuar:

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

Lista Nodo ya es el objetivo `<a>` , leer directamente el nodo actual:

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

Compatibilidad actual del motor `@text` , `@html` , `@outerHtml` , `@href` Esperar el plomo. `@` Está escrito en inglés.
Pero las nuevas reglas se utilizan uniformemente sin un plomo. `@` Es... `text` , `html` , `outerHtml` , `href` .
El plomo `@` se utiliza principalmente para el sufijo de valor en el dispositivo de selección completa, e. g. `a@text` .

### Hipótesis estructural

El motor de regla soporta las hipótesis estructurales más comunes en el navegador:

- Ubicación del niño: `:first-child` , `:last-child` , `:only-child` , `:nth-child(...)` , `:nth-last-child(...)`
- Mismo tipo: `:first-of-type` , `:last-of-type` , `:only-of-type` , `:nth-of-type(...)` , `:nth-last-of-type(...)`
- Exclusión sencilla: `:not(...)`

`nth-*` Admite enteros, `odd` , `even` y fórmulas estándar `An+B`:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Posición por Element Node, roturas de línea y texto puro en HTML no asumirá los números de serie; `*-of-type`
Cuenta sólo entre los mismos elementos de etiqueta en el mismo punto padre.

El navegador actual CSS4 no está completo. `:has(...)` , `:is(...)` , `:where(...)` ,
Los elementos de hipocresía como `:hover` , `:active` , `:checked` y `::before` no están disponibles para uso en los selectores de reglas.
Estos casos deben ser reemplazados por un selector de atributos/nombre de clase estable, utilizando JavaScript si no es posible expresarlos.

### Versión antigua CSS Breve

Guardar para la importación de viejas reglas:

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

La nueva regla da preferencia al selector estándar CSS.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` se puede omitir, e identificar automáticamente a principios de `//` .

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

El motor actual produce un subconjunto de XPath requerido para la resolución de reglas, que no es un motor completo W3C XPath. Soporte claro:

- `/` sub-eje, `//` ejes descendientes, y `/html/body/...` camino absoluto;
- `[2]` y detrás de la agrupación `(//div)[2]` ;
- atributos como `[@id="content"]` , `[@data-type="book"]` ;
- Las propiedades incluyen `contains(@class, "item")` ;
- El texto contiene `contains(normalize-space(.), "下一章")` ;
- `and` , `or` combinaciones en el término;
- `/text()` toma texto, `/@href` toma propiedades, `/html()` convertidos a texto legible, `/only()` utiliza la lectura de nodo interior compatible.

No adivine que cualquier eje XPath, función o palabra compleja también puede funcionar. Si va más allá de la gama anterior, use CSS o `@js:` en su lugar, y verifique con una respuesta real.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` puede ser omitido, prefijo no es sensible.

Retomar valores para cada objeto JSON en la lista:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## Valor ordinario

** La versión antigua es compatible**: se puede obtener un partido regular del texto actual a partir de `:`:

```text
:第\d+章
```

Los positivos complejos recomiendan reglas de reemplazo o JSs , que son más legibles.

## Resultados combinados `&&`

`&&` implementará todas las ramas y consolidará los resultados:

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

Hay dos tipos diferentes de estructuras de tarjetas que se aplican a la misma página. No es una "intersección" de CSS, sino una combinación de los resultados de las reglas.

## Stagger Merge `%%`

`%%` tomará un resultado en el orden de las ramas hasta que todas las ramas estén agotadas:

```text
.primary%%.secondary
```

Si ambos devuelven `[A1, A2]` y `[B1, B2, B3]` respectivamente, el resultado es:
`[A1, B1, A2, B2, B3]` . Se utiliza para preservar la sintaxis de la expresión escalonada de Legado, que no es equivalente a `&&` .

## Alternative Back `||`

`||` ejecutará de izquierda a derecha y devolverá el primer resultado no vacío:

```text
.primary-title@text||h1@text||title@text
```

No en conflicto con la JS `||` :

```javascript
@js:result.name || "未知名称"
```

El compilador identificará el separador en comillas, corchetes, objetos, arrays e internos regulares y no dividirá ciegamente.

## Cadena JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

Orden de aplicación:

1. `.bookname>a@href` devuelve la lista de URL primero.
2. `@js:` ejecuta por separado para cada URL en la lista.
3. Cada JS `result` es la cadena actual de URL.
4. El valor de retorno de cada JS se fusiona en la lista final.

Si desea que la JS procese toda la lista a la vez, comience con `@js:` , llame a la selección en la JS:

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

También puede seguir dando el valor de retorno de la JS a un analista de seguimiento.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

La orden de ejecución es: JS ejecuta primero y devuelve la cadena o objeto JSON, luego `@json:$..url`
Tome todas las direcciones de foto de este valor de retorno. La etiqueta en la etapa posterior debe estar ubicada en la capa superior JavaScript; escrita en cadenas,
`@json:` dentro de la función regular, objeto o no se utilizará como separador de escenarios.

## Plantilla de cuerda `{{...}}`

```text
作者：{{.author@text}}
```

Múltiples valores de lista se agrupan por índice:

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

Si la longitud de las dos listas es diferente, el resultado es una lista más corta.

## Reemplazamiento `##`

Formato:

```text
规则##正则##替换文本##是否只替换第一个
```

Ejemplo:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- No escriba un texto de reemplazo para eliminar el partido.
- En el último párrafo `true` se indica la sustitución de sólo el primero; `false` o la omisión de todos los reemplazos.
- Sustitúyase el texto en apoyo de `$1` y `${1}` grupos de captura.
- `##` se analizará como un gramatical superior, y se recomienda ser reemplazado por JS en un tiempo muy complejo.

Al escribir JSON , el corte negativo en la regla regular pasa por otra conversión de JSON . Por ejemplo, filtrado
`.txtnav@html` de `dingdianzww.org` :

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON decodificado, el positivo real es `dingdianzww\.org` . `@` es el separador de reglas Ikan, escrito directamente
`@` es suficiente; no escriba `\@` , que no es una conversión legal JSON .

## Diferencia entre Lista y Cierre

- lista de campo.
- El campo de valor devuelve múltiples cadenas.
- Cuando una llamada interna requiere una sola cadena, el valor múltiple está conectado en dos espacios.
- No confíe en la JS para girar automáticamente el objeto elemento a JSON . El nodo HTML que cruza el límite JS se expresa en una cadena de HTML .
