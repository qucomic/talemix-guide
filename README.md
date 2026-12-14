# TaleMix

TaleMix is a rule-driven app for novels, manga, video, and audio. This repository contains its international release pages, rule guide, and original demo sources.

- [Release homepage](site/index.html)
- [English rule guide](site/en/rules.html)
- [简体中文规则手册](site/zh/rules.html)
- [Combined example bundle](site/examples/all.json)

The language menu is available on every homepage and guide. It includes English, Simplified Chinese, Traditional Chinese, Japanese, Korean, Latin American Spanish, Brazilian Portuguese, Indonesian, Hindi, Vietnamese, Thai, French, Russian, Filipino, Malay, and Arabic. Arabic pages use RTL layout and keep code samples LTR.

## Preview and verify

From the repository root, run:

```sh
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8000 --directory site
```

Open [the local site](http://127.0.0.1:8000/). The sample files generated with the default base URL are for the local server. To use them from a phone, serve the site over an address reachable by that phone and rebuild with the same address. A deployed HTTPS URL avoids mobile platform restrictions on local HTTP.

## Release maintenance

Set the verified Android or iOS download URL in [releases.json](releases.json). A platform whose value is `null` shows a pending status. Build with the final site URL, including any repository path, and deploy the contents of `site/` as static files:

```sh
python3 scripts/build.py --base-url https://example.org/talemix
python3 scripts/check.py
```

Update the translation files in [locales](locales/) before rebuilding. Each guide covers import, search and discovery, chapter and content extraction, selectors, scripts, pagination, media, authentication, backup hosts, short-drama recommendations, and troubleshooting. The documents start from a local translation draft with key terminology reviewed.

## Example rules

[Novel](site/examples/novel.json), [manga](site/examples/manga.json), [video](site/examples/video.json), and [audio](site/examples/audio.json) samples use fictional titles and self-contained demo fixtures. The demo search endpoint returns a fixed title for each rule. Import the JSON from TaleMix **Settings → Rule management**, then try search, discovery, and the sample chapter. The examples contain no credentials or third-party feeds.

To verify against a TaleMix client checkout whose mobile dependencies are already
resolved, run the optional compatibility check from this repository root:

```sh
dart --disable-dart-dev --packages=/path/to/client/apps/mobile/.dart_tool/package_config.json scripts/check_rules.dart site
```

It exercises import, discovery, search, chapters, and content extraction for
each example using the client’s rule engine and local fixture responses.
