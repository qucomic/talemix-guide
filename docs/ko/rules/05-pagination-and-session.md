# 페이지 나누기와 세션

규칙에는 4 개의 다른 페이지가 있습니다 : 검색 휴식, 발견 휴식, 내용 페이지의 장 테이블 및 동일한 장의 주요 부분에 대한 페이지 휴식. 그들은 정확히 입력의 동일한 유형, 트리거 및 중지 조건이 아닙니다.

## 검색 페이지

### 모드 I : `searchUrl` 자신의 `$page`을 가져 가라

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` 만약 `searchUrl` 포함 `$page` 또는 `searchPage`, 엔진은 사용자가 다음 페이지를 요청할 때 `searchUrl` 재조합합니다.

### 모드 2: 현재 응답에서 다음 페이지를 가져

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` 현재 페이지에 응답합니다. CSS / XPath / JSONPath / JS 규칙과 같습니다. 상대 링크는 현재 검색 페이지로 `baseUrl`입니다.

```html
<a class="next" href="page-2.html">下一页</a>
```

현재 페이지는 `https://example.com/search/index.html`이며 다음 페이지는 `https://example.com/search/page-2.html`입니다.

Selector가 여러 값을 반환하면 엔진은 첫 번째 비empty URL를 사용합니다. 선택자는 다음 페이지를 정확하게 파악하고 이전 페이지와 같은 링크를 동시에 명중하지 않아야합니다.

`@js:` 의 `searchNextUrl` 페이지 추출 규칙에 속한다. 다음 페이지 URL 문자열은 반환되어야하고 요청된 객체는 반환되지 않아야한다.

### 형태 3: `searchNextUrl`는 템플렛입니다

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

selector처럼 보이지 않는 경우, 주소 템플릿에 의해 수행하십시오.

## 발견 페이지 break

페이지 휴식은 검색 페이지와 유사하게 발견되었다:

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` 빈 및 현재 카테고리 URL Ham `$page` / `searchPage` / `{{page}}`, 다음 페이지에 분류를 재평가 URL 。
- `discoverNextUrl`는 선택이 이루어질 때 현재 발견된 응답에서 추출됩니다.
- 구조는 첫번째 페이지 요구는 POST일 수 있고, 다음 페이지는 GET로 페이지의 링크로 개조될 수 있습니다.
- `discoverNextUrl`의 `@js:`는 URL 문자열을 반환하고 요청한 객체를 반환하지 않아야 합니다.

## `@js:` 분류 찾았습니다

`discoverUrl` 시작시 `@js:` , 먼저 JS를 실행하고, 다음 범주 목록으로 반환 값을 변환하고, 다음 lgacy `::`에 의해 해결 :

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

반환을 허용:

- 단일 문자열;
- (a) 문자열/오브젝트의 배열 목록;
- (a) 요청의 구조화 된 객체 ( 요청된 값은 범주로 저장됩니다);
- `null`는 분류가 없다는 것을 나타냅니다.

잘못된 오래된 행위는 JS를 실행하기 전에 `::`에 의해 소스 코드를 분할하는 것입니다. 현재 classifier는 `@@DiscoverRule:`를 검사하고, `@js:`로 시작하고, 마지막으로 레거시 문자열을 나타냅니다.

## 새로운 판은 폭포, `@@DiscoverRule:`를 발견했습니다.

멀티 라인 필터와 조합 주소를 생성:

```javascript
@js:
`${host}/booklist?${params.join("&")}`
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
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

폭포 주소 표현은 사용할 수 있습니다 :

- `host` : 규칙 도메인 이름;
- `rules` : `{name,key,option,value}` 현재 각 선에 선정;
- `values.筛选键` : 현재 선의 값을 읽으려면 `key`을 누르십시오. 예.
  `values.area`、`values.year`；
- `params` : `key=value`와 같은 매개 변수 목록.

또한 `url` / `headers`의 요청으로 URL 또는 사람의 문자열을 반환 할 수 있습니다. JSON의 폭포 구성은 `rules`이며, 별칭 `list`과도 호환됩니다.

Waterfall 현재 표현은 동적 페이지 번호를 직접 사용할 수 있습니다. 응용 프로그램은 실제로 요청을 보낼 때 페이지 틈 표현을 유지
현재 페이지에 바탕을 두어 GET URL 및 POST 몸의 페이지가 자동으로 켜져 있습니다.

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

다음 페이지는 지원됩니다:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- 제한된 알고리즘은 또한 정수, 브래킷 및 `+ - * / %`을 지원하며 임의 JavaScript를 시행하지 않습니다.

예를 들어, POST JSON 인터페이스는 0부터 시작하여 오프셋을 사용합니다.

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` 왼쪽 공백이면 현재 애플리케이션은 빗요 요청이 페이지의 틈표현을 포함합니다.
그룹화 및 필터링 그룹은 다음 페이지에 대한 완벽한 요청을 생성합니다. 웹 사이트가 응답하거나 다음 페이지에 의해 다음 링크를 반환하면됩니다.
Algorithms는 페이지 번호 표식에서 설명할 수 없으며 `discoverNextUrl`에 채우지 않습니다. 그들은 여전히 빈번하지 않을 때 더 높은 우선 순위를 가지고 있습니다.

### 그룹 그룹 필터

영화 TV 쇼, 애니메이션 등과 같은 1 레벨 채널이 독립적으로 상영 될 필요가있을 때, 그들은 상단 층에있을 것입니다.
`rules`는 `groups`를 읽었습니다. 각 subgroup에는 그것의 자신의 `rules`가 있습니다:

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

그룹화 표현은 `host` , `rules` , `params` 이외에 사용될지도 모릅니다:

- `group.id`: 현재 수준 I 수로의 안정화;
- `group.name`: 현재 수준 I 수로는 이름을 표시합니다;
- `group.path` : 예의 채널 경로;
- `group.自定义字段` : `rules` / `list` 이외의 개체 클러스터의 문자열 또는 숫자 필드.

사이트가 쿼리 매개 변수 대신 고정 위치 매개 변수를 사용 할 때, 선택한 값은 `values.筛选键`에 의해 선택 될 수있다
_기타 Organiser

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

첫번째 줄에서 수로를 보여주기 위하여 적용하십시오, 현재 수로의 여과기 선만, 각 것을 따로따로 지킵니다
채널 마지막 선택 조합. 최고 수준의 `rules`의 원래 단일 그룹화는 계속 호환됩니다.

## 짧은 놀이는 갱신을 추천합니다.

만 `recommendUrl`는 `discoverNextUrl`로 계속 구성되며, 이는 비어있을 때 항목 파손 템플릿을 사용할 수 있습니다. `recommendFeed`을 구성하면 다음 요청은 독립적 인 `nextRequest`에 의해 생성되며 첫 번째 요청은 비어있을 때 이루어집니다. [짧은 놀이는 갱신을 추천합니다.](11-short-drama-recommendations.md#recommendation-pagination)。

## 장 카탈로그 페이지 Break

```json
"chapterNextUrl": ".right>a@href"
```

연락처 세부 사항:

1. 1 페이지
2. 현재 페이지 챕터를 즉시 파싱하고 추가합니다.
3. 페이지로드 및 현재 섹션의 목록의 UI를 지정합니다.
4. 현재 페이지의 다음 페이지를 찾을 `chapterNextUrl`를 사용하십시오.
5. 다음 페이지가 비어있지 않고 방문하지 않았기 때문에 계속됩니다.

** 장의 목록은 20 페이지**의 고정 제한이 없습니다. URL 컬렉션을 방문하여 사이클을 중지하고 장 URL에 의해 무거운 것입니다.

사이트의 각 페이지와 페이지 사이에 반환 "마지막 장 전에 ", 설정:

```json
"chapterSourceOrder": "desc"
```

이 응용 프로그램은로드의 기원의 순서를 유지하고로드 후 새로운 표준 판독 주문에 전체 디렉토리를 변환합니다.
`@css:...@[-1:0]` Reverts는 한 페이지에 한 번만 선택하여 디렉토리의 전체 크로스 페이지 재주문을 표현하지 않습니다.

`chapterNextUrl`는 또한 주소 템플릿일 수 있습니다:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

그러나 사이트가 마지막 페이지에 다른 URL에 페이지 번호의 중복을 반환하는 경우, 순수한 `$page` 템플릿은 자동으로 종료 될 때 알 수 없습니다. 우선 순위는 실제 "다음 페이지"링크에 부여됩니다.

`chapterNextUrl`가 CSS, XPath, JSONPath 또는 `@js:`일 때, 그것은 내용 페이지의 현재 테이블에 응답합니다; 상대 링크는 `baseUrl`에 현재 디렉토리 페이지 주소로 구부리고 있습니다. 다중 값이 반환될 때만 첫번째 비empty URL만 사용됩니다.

## 텍스트의 일부

"chapters는 1_2.html, 1_3.html"으로 나뉩니다.

정상적인 페이지는 CSS에서 다음 페이지를 직접 읽을 수 있습니다 :

```json
"contentNextUrl": "a.next@href"
```

JavaScript는 링크 텍스트 또는 페이지 구조에 따라 판단되어야합니다.

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS , XPath , JSONPath 및 `@js:`는 현재 텍스트 틈에 모든 응답입니다. 상대 링크는 현재 페이지 틈 주소 `baseUrl` 으로 참조됩니다; 여러 값이 반환되는 경우, 첫 번째 비-empty URL 사용 됩니다. 여기에 JS `result` 은 HTML , `baseUrl` 현재 페이지 틈이며 `page` 는 요청된 페이지의 수입니다.

보호의 현재 상태:

- `contentNextUrl` 정지 때 반환 `null` / 빈 문자열;
- 다음 페이지 URL는 현재 페이지 URL와 같은 시간에 중지합니다;
- 새로운 페이지 `contentItems` 그것은 비어있을 때 중지;
- ** 20 페이지의 현재 최대는 동일한 장의 주요 부분에서 읽습니다. ** 이것은 장의 주요 부분에 대한 최대 보호 한계이며, 장 디렉토리의 페이지 제한이 아닙니다.

## 페이지 Break Looping

Search and Discovery Stream은 요청된 서명을 기록합니다. 메소드, URL 및 신체. 다음 페이지가 동일한 요청을 생산하는 경우, `paginationCycle`는 무제한 재량 대신보고됩니다.

디렉토리 페이지는 URL에 액세스 할 수있는 사이클을 중지합니다. 페이지는 정말 다음 페이지 주소를 생성해야합니다.

## `result` 및 `lastResult`

이해의 원리:

- **주소 규칙 **: `result`는 일반적으로 이전 단계 URL의 결과입니다.
- ** 파싱 규칙**: `result`는 현재 응답의 단일 값, 현재 목록 노드 또는 체인의 상단입니다.
- `lastResult` 현재 규칙이 `result`가 HTML / Subnode, upstream 주소로 변경하더라도 현재 규칙을 유지하므로 업스트림 프로세스 결과를 유지하십시오.

예를 들어, 장 페이지는 " 즉시 읽기"콘텐츠와 링크의 다음 레벨을 포함 할 수 있으며 `contentItems`는 페이지의 현재 `result` 또는 `lastResult`을 선택할 수 있습니다.

## JS 세션 범위

- `loadJs`는 초기 세션에서 한 번 수행됩니다.
- 각 규칙이 구현되기 전에 글로벌 변수가 업데이트됩니다.
- 작업의 디렉토리는로드 할 수 있으며 신체는 볼 수있는 워크 플로우 세션을 공유하기 위해로드 할 수 있으므로 JS가 설정 한 글로벌 변수는 이후 JS에 의해 사용될 수 있습니다.
- 다양한 규칙과 동시 프로세스는 글로벌 객체를 공유하지 않습니다.
- 세션은 해당 프로세스를 떠날 때 파괴됩니다. JS 글로벌 변수와 영구 로그인 정보를 저장하지 마십시오. 로그인 세션은 쿠키 세션에 의해 관리되어야합니다.
