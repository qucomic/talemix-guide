#!/usr/bin/env python3
"""Verify localized Markdown navigation and import bundles."""
import json
import re
from urllib.parse import urlsplit

from build import KINDS, LANGUAGES, ROOT

for locale in LANGUAGES:
    for name in ("README.md", "rules.md"):
        path = ROOT / "docs" / locale / name
        text = path.read_text(encoding="utf-8")
        for tag in LANGUAGES:
            assert f"../{tag}/{name}" in text, (locale, name, tag)
        if locale == "ar":
            assert text.startswith('<div lang="ar" dir="rtl">')
            if name == "rules.md":
                assert '<pre dir="ltr">' in text
        for link in re.findall(r"\]\(([^ )]+)\)", text):
            if not urlsplit(link).scheme:
                assert (path.parent / link).is_file(), link

expected_screenshots = {
    "home.png", "search.png", "shorts.png", "history.png", "classify.png",
    "read.png", "comic_read.png", "play.png", "download.png",
}
for readme in [ROOT / "README.md", *(ROOT / "docs" / locale / "README.md" for locale in LANGUAGES)]:
    text = readme.read_text(encoding="utf-8")
    images = re.findall(r'<img src="([^"]+)"', text)
    assert len(images) == 9
    assert {link.rsplit("/", 1)[-1] for link in images} == expected_screenshots
    assert all((readme.parent / link).is_file() for link in images)


folder = ROOT / "rule_example"
rules = json.loads((folder / "all.json").read_text(encoding="utf-8"))
assert {rule["contentType"] for rule in rules} == set(KINDS) and len(rules) == len(KINDS)
for rule in rules:
    fixture = ROOT / "fixtures" / rule["contentType"]
    assert all((fixture / name).is_file() for name in ("catalog.html", "detail.html", "chapter.html"))
    assert rule == json.loads((folder / f'{rule["contentType"]}.json').read_text(encoding="utf-8"))
print(f"Verified {len(LANGUAGES)} localized README and guide pairs and {len(rules)} example rules.")
