# 문제 해결

규칙의 오류는 구현 단계에 체크해야합니다, 오히려 반복적으로 다시 초센 때 “부하에로드” 관찰된다. 데이터 체인은 일반적으로:

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## 5개의 시험 첫째로.

1. `host`는 Markdown 링크가 아닌 순수 URL입니다.
2. 주소 요청은 결국 예상 페이지에 도달하고 로그인, 인증 또는 404 페이지에 다시 간접됩니다.
3. `*List` 노드를 찾을 수 없습니다.
4. 단일 노드에서 `*Name` 및 `*Result`는 비어 있지 않습니다. 엔진은 비어있는 URL의 이름 또는 항목을 디카운트합니다.
5. 상대적인 URL는 간단한 끈 spelled `host` 보다는 오히려 현재 페이지에 관계되어야 합니다.

## JS 소스 코드 또는 `${theme.name}`를 표시하는 분류를 찾아내십시오

이유는 일반적으로 `discoverUrl`는 JS 시행을 먼저 입력하지 않습니다, 또는 규칙은 `@js:`로 시작하지 않습니다.

검사:

- `@js:` 이전의 격차가있을지 여부;
- `@js` / `@JS ` / 전체 각도 임프린트로 잘못 작성되었는지 여부;
- JS 궁극적으로 `频道::分类::URL` 문자열 또는 목록;
- undefined `theme`는 문자열에 잘못 사용되지 않습니다.

분류의 현재 순서는: `@@DiscoverRule:` → 처음에 `@js:` → 유산 `::`입니다.

## `FormatException: Unexpected character ... (async() => {`

즉, JavaScript 소스 코드는 JS 실행 시간 대신 JSON 해결사로 보내집니다.

일반적인 원인:

- 필드는 JS를 지원하지 않지만 단순히 JS 소스 코드를 해제;
- 접두사 없이 `@js:`에 쓰여야 합니다.
- 호출기 다시 문자열/resolves 객체를 JS 반환합니다.

## `Converting object to an encodable object failed: Instance of 'Element'`

HTML, `Element` 개체가 JSON 경계로 직접 전송된다는 의미. JS 경계를 교차하는 것은 Dart / HTML DOM 개체없이 문자열, 배열 또는 JSON 개체를 통과해야합니다.

우선권 사용:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

또는 JS `@text` / `@html` / `@outerHtml` / `@href` 이전에 노드를 문자열로 전환합니다.

## `ReferenceError: 'xxx' is not defined`

JS 도메인을 먼저 확인:

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

`if` 외의 변수 선언을 이동합니다. 함수가 존재하지 않는 경우, `loadJs`가 성공적으로 초기화되고 함수 이름은 일관성이 있음을 확인합니다.

## `TypeError: not a function`

일반적인 원인:

- `await css(...)`, Promise `.join()` / `.map()`로 전화하십시오;
- undefined `loadJs` 함수를 호출;
- `{bytes}`의 개체로 `httpByte`에 의해 반환된 배열을 고려하십시오;
- 체인 JS의 `result`는 단일 문자열입니다. 이는 배열 기반 비즈니스 기능만 호출됩니다.

## `SyntaxError: unexpected token '<'`

일반적으로:

```javascript
JSON.parse(result)
```

그러나 `result`는 실제로 `<!DOCTYPE html>`의 처음에 잘못된 페이지/입력 페이지입니다. 요청 확인 URL, HTTP, 쿠키, Refererer, User-Agent 및 `fetchMode` .

## HTTP 404. 그것은 주소입니다. `%40js%3A...` .

즉, 전체 단락 `@js:`는 URL 문자열로 사용되며 코드 URL입니다.

검사:

- JS는 정상적인 속성 필드 대신 주소 필드 (예 : g.) `contentNextUrl` )에서 작성됩니다.
- 정말 `@js:`로 시작하든;
- 이미 주소 JS를 지원하는 새로운 규칙 엔진 버전을 사용하지 않는 것.

## 목록은 일치하지 않습니다, 하지만 오래된 버전은.

예를 들면:

```text
.newbook_list&&.articlegeneral
```

결합된 `&&`를 위한 현재 지원. 결과가 없는 경우에:

1. 현재 응답이 이 노드 모두 포함되는지 확인합니다.
2. 데스크탑 페이지를 얻을 경우 확인하고 규칙은 모바일 버전 선택기, 또는 vice versa입니다.
3. 사용자 계약, 쿠키 및 최종 URL 확인.
4. 따로따로 시험되는 `.newbook_list`와 `.articlegeneral`.

## 목록 노드가 있지만, 페이지는 여전히 내용이 없습니다.

작품 목록은 `name` 및 `result`가 동시에 효과적이어야합니다. 장은 `chapterName` 및 `chapterResult` 또는 `chapterPayload`이 적어도 하나의 유효성을 요구합니다.

단 하나 시험:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

목록은 동일합니다.

## `chapterUrl` 챕터가 왼쪽이 없습니다.

`chapterUrl` 공간을 떠나면 일반적으로 작업의 세부 사항을 상속합니다.

- `searchResult` / `discoverResult`은 내용 페이지의 테이블에 포인트가 없습니다.
- `chapterList`는 잘못된 페이지 구조입니다;
- 장 API 또는 다른 URL 어느 시간에 `chapterUrl` 요구;
- 페이지는 WebView 렌더링 또는 로그인 세션이 필요합니다.

## 디렉토리 페이지는 항상 로드됩니다.

디렉토리는 `chapterNextUrl`로 계속됩니다 새로운 보이지 않는 URL를 반환합니다. 순수한 `$page` 템플릿이 사용되면 서버는 매우 큰 숫자에 대한 중복 페이지를 반환합니다. URL는 서로 다른 엔진은 URL에 의해 초과 될 것으로 판단 될 수 없습니다.

페이지의 실제 링크를 다음 페이지에:

```json
"chapterNextUrl": ".next@href"
```

마지막 페이지는 자연적으로 멈추지 않습니다 `.next`.

## `paginationCycle`

방법 + URL + 몸은 요청된 페이지와 정확히 동일합니다. `$page`가 실제로 URL / 체 계산에 참여하거나 다음 페이지 선택자가 현재 페이지 링크에 대해 잘못했는지 확인하십시오.

## Request timeout, 반환 세부 페이지 더 성공적인

Timeout은 규칙 기반 문법 오류가 아닌 실패한 요청입니다. 페이지와 세부 사항을 클릭하면 동일한 규칙 세션과 리트리블 챕터 콘텐츠 공급자를 사용해야합니다.

규칙의 저자는 여전히 검사해야합니다 :

- (b) 사이트가 속도를 제한 여부;
- Referer/Cookie/User-Agent가 교차점 요청에 보관할 수 있는지 여부;
- JS는 5 초 이상 기다리거나 무제한 주기가 없습니다.

## 중국 스펙트럼

응답 디코더링 단계에서 발생, CSS / XPath와 관련이 없습니다.

처리의 순서:

1. 체크 HTTP `Content-Type` charset.
2. HTML `<meta charset="gbk">` 또는 XML 인코딩을 확인하십시오.
3. 폭발적으로 구조화 된 요청에 `responseEncoding: "gbk"`을 작성합니다.
4. 검색어가 GBK이라면, `requestEncoding: "gbk"`를 쓰십시오.

단지 레거시를 작성하지 `encoding: "gbk"`하지만 응답은 GBK에 의해 디코딩되어야한다고 가정; 그것은 요청 코드 별칭입니다.

## 그림 쇼 짐 실패

검사의 3개 수준:

1. URL 추출물: `contentItems`는 URL 또는 `{url,...}`를 정확하게 돌려보냅니다.
2. 사진 요청: Refererer, User-Agent, Cookie, HTTP는 필요하거나 아닙니다.
3. 처리 / 디코딩 : 정상적인 바이트가 정말 그림인지 여부; AES 키 / iv / 모드 / 패딩이 정확하다; 이름 JS가 유효 바이트와 MIME을 반환 여부.

### `Bad GBK encoding 0x...`

이것은 AES의 문법 오류가 아니지만 비밀 텍스트는 해독하기 전에 텍스트 디코딩을 입력합니다. 구조화 된 `{url, transform}`를 사용 한 후, 이미지 해결자는 바이너리 응답을 요청합니다. 전체 검사를 참조하십시오. [그림 요청 및 변경](06-images-and-transforms.md)。

### AES는 후에 보일 수 없습니다

- 키 UTF -8 텍스트 또는 hex/base64?
- 열쇠는 16/24/32 바이트를 암호로 했습니다?
- CBC IV는 16 바이트입니까?
- 역 PKCS7 또는 아무것도?
- 비밀 텍스트는 삭제해야 할 사용자 정의 헤드 / 접두사가 포함되어 있습니까? 정의 전에 처리해야하는 경우 JS를 명명해야합니다.

## WebView 지원되지 않음 POST /body

이것은 명확한 제약, 네트워크 문제 아닙니다. `fetchMode: webview`는 단지 GET 항법을 지원합니다. 수색이 POST이어야 하는 경우에, 그것은 필요로 합니다:

- 전체 규칙을 `fetchMode: http`로 바꾸고 HTTP Cookie/request 헤더를 통해 사이트를 만나십시오. 또는
- 이용 사이트 GET 에 대한 검색에 대한 액세스.

단일 주소를 전환하려고 `@webview:`를 사용하지 마십시오. 접두사는 지원되지 않습니다.

## 규칙이나 역인지 판단하는 방법?

- 동일한 URL는 현재 User-Agent/쿠키의 밑에 접근할 수 없습니다: 웹사이트에/network/certification를 첫째로 주소하십시오.
- 요청은 성공적이었고 응답은 대상이었지만 `*List`는 비어있었습니다. 선택은 질문입니다.
- `*List`에는 성분이 있습니다, 그러나 모든 품목은 discarded: `*Name` 또는 `*Result`.
- 주소의 전체 섹션은 JS 또는 `%40js`입니다 : 주소 평가 단계는 문제입니다.
- JS 재고 트랙 포인트 `analyzer.js` : JS 라인 번호, 필드, 약속 및 반환 유형보기.
- Picture URL는 접근 가능하지만 이미지는 실패했습니다 : 암호화 된 경우 확인, HTML는 안전 체인 응답 또는 MIME 오류.
