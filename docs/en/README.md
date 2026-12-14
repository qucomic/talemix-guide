# TaleMix

Read novels and manga. Watch videos. Listen to audio. TaleMix brings these experiences together in one app with sources you can add through rules.

[Rule guide](../en/rules/README.md) · [Rule examples](../../rule_example/all.json)

**Language** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## Download and install

Choose an available release for your device. Import a rule or subscription to add content sources.

- **Android** — Download link pending
- **iOS** — Download link pending

### Runtime requirements

- Android 7.0 or later (API 24). Installing an APK outside a store may require granting installation permission to the app that opens the file.
- iOS 13.0 or later is the configured deployment target. Use the distribution link listed for the release when one is available.

## Screenshots

| Home | Search | Short dramas |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="Home"> | <img src="../../screenshots/search.png" width="200" alt="Search"> | <img src="../../screenshots/shorts.png" width="200" alt="Short dramas"> |

| History | Categories | Novel reader |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="History"> | <img src="../../screenshots/classify.png" width="200" alt="Categories"> | <img src="../../screenshots/read.png" width="200" alt="Novel reader"> |

| Manga reader | Video player | Downloads |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="Manga reader"> | <img src="../../screenshots/play.png" width="200" alt="Video player"> | <img src="../../screenshots/download.png" width="200" alt="Downloads"> |

## Project features

- Read novels and manga, watch video and short dramas, and listen to music or audiobooks.
- Discover and search content through rules. Rules can parse details, chapter lists, and content.
- Configure selectors, requests, pagination, and JavaScript processing in JSON.
- Import a file or subscribe to a rule collection. Rule authors can maintain their collections independently.
- Use favorites, history, offline downloads where supported, and 16 interface languages.

## Get started

Open Discover to browse enabled sources, or use Search to find a title. Open Settings to change the interface language or manage rules and subscriptions.

## Independent publishing for rule authors

Rule authors can maintain their own sources, categories, search behavior, names, icons, subscriptions, and optional promotions. Share a subscription URL directly or as a QR code. TaleMix runs the rules and displays the results.

### Publishing workflow

1. Write and test your rules. Publish their JSON to a publicly reachable HTTPS address.
2. To add an author promotion, set `adUrl` to a separate HTTPS URL that returns the ad JSON object.
3. In TaleMix, add the subscription URL to import its rules.
4. After changing the rules, refresh the subscription in TaleMix to fetch the new configuration.
5. Maintain ad data independently. The client picks up changes when it fetches the ad data again.

> The subscription and ad URLs are separate. Use a JSON endpoint for `adUrl`, rather than the image URL itself.

### Author ad fields

| Field | Description |
| --- | --- |
| `version` | Required integer, currently `1`. |
| `ads` | Required array. An empty array means there are no author ads. |
| `id` | Required nonempty identifier, unique within the response. |
| `placement` | Required. Use `category_masonry`, `detail_card`, `reader_chapter_end`, or `video_preroll`. |
| `imageUrl` / `targetUrl` | Image ads use absolute HTTPS URLs. |
| `videoUrl` | Required for pre-roll. Use an HTTPS MP4 link. Clips play for at most 15 seconds, can be skipped after 5 seconds, and time out after 10 seconds if playback has not started. |
| `posterUrl` | Optional absolute HTTPS image shown while the pre-roll loads. |
| `title` | Required for detail and chapter-end ads, optional for pre-roll, unused in category tiles. |
| `description` / `buttonText` | Optional text for detail and chapter-end ads. |
| `openMode` | Optional. `in_app` opens in TaleMix, while `external` hands off to the system. Defaults to `in_app`. |

Recommended image ratios are 5:7 for categories and 1:1 for details and chapter-end ads. Different ratios are center-cropped. Each placement reads up to five valid entries. The included ad JSON uses example URLs to demonstrate the format.

## Rule examples

Download the bundle or an individual JSON file and import it from Rule management. These examples use original demo content with a fixed search result, so you can inspect the full flow without an account.

[All four examples](../../rule_example/all.json) · [Novel](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Video](../../rule_example/video.json) · [Audio](../../rule_example/audio.json) · [Author ad fields JSON](../../rule_example/rule_ads.json)

The bundled rules target the local demo server. When hosting this site, set the public base URL at build time to generate import files that point to your hosted fixtures.

## Rule development

Start with the complete manual and its chapter index. Topics include fields, requests, selectors, JavaScript, pagination, images, authentication, backup hosts, and short-drama recommendations. Use the downloadable samples to learn the import format.

[Rule guide](../en/rules/README.md)

- [Rule field reference](../en/rules/01-fields.md)
- [Addresses and requests](../en/rules/02-address-and-request.md)
- [Selectors and values](../en/rules/03-selectors-and-values.md)
- [JavaScript](../en/rules/04-javascript.md)
- [Pagination and sessions](../en/rules/05-pagination-and-session.md)
- [Images and transforms](../en/rules/06-images-and-transforms.md)
- [Complete rule examples](../en/rules/07-examples.md)
- [Troubleshooting](../en/rules/08-troubleshooting.md)
- [Rule authentication v1](../en/rules/09-authentication.md)
- [Backup hosts (backupHosts)](../en/rules/10-backup-hosts.md)
- [Short-drama recommendations](../en/rules/11-short-drama-recommendations.md)

## Writing rules with an AI agent

An agent can read the repository’s rule-writing skill to draft and check JSON rules. If the agent does not discover skills automatically, ask it to read the skill file explicitly.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### Example prompt

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

Run the validator on an ordinary JSON rule object, then verify actual results inside TaleMix.

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## Usage statement

TaleMix runs rules and displays content retrieved from their sources. The demo rules and author ads illustrate the format. Rule authors are responsible for the sources, promotions, and configurations they publish.

## Feedback

When reporting a problem, include the app version, platform, device model, and steps to reproduce it. For a rule problem, include the failing stage and a minimal rule with any credentials removed.

## About this repository

This repository contains TaleMix release links, screenshots, rule documentation, and examples. Application code is maintained separately.
