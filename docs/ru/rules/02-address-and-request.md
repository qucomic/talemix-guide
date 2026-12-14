# Адреса и запросы

Правила адреса используются в `searchUrl`, `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` и части обрыва страницы. Его задача не только вернуться к URL, но и описать способ, заголовки, корпус и код.

## Обычные шаблоны URL

Самый простой адрес — это строка:

```text
/search?q=$keyword&page=$page
```

Поддерживаемые шаблонные переменные:

| рекомендованный | Совместимость | Значение |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Поиск слов |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Текущий номер страницы, начиная с 1 |
| `$pageSize` | `${pageSize}` | Контекст размера страницы, текущий поток правил обычно 20 |
| `$result` | `${result}` | результаты выше по потоку, например, детали или адреса глав |
| `$lastResult` | `${lastResult}` | Шаблон адресов соответствует результатам upstream |
| `$host` | `${host}`、`{{host}}` | Правило `host` |
| `$baseUrl` | `${baseUrl}` | Текущий адрес страницы |

Шаблон заменяется только один раз.Если `keyword` является строкой `$page`, он не будет заменен в качестве переменной номера страницы.

### Родственник URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` - разбор текущего доменного имени.
- `../page/2.html` Парсед относительно текущего каталога страниц.
- `//cdn...` является относительным адресом протокола, а фотографические ресурсы будут унифицированы согласно HTTPS; адрес страницы предполагает полный текст `https://`.

## Структурированный запрашиваемый объект

** Рекомендовано вернуться к объекту, когда требуется POST, заголовок или код:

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

| Свойства | Тип | Аннотации |
| --- | --- | --- |
| `url` | Струна | Она будет заполнена. Она может быть относительной URL. |
| `method` | Струна | Дефолт `GET`, который преобразуется в верхний регистр. |
| `headers` | Тема | Ключевое значение будет преобразовано в строку, а имя заголовка будет обрабатываться в каждом конкретном случае. |
| `body` | Весна/Объект/Список/JSON | Струны отправляются текстом, другие значения используются как JSON Сохранение данных. |
| `requestEncoding` | Струна | URL/Request Encoding, Support UTFAnd... GBK Series. |
| `encoding` | Струна | ** Старая версия совместима **: `requestEncoding` псевдонимов, которые не являются декодом ответа. |
| `responseEncoding` | Струна | Принудительный ответ на декодирование текста, например, g. `gbk`. |
| `skip` | булочка | `true` указывает на то, что текущий запрос был значительно обойден. |

JavaScript возвращаемая строка URL или объект больше не должны быть заменены шаблоном `$page`/`${keyword}`.

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Статический JSON Запрашиваемый объект

Не нужно JavaScript или писать строку JSON в адресном поле:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

Струна в Static JSON будет возвращена на замену шаблона исполнительного наследия; JS возвращает объект.

## Запрос Skip

Следующие значения возврата создают «запрос прыжка»:

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

Пустое правило `""` не означает то же самое, что возвращение `null`: пустое поле обычно означает адрес по умолчанию с использованием процесса; видимое правило `null` означает, что запрос не отправляется.

## GBK Запросы и ответы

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

- `requestEncoding: "gbk"` Для китайского URL параметр и запрос кодирования.
- Тело объекта под номером GBK будет отправлено к `application/x-www-form-urlencoded; charset=gbk`.
- `responseEncoding: "gbk"` используется для ответа на декодирование.Приложения, которые не заполнены, относятся к HTTP charset, HTML / XML charset Declaration, UTF - 8 validity, последняя попытка GBK.
- ** Старая версия `encoding: "gbk"` отображает только код запроса ** Если ответ также должен быть GBK, напишите `responseEncoding` четко.

<a name="webview-mode"></a>
## Режим WebView

Правила верхнего уровня:

```json
"fetchMode": "webview"
```

Этот режим использует визуальный сеанс браузера для загрузки страницы и возврата к рендерингу HTMLThat's, что мне нужно. JavaScript Отображение, Логин Куки или Проверка сайта GET страница.

Обязательный:

- Поддерживается только навигация GET.
- Не удалось закрыть временную папку: %
- Не возвращайтесь к HTTP, когда WebView не может выразить POST, потому что он потеряет проверенную сессию браузера.
- Не пишите `@webview:`.Текущий адресный асессор прямо отклоняет приставки `@webview:`, `@web:`, `@http:` и `@hetu:`.

## Сессия Cookie & Login

- HTTP с ответом `Set-Cookie` войдет в сессию правил.
- Файлы cookie разделены правилами, доменными именами, путями и Secure и не отправляют несвязанные доменные имена.
- WebView Сеансы сохраняют статус cookie и аутентификации браузера.
- `http.*` в JS также проходит через тот же уровень контролируемого запроса и не является независимой неактивной сетью.

<a name="javascript-requests"></a>
## Центральный запрос JS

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

- `http(url)`/`http.get(...)`/`http.post(...)`/`http.put(...)`/`http.delete(...)` возвращает текст ответа.
- `http.request(options)` возвращается `{status, url, headers, body, bytes}`.
- `httpByte(url, headers)` возвращает байтовые массивы. Стандартные правила не используют его для обработки изображений. [Структурированная трансформация изображения](06-images-and-transforms.md)。

## Обычные ошибки

- `url` Unquoted: `var url = https://...` не является законным JS и должен быть написан `var url = "https://..."`.
- Сделать ссылку Маркдауна URL: `[https://a.com](https://a.com)` недействительной `host`; необходимо сохранить только `https://a.com`.
- В JS `$keyword`: JS переменная `keyword`, `$keyword` является только обычным шаблоном адреса.
- Код адреса `@js:` Источник URL: Обычно это указывает на то, что поле не входит в процесс оценки адреса или что селектор страницы ошибочно записан в поле адреса.
