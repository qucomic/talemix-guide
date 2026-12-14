# 이미지 요청과 변환

`discoverCover`, `searchCover`, `chapterCover` 및 만화 `contentItems`는 사진 자원 의정서의 동일한 세트를 이용합니다. 그들은 URL 또는 구조화한 그림 자원에 정상적인 그림에 돌려보낼 수 있습니다. 구조화된 자원은 “사진 주소”에 의해 따로따로 보일 것입니다 “사진의 의존하는 우두머리” 및 “다운로드 후에 바이트”.

## 분야의 수와 결과 적용

| 제품정보 | 결과 사용 |
| --- | --- |
| `discoverCover` | 이 시간에 작업을 발견하는 첫 번째 효과적인 사진 자원 |
| `searchCover` | 현재 검색의 첫 번째 유효 사진 자원 |
| `chapterCover` | 현재 장에 대한 첫 번째 유효 사진 자원 |
| 만화 `contentItems` | 모든 사진 자원, 규칙에 따라 주문에 반환 |

모든 4개의 분야는 뒤에 오는 5개의 모양을 지원했습니다:

1. 정상 URL 끈;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

체인 규칙 (예 : `img@src@js:...` )은 각각 선택한 결과 JavaScript에 별도로 실행됩니다 ♪ 그래서 그들 중 하나 `result` 그것은 단일입니다. URL . 커버 필드 궁극적으로 첫 번째 유효 개체를 가지고, 만화 책 텍스트 모든 개체를 유지.

## 왼쪽 / 오른쪽 커버

추가 클라이언트 지원은 `discoverCover`, `searchCover`, `chapterCover`로 돌려보낼 수 있습니다
`{"compose": [左图, 右图]}` 목표. 배열은 2개의 위치에, 각 받기 그림 URL, 조정됩니다
포함 independence `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`이름 * URL 분리형
현재 응답 주소로 파싱. 정상적인 배열은 여전히 값의 원래 덮개 semantic를 사용하고, 만화의 목록은 변하지 않습니다.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

클라이언트의 국부적으로 종합은 투명한 PNG, 가득 차있는 공간에서 보이는 좌우 동등한 것 및 동등물입니다. 단 하나 측 선적이 실패할 때 집중하는
또 다른 것을 보여, 원래의 비트 차트와 실패 모두. 컬렉션과 역사는 모두의 전체 리소스 설명을 저장합니다.
이미지는 기존 캐시에 따로따로 사용됩니다; 오프라인 덮개를 지원하는 다운로드 과정은 PNG를 종합하기 위하여 저장됩니다. 의정서는 포함해야 합니다
그룹 커버에 의해 달성 된 새로운 클라이언트는 오래된 버전에 의해 지원되지 않습니다.

## 회사연혁

1. 그림 필드는 현재 작업 노드에서 사진을 추출, 챕터 노드 또는 텍스트 응답 URL .
2. 대응 URL 응답 페이지를 현재 필드에 정렬합니다.
3. 그림 객체를 사용하여 원본 바이트를 다운로드하기위한 `headers`을 적용합니다.
4. 다운로드는**binary**에 의해 명시적으로 처리되며 UTF -8/ GBK 텍스트에 코드가 없습니다.
5. 시행 `transform` : Untreated, Native Base64, Native AES 또는 Named JS.
6. handler 바이트를 그림으로 디코딩하고 표시합니다.

이 주문은 중요합니다. 암호화 된 바이트는 무작위 바이너리입니다. GBK 또는 UTF -8에 의해 디코딩 된 경우 AES 이전에 `Bad GBK encoding 0x...` 또는 데이터 손상이있을 것입니다.

## 프로세스 결과 캐시

원본 응답은 다운로드해야 하고 Base64, AES 또는 JS 프로세싱은 그림과 같이 수행됩니다. `transform` 처음에 표시됩니다. 성공적인 이미지의 최종 바이트는 공유 메모리 캐시와 사진 디스크 캐시로 이동하므로 페이지, 검색 페이지, 상세한 페이지, 챕터 커버 및 만화 책 읽기 페이지가 다시 사용할 수 있으므로 전환 페이지의 결과로 코드를 다시 다운로드하지 않고 다시 사용할 수 있습니다.

캐시 키에는 규칙 ID, 규칙 변경 시간, `loadJs` 내용 및 완전한 사진 자원 (URL, 헤더, 변형 및 args)가 포함되어 있습니다. 규칙이나 프로세스가 자동으로 새로운 캐시 키를 사용합니다. 실패한 처리의 결과는 캐시되지 않으며, 재부트의 클릭은 재부정됩니다. 응용 프로그램에서 "Clean Picture Cache"및 "Clean All Caches"는이 최종 그림 캐시를 동시에 삭제합니다.

## 뚱 베어

```json
"contentItems": ".content-img@src"
```

CSS `contentItems`의 최종 결과가 `src`보다 더 많은 수익을 올릴 때 사진의 목록입니다.

덮개는 동일한 방법에 있습니다:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## Photo Independence 요청 헤더

** 추천: 구조 객체**

```javascript
.manga-img@src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  }
})
```

사슬 JS는 각각 `src`를 위해 따로따로 실행해, 어느 때에 `result`는 단 하나 URL 이었습니다.

객체 형식:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** 오래된 버전 호환성: `@headers` 끈 suffix**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

새로운 규칙은 문자열 계약을 다시 권장하지 않습니다. 객체는 유효성 및 확장이 용이합니다.

동일한 객체는 커버에 직접 사용될 수 있습니다. 예를 들어, 커버를 검색하면 독립적 인 Referererer가 필요합니다.

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Native Base64 디코딩 (추천)

응답자가 사진 주소에서 반환된 경우 사진 이진은 아니지만
`data:image/...;base64,` 접두사 Base64 원본, 사용 원본 `base64`
변환. 그것은 Dart 수준에 직접 삭제, 시작하지 않습니다 QJS 그리고 JS 교량의 전체 그림을 통과하지 않습니다:

```javascript
$.id@js:
({
  url: `https://c2.2thewash.com/comic/${result}/cover.jpg`,
  headers: {
    "Referer": host
  },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

만화의 텍스트는 같은 방법으로 작성됩니다 :

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: { "Referer": host },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

`base64`는 응답 텍스트의 공백 문자를 무시하고 전체 Base64 데이터를 받아들입니다
URL. `outputMime` 응용 프로그램이 우선 순위를 부여 할 수 있음 MIME 데이터의 URL, 다음으로 decoded 사진 바이트 인식 형식.

이 리소스에 대한 `decodeBase64Image` 이름을 다시 쓰지 마십시오. JS 이름은 사용자 정의 바이트 알고리즘에 적합하며, 이는 분명 직렬화 및 메모리 비용을 생산할 것입니다.

<a name="aes-images"></a>
## Original AES Decrypt (추천)

표준 AES - CBC/ECB는 CryptoJS와 `httpByte`를 요구하지 않습니다. 반환:

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  },
  transform: {
    type: "aes",
    mode: "cbc",
    key: "mysecret789",
    iv: "mysecret789",
    keyEncoding: "utf8",
    ivEncoding: "utf8",
    padding: "pkcs7",
    outputMime: "image/webp"
  }
})
```

### AES 모수

| 제품 설명 | 가치 제공 | 이름 * |
| --- | --- | --- |
| `type` | `aes` | 자주 묻는 질문 |
| `mode` | `cbc` / `ecb` | 과태 `cbc` |
| `key` | 팟캐스트 | 채워지기 위해서는 16, 24 또는 32 바이트가 있어야 합니다. |
| `iv` | 팟캐스트 | CBC는 16 바이트로 채워져 수정되어야 합니다; ECB는 omitted 일지도 모릅니다 |
| `keyEncoding` | `utf8` / `hex` / `base64` | 과태 `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | 기본 `keyEncoding`를 따르십시오 |
| `padding` | `pkcs7` / `none` | 과태 `pkcs7` |
| `outputMime` | MIME 문자열 | 명시된 쓰기에 권장 `image/webp`, `image/jpeg` 또는 `image/png` |

참고 :

- 텍스트 길이는 AES 블록 크기 (16 바이트)의 여러이어야합니다.
- `pkcs7` 유효성 검사 및 페딩의 끝을 삭제; Keep/iv 오류는 종종 페딩이 유효하거나 분류되지 않으며 그림이 아닙니다.
- 비밀 문자열을 먼저 설정하지 않고, JS가 텍스트를 다시 놓지 않습니다.

### 전체 JS 세대 사진 개체 목록

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-r-src");
  return urls.map(url => ({
    url,
    headers: { Referer: host },
    transform: {
      type: "aes",
      mode: "cbc",
      key: "mysecret789",
      iv: "mysecret789",
      padding: "pkcs7",
      outputMime: "image/webp"
    }
  }));
})()
```

<a name="named-javascript-image-transforms"></a>
## 이름 JavaScript 이미지 변환

네이티브 AES는 바이트, 버전 슬라이스, XOR 또는 여러 단계와 같은 사이트 알고리즘을 표현할 수 없습니다.

### 1. `loadJs`에 있는 이름 기능을 정의하십시오

```javascript
function decodeMangaImage(context) {
  const bytes = new Uint8Array(context.bytes);
  const key = context.args.xorKey;

  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = bytes[i] ^ key;
  }

  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

### 2. 그림 분야 참고 기능 이름

```javascript
.content-img@data-src@js:
({
  url: result,
  headers: { Referer: host },
  transform: {
    type: "js",
    handler: "decodeMangaImage",
    args: { xorKey: 23 }
  }
})
```

`handler`는 유효한 JavaScript 식별자이고 기능은 `globalThis`에 발견되어야 합니다. 전체 JS 소스 코드는 `handler`에 기록될 수 없습니다.

동일한 `transform` 목표는 다른 덮개 구문을 위한 필요 없이 `discoverCover`, `searchCover` 또는 `chapterCover`에 의해 돌려질 수 있습니다.

### `context` 모수

| 제품정보 | 제품정보 |
| --- | --- |
| `context.url` | 현재 그림은 절대 URL입니다 |
| `context.bytes` | 다운로드 원래 바이트 |
| `context.response.status` | HTTP 상태 코드 |
| `context.response.url` | 최종 응답 URL |
| `context.response.headers` | Header 개체를 대답 |
| `context.response.mimeType` | 응답 MIME, 아마 `null` 또는 정확한 |
| `context.args` | JSON Arguments 에 `transform.args` |

함수 반환:

- `Array<number>`는, 각 수 0.255이어야 합니다;
- `Uint8Array`；
- 자료 URL, 예를들면 `data:image/webp;base64,...`;
- `{bytes, mimeType}` 또는 `{data, mimeType}`.

** 반품 `{bytes: Array.from(bytes), mimeType: "image/webp"}` .**

이름 이미지 프로세서는 `httpByte`를 호출 할 필요가 없습니다. 네트워크 요청, 요청 헤더, 이진 전송, 실패 재량 및 캐시는 응용 프로그램에 의해 처리됩니다.

### 세션 및 내구성 계약

- `handler`는 규칙 `loadJs`, 임시 JS 수색 또는 발견에서만 정의되어야 합니다.
- 처리에 필요한 동적 구성은 검색 / 발견 단계에 일시적으로 작성된 글로벌 변수에 의존하는 `transform.args`로 작성되어야 합니다.
- 그림 이름 JS는 발견, 검색, 세부 사항 또는 텍스트 해상도 세션을 반복하지 않는 사진 전용 세션을 사용합니다. 페이지 스위치는 사전 작업 사진 세션을 해제하지 않습니다.
- 컬렉션은 URL, 헤드 및 변형을 완료합니다. 오래된 컬렉션은 여전히 URL이 될 때만 읽기 쉽습니다.
- 세션을 재구성하여 `loadJs`의 핸들러와 내구성 `transform.args`를 사용할 수 있으며 이전 프로세스의 임시 글로벌 상태는 보장되지 않습니다.

## 오류 crossword

### `contentItems`의 "Second JS" 문자열을 접합

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

`{url, transform}` 개체를 읽으십시오.

### Misunderstanding `httpByte` 반품 값

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

### `Bad GBK encoding 0x...`

이것은 암호화 된 바이너리는 텍스트로 잘못 수정됩니다. 구조화 된 사진 `transform` 이진 응답은 필수이므로 확인하시기 바랍니다 :

- `contentType`는 `0`/`manga`입니다;
- `contentItems` 실제로 객체의 문자열의 결과로 `{url, transform}`을 반환;
- re-compiled/restarted를 적용, 이진 요청을 포함하는 새로운 코드를 사용하여.

## AES에 대한 권고의 순서를 디버그

1. 서버가 먼저 반환된 원래 비밀 파일을 저장합니다.
2. 데스크톱 도구에서 동일한 키 / iv / 모드 / 패딩과 암호를 해독하여 유효 PNG / JPEG / WebP를 확인할 수 있습니다.
3. `utf8`, `hex` 또는 `base64` 키/iv 실제 표현에 따라.
4. 사진 요청이 Referer/User-Agent/Cookie를 필요로 하는지 확인하십시오.
5. 마지막으로 `outputMime` . MIME 오류는 일반적으로 해독 바이트를 변경하지 않지만 디코딩 및 캐시에 영향을 미칩니다.

<a name="manga-image-lines"></a>
## Comic-photo 라인 및 도면

만화의 각 `contentItems` 여전히 한 페이지에 해당합니다. 동일한 페이지는 페이지 상단의 기본 사진을 기록 할 수 있습니다.
`line`는 `lines`에 있는 다른 선을 제공합니다. `line`를 위해 선언된 기본 그림 없음은 이용됩니다
`default` . 정상적인 그림 URL와 단 하나 자원 목표는 유효합니다.

```json
{
  "url": "https://cdn1.example.org/photos/123/01.jpg",
  "line": "cdn1",
  "headers": {"Referer": "https://example.org/"},
  "lines": [
    {"line": "cdn2", "url": "https://cdn2.example.org/photos/123/01.jpg"},
    {"line": "cdn3", "url": "https://cdn3.example.org/photos/123/01.jpg"},
    {"line": "cdn4", "url": "https://cdn4.example.org/photos/123/01.jpg"}
  ]
}
```

백업 리소스는 URL에 의해 별도로 분석됩니다. 기본 `headers` 또는 `transform`은 기본 맵의 해당 구성을 따르는 것입니다.
`"headers": {}` 승계 요청의 머리를 정리, `"transform": null` 상속의 이미지를 삭제합니다.
같은 페이지는 단일 라인 ID를 사용합니다. 모바일 쪽은 독서 페이지의 오른쪽 상단 모서리에 "more"를 제공합니다.

라인이 다른 도면에 대응하는 경우 규칙의 상단에 `mangaQualityLines`을 구성할 수 있습니다.

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

배열은 자원 's `line` 값을 사용하여 요청 페이지 당 우선 순위. 선택한 슬롯의 리소스가 누락되거나
모든 실패할 때, 페이지는 기본 그림에 반환합니다. 만 구성 `lines`는 동일한 그림에 대한 거울을 제공해야합니다.
Offline 다운로드는 페이지 당 기본 리소스를 사용합니다.
