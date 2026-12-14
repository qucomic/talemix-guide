# Recomendaciones de dramas cortos

Las recomendaciones del juego corto se aplican a las reglas de vídeo móvil. Set `contentType: "video"` y retener `enableDiscover: true` (valor predeterminado). Si sólo las recomendaciones del juego corto son proporcionadas por la fuente, `discoverUrl` se puede omitir y `enableSearch` cerrado.

## Entrada e interpretación

- `recommendUrl` es la primera recomendación. Admite plantillas normales URL , plantillas de rotura de página, objeto de solicitud y dirección regla `@js:` . El objeto puede ser designado `method` , `headers` y `body` .
- Sólo `recommendUrl` sigue utilizando `discover*` para la extracción de obras, `discoverNextUrl` para cargar el próximo lote, y `chapter*` , `content*` para la adquisición de directorios y fuentes de juego. El portal de catalogación predeterminado no está configurado `recommendUrl` .
- Al mismo tiempo, `recommendFeed` , el juego corto recomienda el uso de un mapa independiente.

| `recommendFeed` Campos | Función |
| --- | --- |
| `list` | Es necesario rellenar la lista de extractos relativos a toda la respuesta recomendada. |
| `title` | El nombre de campo de interfaz es determinado por el selector. |
| `id` | Estabiliza el trabajo. `url` . Los dos están configurados por lo menos uno. |
| `url` | Detalles del trabajo o catálogo API . La colección completa se puede acceder según sea necesario en conjunto con `chapter*` . |
| `poster` | Seleccione la cubierta para apoyar la dirección, matriz de direcciones o objeto de recurso de imagen. |
| `media` | Vídeo corto o vista previa que se puede reproducir directamente. Múltiples valores son candidatos para el mismo vídeo [Recursos de vídeo](01-fields.md#video-resources)。 |
| `episodes` | Un catálogo completo de obras seleccionadas que contienen `list` , `title` , `id` , `url` , `media` mapas. |
| `mediaRole` | La capa exterior `media` se puede configurar a `full` cuando ya es un vídeo único completo. Incluso si se proporcionan direcciones detalladas y reglas de directorio, los recursos de capa externa se reproducen directamente. |
| `nextRequest` | Reglas de extensión opcionales para recibir la respuesta actual y generar la siguiente solicitud. |

Las tres direcciones corresponden a diferentes etapas. La obra `url` está disponible para Catalogue `chapter*` , una única colección `url` para información de reproducción `content*` , y `media` está disponible directamente desde el reproductor. La dirección relativa se basa en la dirección actual que responde a la solicitud correspondiente.

## Vídeo único y cursor

La siguiente es la regla ilustrativa completa. La dirección de la interfaz y el selector deben ser reemplazados por la fuente real.

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

Sólo se pueden omitir videos cortos que estabilizan IDs y direcciones de juego `url` . Puedes añadir el vídeo completo a la página de detalles. `url` Mapa y Set `"mediaRole": "full"` , la página sigue jugando sólo el vídeo completo.

## Conjunto completo de interfaces

`episodes.list` La lista de reproducción completa se toma en relación con el trabajo actual. Otros `episodes` campos se extraen en relación con un solo conjunto. Al menos `media` o `url` por conjunto se reproduce directamente en `media` . Sólo en un solo conjunto `url` , planta superior `contentItems` se configura y configura `contentUrl` se requiere para convertir la solicitud. Se recomienda que el monoconjunto estable `id` se mapee para permitir los cambios de la misma dirección.

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

## Detalles de la página Cuerpo de retorno o conjunto completo

Si la respuesta recomendada contiene sólo previsualizaciones o parte de la obra, se obtienen catálogos completos con el trabajo `url` más los campos `chapter*` existentes. La siguiente suposición es que los detalles API devuelven la entrada activa con `videos` , cada uno de los cuales apunta a un único conjunto de mensajes API .

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

`chapterUrl` Cuando usted deja un espacio para solicitar el trabajo `url` . El directorio API necesita ser convertido utilizando `chapterUrl` . Cuando usted no tiene una vista previa, el cliente toma el directorio y juega el primer set. Cuando usted configura la vista previa, el directorio puede ser cargado y retrigado independientemente, la vista previa y el progreso real de la pieza registrada por separado. El directorio sólo muestra la "ver copia completa" cuando usted tiene una pieza activa, y el juego de entrada se muestra dos puntos de entrada.

<a name="recommendation-pagination"></a>
## Reconsideración y validación

- `recommendFeed.nextRequest` Sólo se solicita el primer lote cuando salga del espacio. Puede extraer el siguiente conjunto completo de direcciones y también se puede utilizar `@js:` Respuesta actual `result` _Otro Organiser URLor solicitado por `null` . La misma fuente renueva la primera solicitud y la configuración de extensión se puede cubrir. HTTP El método y el cuerpo de la solicitud se especifican por la regla de renovación.
- Cuando se duplica un lote vacío o un lote entero, puede continuar a lo largo del cursor siempre y cuando tenga nuevas solicitudes. Se cargará un máximo de tres lotes a la vez y se renovarán las solicitudes repetidas. Cada vez que la interfaz devuelve el contenido aleatorio, también será necesario distinguir entre las solicitudes, por ejemplo, del cursor o los parámetros de rotura de página soportados por la interfaz.
- Verifique la estabilidad del ID de trabajo, ID de playbook y enlaces en la respuesta real. Revise el primero, lotes vacíos, repita el cursor, la pieza completa de la entrada y el directorio bajo demanda. La verificación sin línea sólo valida la estructura de reglas.
