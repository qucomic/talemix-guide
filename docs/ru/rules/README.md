# Руководство по правилам

[Главная](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

Правило является объектом JSON. Он не сохраняет контент, а вместо этого сохраняет способ получения контента: адрес, режим запроса, узлы списка, выбор поля, ссылки на разрыв страниц и необходимые JavaScript.

## Четыре этапа от страницы к контенту

| Фаза | Адресные поля | Список полей | Ключевой выход |
| --- | --- | --- | --- |
| Поиск | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Найден | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Рекомендация по короткой игре. | `recommendUrl` | `recommendFeed.list` или `discoverList` | Производство, драмы и источники дистрибуции |
| Содержимое | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Текст | `contentUrl` | Нет отдельного поля списка | `contentItems` |

Результаты предыдущего этапа будут включены в более поздний этап:

- Поиск/открытие `*Result` Обычно детали работы являются адресами. `itemOpenMode: "directContent"`, или прямым адресом главы или медиассылкой.
- Фаза каталога может быть использована для этого адреса в `chapterUrl`; оставьте пустой `chapterUrl` запросить его напрямую.
- `chapterResult` является результатом главы, которая рассекается каждым узлом главы и может быть адресом, идентификатором или структурированной строкой для использования по `contentUrl`.
- `chapterPayload` Исходные текстовые данные, которые вернулись с ответом каталога, могут быть извлечены из текущего узла главы.
- Если `chapterPayload` содержит допустимый результат, TaleMix пропускает запрос содержимого и разбирает этот результат с помощью `contentItems`. Иначе запрос использует `contentUrl`, а если поле пусто — напрямую `chapterResult`.

## Три типа выражения правил

### 1.Правила обращения

возвращает URL, или пропускает, или пропускает запросы в словах `searchUrl`, `chapterUrl`, `contentUrl`.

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

За более подробной информацией. [Правила адреса и запроса](02-address-and-request.md)。

### Правила извлечения элементов

Возвращает элементы или список из JSON узлов в полях списка, таких как `searchList`, `discoverList`, `chapterList`.

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. Правила оценки

Возвращает текст, атрибуты, HTML, URL, список или структурированный объект в слова `searchName`, `chapterResult`, `contentItems`.

```text
.title@text
a@href
#content@html
$.data.name
```

За более подробной информацией. [Избиратель & & Ценности](03-selectors-and-values.md)。

## Избиратель имеет отношение к тому, кто его выполняет.

- `searchList`/`discoverList`/`chapterList` ответили на реализацию в целом.
- `searchName`, `searchAuthor`, `searchResult` и т.д. в настоящее время выполняют `searchList` элементов.
- Поля `discover*` выполняются относительно текущего элемента `discoverList`.
- `chapterName`, `chapterResult`, `chapterPayload`, `chapterLock`, в отличие от текущего исполнения элементов `chapterList`; `chapterResult` и `chapterPayload`, по крайней мере, один завершен.
- `contentItems` Ответить на исполнение по отношению к тексту; где имеется `chapterPayload`, по отношению к результатам.
- Выберите значение `@js:` в задней цепи селектора, которое должно быть выполнено отдельно для каждого значения, возвращенного на предыдущем этапе.

## Маршрут обучения

- Начните писать правила:[Полевой словарь](01-fields.md) → [селекционер](03-selectors-and-values.md) → [Полный пример](07-examples.md)。
- Песня, подкаст или аудиокнига:[Ресурс Audio Play](01-fields.md#audio-playback)。
- Короткое видео, предварительный просмотр или полная игра:[Рекомендации по короткой игре.](11-short-drama-recommendations.md)。
- POST, заголовок или GBK требуется:[Адреса и запросы](02-address-and-request.md)。
- Расчеты, расшифровки или сборка API:[Правило JavaScript](04-javascript.md)。
- Текст поиска/каталога/тела имеет следующую страницу:[Page Break Сессия](05-pagination-and-session.md)。
- Фотографии комиксов нужно расшифровать или расшифровать AES:[Фотографии и трансформации](06-images-and-transforms.md)。
- На одной и той же странице есть много рисунков или разных рисунков:[Комик-фото линии и рисунки](06-images-and-transforms.md#manga-image-lines)。
- _Другой организатор[Частые ошибки и поиски](08-troubleshooting.md)。

## Рекомендуемые и совместимые

В документе используются два ярлыка:

- ** Рекомендуемый**: Ясность действующего движка правил типологии, например, структурированный объект, структурированный объект.
- ** Старая версия совместима **: Сохраняется запись для импорта старого правила ESO/Ikan, например, суффикса изображения `@headers{...}`, `searchKey`, `searchPage`.


## Запросы входа и доступа

Источник для входа: Read [Гармонизация конфигурации аутентификации](09-authentication.md)Новое правило использует `auth`; веб-сайт кода аутентификации может использовать `webview` + `cookieMode: "all"`, чтобы объявить, какие операции требуют входа в систему к `requiredFor`. Фактическое доказательство состоит в том, чтобы сохранить его независимо на стороне клиента, глава `chapterLock` поддерживает исходный синтаксис.


Резервная конфигурация домена см. [backupHosts - ограничения на совместное размещение и аутентификацию](10-backup-hosts.md)。
