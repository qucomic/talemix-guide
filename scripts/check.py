#!/usr/bin/env python3
"""Check generated locale pages, internal links, fixtures, and rule bundles."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json

from build import KINDS, LANGUAGES, SITE


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.lang = None
        self.direction = None
        self.links = []
        self.ids = set()
        self.code_dirs = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang, self.direction = attrs.get("lang"), attrs.get("dir")
        if tag == "pre":
            self.code_dirs.append(attrs.get("dir"))
        if "id" in attrs:
            assert attrs["id"] not in self.ids, attrs["id"]
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])


pages = {path: Page(path.read_text(encoding="utf-8")) for path in SITE.rglob("*.html")}
for lang in LANGUAGES:
    for name in ("index.html", "rules.html"):
        page = pages[SITE / lang / name]
        assert page.lang == lang and page.direction == ("rtl" if lang == "ar" else "ltr")
        assert not page.code_dirs or set(page.code_dirs) == {"ltr"}
        for other in LANGUAGES:
            assert f"../{other}/{name}" in page.links, (lang, name, other)
for path, page in pages.items():
    for link in page.links:
        uri = urlsplit(link)
        if uri.scheme or uri.netloc:
            continue
        dest = (path.parent / uri.path).resolve() if uri.path else path
        assert dest.is_file(), (path.relative_to(SITE), link)
        if uri.fragment:
            assert dest in pages and uri.fragment in pages[dest].ids, (path, link)
rules = json.loads((SITE / "examples/all.json").read_text())
assert len({rule["id"] for rule in rules}) == 4
assert {rule["contentType"] for rule in rules} == set(KINDS)
for rule in rules:
    assert rule == json.loads((SITE / f'examples/{rule["contentType"]}.json').read_text())
print(f"Verified {len(LANGUAGES)} locales, {len(pages)} HTML files and {len(rules)} example rules.")
