# 주소와 요청

주소 규칙은 `searchUrl`, `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` 및 페이지 틈의 부분에서 사용됩니다. 작업은 URL로 돌아갈뿐만 아니라 메서드, 헤더, 바디 및 코드를 설명하는 것입니다.

## 일반 URL 템플릿

간단한 주소는 문자열입니다:

```text
/search?q=$keyword&page=$page
```

지원된 템플렛 변수:

| . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 지원하다 | 이름 * |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | 단어를 검색 |
| `$page` | `${page}`、`{{page}}`、`searchPage` | 현재 페이지 번호, 시작 1 |
| `$pageSize` | `${pageSize}` | 페이지 크기 컨텍스트, 현재 규칙 스트림은 일반적으로 20 |
| `$result` | `${result}` | upstream 결과, 예, 세부 사항 또는 장 주소 |
| `$lastResult` | `${lastResult}` | 주소 템플릿은 업스트림 결과에 대응합니다. |
| `$host` | `${host}`、`{{host}}` | 규칙 `host` |
| `$baseUrl` | `${baseUrl}` | 현재 페이지 주소 |

템플릿은 한 번만 교체됩니다. `keyword`가 문자열 `$page`이라면 페이지 번호 변수로 대체되지 않습니다.

### 관계 URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` 현재 도메인 이름을 파싱.
- `../page/2.html` 현재 페이지 디렉토리에 상대를 파싱.
- `//cdn...`는 프로토콜의 상대 주소이며 사진 자원은 HTTPS에 따라 분류되지 않습니다. 페이지 주소는 `https://`의 전체 텍스트를 제안합니다.

## Structured 요청된 개체

**추천 ** POST, 헤더 또는 코드가 필요한 경우 객체로 반환하도록 수정됨:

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

| 제품 정보 | 제품정보 | 이름 * |
| --- | --- | --- |
| `url` | 팟캐스트 | 그것은 채워질 것입니다. 그것은 관계되는 URL일 수 있습니다. |
| `method` | 팟캐스트 | 과태 `GET`, 위례로 변환되는. |
| `headers` | 이름 * | 키 값은 문자열로 변환되며 헤더 이름은 case-by-case에 의해 처리됩니다. |
| `body` | 봄/목표/표/JSON | 요청 몸. 문자열은 텍스트로 전송되며 다른 값은 JSON 데이터 보존으로 사용됩니다. |
| `requestEncoding` | 팟캐스트 | URL / 요청 인코딩, 지원 UTFAnd ... GBK 시리즈. |
| `encoding` | 팟캐스트 | ** 오래된 버전 호환 **: `requestEncoding` 별명으로, 응답 디코딩에 양을 하지 않습니다. |
| `responseEncoding` | 팟캐스트 | 텍스트 디코딩에 대한 강제 응답, e. g. `gbk` . |
| `skip` | 뚱 베어 | `true`는 현재 요청이 크게 우회되었다는 것을 나타냅니다. |

JavaScript 반환 문자열 URL 또는 객체는 더 이상 `$page` / `${keyword}` 템플릿으로 대체 될 수 없습니다. 템플릿 문자열은 JS에서 직접 사용해야합니다.

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## 정적 JSON 요청된 객체

JavaScript가 필요하거나 주소 필드에서 JSON 문자열을 작성하지 마십시오.

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

Static JSON의 문자열은 임원 레거시 템플릿 교체로 반환됩니다. JS는 객체를 반환합니다.

## 공지사항

다음의 반환 값은 "jump request":

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

빈 규칙 `""`는 `null`를 반환과 정확히 동일하지 않습니다 : 빈 필드는 일반적으로 프로세스를 사용하여 기본 주소를 의미합니다. 눈에 보이는 규칙 `null`은 요청이 전송되지 않습니다.

## GBK 요청 및 응답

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

- `requestEncoding: "gbk"` 중국 URL 매개 변수 및 요청 인코딩에 대 한.
- GBK의 밑에 목표 몸은 `application/x-www-form-urlencoded; charset=gbk`에 의해 보내질 것입니다.
- `responseEncoding: "gbk"`는 해독에 응답하기 위하여 이용됩니다. 채워지지 않는 신청은 HTTP charset, HTML/XML charset 선언, UTF - 8 유효성, 마지막 시도 GBK를 나타납니다.
- ** 오래된 버전 `encoding: "gbk"`는 요청 코드**만 맵합니다. 응답이 GBK이어야 하는 경우, `responseEncoding`을 명확하게 작성하십시오.

<a name="webview-mode"></a>
## WebView 형태

규칙 최고 수준:

```json
"fetchMode": "webview"
```

이 모드는 페이지를로드하고 렌더링 HTMLThat에 반환하는 시각적 브라우저 세션을 사용합니다. JavaScript Rendering, 로그인 쿠키 또는 사이트 검증 GET 페이지.

묶기:

- 만 GET 내비게이션이 지원됩니다.
- 임시 폴더를 닫을 수 없습니다: %s
- WebView가 유효 브라우저 세션을 잃기 때문에 POST을 표현할 수 없을 때 HTTP로 돌아다니지 마십시오.
- `@webview:`를 쓰지 마십시오. 현재 주소 평가자는 `@webview:`, `@web:`, `@http:` 및 `@hetu:`의 prefixes를 표현합니다.

## 쿠키 및 로그인 세션

- HTTP 응답 `Set-Cookie` 규칙 세션을 입력합니다.
- 쿠키는 규칙, 도메인 이름, 경로 및 보안에 의해 분리되며 관련 도메인 이름을 전송하지 않습니다.
- WebView 세션은 브라우저 쿠키 및 인증 상태를 유지합니다.
- JS에 있는 `http.*`는 또한 동일한 통제되는 요구 수준을 통과하고 독립적인 비활동성 네트워크가 아닙니다.

<a name="javascript-requests"></a>
## JS 중앙 요청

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

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` 응답 텍스트를 반환합니다.
- `http.request(options)` 은 `{status, url, headers, body, bytes}` 을 반환합니다.
- `httpByte(url, headers)`는 바이트 배열을 반환합니다. 표준 규칙은 그림 가공에 그것을 사용하지 않습니다. 이미지 해독은 사용되어야 합니다 [Structured 이미지 변환](06-images-and-transforms.md)。

## 자주 묻는 질문

- `url` 불평: `var url = https://...`는 법적인 JS가 아니며 `var url = "https://..."`을 작성해야 합니다.
- Markdown 링크를 URL : `[https://a.com](https://a.com)` 유효하지 않음 `host`; 만 `https://a.com` 유지해야합니다.
- JS `$keyword`에서 : JS 변수 `keyword` , `$keyword`은 정상적인 주소 템플릿만 있습니다.
- 주소 코드. `@js:` 소스 URL : 이것은 일반적으로 필드가 주소 평가 프로세스를 입력하지 않거나 페이지 선택자는 주소 필드에 적절하게 작성된다는 것을 나타냅니다.
