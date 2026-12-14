# Maintaining this repository

Edit the translation catalogs in [locales](locales/) and run `python3 scripts/build.py` to regenerate the README files, manual links, and sample JSON. The catalogs were drafted using local translation models and key terminology was reviewed.

Set verified Android and iOS release links in [releases.json](releases.json). Leave the value as `null` until the corresponding download is available, then regenerate the README files.

## Preview the sample rules

```sh
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8000
```

The default sample rules point to the fixture server on localhost. For a phone or public release, serve the fixture directory from a reachable HTTPS base and regenerate with `python3 scripts/build.py --base-url https://example.org/talemix`. The public URL must expose the resources at its `fixtures/` subpath. Publishing the Markdown and JSON to GitHub and hosting the fixtures are separate operations.

To run the optional compatibility check using the client’s actual rule engine:

```sh
dart --disable-dart-dev --packages=/path/to/client/apps/mobile/.dart_tool/package_config.json scripts/check_rules.dart .
```

## Screenshots

The nine preview images are copied from the Chinese Ikan repository. Replace the PNG files in [screenshots](screenshots/) using the same filenames to update every translated README.


## Rule manual

Each language has a standalone manual under `docs/<locale>/rules/` with the same entry point and eleven chapter filenames as the Chinese Ikan reference. The Simplified Chinese manual mirrors the source snapshot, and the other languages are checked in as translations. The site build does not overwrite the chapters. When editing them, keep fenced code blocks, inline identifiers, and internal links in sync. Arabic Markdown wraps prose in RTL containers and each fenced example in an LTR container.
