# 전체 규칙 예제

다음은 완전히 구조화 된, 수입 가능한 JSON 템플릿의 예입니다. `example.com`는 도메인 이름이며, selector는 대상 사이트에서 실제 콘텐츠를 캡처하기 위해 수정되어야하는 프리젠 테이션 구조입니다.

## 예: 최소 소설 규칙

```json
{
  "id": "guide-basic-novel",
  "name": "手册示例小说",
  "author": "Ikan",
  "host": "https://www.example.com",
  "contentType": 1,
  "enabled": true,
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword&page=$page",
  "searchNextUrl": "a.next@href",
  "searchList": ".book-list .book-item",
  "searchName": ".title>a@text",
  "searchCover": ".cover@src",
  "searchAuthor": ".author@text",
  "searchDescription": ".description@text",
  "searchResult": ".title>a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/list/$page\n分类::玄幻::/sort/1/$page\n排行::热门::/top/hot/$page",
  "discoverNextUrl": "a.next@href",
  "discoverList": ".book-list .book-item",
  "discoverName": ".title>a@text",
  "discoverCover": ".cover@src",
  "discoverAuthor": ".author@text",
  "discoverDescription": ".description@text",
  "discoverResult": ".title>a@href",
  "enableMultiRoads": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": "#content@text"
}
```

참고 :

- `chapterUrl` Leave blank, 디렉토리는 `searchResult` / `discoverResult`에서 사용할 수있는 페이지의 세부 사항을 요청합니다.
- `contentUrl` 왼쪽 공백, `chapterResult` 텍스트에서 직접 요청.
- `searchNextUrl` / `discoverNextUrl`는 현재 응답에서 실제 다음 페이지 링크가 걸립니다.

## 예제 II: POST + GBK + JavaScript 의 의 의 의

```json
{
  "id": "guide-gbk-js-novel",
  "name": "手册示例 GBK 小说",
  "host": "https://www.example.com",
  "contentType": "novel",
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "useCryptoJS": true,
  "loadJs": "function cleanTitle(value) { return String(value).replace(/\\s+/g, ' ').trim(); }\nfunction requestSign(value) { return CryptoJS.MD5(value).toString(); }",
  "enableSearch": true,
  "searchUrl": "@js:\n(() => {\n  const ts = String(Date.now());\n  return {\n    url: '/modules/article/search.php',\n    method: 'post',\n    headers: {\n      'Referer': host,\n      'X-Sign': requestSign(keyword + ts)\n    },\n    body: {searchkey: keyword, page: page, ts: ts},\n    requestEncoding: 'gbk',\n    responseEncoding: 'gbk'\n  };\n})()",
  "searchList": ".searchresult>p",
  "searchName": "a@text@js:cleanTitle(result)",
  "searchAuthor": ".author>a@text",
  "searchResult": ">a:nth-child(1)@href",
  "enableDiscover": false,
  "chapterList": "#chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentNextUrl": "@js:\n(() => {\n  const links = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return links ? links[1] : null;\n})()",
  "contentItems": "#content@html"
}
```

주요 점:

- JS 주소 개체는 같은 시간에 `responseEncoding`에서 `requestEncoding`를 구별합니다.
- `loadJs` 함수는 세션이 시작될 때 주사됩니다. 다른 JSs는 직접 호출될 수 있습니다.
- `a@text@js:cleanTitle(result)`는 각 타이틀을 별도로 정리하는 체인 JS입니다.
- `contentNextUrl`의 `result`는 HTML의 현재 텍스트 휴식입니다.

## 예제 3 : 일반 만화 및 사진 헤더

```json
{
  "id": "guide-basic-manga",
  "name": "手册示例漫画",
  "host": "https://www.example.com",
  "contentType": 0,
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "enableSearch": true,
  "searchUrl": "/search?keyword=$keyword&page=$page",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "searchAuthor": ".author@text",
  "searchResult": "a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/manga/$page",
  "discoverList": ".manga-card",
  "discoverName": ".name@text",
  "discoverCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "discoverAuthor": ".author@text",
  "discoverResult": "a@href",
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterCover": "img.chapter-cover@src@js:({url: result, headers: {Referer: host}})",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1'\n  }\n})"
}
```

`searchCover` , `discoverCover` , `chapterCover` 및 `contentItems` 같은 `{url, headers}` 형식을 사용합니다. 커버는 첫 번째 활성 자원이 걸립니다. `contentItems` 먼저 모든 `data-src`을 가져 와서 독립적 인 그림 개체에 URL을 반환합니다.

## 예 4 : 네이티브 AES - CBC 만화

```json
{
  "id": "guide-aes-manga",
  "name": "手册示例 AES 漫画",
  "host": "https://www.example.com",
  "contentType": "manga",
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": ".cover@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})",
  "searchResult": "a@href",
  "enableDiscover": false,
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-r-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 ...'\n  },\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    keyEncoding: 'utf8',\n    ivEncoding: 'utf8',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})"
}
```

이 방법에서:

- 자신의 사진 다운로드를 적용;
- 필수 바이너리 처리에 응답;
- 본래 실행의 신청 AES - CBC/PKCS7;
- JS는 비밀 텍스트의 큰 양을 전달하지 않으며 `CryptoJS`는 않습니다.
- 동일한 AES 객체는 커버와 만화 몸에서 모두 사용할 수 있습니다.

## 예제 5 : Naming JS 바이트

```json
{
  "id": "guide-custom-image-manga",
  "name": "手册示例自定义图片处理",
  "host": "https://www.example.com",
  "contentType": 0,
  "loadJs": "function decodeImage(context) {\n  const bytes = new Uint8Array(context.bytes);\n  const key = context.args.xorKey;\n  for (let i = 0; i < bytes.length; i++) {\n    bytes[i] = bytes[i] ^ key;\n  }\n  return {bytes: Array.from(bytes), mimeType: 'image/webp'};\n}",
  "enableSearch": false,
  "enableDiscover": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'js',\n    handler: 'decodeImage',\n    args: {xorKey: 23}\n  }\n})"
}
```

그것은 metaphor입니다. 실제 규칙은 ... `decodeImage`는 실제 바이트 변환으로 사이트를 대체합니다.

이름 JS 덮개는 또한 동일한 핸들러, 예를들면에 직접 나타납니다:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: {Referer: host},
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {xorKey: 23}
  }
})
```

`decodeImage`는 `loadJs`에서 정의되어야 합니다. 수집이 복원될 때, `loadJs`는 재편집될 것입니다, 그러나 검색 단계 도중 임시 기초에 창조된 세계적인 변하기 쉬운 복원되지 않을 것입니다, 그래서 필요한 모수는 `args`에서 두어야 합니다.

## 예 VI : 폭포 흐름의 발견

`discoverUrl` 필드 내용:

```javascript
@js:
({
  url: `${host}/booklist?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "rules": [
    {
      "name": "分类",
      "key": "category",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "玄幻", "value": "1"},
        {"option": "都市", "value": "2"}
      ]
    },
    {
      "name": "状态",
      "key": "status",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "连载", "value": "1"},
        {"option": "完结", "value": "2"}
      ]
    }
  ]
}
```

JSON에서 사용될 때, 선 틈 및 두 배 인용 표는 제대로 transposed 일 필요가 있습니다; 위는 적용 가능한 다 선 규칙 편집기에서 직접 풀 수 있습니다.

## 복잡한 작성 순서에 대한 단순성

1. `host + searchUrl + searchList + searchName + searchResult`만 작성하면 목록이 성공한다는 것을 확인합니다.
2. 덮개, 저자, 상태 및 단면도를 추가하십시오.
3. `chapterList + chapterName + chapterResult`의 3 세트를 씁니다.
4. `contentItems`을 작성하여 단일 페이지 몸의 성공을 보장합니다.
5. 마지막 페이지 추가, POST, GBK, JS, WebView 또는 이미지 변경.

이것은 요청 여부를 판단하기 쉬운, 목록 또는 필드 규칙은 오류의 질문입니다. 각 시간마다 새로운 변수가 도입됩니다.
