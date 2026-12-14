### Runtime requirements

- Android 7.0 or later (API 24). Installing an APK outside a store may require granting installation permission to the app that opens the file.
- iOS 13.0 or later is the configured deployment target. Use the distribution link listed for the release when one is available.

## Project features

- Read novels and manga, watch video and short dramas, and listen to music or audiobooks.
- Discover and search content through rules. Rules can parse details, chapter lists, and content.
- Configure selectors, requests, pagination, and JavaScript processing in JSON.
- Import a file or subscribe to a rule collection. Rule authors can maintain their collections independently.
- Use favorites, history, offline downloads where supported, and 16 interface languages.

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

## Rule development

Start with the complete manual and its chapter index. Topics include fields, requests, selectors, JavaScript, pagination, images, authentication, backup hosts, and short-drama recommendations. Use the downloadable samples to learn the import format.

## Writing rules with an AI agent

An agent can read the repository’s rule-writing skill to draft and check JSON rules. If the agent does not discover skills automatically, ask it to read the skill file explicitly.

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
