# TaleMix

TaleMix에서 소설과 만화를 읽고, 동영상을 보고, 오디오를 들을 수 있습니다. 규칙을 가져와 콘텐츠 소스를 추가하세요.

[규칙 안내서](../ko/rules/README.md) · [규칙 예제](../../rule_example/all.json)

**언어** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## 다운로드 및 설치

기기에 대한 사용 가능한 릴리스를 선택하십시오. 규칙을 가져 오거나 콘텐츠 소스를 추가하기 위해 구독하십시오.

- **Android** — 다운로드 링크 준비 중
- **iOS** — 다운로드 링크 준비 중

### Runtime 요구

- Android 7.0 이상 (API 24). 상점 밖에 APK을 설치하면 파일을 열 수있는 응용 프로그램에 설치 권한을 부여해야합니다.
- iOS 13.0 또는 나중에 구성 된 배포 대상입니다. 배포 링크를 사용할 때 릴리스에 사용할 수 있습니다.

## 스크린샷

| 홈 | 검색 | 숏드라마 |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="홈"> | <img src="../../screenshots/search.png" width="200" alt="검색"> | <img src="../../screenshots/shorts.png" width="200" alt="숏드라마"> |

| 기록 | 카테고리 | 소설 읽기 |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="기록"> | <img src="../../screenshots/classify.png" width="200" alt="카테고리"> | <img src="../../screenshots/read.png" width="200" alt="소설 읽기"> |

| 만화 읽기 | 동영상 재생 | 내 다운로드 |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="만화 읽기"> | <img src="../../screenshots/play.png" width="200" alt="동영상 재생"> | <img src="../../screenshots/download.png" width="200" alt="내 다운로드"> |

## 프로젝트 기능

- 소설과 만화를 읽고, 비디오와 짧은 드라마를 시청하고, 음악이나 오디오북을 듣고.
- 규칙을 통해 검색 및 검색 내용. 규칙은 세부 사항, 챕터 목록 및 내용으로 나눌 수 있습니다.
- JSON에서 선별, 요청, 질 및 JavaScript 처리를 구성하십시오.
- 파일 가져 오기 또는 규칙 수집에 가입하십시오. 규칙 저자는 독립적으로 컬렉션을 유지할 수 있습니다.
- 즐겨 찾기, 역사, 오프라인 다운로드를 지원하며 16개의 인터페이스 언어를 사용합니다.

## 시작하기

발견 탭에서 활성화된 소스를 둘러보거나 검색 탭에서 작품을 찾으세요. 설정에서 언어를 바꾸고 규칙과 구독을 관리할 수 있습니다.

## 규칙 저자에 대한 독립적 인 출판

규칙 저자는 자신의 소스, 범주, 검색 행동, 이름, 아이콘, 구독 및 옵션 프로모션을 유지할 수 있습니다. 구독을 공유 URL 직접 또는 QR 코드로. TaleMix 규칙을 실행하고 결과를 표시.

### 회사연혁

1. 규칙을 작성하고 테스트하십시오. JSON를 공개적으로 도달 할 수있는 HTTPS 주소로 출판하십시오.
2. 저자 홍보를 추가하려면 `adUrl`를 별도의 HTTPS URL로 설정하여 광고 JSON 개체를 반환합니다.
3. TaleMix 에서는, 그것의 규칙을 수입하기 위하여 구독 URL를 추가하십시오.
4. 규칙을 변경 한 후, 새로운 구성을 fetch하기 위해 TaleMix의 구독을 새로 고침하십시오.
5. ad data를 독립적으로 유지하십시오. 클라이언트는 광고 데이터를 다시 태깅 할 때 변경 사항을 선택합니다.

> 구독 및 광고 URLs는 별도입니다. 이미지 URL 자체보다 `adUrl`에 대한 JSON 엔드 포인트를 사용하십시오.

### 저자 광고 필드

| (주)태영 | 제품 설명 |
| --- | --- |
| `version` | 필수 정수, 현재 `1` . |
| `ads` | 필수 배열. 빈 배열은 저자 광고가 없다는 것을 의미합니다. |
| `id` | Required nonempty 식별자, 응답 내에서 고유. |
| `placement` | 필수. 사용 `category_masonry`, `detail_card`, `reader_chapter_end`, 또는 `video_preroll`. |
| `imageUrl` / `targetUrl` | 이미지 광고 사용 절대 HTTPS URLs . |
| `videoUrl` | 사전 롤에 필요한. HTTPS MP4 링크를 사용하십시오. 대부분의 15 초 동안 클립 플레이는 5 초 후에 건너 뛸 수 있으며 재생이 시작되지 않은 경우 10 초 후에 시간이 지남에 따라 시간이 지남에 따라 건너 뛸 수 있습니다. |
| `posterUrl` | 선택적 절대 HTTPS 이미지는 사전 롤로드 동안 표시됩니다. |
| `title` | 세부 사항 및 장 엔드 광고에 필요한, 사전 롤에 대한 옵션, 범주 타일에 사용되지. |
| `description` / `buttonText` | 세부사항과 장 최후 광고를 위한 선택적인 원본. |
| `openMode` | 선택 사항입니다. `in_app`는 TaleMix에서 열리고, `external`은 시스템에 손을 잡고 있습니다. 기본값은 `in_app`입니다. |

권장 이미지 비율은 5 : 7 카테고리 및 1:1 세부 사항 및 장 엔드 광고입니다. 다른 비율은 중심 충돌입니다. 각 배치는 최대 5 유효 항목을 읽습니다. 포함 된 광고 JSON는 형식을 설명하기 위해 예를 들어 URLs을 사용합니다.

## 규칙 예제

번들 또는 개별 JSON 파일을 다운로드하고 규칙 관리에서 가져 오기. 이 예제는 고정 검색 결과와 원본 데모 콘텐츠를 사용하므로 계정없이 전체 흐름을 검사 할 수 있습니다.

[모든 4개의 예](../../rule_example/all.json) · [소설](../../rule_example/novel.json) · [만화](../../rule_example/manga.json) · [동영상](../../rule_example/video.json) · [오디오](../../rule_example/audio.json) · [저자 광고 필드 JSON](../../rule_example/rule_ads.json)

번들 된 규칙은 로컬 데모 서버를 대상으로합니다. 이 사이트를 호스팅 할 때, 빌드 시간에 공개 기본 URL을 설정하여 호스팅 된 고정물에 대한 가져 오기 파일을 생성하십시오.

## 규칙 개발

전체 매뉴얼 및 그 장 인덱스로 시작하십시오. 주제에는 필드, 요청, 선택자, JavaScript, pagination, 이미지, 인증, 백업 호스트 및 짧은 데라마 권장 사항이 포함됩니다. 다운로드 가능한 샘플을 사용하여 가져 오기 형식을 배우십시오.

[규칙 안내서](../ko/rules/README.md)

- [규칙 필드 참조](../ko/rules/01-fields.md)
- [주소와 요청](../ko/rules/02-address-and-request.md)
- [선택자와 값 추출](../ko/rules/03-selectors-and-values.md)
- [JavaScript](../ko/rules/04-javascript.md)
- [페이지 나누기와 세션](../ko/rules/05-pagination-and-session.md)
- [이미지 요청과 변환](../ko/rules/06-images-and-transforms.md)
- [전체 규칙 예제](../ko/rules/07-examples.md)
- [문제 해결](../ko/rules/08-troubleshooting.md)
- [규칙 인증 v1](../ko/rules/09-authentication.md)
- [예비 호스트 (backupHosts)](../ko/rules/10-backup-hosts.md)
- [숏드라마 추천](../ko/rules/11-short-drama-recommendations.md)

## AI 에이전트와 규칙 작성

에이전트는 JSON 규칙을 초안하고 확인하기 위해 저장소의 규칙 쓰기 기술을 읽을 수 있습니다. 대리인이 기술을 자동적으로 발견하지 않는 경우에, 기술 파일을 명시적으로 읽는 것을 요구하십시오.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### 예제 프롬프트

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

정규적인 JSON 규칙 목표에 있는 validator를 실행하고, 그 후에 TaleMix 안쪽에 실제적인 결과를 확인합니다.

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## 사용법 문

TaleMix는 규칙을 실행하고 그들의 소스에서 콘텐츠를 재생합니다. 데모 규칙 및 저자 광고는 형식을 설명합니다. 규칙 저자는 소스, 프로모션 및 구성에 대한 책임이 있습니다.

## 제품 설명

문제를 보고할 때, 앱 버전, 플랫폼, 장치 모델 및 단계가 포함되어 있습니다. 규칙 문제의 경우, 실패 단계 및 제거된 모든 자격으로 최소 규칙을 포함합니다.

## 이 저장소에 관하여

이 저장소에는 TaleMix 릴리스 링크, 스크린 샷, 규칙 문서 및 예가 포함되어 있습니다. 응용 코드는 별도로 유지됩니다.
