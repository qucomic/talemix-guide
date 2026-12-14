# Guía de reglas

[Inicio](README.md) · **Idioma** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

Una regla describe cómo TaleMix encuentra y lee el contenido de una fuente. Esta guía cubre los campos principales, el flujo de trabajo de pruebas, y los casos de fracaso común.

## Importación y prueba

Abrir Configuración, luego Gestión de Reglas. Utilice Importar para seleccionar un archivo JSON. También puede pegar JSON en el diálogo de importación. Importar el paquete de ejemplo, habilitar la regla que desee, y probarlo en la depuración de Regla antes de editarlo.

Un archivo JSON puede contener un objeto de regla o una serie de objetos de regla. Dar a cada regla un identificador único y un nombre legible. Prueba búsqueda y descubrimiento independiente, luego comprueba capítulos y contenido en ese orden.

## Campos de reglas y flujo de contenidos

Utilice un identificador estable, un nombre de pantalla, una URL de origen y un tipo de contenido. Habilitar búsqueda y descubrimiento por separado. Los nombres de campo a continuación son claves JSON literales.

La búsqueda y el descubrimiento producen un título y una dirección de resultado. La dirección abre la página de detalles por defecto. Las reglas del capítulo convierten esa página en enlaces del capítulo. Las reglas del contenido convierten una respuesta del capítulo en texto, imágenes o medios jugables.

Si el campo de solicitud de capítulo está vacío, el motor puede utilizar la dirección de trabajo seleccionada. Si el campo de solicitud de contenido está vacío, el motor puede utilizar la dirección de capítulo seleccionada. Para un solo elemento jugable, el modo de contenido directo puede saltar la lista de capítulos.

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## Direcciones y solicitudes

Una dirección puede ser absoluta o relativa a la fuente. El motor resuelve resultados relativos en el contexto de la respuesta que los produjo. Construya consultas con las variables de palabra clave y página. Agregue una entrada de descubrimiento y confirme que su selección abre la URL esperada.

Use un objeto de solicitud cuando un punto final necesite un método HTTP, encabezados o un cuerpo más allá de una simple URL. Mantenga las codificacións de solicitud y respuesta separadas cuando una fuente anterior los requiera. Compruebe la URL final y el estado en la depuración de Regla.

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## Selectores y valores

Utilice CSS para combinar listas HTML y extraer texto o atributos. Los selectores de campo se ejecutan contra cada nodo de resultado, por lo que un selector que trabaja contra una página entera puede producir nada dentro de un artículo. XPath y JSONPath también son compatibles para los tipos de respuesta apropiados.

Revise ese título y los selectores de resultados devuelven valores para el mismo artículo. Texto, enlaces e imágenes tienen diferentes extractores. Para las respuestas JSON, inspeccione la estructura real antes de escribir un camino.

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## Procesamiento de JavaScript

Utilice JavaScript cuando una solicitud o un valor extraído necesita una transformación que los selectores no pueden expresar. Pruebe el selector primero, a continuación, agregue la transformación más pequeña necesaria. Regrese un valor del tipo esperado por el campo receptor.

Los ayudantes compartidos pueden ser declarados en el script de sesión. Mantenga su entrada explícita y mantenga las credenciales fuera de scripts y ejemplos. Una transformación de campo puede recibir el valor extraído actual.

```text
loadJs
.title@text@js:String(result).trim()
```

## Paginación y sesiones

Los campos de página siguiente deben devolver una dirección actual de la respuesta actual. Deténgase cuando la dirección esté vacía. Pruebe las dos primeras páginas y la última página para capturar resultados duplicados, un cursor repetido, o un enlace que regrese a la primera página.

Mantenga los pasos dependientes de la sesión en el mismo flujo de reglas. Si un resultado funciona sólo después de la reapertura de un navegador, compruebe si las solicitudes necesitan la misma sesión de reglas y si la fuente requiere registro.

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## Novelas, manga, vídeo y audio

Una regla novedosa devuelve texto legible. Una regla del manga devuelve URLs de imagen o objetos de recursos de imagen. El lector mantiene el orden devuelto por la regla, así que compruebe el orden de página antes de añadir paginación o imagen transforma.

Las reglas de vídeo y audio pueden devolver una URL de medios jugables o un objeto de recurso soportado. Una página web que incrusta un reproductor y un archivo de medios jugables son diferentes salidas. Revise la solicitud de medios, formato y cualquier encabezado requerido en el reproductor.

Un recurso de imagen puede especificar una URL y encabezados. Agregue una transformación de imagen sólo cuando la fuente lo requiera y el cliente apoya esa transformación. Comience con una regla de imagen simple de trabajo antes de permitir el procesamiento adicional.

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## autenticación del sitio

Una regla puede describir el método de registro de un sitio. El objeto de autenticación define el método y donde se aplica. El usuario final entra credenciales a través del flujo de registro de reglas de la aplicación.

Mantenga contraseñas, cookies de sesión y datos de acceso de JSON compartidos. Utilice los orígenes HTTPS de confianza explícita para solicitudes autenticadas y pruebe el flujo de inicio de sesión contra un servicio que administra.

```text
auth.version
auth.entries
auth.inject
```

## Los anfitriones de respaldo

Establezca un host de copia de seguridad sólo cuando sirve la misma estructura de origen. Verifique sus URLs, selectores y respuestas de medios por separado. Mantenga las restricciones de entrada y origen abarcadas a los puntos finales para los que fueron diseñados.

```text
backupHosts
```

## Recomendaciones de corto plazo

Las recomendaciones de Short-drama usan una regla de vídeo. Establece la dirección de entrada de recomendación y mapea los elementos de alimentación. Un pienso dedicado puede mapear previsiones, listas de episodios y un cursor; una regla más simple puede reutilizar campos de descubrimiento cuando su salida coincide con el alimento.

```text
recommendUrl
recommendFeed
```

## Solución de problemas

Comienza con la primera etapa de falla. Consulta la URL de solicitud y el estado, luego verifica el selector de lista, campos de elementos y el selector de contenido final. Compare un artículo exitoso con una respuesta de muestra guardada.

Para resultados vacíos, compruebe si el servidor devolvió una página de inicio de sesión, una página de error o un formato de respuesta diferente. Un estado de HTTP exitoso no garantiza la respuesta contiene contenido.

Al compartir un informe de fallos, incluye la versión de aplicación, el tipo de contenido, la etapa fallida, y una regla mínima o respuesta redactada. Eliminar direcciones y credenciales privadas.

## Ejemplos para descargar

Estas reglas de muestra utilizan selectores CSS y accesorios HTML simples. Lea el JSON para cada tipo de contenido, o importar el paquete combinado.

[Todos los cuatro ejemplos](../../rule_example/all.json) · [Novelas](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Videos](../../rule_example/video.json) · [Audio](../../rule_example/audio.json)

Las reglas agrupadas apuntan al servidor demo local. Al hospedar este sitio, establecer la URL de base pública en tiempo de construcción para generar archivos de importación que apuntan a sus accesorios hospedados.
