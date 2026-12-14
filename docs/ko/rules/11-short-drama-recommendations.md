# 숏드라마 추천

짧은 놀이 권고는 이동할 수 있는 영상 규칙에 적용합니다. `contentType: "video"`를 놓고 `enableDiscover: true` (과태 가치)를 유지합니다. 짧은 놀이 권고가 근원에 의해 제공된 경우에, `discoverUrl`는 omitted와 `enableSearch` 닫힐 수 있습니다.

## 등록 및 해석

- `recommendUrl`는 첫번째 권고입니다. 정상적인 URL의 페이지 틈 템플렛, 요구의 목표 및 주소 규칙 `@js:`를 지원하십시오. 목표는 `method`, `headers` 및 `body`를 지정할 수 있습니다.
- 만 `recommendUrl` 계속 사용 `discover*` 추출 작품에 대 한, `discoverNextUrl` 다음 일괄 처리에 대 한, 그리고 `chapter*`, `content*` 취득 감독 및 재생 소스. 기본 카탈로그 포털 구성 되지 않습니다. `recommendUrl` .
- 동시에, `recommendFeed`, 짧은 놀이는 독립적 인지도의 사용을 권장합니다.

| `recommendFeed` 필드 | 제품정보 |
| --- | --- |
| `list` | 전체 권장 응답과 관련된 추출물 목록을 작성하는 것이 필요합니다. |
| `title` | 인터페이스 필드 이름은 selector에 의해 결정됩니다. |
| `id` | 작업을 안정화합니다. `url` . 두 가지는 적어도 하나 형성됩니다. |
| `url` | 작업 또는 카탈로그의 세부 API. 전체 컬렉션은 `chapter*`과 함께 필요에 따라 액세스 할 수 있습니다. |
| `poster` | 주소, 주소 배열 또는 그림 자원 개체를 지원하는 덮개를 선택하십시오. |
| `media` | 직접 재생할 수있는 짧은 비디오 또는 미리보기. 여러 값은 동일한 비디오의 후보자입니다 [비디오 리소스](01-fields.md#video-resources)。 |
| `episodes` | 선택된 놀이의 전체 카탈로그 `list` , `title` , `id` , `url` , `media` 지도. |
| `mediaRole` | 외부 층 `media`는 이미 완전한 단 하나 영상일 때 `full`로 놓일 수 있습니다. 상세한 주소 및 지시 규칙이 제공된 경우에 조차, 외부 층 자원은 직접 재생됩니다. |
| `nextRequest` | 현재 응답을 수신하고 다음 요청을 생성하는 옵션 확장 규칙. |

세 가지 주소는 다른 단계에 해당합니다. 작업 `url`는 카탈로그 `chapter*`, 재생 정보 `content*`에 대한 단일 수집 `url` 및 `media`은 플레이어에서 직접 사용할 수 있습니다. 상대 주소는 해당 요청에 응답하는 현재 주소에 근거합니다.

## 단일 비디오 및 커서

다음은 전체 설명 규칙입니다. 인터페이스 주소와 선택자는 실제 소스로 대체해야합니다.

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

IDs 및 재생 주소를 안정화하는 짧은 비디오 만 `url` omitted 할 수 있습니다. 자세한 페이지에 전체 비디오를 추가 할 수 있습니다. `url` 지도 및 설정 `"mediaRole": "full"`, 페이지는 전체 비디오를 재생하는 것을 계속.

## 공용영역의 전체 세트

`episodes.list` 전체 플레이 목록은 현재 작업에 상대적입니다. 다른 `episodes` 필드는 단일 세트와 상대를 추출하고 있습니다. 적어도 `media` 또는 `url` 세트 당 직접 재생됩니다 `media`. 단일 세트에서만 `url`, 최고 층 `contentItems` 구성 및 구성 된 `contentUrl` 요청을 변환해야합니다. 안정적인 모노셋 `id`는 재생 변경 후 복원 할 수있는 동일한 세트를 허용하는 것이 좋습니다.

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

## 세부사항 페이지 반환 몸 또는 가득 차있는 세트

권장 응답은 단지 미리보기 또는 게임의 일부가 포함 된 경우, 전체 카탈로그는 기존 `chapter*` 필드 플러스 작업 `url`로 얻고 있습니다. 다음 가정은 세부 사항 API은 `videos`과 활성 항목을 반환한다는 것입니다, 각 메시지의 단일 세트에 포인트 API .

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

`chapterUrl` 작업을 요청할 수있는 공간을 떠날 때 `url` . 디렉토리 API 는 `chapterUrl` 를 사용하여 변환해야합니다. 미리보기가 없을 때 클라이언트는 디렉토리를 취하고 첫 번째 세트를 재생합니다. 미리보기를 구성 할 때 디렉토리는 독립적으로로드 및 재개발 될 수 있으며 미리보기 및 실제 조각 진행이 별도로 기록됩니다. 디렉토리는 하나의 활성 조각이있는 경우 "watch 전체 복사"를 보여줍니다. "watch 전체 재생"는 두 가지 소스가 제공되지 않고 두 개의 소스 만 사용되지 않습니다.

<a name="recommendation-pagination"></a>
## Reconsideration와 검증

- `recommendFeed.nextRequest` 단지 첫번째 배치는 당신이 공간을 떠나는 때 요구됩니다. 그것은 주소의 다음 가득 차있는 세트를 추출할 수 있고 또한 `@js:` 읽기 현재 응답 `result` _Other Organiser URLor에 의해 요구된 `null` 읽을 수 있습니다. 동일한 근원은 첫번째 요구를 새롭게 하고 연장 윤곽은 덮을 수 있습니다. HTTP 방법 및 요구의 몸은 갱신의 규칙에 의해 지정됩니다.
- 빈 배치 또는 전체 배치가 복제 될 때, 당신은 새로운 요청을 가지고만큼 커서를 따라 계속할 수 있습니다. 최대 3 개의 배치가 시간에로드되고 반복 된 요청이 갱신됩니다. 각 시간은 인터페이스가 임의의 콘텐츠를 반환합니다. 예를 들어 커서 또는 페이지가 인터페이스에 의해 지원되는 매개 변수에서 요청을 구별하는 데 필요한 것입니다.
- 작업 ID, playbook ID 및 실제 응답에 대한 링크의 안정성을 검증합니다. 먼저 빈 배치를 확인하고 커서를 반복하고, 항목의 전체 조각과 수요에 디렉토리. 오프라인 검증은 규칙 구조를 검증합니다.
