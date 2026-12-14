# 규칙 매뉴얼

[홈](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

규칙은 JSON 객체입니다. 콘텐츠를 저장하지 않지만, 대신 주소, 요청 모드, 목록 노드, 필드 선택, 페이지 휴식 링크 및 필요한 JavaScript의 방법을 저장합니다.

## 4 단계 페이지에서 콘텐츠

| 주요연혁 | 회사연혁 | 공지사항 | 핵심 산출 |
| --- | --- | --- | --- |
| 제품정보 | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| 회사연혁 | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| 짧은 놀이 권고. | `recommendUrl` | `recommendFeed.list` 또는 `discoverList` | 생산, 드라마 및 유통원 |
| 제품정보 | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| . . . . . . . . . . . . . . . . . . | `contentUrl` | 별도의 목록 필드 없음 | `contentItems` |

이전 단계의 결과는 나중에 입력 될 것입니다:

- Search/discovery `*Result` 보통 작업의 세부 사항은 주소입니다. `itemOpenMode: "directContent"` 또는 직접 장 주소 또는 미디어 링크.
- 디렉토리 단계는 `chapterUrl`에 이 주소를 위해 사용될 수 있습니다; 직접 `chapterUrl` 요청을 남겨두십시오.
- `chapterResult`는 각 챕터 노드에 의해 해체되는 챕터의 결과이며 주소, ID 또는 `contentUrl`의 사용을위한 구조 문자열이 될 수 있습니다.
- `chapterPayload` 디렉토리 응답으로 돌아온 원본 텍스트 데이터는 현재 챕터 노드에서 추출할 수 있습니다.
- `chapterPayload`가 유효하면 본문 요청을 생략하고 `contentItems`로 파싱합니다. 그 외에는 `contentUrl`로 요청하며, 이 필드가 비어 있으면 `chapterResult`를 직접 사용합니다.

## 3가지 유형의 규칙 표현

### 1. 주소 규칙

URL , 또는 건너뛰기 또는 건너뛰기 요청을 단어 `searchUrl` , `chapterUrl` , `contentUrl` .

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

더 많은 정보를 원하시면. [주소 및 요청 규칙](02-address-and-request.md)。

### 성분을 추출하기위한 규칙

요소 또는 목록의 반환 JSON 같은 목록 필드에 노드 `searchList`, `discoverList`, `chapterList`.

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. 가치 taking 규칙

텍스트, 속성, HTML, URL, 단어의 목록 또는 구조 대상 `searchName`, `chapterResult`, `contentItems` .

```text
.title@text
a@href
#content@html
$.data.name
```

더 많은 정보를 원하시면. [선택 및 & 가치](03-selectors-and-values.md)。

## selectr는 실행하는 상대입니다.

- `searchList` / `discoverList` / `chapterList` 전체로 구현에 응답했습니다.
- `searchName`, `searchAuthor`, `searchResult`, 등은 현재 `searchList` 요소를 수행하고 있습니다.
- `discover*` 필드는 현재 `discoverList` 요소와 상대를 실행합니다.
- `chapterName`, `chapterResult`, `chapterPayload`, `chapterLock`, 현재 `chapterList` 요소 실행과 반대; `chapterResult` 및 `chapterPayload`, 적어도 하나 완료.
- `contentItems` 텍스트와 관련하여 실행에 응답; 여기서 `chapterPayload`, 결과와 관련하여.
- 가치 선택 `@js:` selectr의 후방 체인에서 이전 단계에서 반환된 각 값에 대해 별도로 실행됩니다.

## 학습 경로

- 그냥 규칙을 작성 시작:[본문내용 바로가기](01-fields.md) → [옵션 정보](03-selectors-and-values.md) → [전체 예시](07-examples.md)。
- 노래, 팟 캐스트, 또는 오디오 북 :[Audio Play 리소스](01-fields.md#audio-playback)。
- 짧은 영상, 시사 또는 가득 차있는 놀이:[짧은 놀이 권고.](11-short-drama-recommendations.md)。
- POST, 우두머리 또는 GBK는 요구했습니다:[주소 및 요청](02-address-and-request.md)。
- 계산, 해독 또는 API 집합은 요구됩니다:[JavaScript 규칙](04-javascript.md)。
- 검색/카탈로그/체 텍스트에는 다음 페이지가 있습니다:[페이지 Break Session](05-pagination-and-session.md)。
- 만화 사진 참조 또는 AES 해독 필요:[그림과 변환](06-images-and-transforms.md)。
- 같은 페이지에서 많은 그림 침대 또는 다른 그림이 있습니다.[Comic-photo 라인 및 도면](06-images-and-transforms.md#manga-image-lines)。
- _기타 Organiser[긴급 오류 및 퀘스트](08-troubleshooting.md)。

## 추천 및 호환

문서는 두 개의 라벨을 사용합니다.

- ** 권장**: 현재 태아 규칙 엔진의 명확성, 예를 들어, 구조 객체, 구조 객체.
- ** 오래된 버전은 호환 ** : 오래된 규칙 ESO / Ikan의 수입에 보관 된 서면, 예. g. `@headers{...}` 이미지 suffix, `searchKey`, `searchPage`. 새로운 규칙은 사용할 수 있지만,이 문자열 프로토콜을 확장하는 것이 좋습니다.


## 로그인 및 액세스 요청

로그인 소스: 읽기 [인증 설정 Harmonize](09-authentication.md). 새로운 규칙은 `auth`를 사용합니다; 인증 코드 웹 사이트는 `webview` + `cookieMode: "all"`을 사용하여 운영이 `requiredFor`에 의해 로그인해야하는지 선언 할 수 있습니다. 실제 증거는 클라이언트 측에 독립적으로 유지하기 위해 `chapterLock`은 원래 문법을 유지합니다.


Backup Domain 구성 보기 [backupHosts : 공동위치 및 인증 제한](10-backup-hosts.md)。
