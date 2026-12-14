# 규칙 필드 참조

이 페이지는 구현 단계에 의해 현재 `Rule` 모델의 필드를 나열합니다. 빈 문자열은 일반적으로 기능을 활성화하지 않거나 업스트림 기본 값이 사용되지 않습니다.

## 회사연혁

| 제품정보 | 제품정보 | 제품정보 |
| --- | --- | --- |
| `id` | 팟캐스트 | 유일한 규칙 식별자는 채워야 합니다. 기존 규칙은 동일한 ID 수입에 의해 overridden일 수 있습니다. |
| `name` | 팟캐스트 | 규칙은 채워야 하는 이름을 보여줍니다. |
| `author` | 팟캐스트 | 규칙 저자. |
| `host` | 팟캐스트 | 사이트 루트 주소는 상대 URL의 기초 중 하나입니다. 그것은 `https://...`에 의해 완료 될 것을 권장합니다. |
| `backupHosts` | 동일한 미러 소스 배열, 최대 8. 지원 co-detection, 캐시, 실패 재 검사 및 수동 수정; 로그인 모드의 자동 공유 없음. [백업 도메인 이름](10-backup-hosts.md)。 |
| `icon` | 팟캐스트 | 규칙 아이콘 URL, 이는 상대적인 주소가 될 수 있습니다. |
| `group` | 팟캐스트 | 규칙 그룹화. |
| `contentType` | Int/스트링 | 내용의 유형은 아래 표에 표시됩니다. |
| `enabled` | 뚱 베어 | 규칙이 활성화되었는지 여부, 기본 `true` . |
| `createTime` | (주) | 시간 메타데이터 만들기. |
| `modifiedTime` | (주) | 시간 메타데이터를 수정합니다. |
| `sort` | (주) | 첫 번째 가져 오기의 기본 순서는 이전 semantic을 따릅니다. 더 큰 값, 더 높은 그것은입니다. 이후 순서는 규칙 관리 페이지의 상단 또는 드래그하여 사용자에 의해 조정됩니다. 수입 및 구독 업데이트를 반복하면 로컬 순서를 덮지 않습니다. |
| `viewStyle` | (주) | 첫번째 수입품을 위한 기본 전시 작풍. 사용자가 신청을 조정한 후에, 반복한 수입품 및 구독 갱신은 국부적으로 선택을 겹쳐 쌓이지 않습니다. |
| `postScript` | 팟캐스트 | Remarks/compatible metadata; 현재 마스터 해상도 프로세스에 대한 백-script로 실행되지 않습니다. |
| `subscriptionId` | 팟캐스트 | 규칙이 속해있는 구독의 내부 상관 가치. |
| `editProtection` | 이름 * | 이 규칙은 응용 프로그램에 의해 생성 된 보호 된 정보를 편집하고 Handwritten 쓰기에 권장되지 않습니다. |
| `itemOpenMode` | 팟캐스트 | `detail` (과태)는 세부 사항을 입력합니다. `directContent`는 검색 또는 발견에서 독자 또는 플레이어를 직접 열고 디렉토리를 건너 뛸 수 있습니다. |

### `contentType`

| 수 있습니다. | 팟캐스트 | 제품정보 |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | Comic 그림 |
| `1` | `novel` / `文字` | 이름 * |
| `2` | `video` / `视频` | (주)디지 |
| `3` | `audio` / `音频` | (주)아이디 |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | 혼합 내용 |

## 글로벌 요청 versus JavaScript

| 제품정보 | 제품정보 |
| --- | --- |
| `userAgent` | 이 규칙 HTTP 요청 사용자 계약. 당신은 일반 UA 문자열을 채울 수 있습니다; 당신은 또한 JSON 객체 문자열을 채울 수 있습니다. 이전 규칙에 대한 글로벌 요청 헤더와 호환 될 때, 이는 요청된 객체의 동일한 이름에 의해 커버됩니다 `headers` . |
| `cookies` | 오래된 규칙과 호환; 실제 쿠키는 클라이언트 로그인 관리 및 일반 편집 페이지에 저장하고 규칙을 공유하는 것은 더 이상 사용되지 않습니다. |
| `auth` | Harmonized 인증 구성; 웹 로그인 주소는 `entries`의 `webview` 포털에서 구성됩니다. 자세한 내용은 여기를 참조하십시오. [인증 구성](09-authentication.md)。 |
| `loginUrl` | 이전 필드, 만 가져 오기 호환; 자동으로 할당 된 `auth.entries` 새로운 규칙은 더 이상 생성되지 않습니다. |
| `fetchMode` | `http` 또는 `webview` . `webview`는 HTML의 렌더링을 얻기 위해 브라우저 세션을 사용하며 인증 / 쿠키를 유지합니다. |
| `useCryptoJS` | 예. `true` 시간 사전 로드 내용 CryptoJS . 일반적인 실행 가능한 필드는 `CryptoJS` 항상 자동이지만 새로운 규칙은 그것에 달려 있습니다. CryptoJS 그것은 명확하게 정의되어야한다 `true` . |
| `loadJs` | 규칙 세션이 공개 기능 및 일정을 정의하는 것을 시작했을 때 한 번 실행되는 JS. |

`fetchMode: webview` 현재 단지 GET 네비게이션이 지원되고 있으며 POST / PUT 몸은 지원되지 않습니다. [WebView 형태](02-address-and-request.md#webview-mode)。

## 관련 상품

| 제품정보 | 제품정보 |
| --- | --- |
| `enableSearch` | 검색, 기본 `true` 를 활성화 할 수 있는지 여부. |
| `searchUrl` | 첫 페이지에 주소 규칙 검색, 일반 `keyword` 및 `page` . |
| `searchNextUrl` | 다음 페이지에 대한 검색. 그것은 페이지 또는 주소 템플릿에 링크 선택자 일 수 있습니다. |
| `searchList` | 검색 응답에서 작업 노드의 목록을 가져옵니다. |
| `searchName` | 작업의 이름, 필요한. |
| `searchResult` | 작업의 페이지 주소, 또한 장 주소 또는 직접 모드에서 미디어 링크 될 수, 필요한. |
| `searchTags` | 탭 목록. |
| `searchCover` | 덮개를 위한 수색. 당신은 정상 URL, `URL + headers` 목표, 본래 AES, 또는 JS 이미지 자원 돌려보낼 수 있습니다. |
| `searchAuthor` | 저자. |
| `searchStatus` | serialation/termination 등의 국가. |
| `searchChapter` | 가장 최근의 장 이름. |
| `searchDescription` | 회사연혁 |

## 회사연혁

`discover*`에 대한 가치를 가져가는 규칙은 동일한 이름 `search*` 필드와 일치합니다.

| 제품정보 | 제품정보 |
| --- | --- |
| `enableDiscover` | 찾을 수 여부, 기본 `true` . |
| `discoverUrl` | 분류 및 주소 규칙은 레거시 `::`, `@js:`, `@@DiscoverRule:` 및 `@@DiscoverRule:` + `groups`의 그룹 선택을 지원하기 위해 발견되었습니다. |
| `recommendUrl` | 첫 번째 요청을 추천하고 URL, 요청 또는 JS의 객체를 허용하는 짧은 재생을 선택합니다. 우선 순위는 기본 클래스 항목에 부여됩니다. |
| `recommendFeed` | 선택적으로, 당신은 자주적으로 해결책을 추천할 수 있습니다, 지도 일, 시사, 가득 차있는 세트 및 커서. 만 윤곽 입구는 `discover*`를 위해 사용될 것입니다. 더 많은 것을 보십시오. [짧은 놀이 권고.](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | Link Selector 또는 주소 템플릿의 다음 페이지를 찾습니다. |
| `discoverList` | 노드의 목록. |
| `discoverName` | 작업의 이름, 필요한. |
| `discoverResult` | 작업의 페이지 주소, 또한 장 주소 또는 직접 모드에서 미디어 링크 될 수, 필요한. |
| `discoverTags` | 탭 목록. |
| `discoverCover` | 덮개를 발견했습니다. 동일한 사진 자원 의정서를 `searchCover`로 사용하십시오. |
| `discoverAuthor` | 저자. |
| `discoverStatus` | 계정 정보 |
| `discoverChapter` | 가장 최근의 장 이름. |
| `discoverDescription` | 회사연혁 |

### 레거시 형식 `discoverUrl`

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

2개의 단락의 체재 `频道::URL`는 또한 유효합니다, 어떤 점에서 종류 이름은 "모든"이기 위하여 과태됩니다. 다수 선은 Legacy `&&`에 의해 끊거나 분리됩니다.

## 디렉토리 필드

| 제품정보 | 제품정보 |
| --- | --- |
| `enableMultiRoads` | Multiline 디렉토리를 활성화 할 수 없습니다. |
| `chapterUrl` | 디렉토리 페이지의 주소. |
| `chapterNextUrl` | 디렉토리 선택자 또는 주소 템플릿의 다음 페이지. |
| `chapterList` | 챕터 노드 목록. |
| `chapterSourceOrder` | 전체 사이트 디렉토리의 원래 순서: `asc` (기본값, 이전 새로운) 또는 `desc` (이전에). 디렉토리가로드 될 때 올바른 읽기 구문으로 변환하는 적용. |
| `chapterName` | 장 이름, 필요한. |
| `chapterResult` | 챕터 결과. `contentUrl`의 주소, ID 또는 구조 문자열을 반환 할 수 있습니다. 적어도 `chapterPayload`로 하나. |
| `chapterPayload` | 장 임베디드 데이터. 이미 신체, 사진 목록 또는 놀이 정보를 포함 하는 상황에 대 한 디렉토리 응답을 사용 합니다. 그리고 `chapterResult` 적어도 하나. |
| `chapterLock` | 챕터는 상태 문자열을 잠금한다. |
| `chapterRoads` | Multi-line 노드 목록. |
| `chapterRoadName` | 현재 선 이름. |
| `chapterCover` | 장 덮개. 동일한 사진 자원 의정서는 덮개를 찾아서, 만화 책 몸을 찾아내기 위하여 이용됩니다. |
| `chapterTime` | Keeps/compatible 필드; 현재 마스터 디렉토리 맵은 그 값을 소비하지 않습니다. |

여러 줄을 열 때, `chapterRoads`로 각 줄을 먼저 얻고, 현재 라인 내에서 `chapterRoadName` 및 장 규칙을 구현합니다.

`chapterSourceOrder` 전체 디렉토리의 소스 주문 설명 (모든 페이지 포함). 사용 하지 마십시오
`@css:...@[-1:0]`는 그것을 대체합니다 : 이 작업은 현재 첫 번째 선택기에 의해 얻어진 노드를 반전하고 브레이크 아웃 디렉토리에서 동일한 순서 "에 페이지 당 "이됩니다.

## 긍정 텍스트 세그먼트

| 제품정보 | 제품정보 |
| --- | --- |
| `contentUrl` | 텍스트 요청 주소. `chapterPayload`가 유효하지 않은 경우에만; 공백은 `chapterResult`에 의해 직접 사용됩니다. `null` 또는 `{skip:true}`를 반환하면 요청을 건너 뛸 수 있습니다. |
| `contentNextUrl` | 몸의 다음 주소는 동일한 장이 여러 페이지로 나뉩니다. |
| `contentItems` | Novel 반환 텍스트 목록, 만화는 페이지에 의해 사진을 반환 URL /photo 개체, 참조[Comic-photo 라인 및 도면](06-images-and-transforms.md#manga-image-lines), 비디오는 재생 주소를 반환, 비디오 리소스 객체 또는 리소스 배열, 참조[비디오 리소스 및 명확성](#video-resources);오디오스[Audio Play 리소스](#audio-playback)。 |
| `mangaQualityLines` | 선택적인 만화는 지도될 수 있습니다. 첫번째 우선권은 `smooth`와 `clear`를 사용하여, 각각, 주문 그림 `line` ID를 인용하기 위하여 주어집니다. |

텍스트 입력은 다음 순서로 결정됩니다:

1. `chapterPayload` 효과적인 결과 : `contentItems`의 `result`로 텍스트 요청을 건너;
2. 그렇지 않으면 `contentUrl` 비-empty : 텍스트 요청의 실행;
3. 그렇지 않으면, `chapterResult`는, 오래된 규칙을 호환.

<a name="audio-playback"></a>
## Audio Play 리소스

모바일 쪽에서는 노래, 팟캐스트, 사운드북을 재생할 수 있습니다. `contentType: "audio"`. 단 하나 오디오 세트 `itemOpenMode: "directContent"`. 언제 `contentUrl` 그리고, `contentItems` 왼쪽 빈, 목록 결과 주소 또는 `chapterResult` 미디어 주소로 직접 사용됩니다. Multisets는 기본값을 사용합니다 `detail` 모드를 생성하고 기존 챕터 필드로 목록을 생성합니다.

`contentItems` 이름 * URL 문자열 또는 `{url, headers}` 객체, 예. g. `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}`, 당신은 페이지 또는 인터페이스에서 오디오를 해독해야 할 경우. 상대 주소는 리소스를 해독하기 위해 요청 된 주소를 기반으로하고, 첫 번째 유효성 HTTP (S) 설정 당 주소는 기본적으로 표시됩니다. 여러 주소를 반환하면 채울 수 있습니다. `line`, 예를들면 `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]`, 이동할 수 있는 끝은 건강한 스위치를 제공합니다. 자원 목표는 또한 돌려보낼 수 있습니다 `cover` (커버) URL)와 `lyrics` (LRC 또는 일반 텍스트). 이 속성은 오디오 리소스로 반환합니다.

- `line`는 오디오가 실제로 사이트에서 돌아올 때 소리 이름입니다. 비디오의 `qualityHeight`는 픽셀 해상도에 사용되며 오디오 사운드 선택에 참여하지 않습니다.
- `headers`는 매체 요구의 머리입니다. `cover`는 lyrics `lyrics`의 원본을 해결하기 위하여 사용될 수 있습니다.
- 재생 캐시 및 오프라인 다운로드는 모바일 엔드에 의해 관리되며, 규칙은 해당 필드의 선언이 필요하지 않습니다. 데스크톱 엔드는 현재 유일한 오디오 입력 팁을 제공합니다.

## Abandoned 필드

오래된 규칙의 `enableUpload`, `searchItems`, `discoverItems` 및
`chapterItems`는 수입될 때 침묵하게 무시될 것입니다, 그리고 이 열쇠는 새로운 규칙이 수출될 때 포함되지 않을 것입니다.
descriptive 노드의 목록을 사용하세요. `searchList`, `discoverList` 그리고, `chapterList`각각.

인라인 텍스트 예제:

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

텍스트 단계에 대한 변수는 동의한다 : `result`는 `chapterPayload`의 결과, `lastResult`은
`chapterResult` , `baseUrl`는 장으로 상승한 내용의 테이블의 주소입니다. `chapterPayload`는 해독 입력만 제공합니다.
규칙 없음 `contentItems`는 덮거나 rewritten일 것입니다.

`chapterResult`가 비어있을 때 `chapterPayload`는 가치가 있고, Payload 안정성 끈을 것과 같이 적용합니다
챕터의 호환성 결과,그래서 텍스트 단계 `lastResult` 당신은 또한 문자열을 읽을 수 있습니다. 그것은 큰 때 페이로드가 여전히 추가된다는 것을 건의됩니다
짧은, 안정 및 단지 `chapterResult` 레코드 및 캐시 인덱스의 읽기를 용이하게 제공합니다.

<a name="video-resources"></a>
### 비디오 리소스 및 명확성

비디오 규칙의 `contentItems` (`contentType: 2` )은 URL, `URL@headers{...}`, `url`, 또는 이러한 값의 배열이있는 비디오 리소스 개체를 반환 할 수 있습니다. 상대 주소는 현재 신체 소스에 따라 엔진에 의해 분석됩니다. 하나의 주소 만 반환하기위한 규칙은 다음 될 수 있습니다.

동일한 선에 동일한 세트에 있는 다수 놀이 주소가 있을 때, `contentItems`를 하십시오. 예: JavaScript Expression의 완전한 규칙 JSON 매체 `contentItems` 가치는 끈입니다.

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- `qualityHeight`는 화소에 있는 각 영상 자원의 긍정적인 정수입니다. 클라이언트는 `720`, `1080`로 `720P`, `1080P`를 표시합니다. 위치에 의해 실제로 제공된 해결책을 사용하십시오.
- 배열의 첫 번째는 기본 재생 주소입니다. 이미 비디오 리소스 배열을 지원하는 이전 클라이언트는 더 나은 호환 기본 주소를 배열 할 수 있도록 따라 먼저 읽을 것입니다.
- 각 주소는 자체를 나릅니다. `headers` 、 `format` 、 `variant` 또는 `transform` . 사용 가능한 경우 `variant`, 동일한 세트의 동일한 미디어 버전은 안정 기호 URL로 서명해야합니다 표시는 또한 업데이트 될 때 계속 사용될 것입니다.
- 멀티 라인은 독립 플레이북 디렉토리로 전환하는 데 사용될 수 있습니다. 동일한 세트의 다른 해상도는 `contentItems` 및 섹션, 라인 및 규칙 최상위 필드가 구성을 따를 수 있습니다.
- HLS Master의 단일 주소는 반환 될 수 있으며 내부 트랙은 플레이어에 의해 읽을 수 있습니다. 여러 개의 슬롯이 분리 된 주소가있는 경우 리소스 배열을 사용하십시오. 먼저 주소 슬롯을 선택하고 선택한 주소는 내부 트랙을 선택하기 전에 HLS Master입니다.

### 사진 자료

`searchCover` , `discoverCover` , `chapterCover` 및 만화 책 `contentItems` 공유 기본 이미지 개체 형식, 모든 지원:

- 일반 URL;
- `{url, headers}` 독립적인 요구의 머리;
- `{url, headers, transform: {type: "aes", ...}}` 본래 AES;
- `{url, headers, transform: {type: "js", handler, args}}` JS를 지명했습니다.

커버 필드는 규칙 결과에 첫 번째 유효 사진 리소스를 가지고 있습니다. 만화 `contentItems`은 모든 사진 리소스와 시퀀스를 보존합니다. 전체 형식보기 [사진 요청, AES 암호 및 Named JS](06-images-and-transforms.md)。

## 현장 성공점

- `chapterUrl == ""`는 오류가 없습니다. 디렉토리는 기본적으로 작업의 세부 사항입니다.
- `contentUrl == ""`는 오류가 없습니다 : 텍스트가 임차적으로 장 주소를 상속합니다.
- 주소 규칙의 `result`는 현재 과정의 상류 주소를 나타냅니다; 이륙 규칙의 `result`는 현재 응답 또는 현재 선정한 가치를 나타냅니다.
