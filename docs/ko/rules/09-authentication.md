# 규칙 인증 v1

이 프로토콜은 사이트 계정에서 사용되며 iKan 계정 시스템이 아닙니다. 하나의 현재 세션은 각 규칙에 저장됩니다. 암호는 기본적으로 암호화되어 사용자가 자신의 이니셔티브에 열렸을 때만 암호화됩니다. 새로운 인증서는 Secure Storage, Rule JSON에서만 인증 방법을 저장합니다.

## 편집자 위치

모바일 및 데스크톱 끝 모두 "편집 규칙 로그인", certifier 구성 (JSON ) "; 프로토콜 필드를 설명하는 데 도움이 버튼을 편집 할 수 있습니다. `auth`는 자동으로 입력되며 편집 'JSON'으로 저장되며 구성을 제거하기 위해 `{}`에서 빈 또는 채우십시오. Illegal JSON, non-object, unsupported version of the protocol and the wrong top Structure will prevent the original rule from 보존 및 보존.

인증 방법은 실제 암호 또는 토큰없이 여기에서 채워집니다. 실제 증명은 액세스 규칙을 통해 독립적으로 유지됩니다.

## 최소 API 로그인

아래 `auth` 개체는 일반 iKan 규칙에 배치 될 수 있습니다. 예는 대상 사이트에 따라 실제 주소가 구성되어야하는 example.com을 사용합니다.

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` 현재 만 지원 `1`, 다른 버전은 명확하게 보고 과실입니다. 입장은 입니다 `api`、`manual`、`webview`; 여러 액세스 포인트는 사용자에 의해 선택됩니다.API 자주 묻는 질문 `loginUrl`，`fields` 그것은 ... `name` 제출 필드 이름입니다. 로그인 요청은 동적 헤더의 계산 후 테이블 필드를 병합합니다. JSON 인코딩 제출; 눈에 보이는 Content-Type은 원래 값을 유지하고 누락 될 때 기본 유형과 채우기 (일부 사이트 체크 charset 케이스);`encoding: "form"` (주) UTF-8 양식 코드, 따옴표를 유지,`&`, 중국, 등.`request` 현재 사용 URL / 요청의 객체 / `@js:` 주소 구문, 지원 `loadJs` 그리고, CryptoJS. JS에 있는 암호 문자열을 spell하지 마십시오.

## 배송 및 사전 요청

추출물 품목은 ID, `name`의 내부 증명서에 의해 지원되고 `required`를 위한 과태는 `true`입니다. `persist: false`는 이 과정을 위해 단지 이용된다는 것을 나타냅니다; 정규적인 로그인 철수를 위한 과태는 영원합니다 전 탐구는 광고 사기입니다.

| `source` | 제품 설명 | 이름 * |
| --- | --- | --- |
| `body` | `path` | JSON 클라이언트 인증 요청에 응답기 |
| `header` | `key`의 선택적인 `path` | 클라이언트 인증 응답 헤더, 이름은 민감하지 않습니다; `path` 파싱 헤더 JSON |
| `cookie` | `key` | API 현재 허용된 소스 쿠키에 Set-Cookie 또는 제어 WebView에 응답 |
| `localStorage` | `key`의 선택적인 `path` | 통제되는 WebView 현재 허용된 근원 |
| `sessionStorage` | `key`의 선택적인 `path` | 통제되는 WebView 현재 허용된 근원 |
| `manual` | `name` 대응 분야 | Native Interface 수동 입력 |

`path` 지원 포인트 경로 (%1) `data.token` 및 JSONPath ( `$.data.token` . 저장 값은 JSON 문자열 `key`에서 먼저 읽습니다. `path` 내부 필드를 읽습니다. 빈 증거가 있어야하며 로그인 할 수 없습니다.

Top Level `prepare`는 최대 5개의 순차적 요청입니다: 각에는 `request`, 옵션 `success` 및 `extract`가 포함되어 있습니다. 사전 요청된 쿠키는 해당 규칙 세션에서 저장되며 CSRF의 추출된 프로퍼런스 값은 `{{csrfToken}}`에 의해 다음 요청의 머리 또는 몸으로 주입될 수 있습니다. 참고는 스크립트의 끝에 클라이언트로 대체되며 JS 글로벌 변수로 제공되지 않습니다. 인증 요청은 항상 제한 시간이 있습니다.

`manual` 입학 선언문 `fields` 그리고, `extract`예를 들어, 하나 `name: "accessToken"` . 암호 유형 입력 상자와 같은 이름을 가진 추출물 입장.`webview` 입학 선언문 `url`제품정보 `origins` 추출 항목으로; 사용자 클릭 " 끝 로그인" 추출을 트리거.WebView 읽을 수 없는 소스를 방지하기 위해 허용된 소스 내에서. 다른 규칙은 격리된 임시 브라우저 세션을 사용합니다.iOS/macOS 현재 Private에서 WebView 메시지를 열 수 없습니다 HttpOnly;Android / Windows는 현재 웹 사이트 만 추출 할 수없는 쿠키의 현재 페이지를 읽습니다. HttpOnly. 클라이언트는 글로벌 쿠키 저장소에 반환하지 않습니다. 시스템의 외부 브라우저와 타사 웹 페이지는 무료로 제공됩니다.XHR 웹 사이트의 텍스트 메시지, 스캔 및 인증 코드는 웹 사이트의 사용자에 의해 액세스 할 수 있습니다. API 다단계 도전은 현재 시대의 범위 밖에있다.

## 옵션 등록 및 계정 암호

`auth`에 있는 선택권 `registration`, 로그인에서 분리되는 `entries`를 구성하십시오:

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

설정할 때, 로그인 페이지는 "등록 계정 번호 " ; 구성되지 않을 때 숨겨집니다. URL 절대로 HTTPS 허용된 근원 안에 주소; `origins` 프로토콜, 도메인 이름 및 포트를 정확하게 포함하고, 어떤 경로에 채울 수 없습니다. Cross-source 검증이 필요할 때 소스의 가시 목록이 필요합니다. 클라이언트는 독립적 인 임시 사용을 사용합니다. WebView, 제한 페이지 내비게이션, 새 창을 prohibiting 기존 로그인 문서를 주입하지; 등록 네트워크 응답을 차단하거나 추출하지 않습니다, 등록 암호를 읽지 않습니다, 자동으로 성공을 결정하지 않습니다, 로그인하지 않습니다, 그리고 사용자는 완료 후 로그인에 반환. 이 구성은 토큰 주입 범위에 등록 된 소스를 포함하지 않습니다. 등록 된 웹 페이지가 확인되지 않을 때, 등록 된 링크를 만들 수 없습니다.

API Original form은 규칙 필드를 추가하지 않고 두 개의 클라이언트 엔드 스위치를 제공합니다. 계정 기본 오프닝 및 암호 기본 종료를 기억하십시오. 로그인이 성공한 후에는 ticked 필드를 저장합니다. 암호는 숨겨지지지지 않고 자동 다음 번만 미리 채워지지 않았습니다. 스위치 변경은 즉시 저장된 필드를 삭제하고 종료 입력을 캡처하지 마십시오. 필드 값은 독립적으로 사용됩니다. `login-forms` 보안 된 저장 공간의 로그인 항목을 분리하고 로그인 대상을 바인딩합니다. 이 문서는 웹 로그를 표시하지 않으며, 웹 로그를 삭제하지 않습니다.

암호 기본 계약은 여전히 유효하며, 오직 새로운 예외는 사용자의 기억 암호를 열 수있는 이니셔티브입니다. 페이지 파일은 스위치로 변경됩니다. 인증 규칙 편집기의 도움은이 필드를 동기화합니다. 업데이트 된 코드를로드 한 후 로그인 페이지를 다시 입력하여 새 양식을 초기화하십시오.

## 인증서의 사용 및 상쾌

`inject` 각 지정된 요청에 대 한, `header`, `template`, HTTPS `origins` 및 옵션 `pathPrefix` . 원래 값은 `{{accessToken}}`, Bearer 사용 `Bearer {{accessToken}}`, 쿠키를 사용할 수 있습니다 `header: "cookie"` 및 템플릿 `sid={{sessionId}}; csrf={{csrfToken}}` . 여러 인증서는 템플릿에 결합 될 수 있습니다. 선언 된 프로토콜, 도메인 이름, 포트 및 경로 범위 내에서만 허용, CDN 독립적으로 구성 됩니다. 규칙 구성/출처가 필요 하 고 필요 합니다.

실행의 순서는 "실제 요청과 동적 서명을 생성 > . 클라이언트는 보낼 증거를 주사합니다. 동적 헤드는 인증 헤드가 인증 헤드와 동일 할 때 보낼 거부, 침묵 오버레이 방지. 일반 내용 / 긴급 HTTP 인증 헤드를 수행 할 때 자동 재접근(co-sources 포함)가 아니라, 규칙은 최종 제공해야 합니다. HTTPS 주소; non-authenticated cross-source jump는 원래 요청의 머리를 제거합니다. 검색, 발견, 디렉토리, 본문 및 그림은 사용 UACP 수로; 그림의 목적은 단지 그림을 진짜로 필요로 하고 복사하지 않을 독립적인 머리를 선언할 것입니다 API 인증.

`check`는 `request`, `success`로 이루어져 있습니다; 그것은 증명서 추출 후에 시험에 의해만 저장됩니다. 조건은 HTTP `status`로 또는 응답자 `path` + `equals`/`nonEmpty`로 지정될 수 있습니다. HTTP non-2x는 항상 실패했습니다. `expired`는 동일한 조건 체재를 사용하고 명확하게 일치한 경우에만 불평하게 여겨집니다; 로그인하지 않기 때문에 모든 403 또는 파싱 오류를 정의하지 마십시오.

옵션 정보 `refresh` 자주 묻는 질문 `request`、`success`、`extract`. 동일한 규칙은 갱신된 증명서로 상쾌하고 늦은 오래된 토큰 응답을 위한 요구로 공유됩니다. 자동적으로 최대까지 재생, 단지 한 번만 GET/HEAD；POST 로그인, 구매 등의 부작용은 자동으로 재설정되지 않습니다. `retryRequest`, re-values의 요청 주소 규칙입니다;`result` 원래 요청입니다. `{url, method, headers, body}`, time/nonce/signature recreated이어야 합니다. 호출자는 재 서명 항목이 제공되지 않을 때 반환 요청됩니다. 새로 고침은 추적하지 않습니다; 네트워크 오류는 문서를 직접 제거하지 않습니다.

Original video 온라인 액세스 인증 via CIRL: 플레이어는 임의 용량 주소를 수신하고 역 증명을받지 않습니다. 직접 링크 미디어는 범위 / 범위를 전달합니다. HEAD 스트림의 상태 정보; HLS 마스터 목록, 하위 목록, 분수, 초기화 리소스 및 키 URL 최종 목록 주소를 가진 상대적인 경로를 해결하기 위하여 대리인에 rewrited. 각 실제적인 자원 및 각 간접은 명확한 근원 범위에 따라 재 지원됩니다; HTTPS downgrades는 소스를 통해 denied. 채널은 토큰을 미디어에 쓰지 않습니다. URL, 다운로드 이력서 설명 또는 캐시 인덱스, 선수가 파괴 될 때 에이전트를 닫, 소스를 전환 또는 초기화 실패. 현재 개인 HLS 목록 캡 2 MiB, 각 방송 세션은 최대 16384 자원; 추가 플레이어 프로토콜에 대한 지원이 없습니다 DRM.

Straight-link 다운로드, HLS 목록 / score / 키 다운로드 및 프록시 일반적인 자원 인증 튜브 라인의 온라인 플레이. 스트리밍 리소스는 명확하게 HTTP에 기반을두고, `expired.status` 트리거를 새로 고침하고 바이너리 텍스트 판단 비즈니스 코드를 읽지 않습니다; 텍스트 조건으로 오류 구성은이 채널에서 상쾌하지 않습니다. 동일한 규칙은 공유, GET / HEAD, 가장 한 번에 새로 고침하고 재생됩니다, 범위; POST는 여전히 미디어 요청을 제공 할 수 없습니다.

`logout` Configures Remote Exit request. Exit first removes local Certificate, serves to Cookies and web-page sessions, cancels login/ 상쾌한 뒤, 그리고 원격 끝에 출구로 삼는; 실패는 원격 세션이 개정되지 않을 것이라는 것을 건의합니다. 규칙을 삭제하는 것은 또한 증거를 청소할 수 있습니다. 안전한 저장은 재시작 후에 회의를 다시 시작할 수 있습니다.

## 오래된 규칙 및 수출

오래된 `cookies`는 여전히 오래된 규칙을 위해 수입되고 사용될 수 있고, 호환성 분야는 데이타베이스 코드로 유지됩니다. 새로운 웹 로그인에서 쿠키는 독립적인 보안 세션에서 저장되고 더 많은 것은 규칙에서 기록됩니다. 출구 후에 눈에 띄는 철회 표를 사용하여 자동적으로 재 활성화되고 있는 오래된 미리 설치된 과자를 방지하십시오. 사용자 중심 규칙은 오래된 `cookies`의 과태 deletion를 수출합니다, 그래서 공유한 파일은 오래된 로그인을 나르지 않습니다; 내부 데이타베이스 그래픽은 기존의 암호를 방지하기 위하여 조직을 허용하지 않습니다. 이 규칙은 새로운 암호를 허용하고, 새로운 암호를 허용하는 새로운 규칙을 허용하는 것을 허용하지 않습니다.

인증 응답, 요청 바디, 쿠키, 인증 또는 수동 증거를 기록하지 마십시오. 인증은 통제 된 정보의 사용을 나타내는 데 실패하고 가능한 에코 암호 / 토큰의 원래 서비스 종료 텍스트를 표시하지 않았다.

### 로그인이 필요한 것을 선언합니다.

`auth.requiredFor`는 선택 문자열 배열입니다. 예를 들어, 제한 검색:

```json
{"version": 1, "requiredFor": ["search"]}
```

지원하다 `discover` (Discovery), `search` (연구), `detail` (세부사항), `chapter` (카탈로그), `content` (체 텍스트) 및 `all` (모든). 다중 작업이 결합 될 수 있습니다. 배출 또는 빈 배열은 오래된 행동을 계속하고 적극적으로 교차하지 않을 것입니다. 세부 사항은 현재 디렉토리 요청을 통해로드되므로 디렉토리 요청은 세부 사항과 장 요청을 모두 충족합니다. 장 `lock` 추가하지 않음 VIP 발표에.

동시에 구성 `auth.entries` 또는 오래. `loginUrl` 로그인에 대한 항목 포인트로. 오래된 웹 페이지 로그인 만 선언 할 수 있습니다 `auth.version` 、 `requiredFor` 및 옵션 `registration`, 쿠키는 클라이언트가 독립적으로 저장되도록 계속. 클라이언트는 로그인이 요청되었지만 액세스가 누락 될 때 규칙을 업데이트 할 수 있습니다.

클라이언트는 요청하기 전에 로컬 로그인 문서를 확인합니다. " 로그인 이동"은 증거가 없을 때 표시되며 " 로그인"은 분명 함이있을 때 표시됩니다. 로그인이 성공되면 원래 페이지로 돌아가 다시 시도하고 다시 시도하고 다시 시도하십시오. Multisource searches는 영향을받는 소스를 나타냅니다. 다른 결과는 계속 표시되지 않습니다. 그들은 일반 403 이상 VIP 잠금이 유효하지 않습니다. 구성 `expired` 상태는 여전히 세션을 인식하는 데 사용됩니다.


### 웹 로그인 auth

새로운 규칙은 더 이상 최고 수준의 `loginUrl`를 구성하지 않습니다. 인증 코드 사이트는 전체 쿠키 세션을 사용합니다.

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` 및 `extract` Cross-crowding; 실제 쿠키에서 채우지 않습니다. HTTPS 웹 페이지 점프는 보존 될 수 있습니다. 크로스 소스 또는 다운 그레이드는 로그인 세션을 수행 할 수 없습니다. 정상적인 이름은 쿠키 / localStorage 인출 방법은 동일합니다.

뚱 베어 `loginUrl` 자동 분류 `auth.entries` 가져 오기, 데이터베이스 읽기 및 편집; 비-empty `entries` 이 웹 사이트는 귀하가 웹 사이트를 탐색하는 동안 귀하의 경험을 향상시키기 위해 쿠키를 사용합니다. 이 쿠키들 중에서 필요에 따라 분류 된 쿠키는 웹 사이트의 기본적인 기능을 수행하는 데 필수적이므로 브라우저에 저장됩니다. 또한이 웹 사이트의 사용 방식을 분석하고 이해하는 데 도움이되는 제 3 자 쿠키를 사용합니다. 이 쿠키는 귀하의 동의하에 만 브라우저에 저장됩니다. 이러한 쿠키 중 일부를 선택 해제하면 검색 환경에 영향을 미칠 수 있습니다. URL 또는 쿠키 입력 상자.


### 로그인 양식에 대한 공개 기본 API

`auth.entries[].fields[].defaultValue`는 API 로그인 양식의 초기 사전 작성에만 사용되는 옵션 문자열입니다.

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

포털의 위 테이블 세그먼트는 여전히 구성 할 실제 규칙이 필요합니다. 기본 계정 암호는 규칙과 공유되는 정보이며, 저자가 제공하는 공유 계정에만 사용됩니다. `secret` 이 웹 사이트는 귀하가 웹 사이트를 탐색하는 동안 귀하의 경험을 향상시키기 위해 쿠키를 사용합니다. 이 쿠키들 중에서 필요에 따라 분류 된 쿠키는 웹 사이트의 기본적인 기능을 수행하는 데 필수적이므로 브라우저에 저장됩니다. 또한이 웹 사이트의 사용 방식을 분석하고 이해하는 데 도움이되는 제 3 자 쿠키를 사용합니다. 이 쿠키는 귀하의 동의하에 만 브라우저에 저장됩니다. 이러한 쿠키를 거부 할 수도 있습니다. 이러한 쿠키 중 일부를 선택 해제하면 검색 환경에 영향을 미칠 수 있습니다.

개인 양식 또는 메모리 스위치 세트 우선 순위를 저장 : 계정 번호가 저장 될 때 암호는 비어있게 유지되며 공유 암호는 혼합되지 않습니다. 메모리가 닫히는 후 기본 값에 다시 입력하거나 채우지 마십시오. 현재 페이지 트리거 리필에 메모리 설정에서 네이터 변경, 빈 또는 변경. 저자 추가 또는 수정 defaultValue 기존 개인 양식 또는 인증 문서를 잘못하지 않습니다. 기본 값은 UI 사용에서만 사용할 수 있으며 인증 서비스는 사용자가 확인한 사용자에 의해 양식을 제출합니다.
