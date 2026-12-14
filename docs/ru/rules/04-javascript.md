# JavaScript

JavaScript используется для вычислений, динамических адресов, сигнатур, целых чисел данных и пользовательских байтов, которые не могут быть выражены селектором. Текущий мобильный конец использует скрипт правил QuickJS.

## Базовый

```javascript
@js:
(() => {
  return result.trim();
})()
```

Шаг кода:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

Правила JS могут быть возвращены:

- `string` / `number` / `boolean`
- `null`
- Объект JSON
- Array (включает вышеперечисленные значения)
- Обещание, включая результаты `async` IIFE

Адресные поля (включая адреса `recommendUrl` и `recommendFeed.nextRequest` JS) принимают только URL строк, запрашиваемых объектов или `null`. Было обнаружено, что `discoverUrl` JS может возвращать строки, списки или запрашиваемые объекты. Комикс `contentItems` возвращает изображения URL или структурированные объекты по странице. Альтернативная чертежная кровать на той же странице находится в массиве `lines` объектов на той же странице и представлена в полном объеме.[Комик-фото линии и рисунки](06-images-and-transforms.md#manga-image-lines)Видео `contentItems` может возвращать URL или[Объекты видеоресурсов и их массивы](01-fields.md#video-resources)。

## Держите глобальные переменные

Перед каждой реализацией обновляются следующие переменные:

| Переменные | Значение |
| --- | --- |
| `result` | Правило адреса обычно является результатом вверх по течению; правило захвата - текущий ответ или значение текущей цепи. |
| `lastResult` | Например, текст тела может быть проанализирован для сохранения вводной части главы. |
| `baseUrl` | Текущая страница полный адрес. |
| `host` | Правило `host`. |
| `page` | Текущий номер страницы, начиная с 1. |
| `pageSize` | Текущий размер страницы в контексте. |
| `cookie` | Правило Cookie контекст. |
| `keyword` | Поисковые слова; непоисковая стадия обычно представляет собой пустую строку. |

Примечание:

- JS `keyword`, `page`, `result`, не `$keyword`, `$page`, `$result`.
- Не прикрывайте эти оговорки как постоянное глобальное государство, и они будут обновлены до следующей реализации.
- Тип `result` зависит от расположения исполнения, которое может быть строкой, JSON, массивом или байтовым массивом.Если вам нужно сначала использовать `Array.isArray(result)` или `typeof result`.

## Цепочка JS и независимость JS

### Цепочка JS: выполнение по стоимости

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS Сначала получите список фотографий URL, JS выполняет каждый URL один раз, каждый раз `result` является одной строкой.

### Независимый JS: список самоприобретения

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

На данный момент JS выполняется только один раз, `result` - это весь текущий ответ страницы.

### JS продолжает работать после

Старая версия правил допускает добавление JSONPath, CSS или XPath после JS. Новая версия также сохраняет эту многоступенчатую реализацию:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

Это не `@json:`, как у JavaScript. Двигатель запустится с JS впереди, затем обратная величина.
На следующем этапе `result` JS должен вернуть строку, объект или список, который может прочитать преемник.

## Селектор API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | Назад |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

Эти APIs являются ходячими и должны быть `await`.

```javascript
const title = css(result, ".title@text").join("");
```

Правильно:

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

API для подробных значений возврата [Адреса и запросы](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` выполняется один раз при инициализации сессии по обеспечению соблюдения правил, подходящей для публичных функций:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

Другие поля называются непосредственно:

```javascript
@js:normalizeTitle(result)
```

Договорились:

- `loadJs` определяет только функции и необходимые константы и не отправляет запросы, связанные с текущей страницей на стадии инициализации.
- Общие глобальные переменные видны только в одном и том же видимом потоке правил / сессии, и разные правила не разделяют глобальные объекты JS.
- Поиски, обнаружение и детали работы имеют управляемый сеанс; каталог работы и тело работы имеют один и тот же рабочий поток.
- Сессия выпускается после выхода из соответствующего процесса и не может считаться постоянной базой данных.

## CryptoJS

Доступны два варианта:

```json
"useCryptoJS": true
```

или использовать `CryptoJS` непосредственно в правилах.

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Стандарт AES - CBC / ECB для расшифровки комических изображений, не рекомендует ручную передачу большого количества байтов через мост в JS, пожалуйста, используйте [Оригинальное название: AES Image Transformation](06-images-and-transforms.md#aes-images)。

## Оборудование JS Image Processor

Это специальное соглашение об изменении байт-байт для изображений, а не обычный селекционер JS. Определяет названную функцию в `loadJs`:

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

`contentItems` возвращает только имена и параметры функций:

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

Увидимся в конце сделки. [Название JavaScript Трансформация изображения](06-images-and-transforms.md#named-javascript-image-transforms)。

## Ограничения в области безопасности и ресурсов

- JS по умолчанию выполняет около 5 секунд овертайма.Пробег будет прекращен по истечении времени и не будет продолжать работу в фоновом режиме.
- Существует верхний предел по количеству памяти, стеков, мостов и незавершенных вызовов Обещания.
- Возможность чтения системы не предоставляется.
- Запрещается импорт относительных, абсолютных, `file:`, HTTP/HTTPS и динамических внешних модулей.
- Не полагайтесь на таймер или выход из текущей задачи за кулисами.

## Обычные ошибки JS

### `ReferenceError: content is not defined`

Переменные действительны только в блоках, где они объявлены:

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

Обычно:

- No `await css(...)`;
- функции вызовов, не определенные в `loadJs`;
- Рассмотрим байты, возвращенные `httpByte` как объекты `{bytes: ...}`.

### `Unexpected token '<'`

Исходный код JS обычно не `<`, но ответ HTML передается на `JSON.parse`.Сначала проверьте, находится ли HTTP в состоянии, каков ответ и перенаправлена ли проверенная/зарегистрированная страница.
