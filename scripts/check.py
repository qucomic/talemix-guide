#!/usr/bin/env python3
"""Verify localized Markdown navigation and import bundles."""
import json
import re
from urllib.parse import urlsplit

from build import KINDS, LANGUAGES, ROOT

def fenced_blocks(text):
    return re.findall(r"^(```[^\n]*\n.*?^```)[ \t]*$", text, re.M | re.S)


def prose(text):
    return re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", "", text, flags=re.M | re.S)


def content_line_count(text):
    wrappers = {'<div lang="ar" dir="rtl">', '<div dir="ltr">', '</div>'}
    return sum(bool(line.strip()) and line.strip() not in wrappers for line in text.splitlines())


def check_links(path, text):
    for link in re.findall(r"\]\(([^ )]+)\)", text):
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        target = (path.parent / url.path) if url.path else path
        assert target.is_file(), (path, link)
        if url.fragment:
            assert f'<a name="{url.fragment}"></a>' in target.read_text(encoding="utf-8"), (path, link)


manual_root = ROOT / "docs" / "zh" / "rules"
chapter_names = {path.name for path in manual_root.glob("*.md")}
assert len(chapter_names) == 12
numbered_chapters = chapter_names - {"README.md"}
source_text = {name: (manual_root / name).read_text(encoding="utf-8") for name in chapter_names}
for locale in LANGUAGES:
    directory = ROOT / "docs" / locale
    home = directory / "README.md"
    text = home.read_text(encoding="utf-8")
    assert "(../" + locale + "/rules/README.md)" in text
    assert all(f"../{tag}/README.md" in text for tag in LANGUAGES)
    manual_index = (directory / "rules" / "README.md").read_text(encoding="utf-8")
    assert all(f"../../{tag}/rules/README.md" in manual_index for tag in LANGUAGES)
    assert all(f"]({name}" in manual_index for name in numbered_chapters)
    check_links(home, text)
    supplement = (ROOT / "locales" / "readme" / locale / "content.md").read_text(encoding="utf-8")
    headings = re.findall(r"^#{2,3} .+$", supplement, re.M)
    assert len(headings) == 11 and all(heading in text.splitlines() for heading in headings), locale
    assert "rule_example/rule_ads.json)" in text and "writing-talemix-rules/SKILL.md)" in text, locale
    assert all(f"/rules/{name})" in text for name in numbered_chapters), locale
    if locale == "ar":
        assert text.startswith('<div lang="ar" dir="rtl">')
        assert text.count('<div dir="ltr">') == len(fenced_blocks(text))
    assert {p.name for p in (directory / "rules").glob("*.md")} == chapter_names
    for name, reference in source_text.items():
        chapter = directory / "rules" / name
        localized = chapter.read_text(encoding="utf-8")
        assert fenced_blocks(localized) == fenced_blocks(reference), (locale, name, "code blocks")
        baseline_prose, localized_prose = prose(reference), prose(localized)
        assert content_line_count(localized_prose) == content_line_count(baseline_prose), (locale, name, "prose lines")
        assert re.findall(r"^(#+) ", baseline_prose, re.M) == re.findall(r"^(#+) ", localized_prose, re.M), (locale, name, "headings")
        assert sorted(re.findall(r"(?<!`)`([^`\n]+)`(?!`)", baseline_prose)) == sorted(re.findall(r"(?<!`)`([^`\n]+)`(?!`)", localized_prose)), (locale, name, "inline code")
        assert len(re.findall(r"^\|", baseline_prose, re.M)) == len(re.findall(r"^\|", localized_prose, re.M)), (locale, name, "table rows")
        if locale == "ar":
            assert localized.startswith('<div lang="ar" dir="rtl">')
            assert localized.count('<div dir="ltr">') == len(fenced_blocks(localized))
        check_links(chapter, localized_prose)

expected_screenshots = {
    "home.png", "search.png", "shorts.png", "history.png", "classify.png",
    "read.png", "comic_read.png", "play.png", "download.png",
}
for readme in [ROOT / "README.md", *(ROOT / "docs" / locale / "README.md" for locale in LANGUAGES)]:
    text = readme.read_text(encoding="utf-8")
    check_links(readme, text)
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
block_count = sum(len(fenced_blocks(text)) for text in source_text.values())
print(f"Verified {len(LANGUAGES)} languages, {len(chapter_names)} manual files and {block_count} matching code blocks per language, and {len(rules)} example rules.")
