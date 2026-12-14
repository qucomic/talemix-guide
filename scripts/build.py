#!/usr/bin/env python3
"""Build the TaleMix release site, localized guide, and demo rules."""
import argparse
from html import escape
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
LANGUAGES = {
    "en": "English", "zh": "简体中文", "zh-Hant": "繁體中文",
    "ja": "日本語", "ko": "한국어", "es-419": "Español (Latinoamérica)",
    "pt-BR": "Português (Brasil)", "id": "Bahasa Indonesia", "hi-IN": "हिन्दी",
    "vi": "Tiếng Việt", "th": "ไทย", "fr": "Français", "ru": "Русский",
    "fil": "Filipino", "ms": "Bahasa Melayu", "ar": "العربية",
}
SECTIONS = {
    "start": (2, ()),
    "fields": (3, ("id · name · host · contentType", "searchList → searchName + searchResult", "discoverList → discoverName + discoverResult", "chapterList → chapterName + chapterResult", "contentItems")),
    "request": (2, ('"searchUrl": "/search?q=$keyword&page=$page"', 'category::all::/catalog')),
    "selectors": (2, (".item", ".title@text", "a@href", "img@src", "$.items[*]")),
    "javascript": (2, ("loadJs", ".title@text@js:String(result).trim()")),
    "pagination": (2, ("searchNextUrl · discoverNextUrl", "chapterNextUrl · contentNextUrl")),
    "media": (3, ('"contentType": "novel" | "manga" | "video" | "audio"', '"itemOpenMode": "directContent"', '{ "url": "/page.png", "headers": {} }')),
    "auth": (2, ("auth.version", "auth.entries", "auth.inject")),
    "backup": (1, ("backupHosts",)),
    "drama": (1, ("recommendUrl", "recommendFeed")),
    "troubleshooting": (3, ()),
}
KINDS = {"novel": "The Lantern", "manga": "Paper Moon", "video": "Color Bars", "audio": "Studio Tone"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(contents, encoding="utf-8")


def write_json(path, data):
    write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def validate_url(value):
    parsed = urlsplit(value)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError(f"Expected a public base or download URL: {value}")
    return value.rstrip("/")


def page(locale, t, content, prefix, page_type):
    direction = "rtl" if locale == "ar" else "ltr"
    path = "rules.html" if page_type == "guide" else "index.html"
    choices = "".join(
        f'<a href="{prefix}{tag}/{path}" lang="{tag}" dir="auto"'
        + (' aria-current="true"' if tag == locale else "")
        + f'>{escape(name)}</a>'
        for tag, name in LANGUAGES.items()
    )
    title = f'TaleMix · {t["guide"]}' if page_type == "guide" else "TaleMix"
    home_link = f"{prefix}{locale}/index.html"
    guide_link = f"{prefix}{locale}/rules.html"
    return f"""<!doctype html>
<html lang="{locale}" dir="{direction}">
<head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="{prefix}style.css"></head>
<body>
<header class="top"><div class="shell toolbar">
<a href="{home_link}" class="brand"><bdi>TaleMix</bdi></a>
<nav aria-label="{t['home']}"><a href="{home_link}">{t['home']}</a><a href="{guide_link}">{t['guide']}</a></nav>
<details class="languages"><summary>{t['language']} · <bdi>{LANGUAGES[locale]}</bdi></summary><nav aria-label="{t['language']}">{choices}</nav></details>
</div></header>
{content}
<footer class="shell"><bdi>TaleMix</bdi> <span>·</span> <a href="{guide_link}">{t['guide']}</a></footer>
</body></html>
"""


def sample_links(t, prefix):
    return "".join(f'<a class="sample" href="{prefix}examples/{kind}.json" download>{t[key]}</a>'
                   for kind, key in [("all", "allExamples"), *((kind, kind) for kind in KINDS)])


def home(locale, t, prefix, releases):
    release_links = "".join(
        f'<div class="release"><strong><bdi>{name}</bdi></strong> '
        + (f'<a href="{escape(url)}">{t["download"]}</a>' if url else f'<span>{t["pending"]}</span>')
        + '</div>'
        for name, url in releases.items()
    )
    return f"""<main class="shell">
<section class="hero"><h1><bdi>TaleMix</bdi></h1><p>{t['siteIntro']}</p>
<div class="actions"><a class="button primary" href="#downloads">{t['downloads']}</a>
<a class="button" href="{prefix}{locale}/rules.html">{t['guide']}</a></div></section>
<div class="cards">
<section id="downloads" class="card"><h2>{t['installTitle']}</h2><p>{t['installText']}</p>{release_links}</section>
<section class="card"><h2>{t['gettingStarted']}</h2><p>{t['gettingStartedText']}</p>
<h2>{t['authorTitle']}</h2><p>{t['authorText']}</p></section>
</div>
<section id="examples" class="card"><h2>{t['examples']}</h2><p>{t['exampleText']}</p>
<div class="samples">{sample_links(t, prefix)}</div><p class="note">{t['exampleNote']}</p></section>
</main>"""


def guide(t, prefix):
    entries = []
    links = []
    for slug, (count, snippets) in SECTIONS.items():
        key = "startTitle" if slug == "start" else f"{slug}Title"
        links.append(f'<a href="#{slug}">{t[key]}</a>')
        paragraphs = "".join(f"<p>{t[f'{slug}{i}']}</p>" for i in range(1, count + 1))
        example = (f"<figure><figcaption>{t['codeCaption']}</figcaption>"
                   + '<pre dir="ltr"><code>' + escape("\n".join(snippets)) + '</code></pre></figure>') if snippets else ""
        entries.append(f'<section id="{slug}"><h2>{t[key]}</h2>{paragraphs}{example}</section>')
    links.append(f'<a href="#examples">{t["sampleTitle"]}</a>')
    return f"""<main class="shell guide">
<aside><nav aria-label="{t['contents']}"><strong>{t['contents']}</strong>{"".join(links)}</nav></aside>
<article><h1>{t['guide']}</h1><p class="intro">{t['manualIntro']}</p>
{"".join(entries)}
<section id="examples"><h2>{t['sampleTitle']}</h2><p>{t['sampleIntro']}</p>
<div class="samples">{sample_links(t, prefix)}</div><p>{t['exampleNote']}</p></section>
</article></main>"""


def build_examples(base):
    rules = []
    for kind, title in KINDS.items():
        fixture = f"{base}/fixtures/{kind}"
        rule = {
            "id": f"talemix-guide-{kind}", "name": f"TaleMix Demo · {title}",
            "author": "TaleMix", "host": base, "contentType": kind,
            "enabled": True, "enableSearch": True,
            "searchUrl": f"{fixture}/catalog.html?q=$keyword",
            "searchList": ".entry", "searchName": "a@text", "searchResult": "a@href",
            "enableDiscover": True,
            "discoverUrl": f"Demo::All::{fixture}/catalog.html",
            "discoverList": ".entry", "discoverName": "a@text", "discoverResult": "a@href",
            "chapterList": ".chapter", "chapterName": "a@text", "chapterResult": "a@href",
            "contentItems": {
                "novel": "article@text", "manga": "article img@src",
                "video": "video@src", "audio": "audio@src",
            }[kind],
        }
        rules.append(rule)
        write_json(SITE / "examples" / f"{kind}.json", rule)
        fixture_dir = SITE / "fixtures" / kind
        html_prefix = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title></head><body>'
        write(fixture_dir / "catalog.html", html_prefix + f'<main class="entry"><a href="{escape(fixture)}/detail.html">{title}</a></main></body></html>\n')
        write(fixture_dir / "detail.html", html_prefix + f'<main class="chapter"><a href="{escape(fixture)}/chapter.html">Part 1</a></main></body></html>\n')
        content = {
            "novel": "<article>A lantern waited on the empty station platform. At sunrise, its keeper returned with a letter.</article>",
            "manga": f'<article><img src="{escape(base)}/fixtures/media/paper-moon.png" alt="Paper Moon demo page"></article>',
            "video": f'<video src="{escape(base)}/fixtures/media/color-bars.mp4" controls></video>',
            "audio": f'<audio src="{escape(base)}/fixtures/media/studio-tone.wav" controls></audio>',
        }[kind]
        write(fixture_dir / "chapter.html", html_prefix + content + "</body></html>\n")
    write_json(SITE / "examples" / "all.json", rules)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:8000", help="Public URL of the site root used by demo rules")
    args = parser.parse_args()
    base = validate_url(args.base_url)
    releases = read_json(ROOT / "releases.json")
    if set(releases) != {'Android', 'iOS'}:
        raise ValueError('Expected Android and iOS entries in releases.json')
    for url in releases.values():
        if url:
            validate_url(url)
    expected = set(read_json(ROOT / "locales/en.json"))
    for locale in LANGUAGES:
        messages = read_json(ROOT / f"locales/{locale}.json")
        if set(messages) != expected or any(not isinstance(v, str) or not v.strip() for v in messages.values()):
            raise ValueError(f"Invalid catalog: {locale}")
        t = {key: escape(value) for key, value in messages.items()}
        write(SITE / locale / "index.html", page(locale, t, home(locale, t, "../", releases), "../", "home"))
        write(SITE / locale / "rules.html", page(locale, t, guide(t, "../"), "../", "guide"))
        if locale == "en":
            write(SITE / "index.html", page(locale, t, home(locale, t, "", releases), "", "home"))
    build_examples(base)


if __name__ == "__main__":
    main()
