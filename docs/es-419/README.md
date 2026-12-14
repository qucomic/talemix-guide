# TaleMix

Leer novelas y manga. Ver vídeos. Escuchar audio. TaleMix reúne estas experiencias en una app con fuentes que puedes añadir a través de reglas.

[Guía de reglas](../es-419/rules/README.md) · [Ejemplos de la regla](../../rule_example/all.json)

**Idioma** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## Descarga e instalación

Elija una versión disponible para su dispositivo. Importe una regla o suscripción para agregar fuentes de contenido.

- **Android** — Enlace de descarga pendiente
- **iOS** — Enlace de descarga pendiente

### Requisitos de duración

- Android 7.0 o posterior ( API 24). La instalación de un APK fuera de una tienda puede requerir el permiso de instalación a la aplicación que abre el archivo.
- iOS 13.0 o posterior es el objetivo de despliegue configurado. Utilice el enlace de distribución listado para la liberación cuando se dispone de uno.

## Capturas de pantalla

| Inicio | Buscar | Dramas |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="Inicio"> | <img src="../../screenshots/search.png" width="200" alt="Buscar"> | <img src="../../screenshots/shorts.png" width="200" alt="Dramas"> |

| Historial | Categorías | Lector de novelas |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="Historial"> | <img src="../../screenshots/classify.png" width="200" alt="Categorías"> | <img src="../../screenshots/read.png" width="200" alt="Lector de novelas"> |

| Lector de manga | Reproductor de video | Mis descargas |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="Lector de manga"> | <img src="../../screenshots/play.png" width="200" alt="Reproductor de video"> | <img src="../../screenshots/download.png" width="200" alt="Mis descargas"> |

## Características del proyecto

- Leer novelas y manga, ver vídeo y cortos dramas, y escuchar música o audiolibros.
- Descubrir y buscar contenido a través de reglas. Las reglas pueden analizar detalles, listas de capítulos y contenidos.
- Configurar selectores, solicitudes, paginación y JavaScript procesamiento en JSON .
- Importar un archivo o suscribirse a una colección de reglas. Los autores de reglas pueden mantener sus colecciones independientemente.
- Utilice favoritos, historia, descargas sin conexión donde se admiten, y 16 idiomas de interfaz.

## Primeros pasos

Abrir Descubrir buscar fuentes habilitadas, o utilizar Buscar encontrar un título. Abrir ajustes para cambiar el idioma de la interfaz o gestionar reglas y suscripciones.

## Publicación independiente para autores de normas

Los autores de reglas pueden mantener sus propias fuentes, categorías, comportamiento de búsqueda, nombres, iconos, suscripciones y promociones opcionales. Compartir una suscripción URL directamente o como código QR. TaleMix ejecuta las reglas y muestra los resultados.

### Flujo de trabajo publicado

1. Escribe y prueba tus reglas. Publica su JSON a una dirección de HTTPS accesible al público.
2. Para añadir una promoción de autor, establece `adUrl` a un HTTPS URL separado que devuelve el objeto ad JSON.
3. En TaleMix , agregue la suscripción URL para importar sus reglas.
4. Después de cambiar las reglas, refresque la suscripción en TaleMix para buscar la nueva configuración.
5. Mantener los datos de anuncio de forma independiente. El cliente recoge los cambios cuando se reproducen los datos de anuncio de nuevo.

> La suscripción y el anuncio URLs son separados. Utilice un punto final JSON para `adUrl` , en lugar de la imagen URL en sí.

### Campos de anuncios

| Campo | Descripción |
| --- | --- |
| `version` | entero requerido, actualmente `1` . |
| `ads` | Una matriz vacía significa que no hay anuncios de autor. |
| `id` | Identificador no vacío requerido, único dentro de la respuesta. |
| `placement` | Necesario. Uso `category_masonry` , `detail_card` , `reader_chapter_end` , o `video_preroll` . |
| `imageUrl` / `targetUrl` | Los anuncios de imagen utilizan absoluto HTTPS URLs . |
| `videoUrl` | Se requiere para pre-roll. Usa un enlace HTTPS MP4. Los clips juegan durante los 15 segundos más, se puede esquiar después de 5 segundos, y tiempo fuera después de 10 segundos si la reproducción no ha comenzado. |
| `posterUrl` | Opcional absoluta HTTPS imagen mostrada mientras el pre-roll se carga. |
| `title` | Necesario para detalles y anuncios de capítulo, opcional para pre-rollo, no utilizado en fichas de categoría. |
| `description` / `buttonText` | Texto opcional para los anuncios detallados y de capítulos. |
| `openMode` | Opcional. `in_app` se abre en TaleMix , mientras que `external` manos fuera al sistema. Defaults a `in_app` . |

Los ratios de imagen recomendados son 5:7 para las categorías y 1:1 para los detalles y los anuncios de capítulos. Los diferentes ratios son centrados. Cada colocación lee hasta cinco entradas válidas. El anuncio incluido JSON utiliza el ejemplo URLs para demostrar el formato.

## Ejemplos de la regla

Descargue el paquete o un archivo JSON individual e importe de la gestión Regla. Estos ejemplos utilizan el contenido demo original con un resultado de búsqueda fijo, para que pueda inspeccionar el flujo completo sin una cuenta.

[Todos los cuatro ejemplos](../../rule_example/all.json) · [Novelas](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Videos](../../rule_example/video.json) · [Audio](../../rule_example/audio.json) · [Campos de anuncios JSON](../../rule_example/rule_ads.json)

Las reglas agrupadas apuntan al servidor demo local. Al hospedar este sitio, establecer la URL de base pública en tiempo de construcción para generar archivos de importación que apuntan a sus accesorios hospedados.

## Desarrollo de las normas

Comience con el manual completo y su índice de capítulo. Los temas incluyen campos, solicitudes, selectores, JavaScript , paginación, imágenes, autenticación, hosts de copia de seguridad y recomendaciones de corto-drama. Utilice las muestras descargables para aprender el formato de importación.

[Guía de reglas](../es-419/rules/README.md)

- [Referencia de campos](../es-419/rules/01-fields.md)
- [Direcciones y solicitudes](../es-419/rules/02-address-and-request.md)
- [Selectores y valores](../es-419/rules/03-selectors-and-values.md)
- [JavaScript](../es-419/rules/04-javascript.md)
- [Paginación y sesiones](../es-419/rules/05-pagination-and-session.md)
- [Imágenes y transformaciones](../es-419/rules/06-images-and-transforms.md)
- [Ejemplos completos](../es-419/rules/07-examples.md)
- [Solución de problemas](../es-419/rules/08-troubleshooting.md)
- [Autenticación de reglas v1](../es-419/rules/09-authentication.md)
- [Hosts de respaldo (backupHosts)](../es-419/rules/10-backup-hosts.md)
- [Recomendaciones de dramas cortos](../es-419/rules/11-short-drama-recommendations.md)

## Escribir reglas con un agente de inteligencia artificial

Un agente puede leer la habilidad de redacción de reglas del repositorio para redactar y verificar las reglas JSON. Si el agente no descubre las habilidades automáticamente, pídale que lea el archivo de habilidad explícitamente.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### Momento de ejemplo

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

Ejecute el validador en un objeto de regla JSON ordinario, luego verifique los resultados reales dentro de TaleMix .

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## Estado de uso

TaleMix ejecuta reglas y muestra contenido recuperado de sus fuentes. Las reglas de demostración y los anuncios de autor ilustran el formato. Los autores de reglas son responsables de las fuentes, promociones y configuraciones que publican.

## Feedback

Al informar de un problema, incluye la versión de aplicación, plataforma, modelo de dispositivo y pasos para reproducirlo. Para un problema de reglas, incluya la etapa de falla y una regla mínima con cualquier credenciales eliminadas.

## Sobre este repositorio

Este repositorio contiene TaleMix enlaces de liberación, capturas de pantalla, documentación de reglas y ejemplos. El código de aplicación se mantiene por separado.
