# Maintaining this repository

Edit the translation catalogs in [locales](locales/) and run `python3 scripts/build.py` to regenerate the README files and manual links. The catalogs were drafted using local translation models and key terminology was reviewed.

Set verified Android and iOS release links in [releases.json](releases.json). Leave the value as `null` until the corresponding download is available, then regenerate the README files.

## Example rules

Maintain the public import bundle in [rule_example/all.json](rule_example/all.json). Add real source rules and verify they can be imported in TaleMix. Run `python3 scripts/check.py` to check the bundle format and documentation links.

## Screenshots

The nine preview images are copied from the Chinese Ikan repository. Replace the PNG files in [screenshots](screenshots/) using the same filenames to update every translated README.


## Rule manual

Each language has a standalone manual under `docs/<locale>/rules/` with the same entry point and eleven chapter filenames as the Chinese Ikan reference. The Simplified Chinese manual mirrors the source snapshot, and the other languages are checked in as translations. The site build does not overwrite the chapters. When editing them, keep fenced code blocks, inline identifiers, and internal links in sync. Arabic Markdown wraps prose in RTL containers and each fenced example in an LTR container.
