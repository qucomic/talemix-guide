# JavaScript

JavaScript는 계산, 동적 주소, 서명, 데이터 정수 및 사용자 정의 바이트에 사용됩니다. 현재 모바일 엔드는 QuickJS 실행 규칙 스크립트를 사용합니다.

## 기본 정보

```javascript
@js:
(() => {
  return result.trim();
})()
```

단계 부호:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

JS 규칙은 반환될 수 있습니다:

- `string` / `number` / `boolean`
- `null`
- JSON 개체
- 배열 (위 값 포함)
- `async` IIFE의 결과를 포함하여 약속

주소 필드 (`recommendUrl` 및 `recommendFeed.nextRequest` JS의 주소를 포함) 만 허용 URL 문자열, 요청된 개체, 또는 `null` . 그것은 `discoverUrl` JS 문자열, 목록 또는 요청된 개체를 반환 할 수 있다는 것을 발견했다. Comic `contentItems`는 페이지에 의해 사진 URL 또는 구조화 된 개체를 반환한다. 같은 페이지에서 같은 페이지의 대체 그림 침대는 `lines` 같은 페이지에 개체의 배열과 전체에서 제시된다.[Comic-photo 라인 및 도면](06-images-and-transforms.md#manga-image-lines). 영상 `contentItems`는 URL 또는 돌려보낼 수 있습니다[비디오 리소스 개체 및 그 배열](01-fields.md#video-resources)。

## 글로벌 변수 유지

다음과 같은 변수는 각 구현 전에 업데이트됩니다:

| 변수 | 이름 * |
| --- | --- |
| `result` | 현재 입력. 주소 규칙은 보통 상류 결과입니다; take-up 규칙은 현재 응답 또는 현재 사슬 가치입니다. |
| `lastResult` | 상류 단계의 결과. 예를 들어, 신체 텍스트는 장 항목을 보존하는 분석 할 수 있습니다. |
| `baseUrl` | 현재 페이지 전체 주소. |
| `host` | 규칙 `host`. |
| `page` | 현재 페이지 번호, 시작 1. |
| `pageSize` | 컨텍스트의 현재 페이지 크기. |
| `cookie` | 규칙 쿠키 컨텍스트. |
| `keyword` | 검색어; 비 연구 단계는 보통 빈 문자열입니다. |

참고 :

- JS `keyword`, `page`, `result`, `$keyword`, `$page`, `$result`.
- 이 예약은 영구적인 글로벌 상태로 자동 처리하지 않으며, 다음 구현 전에 업데이트됩니다.
- 유형 `result`는 문자열, JSON, 배열 또는 바이트 배열일 수 있는 실행의 위치에 달려 있습니다. `Array.isArray(result)` 또는 `typeof result`를 첫째로 사용해야 하는 경우에.

## 체인 JS 및 독립 JS

### Chained JS: 가치 가치 실행

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS 먼저 사진 URL 목록을 얻을, JS는 각각 실행 URL 한 번, 각 시간 `result` 단일 문자열입니다.

### 독립적 인 JS : 자기 취득 목록

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

이 시점에서 JS는 한 번만 실행되며 `result`는 전체 현재 페이지 응답입니다.

### JS는 후에 계속 파는

규칙의 오래된 버전은 JS 후에 JSONPath, CSS 또는 XPath의 추가를 허용합니다. 새로운 버전은 또한 이 다단계 구현을 유지합니다:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

이것은 JavaScript로 `@json:` 아닙니다. 엔진은 정면에 있는 JS로, 그 후에 반환 가치 시작합니다.
다음 단계 `result` . JS는 문자열을 반환해야, 객체 또는 목록은 성공자는 읽을 수 있습니다.

## 작성자: API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | 이름 * |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

이 APIs는 워커이며 `await`이어야합니다. 오류 :

```javascript
const title = css(result, ".title@text").join("");
```

정확한:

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

상세한 반환 값에 대한 API [주소 및 요청](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs`는 일반 기능에 적합한 규칙 시행 세션의 초기화에서 한 번 수행됩니다.

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

다른 분야는 직접 불립니다:

```javascript
@js:normalizeTitle(result)
```

동의했다 :

- `loadJs`는 기능 및 필요한 일정을 정의하고 초기화 단계에서 현재 페이지와 관련된 요청을 보내지 않습니다.
- 공유 글로벌 변수는 동일한 가시적 규칙 스트림/세션에서만 볼 수 있으며, 다른 규칙은 JS 글로벌 객체를 공유하지 않습니다.
- 각 작업의 검색, 발견 및 세부 사항은 관리 세션이 있습니다. 작업의 카탈로그 및 작업의 몸은 동일한 작업 스트림을 공유합니다.
- 세션은 해당 프로세스에서 출발 후 발표되며 영구적인 데이터베이스를 고려할 수 없습니다.

## CryptoJS

2개의 선택권은 유효합니다:

```json
"useCryptoJS": true
```

또는 규칙에서 `CryptoJS`를 직접 사용하십시오. 일반적인 사용법:

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

표준 AES - 만화 사진 해독을 위한 CBC/ECB는, JS에 있는 교량의 맞은편에 많은 바이트의 수동 변속을 추천하지 않습니다, 사용하시기 바랍니다 [원본 AES 이미지 변환](06-images-and-transforms.md#aes-images)。

## Named JS 이미지 프로세서

이것은 일반 선택기 JS가 아닌 사진에 대한 특별한 바이트 바이트 변경 계약입니다. `loadJs`의 이름으로 이름을 붙입니다 :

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

`contentItems`는 기능 이름과 모수를 단지 돌려보냅니다:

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

거래의 끝에서 당신을 볼 수 있습니다. [이름 JavaScript 이미지 변환](06-images-and-transforms.md#named-javascript-image-transforms)。

## 보안 및 자원 제약

- 기본 JS는 과시의 약 5 초를 실행합니다. 실행은 시간이 경과 한 후 종료되며 배경에서 계속 실행되지 않습니다.
- 메모리, 스택, 브리지 및 불완전한 Promise 통화의 수에 상한 제한이 있습니다.
- 시스템 판독 기능은 없습니다.
- 친척, 절대, `file:`, HTTP / HTTPS 및 동적 외부 모듈의 수입은 금지됩니다.
- 타이머에 의존하지 않거나 현재 Promise backstage 작업에서 종료하지 마십시오.

## 일반적인 JS 오류

### `ReferenceError: content is not defined`

변수는 선언 된 블록에서만 유효합니다.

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

보통:

- `await css(...)` 없음;
- `loadJs`에서 정의되지 않는 통화 기능;
- `{bytes: ...}`의 개체로 `httpByte`에 의해 반환된 바이트를 고려하십시오.

### `Unexpected token '<'`

JS 소스 코드는 일반적으로 `<`이지만 HTML 응답은 `JSON.parse`로 전송됩니다. HTTP가 주에 있는지 먼저 확인하면 응답이 무엇인지 확인하고 유효 / 로그인 페이지가 리디렉션됩니다.
