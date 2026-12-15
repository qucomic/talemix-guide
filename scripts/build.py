#!/usr/bin/env python3
"""Generate multilingual repository documentation."""
import argparse
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

LANGUAGES = {
    "en": "English", "zh": "简体中文", "zh-Hant": "繁體中文",
    "ja": "日本語", "ko": "한국어", "es-419": "Español (Latinoamérica)",
    "pt-BR": "Português (Brasil)", "id": "Bahasa Indonesia", "hi-IN": "हिन्दी",
    "vi": "Tiếng Việt", "th": "ไทย", "fr": "Français", "ru": "Русский",
    "fil": "Filipino", "ms": "Bahasa Melayu", "ar": "العربية",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(contents, encoding="utf-8")


def validate_url(value):
    parsed = urlsplit(value)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError(f"Expected a public download URL: {value}")
    return value.rstrip("/")


def document(locale, title, body):
    markdown = f"# {title}\n\n{body.rstrip()}\n"
    return f'<div lang="ar" dir="rtl">\n\n{markdown}\n</div>\n' if locale == "ar" else markdown


def languages(prefix, filename):
    return " · ".join(f"[{name}]({prefix}{tag}/{filename})" for tag, name in LANGUAGES.items())


# Keep the source repository’s filenames so each preview is replaceable in place.
SCREENSHOT_LABELS = {
    "en": ("Screenshots", "Home", "Categories", "Novel reader", "Manga reader", "Video player"),
    "zh": ("项目截图", "首页", "分类", "小说阅读", "漫画阅读", "视频播放"),
    "zh-Hant": ("專案截圖", "首頁", "分類", "小說閱讀", "漫畫閱讀", "影片播放"),
    "ja": ("スクリーンショット", "ホーム", "カテゴリ", "小説ビューア", "マンガビューア", "動画再生"),
    "ko": ("스크린샷", "홈", "카테고리", "소설 읽기", "만화 읽기", "동영상 재생"),
    "es-419": ("Capturas de pantalla", "Inicio", "Categorías", "Lector de novelas", "Lector de manga", "Reproductor de video"),
    "pt-BR": ("Capturas de tela", "Início", "Categorias", "Leitor de romances", "Leitor de mangá", "Reprodutor de vídeo"),
    "id": ("Tangkapan layar", "Beranda", "Kategori", "Pembaca novel", "Pembaca manga", "Pemutar video"),
    "hi-IN": ("स्क्रीनशॉट", "होम", "श्रेणियाँ", "उपन्यास रीडर", "मांगा रीडर", "वीडियो प्लेयर"),
    "vi": ("Ảnh chụp màn hình", "Trang chủ", "Danh mục", "Đọc tiểu thuyết", "Đọc manga", "Phát video"),
    "th": ("ภาพหน้าจอ", "หน้าแรก", "หมวดหมู่", "อ่านนิยาย", "อ่านมังงะ", "เล่นวิดีโอ"),
    "fr": ("Captures d’écran", "Accueil", "Catégories", "Lecteur de romans", "Lecteur de mangas", "Lecteur vidéo"),
    "ru": ("Скриншоты", "Главная", "Категории", "Чтение романов", "Чтение манги", "Видеоплеер"),
    "fil": ("Mga screenshot", "Home", "Mga kategorya", "Pagbasa ng nobela", "Pagbasa ng manga", "Video player"),
    "ms": ("Tangkapan skrin", "Laman utama", "Kategori", "Pembaca novel", "Pembaca manga", "Pemain video"),
    "ar": ("لقطات الشاشة", "الرئيسية", "الفئات", "قارئ الروايات", "قارئ المانغا", "مشغّل الفيديو"),
}


def screenshot_section(locale, t, prefix):
    title, home, category, reader, manga, video = SCREENSHOT_LABELS[locale]
    rows = (
        ((home, "home.png"), (SEARCH_LABELS[locale], "search.png"), (DRAMA_LABELS[locale], "shorts.png")),
        ((HISTORY_LABELS[locale], "history.png"), (category, "classify.png"), (reader, "read.png")),
        ((manga, "comic_read.png"), (video, "play.png"), (t["downloads"], "download.png")),
    )
    tables = []
    for row in rows:
        headings = " | ".join(label for label, _ in row)
        images = " | ".join(
            f'<img src="{prefix}screenshots/{name}" width="200" alt="{escape(label)}">'
            for label, name in row
        )
        tables.append(f"| {headings} |\n|:---:|:---:|:---:|\n| {images} |")
    return f"## {title}\n\n" + "\n\n".join(tables)


SEARCH_LABELS = dict(zip(LANGUAGES, (
    "Search", "搜索", "搜尋", "検索", "검색", "Buscar", "Buscar", "Cari",
    "खोज", "Tìm kiếm", "ค้นหา", "Recherche", "Поиск", "Maghanap", "Cari", "البحث",
)))

HISTORY_LABELS = dict(zip(LANGUAGES, (
    "History", "历史", "歷史", "履歴", "기록", "Historial", "Histórico", "Riwayat",
    "इतिहास", "Lịch sử", "ประวัติ", "Historique", "История", "Kasaysayan", "Sejarah", "السجل",
)))

DRAMA_LABELS = dict(zip(LANGUAGES, (
    "Short dramas", "短剧", "短劇", "ショートドラマ", "숏드라마", "Dramas", "Minidramas", "Drama pendek",
    "शॉर्ट ड्रामा", "Phim ngắn", "ละครสั้น", "Séries courtes", "Мини-сериалы", "Maiikling drama", "Drama pendek", "مسلسلات قصيرة",
)))


INSTALL_LABELS = dict(zip(LANGUAGES, (
    "Download and install", "下载安装", "下載與安裝", "ダウンロードとインストール",
    "다운로드 및 설치", "Descarga e instalación", "Download e instalação",
    "Unduh dan instal", "डाउनलोड और इंस्टॉल करें", "Tải xuống và cài đặt",
    "ดาวน์โหลดและติดตั้ง", "Téléchargement et installation", "Загрузка и установка",
    "Pag-download at pag-install", "Muat turun dan pasang", "التنزيل والتثبيت",
)))


def home(locale, t, prefix, docs, releases):
    links = f'[{t["guide"]}]({docs}{locale}/rules/README.md) · [{t["examples"]}]({prefix}rule_example/all.json)'
    release_lines = "\n".join(
        f'- **{name}** — ' + (f'[{t["download"]}]({url})' if url else t["pending"])
        for name, url in releases.items()
    )
    content = (ROOT / "locales" / "readme" / locale / "content.md").read_text(encoding="utf-8")
    sections = [section.strip() for section in re.split(r"(?m)(?=^#{2,3} )", content) if section.strip()]
    requirements, features, author, workflow, ads, development, ai, prompt, usage, feedback, about = sections
    ad_label = ads.splitlines()[0].lstrip("# ")
    skills = f"{prefix}.agents/skills/writing-talemix-rules"
    chapters = []
    for chapter in sorted((ROOT / "docs" / locale / "rules").glob("[0-9]*.md")):
        title = re.search(r"^# (.+)$", chapter.read_text(encoding="utf-8"), re.M).group(1)
        chapters.append(f"- [{title}]({docs}{locale}/rules/{chapter.name})")
    chapter_links = "\n".join(chapters)
    return document(locale, "TaleMix", f"""{t['siteIntro']}

{links}

**{t['language']}** · {languages(docs, 'README.md')}

## {INSTALL_LABELS[locale]}

{t['installText']}

{release_lines}

{requirements}

{screenshot_section(locale, t, prefix)}

{features}

## {t['gettingStarted']}

{t['gettingStartedText']}

{author}

{workflow}

{ads}

## {t['examples']}

[{t['examples']}]({prefix}rule_example/all.json) · [{ad_label} JSON]({prefix}rule_example/rule_ads.json)

{development}

[{t["guide"]}]({docs}{locale}/rules/README.md)

{chapter_links}

{ai}

- [writing-talemix-rules]({skills}/SKILL.md)
- [validate_rule.py]({skills}/scripts/validate_rule.py)

{prompt}

{usage}

{feedback}

{about}
""")


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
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
        guide_path = docs / "rules" / "README.md"
        if not guide_path.is_file():
            raise ValueError(f"Missing translated rule manual: {locale}")
        write(docs / "rules.md", document(
            locale, messages["guide"],
            f'[{messages["guide"]}](rules/README.md) · [{messages["home"]}](README.md)',
        ))
        if locale == "en":
            root_home = home(locale, messages, "", "docs/", releases)
            write(ROOT / "README.md", root_home + "\n[Maintainer notes](MAINTAINING.md)\n")


if __name__ == "__main__":
    main()
