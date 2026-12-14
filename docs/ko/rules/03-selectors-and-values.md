# 선택자와 값 추출

추출 규칙 지원 CSS, XPath, JSONPath, 일반, JavaScript, 템플릿, 결과 합병 및 대안 출구. 엔진은 전체 표현을 컴파일하고 단순히 JS 소스 코드에 대한 글로벌 `split("||")`을하지 않습니다.

## CSS

```text
@css:.book-item
.book-item
```

`@css:`는 omitted 일지도 모릅니다. 규칙이 `//`, `$.` 또는 다른 명시한 접두사로 시작하지 않을 때, 과태 처리는 CSS입니다.

### 제품정보

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| 포스트픽스 | 제품정보 |
| --- | --- |
| `@text` | 노드 텍스트, 기본값 |
| `@html` | 읽기 쉬운 텍스트를 변환하는 노드 HTML는 스크립트와 순수 태그 간섭을 제거합니다. |
| `@outerHtml` | 고유 노드 HTML |
| `@href`、`@src`、`@data-src` | 관련 상품 |
| `@abs:href` | ** 호환 구문 **: 현재 해상도는 `href` 속성이며, 진정한 절대 URL 표준 주소 / 리소스 프로세스 |

### 본문 바로가기

노드의 미래 세대에서 자신의 텍스트를 구별 할 때, 가시적 `@css:`를 사용합니다 :

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText`는 하위 요소 텍스트를 포함하지 않는 요소 자체의 직접 텍스트를 반환합니다.
- `@textNodes`는 요소의 직접 텍스트 노드를 반환합니다. 여러 매칭 요소의 결과는 정상적인 목록 규칙에 따라 합병됩니다.

### CSS Query 결과 설정 작업

결과 세트는 완전한 CSS selector 및 독자의 앞에 기록됩니다:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- 단일 숫자의 결과를 선택하고, 부정적인 숫자는 끝에서 계산됩니다.
- `start:end`는 `step`에 추가될 수 있는 2 최후 범위입니다.
- `!` 지정된 인덱스 또는 범위 제외.
- `[-1:0]` 결과 주문.
- 작업은 완전한 쿼리 결과에 대해 수행하고 따라서 `@css:.group@[1]>a`로 작성할 수 없습니다.

CSS는 상대적인 subselectors를 위해 사용될 수 있습니다:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

필드가 현재 목록 노드에 상대를 실행할 때, 선택은 시작한다. `>` 현재 노드의 직접적인 하위 요소만 일치하고 있음을 의미합니다. `:scope > ...` 현재 노드 도메인에서:

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text`는 현재 노드 `a` 내의 모든 깊이에서 미래의 오프 스프링을 요청합니다.
- `>a@text` Query는 현재 노드의 직접 서브 엘리먼트 만 `a`。
- Foreword `>` Ikan의 상대 CSS 확장; 선택자 사이 `>` 여전히 정상. CSS 직접 subset.

### 현재 목록 노드 자체는 값이 걸립니다.

구문 `searchName` , `discoverName` , `chapterName` 현재 목록 노드와 상대를 실행합니다.
글쓰기는 목록 선택자가 대상 요소를 선택했는지 여부에 따라 달라집니다.

목록 노드가 외부 포장일 때 내부 요소는 계속됩니다.

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

Node는 이미 대상 `<a>` 이며, 현재 노드를 읽습니다.

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

현재 엔진 호환성 `@text` 、 `@html` 、 `@outerHtml` 、 `@href` 리드를 기다리고 있습니다. `@` 그것은 영어로 작성되었습니다.
그러나 새로운 규칙은 리드없이 균일하게 사용됩니다. `@` ... `text` 、 `html` 、 `outerHtml` 、 `href` 。
지도 `@`는 완전한 선택 장치, e. g. `a@text`에 있는 가치 suffix를 위해 주로 이용됩니다.

### 구조 Hypothetical

규칙 엔진은 브라우저에서 가장 일반적인 구조상 hypotheses를 지원합니다:

- 어린이의 위치: `:first-child`, `:last-child`, `:only-child`, `:nth-child(...)`, `:nth-last-child(...)`
- 동일한 유형: `:first-of-type`, `:last-of-type`, `:only-of-type`, `:nth-of-type(...)`, `:nth-last-of-type(...)`
- 간단한 예외: `:not(...)`

`nth-*`는 정수, `odd`, `even` 및 표준 `An+B` 공식을 지원합니다:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Element Node, line breaks 및 HTML의 순수 텍스트가 일련 번호를 가지고 있지 않습니다. `*-of-type`
같은 부모의 시점에서 동일한 라벨 요소 사이에만 계산합니다.

현재 브라우저 CSS4는 완료되지 않습니다. `:has(...)`, `:is(...)`, `:where(...)`,
`:hover`, `:active`, `:checked` 및 `::before`와 같은 Hypocrisy 성분은 규칙 선택자에 있는 사용을 위해 유효하지 않습니다.
이 경우 안정된 클래스 이름/ 속성 선택기로 대체되어야 합니다. JavaScript를 사용 하 여 그(것)들을 표현할 수 없습니다.

### 올드 버전 CSS

오래된 규칙의 수입에 대한 저장 :

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

새로운 규칙은 표준 CSS selector에 선호합니다.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:`는 `//`의 처음에 자동적으로 확인될지도 모릅니다.

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

현재 엔진은 규칙 해결책에 요구되는 XPath의 subset를, 완전한 W3C XPath 엔진 아닙니다 생성합니다. 명확한 지원:

- `/` 하위 축, `//` 후손 축, 그리고 `/html/body/...` 절대 경로;
- `[2]`와 뒤에 그룹화 `(//div)[2]`;
- `[@id="content"]`, `[@data-type="book"]`와 같은 특성;
- 재산은 `contains(@class, "item")`를 포함합니다;
- 텍스트 포함 `contains(normalize-space(.), "下一章")`;
- `and`, `or` 용어 조합;
- `/text()`는 텍스트를 가지고, `/@href`는 속성을 가지고, `/html()`는 읽기 쉬운 텍스트로 변환, `/only()`은 호환되는 안 노드 읽기를 사용합니다.

어떤 XPath 축, 기능 또는 복잡한 단어도 작동 할 수 있다는 것을 추측하지 마십시오. 위의 범위를 넘어가는 경우, 대신 CSS 또는 `@js:`을 사용하고 실제 응답으로 확인하십시오.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:`는 omitted, 접두사는 과민하지 않을지도 모릅니다.

목록의 각 JSON 개체에 대한 리테이트 값:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## 일반 값

** 이전 버전은 호환**: 정규 경기는 `:`로 시작하는 현재 텍스트에서 얻을 수 있습니다:

```text
:第\d+章
```

복잡한 긍정적 인 보충 규칙 또는 JSs는 더 읽을 수 있습니다.

## 결과 결합 `&&`

`&&`는 모든 분지를 구현하고 결과를 통합합니다.

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

동일한 페이지로 적용되는 카드 구조의 두 가지 종류가 있습니다. 규칙의 결과의 조합은 CSS의 "intersection"이 아니라는 것입니다.

## 비틀림 `%%`

`%%`는 모든 분지가 소진 될 때까지 분지의 순서에서 1개의 결과가 걸릴 것입니다:

```text
.primary%%.secondary
```

각각 `[A1, A2]` 및 `[B1, B2, B3]`를 반환하면 결과는 다음과 같습니다.
`[A1, B1, A2, B2, B3]` . Legado의 구문을 보존하는 데 사용되며, `&&`과 동일하지 않습니다.

## 대안 뒤 `||`

`||`는 왼쪽에서 오른쪽으로 실행되며 첫 번째 비절기 결과를 반환합니다.

```text
.primary-title@text||h1@text||title@text
```

JS `||`와 충돌하지 :

```javascript
@js:result.name || "未知名称"
```

컴파일러는 인용 표, 부류, 목표, 배열 및 일정한 내부에 있는 분리기를 확인하고 장님으로 분할하지 않을 것입니다.

## 사슬 JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

구현의 순서:

1. `.bookname>a@href`는 URL의 목록을 먼저 반환합니다.
2. `@js:`는 목록에서 각 URL에 대해 별도로 실행합니다.
3. 각 JS `result`는 현재 단 하나 URL 끈입니다.
4. 각 JS의 반환 값은 최종 목록으로 병합됩니다.

한 번에 전체 목록을 처리하려면 JS를 원하면 `@js:`로 시작하며 JS에서 선택을 호출합니다.

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

JS의 반환값을 따기 위해 계속할 수 있습니다.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

실행의 순서는: JS는 첫번째 실행하고 JSON 끈 또는 목표, 그 후에 `@json:$..url`를 반환합니다
이 반환 값에서 모든 사진 주소를 가져 가라. 후속 단계의 태그는 JavaScript 상단 레이어에 위치해야합니다; 문자열에 쓰기,
일반, 객체 또는 함수 안쪽에 `@json:`는 단계 분리기로 사용되지 않습니다.

## 문자열 템플릿 `{{...}}`

```text
作者：{{.author@text}}
```

여러 목록 값은 인덱스에 의해 그룹화됩니다:

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

두 목록의 길이가 다르면 결과가 더 짧은 목록입니다.

## 해결 `##`

체재:

```text
规则##正则##替换文本##是否只替换第一个
```

예:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- 대체 텍스트를 작성하지 않고 일치를 삭제합니다.
- 마지막 단락 `true`는 첫번째의 보충을 나타냅니다; `false` 또는 모든 보충을 omitting.
- 텍스트를 `$1` 및 `${1}` 캡처 그룹 지원으로 대체하십시오.
- `##`는 최고 문법으로 분석되며 매우 복잡한 시간에 JS로 교체하는 것이 좋습니다.

JSON를 쓸 때, 정규적인 규칙에 있는 부정적인 슬래시는 다른 JSON 변환을 통해서 갑니다. 예를 들면, 거르기
`dingdianzww.org` 중 `.txtnav@html` :

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON는, 실제적인 긍정적인 `dingdianzww\.org`입니다. `@`는 Ikan 규칙 분리기, 직접 쓴입니다
`@`는 충분합니다; 법적인 변환이 아닙니다 `\@`를, 쓰지 마십시오 JSON.

## 목록과 문자열의 차이

- 목록 분야.
- 값 필드는 여러 문자열을 반환합니다.
- 내부 호출이 단일 문자열을 필요로 할 때, 다중 값은 두 개의 공간에 연결됩니다.
- JS에 의존하지 마십시오. JSON에 엘리먼트 객체를 자동으로 턴합니다. JS 경계를 교차하는 HTML 노드는 HTML 문자열로 표현됩니다.
