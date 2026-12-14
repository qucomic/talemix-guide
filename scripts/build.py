#!/usr/bin/env python3
"""Generate multilingual repository documentation and demo rules."""
import argparse
from html import escape
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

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


def document(locale, title, body):
    markdown = f"# {title}\n\n{body.rstrip()}\n"
    return f'<div lang="ar" dir="rtl">\n\n{markdown}\n</div>\n' if locale == "ar" else markdown


def languages(prefix, filename):
    return " · ".join(f"[{name}]({prefix}{tag}/{filename})" for tag, name in LANGUAGES.items())


def sample_links(t, prefix):
    return " · ".join(
        f'[{t[key]}]({prefix}rule_example/{kind}.json)'
        for kind, key in [("all", "allExamples"), *((kind, kind) for kind in KINDS)]
    )


def home(locale, t, prefix, docs, releases):
    links = f'[{t["guide"]}]({docs}{locale}/rules.md) · [{t["examples"]}]({prefix}rule_example/all.json)'
    release_lines = "\n".join(
        f'- **{name}** — ' + (f'[{t["download"]}]({url})' if url else t["pending"])
        for name, url in releases.items()
    )
    return document(locale, "TaleMix", f"""{t['siteIntro']}

{links}

**{t['language']}** · {languages(docs, 'README.md')}

## {t['downloads']}

{t['installText']}

{release_lines}

## {t['gettingStarted']}

{t['gettingStartedText']}

## {t['authorTitle']}

{t['authorText']}

## {t['examples']}

{t['exampleText']}

{sample_links(t, prefix)}

{t['exampleNote']}
""")


def guide(locale, t):
    entries = []
    for slug, (count, snippets) in SECTIONS.items():
        paragraphs = "\n\n".join(t[f"{slug}{i}"] for i in range(1, count + 1))
        if snippets:
            code = "\n".join(snippets)
            block = f'<pre dir="ltr"><code>{escape(code)}</code></pre>' if locale == "ar" else f"```text\n{code}\n```"
            paragraphs += f"\n\n{block}"
        entries.append(f"## {t[f'{slug}Title']}\n\n{paragraphs}")
    sections = "\n\n".join(entries)
    return document(locale, t["guide"], f"""[{t['home']}](README.md) · **{t['language']}** · {languages('../', 'rules.md')}

{t['manualIntro']}

{sections}

## {t['sampleTitle']}

{t['sampleIntro']}

{sample_links(t, '../../')}

{t['exampleNote']}
""")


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
        write_json(ROOT / "rule_example" / f"{kind}.json", rule)
        fixture_dir = ROOT / "fixtures" / kind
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
    write_json(ROOT / "rule_example" / "all.json", rules)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:8000", help="Base URL serving the demo fixtures")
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
        docs = ROOT / "docs" / locale
        write(docs / "README.md", home(locale, messages, "../../", "../", releases))
        write(docs / "rules.md", guide(locale, messages))
        if locale == "en":
            root_home = home(locale, messages, "", "docs/", releases)
            write(ROOT / "README.md", root_home + "\n[Maintainer notes](MAINTAINING.md)\n")
    build_examples(base)


if __name__ == "__main__":
    main()
