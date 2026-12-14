#!/usr/bin/env python3
"""Validate one ordinary TaleMix JSON rule object without modifying it."""

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, List
from urllib.parse import urlparse


@dataclass(frozen=True)
class Issue:
    level: str
    field: str
    message: str


CONTENT_TYPES = {
    0,
    1,
    2,
    3,
    4,
    5,
    "manga",
    # Keep legacy Chinese aliases compatible with imported rules.
    "\u6f2b\u753b",
    "\u56fe\u7247",
    "novel",
    "\u6587\u5b57",
    "video",
    "\u89c6\u9891",
    "audio",
    "\u97f3\u9891",
    "rss",
    "mixed",
    "\u56fe\u6587",
}

DEPRECATED_FIELDS = {
    "enableUpload",
    "searchItems",
    "discoverItems",
    "chapterItems",
}

ADDRESS_FIELDS = {
    "searchUrl",
    "searchNextUrl",
    "discoverUrl",
    "recommendUrl",
    "discoverNextUrl",
    "chapterUrl",
    "chapterNextUrl",
    "contentUrl",
    "contentNextUrl",
}

SELECTOR_FIELDS = {
    "searchNextUrl",
    "searchList",
    "searchTags",
    "searchName",
    "searchCover",
    "searchAuthor",
    "searchStatus",
    "searchChapter",
    "searchDescription",
    "searchResult",
    "discoverNextUrl",
    "discoverList",
    "discoverTags",
    "discoverName",
    "discoverCover",
    "discoverAuthor",
    "discoverStatus",
    "discoverChapter",
    "discoverDescription",
    "discoverResult",
    "chapterNextUrl",
    "chapterRoads",
    "chapterRoadName",
    "chapterList",
    "chapterName",
    "chapterCover",
    "chapterLock",
    "chapterTime",
    "chapterResult",
    "chapterPayload",
    "contentNextUrl",
    "contentItems",
}

CURRENT_NODE_VALUE_FIELDS = {
    "searchTags",
    "searchName",
    "searchCover",
    "searchAuthor",
    "searchStatus",
    "searchChapter",
    "searchDescription",
    "searchResult",
    "discoverTags",
    "discoverName",
    "discoverCover",
    "discoverAuthor",
    "discoverStatus",
    "discoverChapter",
    "discoverDescription",
    "discoverResult",
    "chapterRoadName",
    "chapterName",
    "chapterCover",
    "chapterLock",
    "chapterTime",
    "chapterResult",
    "chapterPayload",
}

CURRENT_NODE_COMPATIBILITY_READERS = {
    "@text",
    "@text()",
    "@html",
    "@outerHtml",
    "@href",
    "@src",
    "@data-src",
}

SUPPORTED_CSS_PSEUDO_CLASSES = {
    "root",
    "empty",
    "blank",
    "first-child",
    "last-child",
    "only-child",
    "first-of-type",
    "last-of-type",
    "only-of-type",
    "nth-child",
    "nth-last-child",
    "nth-of-type",
    "nth-last-of-type",
    "not",
    "link",
    "visited",
    "lang",
}

CSS_PSEUDO_CLASS_PATTERN = re.compile(r"(?<!:):([A-Za-z][A-Za-z-]*)")
CSS_PSEUDO_ELEMENT_PATTERN = re.compile(r"::([A-Za-z][A-Za-z-]*)")
WATERFALL_MARKER = "@@DiscoverRule:"
UNSUPPORTED_WATERFALL_SCRIPT_PATTERNS = (
    (re.compile(r"\b(?:const|let|var)\b"), "variable declarations"),
    (re.compile(r"\.filter\s*\("), "filter()"),
    (re.compile(r"(?<!rules)\.map\s*\("), "map()"),
    (re.compile(r"\.push\s*\("), "push()"),
    (re.compile(r"\bencodeURIComponent\s*\("), "encodeURIComponent()"),
    (re.compile(r"\b(?!params\b)[A-Za-z_$][\w$]*\.join\s*\("), "custom join() calls"),
)
DIRECT_WATERFALL_FUNCTION_CALL_PATTERN = re.compile(
    r"^(?:return\s+)?(?!JSON\.stringify\b)([A-Za-z_$][\w$]*)\s*\(",
    re.DOTALL,
)


def _present(rule: dict, field: str) -> bool:
    value = rule.get(field)
    return value is not None and (not isinstance(value, str) or bool(value.strip()))


def _error(field: str, message: str) -> Issue:
    return Issue("error", field, message)


def _warning(field: str, message: str) -> Issue:
    return Issue("warning", field, message)


def _require(rule: dict, fields: List[str], issues: List[Issue]) -> None:
    for field in fields:
        if not _present(rule, field):
            issues.append(_error(field, "This field is enabled or part of the main flow and cannot be empty."))


def _unsupported_css_pseudo_classes(value: str) -> List[str]:
    stripped = value.lstrip()
    lowered = stripped.lower()
    if lowered.startswith(("@js:", "@json:", "@xpath:")) or stripped.startswith(
        ("$", "//")
    ):
        return []
    if lowered.startswith("@css:"):
        stripped = stripped[5:]
    selector = stripped.split("@", 1)[0]
    pseudo_classes = {
        ":" + name
        for name in CSS_PSEUDO_CLASS_PATTERN.findall(selector)
        if name.lower() not in SUPPORTED_CSS_PSEUDO_CLASSES
    }
    pseudo_elements = {
        "::" + name for name in CSS_PSEUDO_ELEMENT_PATTERN.findall(selector)
    }
    return sorted(pseudo_classes | pseudo_elements)


def _unsupported_waterfall_script_features(value: str) -> List[str]:
    marker_index = value.find(WATERFALL_MARKER)
    if marker_index < 0:
        return []
    script = value[:marker_index].strip()
    if script.lower().startswith("@js:"):
        script = script[script.index(":") + 1 :].strip()
    unsupported = [
        label
        for pattern, label in UNSUPPORTED_WATERFALL_SCRIPT_PATTERNS
        if pattern.search(script)
    ]
    if DIRECT_WATERFALL_FUNCTION_CALL_PATTERN.search(script):
        unsupported.append("direct calls to loadJs or custom functions")
    return unsupported


def _looks_like_eager_discover_request_object_list(value: str) -> bool:
    """Detect labeled request objects that ordinary discovery cannot use as categories."""
    stripped = value.lstrip()
    if not stripped.startswith("@js:") or WATERFALL_MARKER in value:
        return False
    return all(
        pattern.search(value)
        for pattern in (
            re.compile(r"\.map\s*\("),
            re.compile(r"\btitle\s*:"),
            re.compile(r"\burl\s*:"),
        )
    )


def validate_document(document: Any) -> List[Issue]:
    if not isinstance(document, dict):
        return [
            _error(
                "$",
                "Pass one plain JSON rule object. Arrays, ikan:// strings, and subscription files are unsupported.",
            )
        ]
    return validate_rule(document)



def _https_origin(value, root=False):
    if not isinstance(value, str):
        return None
    try:
        url = urlparse(value)
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            return None
        if root and (url.path not in ("", "/") or url.query or url.fragment):
            return None
        port = url.port
        return "https://" + url.hostname.lower() + (":" + str(port) if port and port != 443 else "")
    except ValueError:
        return None


def _validate_auth(rule, issues):
    if rule.get("loginUrl"):
        issues.append(_warning("loginUrl", "This legacy field is for import compatibility. Use a webview entry in auth.entries for new rules."))
    if rule.get("cookies"):
        issues.append(_error("cookies", "Store cookies in the app's login manager before sharing the rule."))
    user_agent = rule.get("userAgent")
    if isinstance(user_agent, str) and user_agent.lstrip().startswith("{"):
        try:
            headers = json.loads(user_agent)
        except (ValueError, TypeError):
            headers = {}
        if isinstance(headers, dict) and any(str(k).lower() in {"cookie", "authorization", "proxy-authorization", "x-auth-token", "x-access-token"} and v for k, v in headers.items()):
            issues.append(_error("userAgent", "Global headers contain credentials. Use an auth.inject template or a WebView login session."))
    auth = rule.get("auth")
    if auth is None or auth == {}:
        return
    if not isinstance(auth, dict):
        issues.append(_error("auth", "auth must be a JSON object."))
        return
    if type(auth.get("version")) is not int or auth["version"] != 1:
        issues.append(_error("auth.version", "Only integer version 1 is supported."))
    if "allowHostSwitch" in auth and type(auth["allowHostSwitch"]) is not bool:
        issues.append(_error("auth.allowHostSwitch", "Must be a boolean. Enable it only if the mirrors share authentication and you have declared their origins."))
    required = auth.get("requiredFor", [])
    allowed = {"all", "discover", "search", "detail", "chapter", "content"}
    if not isinstance(required, list) or any(not isinstance(op, str) or op not in allowed for op in required):
        issues.append(_error("auth.requiredFor", "Use an array of supported actions: all, discover, search, detail, chapter, or content. chapterLock is unsupported here."))
    entries = auth.get("entries", [])
    if not isinstance(entries, list):
        issues.append(_error("auth.entries", "entries must be an array of login entries."))
        entries = []
    if required and not entries and not rule.get("loginUrl"):
        issues.append(_error("auth.entries", "Authentication is required, but no login entries were provided."))
    for index, entry in enumerate(entries):
        field = "auth.entries[{}]".format(index)
        if not isinstance(entry, dict):
            issues.append(_error(field, "The entry must be a JSON object."))
            continue
        if not isinstance(entry.get("type"), str) or entry["type"] not in {"api", "manual", "webview"}:
            issues.append(_error(field + ".type", "Supported entry types are api, manual, and webview."))
        fields = entry.get("fields", [])
        if not isinstance(fields, list):
            issues.append(_error(field + ".fields", "Login form fields must be an array."))
            fields = []
        for field_index, form_field in enumerate(fields):
            if isinstance(form_field, dict) and "defaultValue" in form_field:
                if entry.get("type") != "api" or not isinstance(form_field["defaultValue"], str):
                    issues.append(_error(field + ".fields[{}].defaultValue".format(field_index), "defaultValue accepts a public string initial value for API login forms only."))
        if entry.get("type") == "webview":
            origins = entry.get("origins", [])
            origin_set = {_https_origin(v, root=True) for v in origins} if isinstance(origins, list) else {None}
            if not origins or None in origin_set or _https_origin(entry.get("url")) not in origin_set:
                issues.append(_error(field, "The WebView login url must belong to an explicitly allowed HTTPS origin."))
        if "cookieMode" in entry:
            if entry.get("type") != "webview" or entry["cookieMode"] != "all" or entry.get("extract"):
                issues.append(_error(field + ".cookieMode", "cookieMode: all is supported only for WebView login and cannot be combined with extract."))
    for key in ("prepare", "inject"):
        if key in auth and (not isinstance(auth[key], list) or any(not isinstance(v, dict) for v in auth[key])):
            issues.append(_error("auth." + key, "Must be an array of JSON objects."))
    if isinstance(auth.get("inject"), list):
        for index, injection in enumerate(auth["inject"]):
            if not isinstance(injection, dict):
                continue
            origins = injection.get("origins", [])
            field = "auth.inject[{}]".format(index)
            if not isinstance(origins, list) or not origins or any(_https_origin(v, root=True) is None for v in origins):
                issues.append(_error(field + ".origins", "Credentials can be injected only into explicitly allowed HTTPS origins."))
            template = injection.get("template")
            if not isinstance(template, str) or not re.search(r"\{\{[A-Za-z0-9_]+\}\}", template):
                issues.append(_error(field + ".template", "Reference credentials with {{credentialName}} placeholders. Keep actual tokens and cookies out of the template."))
    for key in ("check", "expired", "refresh", "logout"):
        if key in auth and not isinstance(auth[key], dict):
            issues.append(_error("auth." + key, "Must be a JSON object."))
    registration = auth.get("registration")
    if registration is not None:
        origins = registration.get("origins", []) if isinstance(registration, dict) else []
        origin_set = {_https_origin(v, root=True) for v in origins} if isinstance(origins, list) else {None}
        if not isinstance(registration, dict) or not origins or None in origin_set or _https_origin(registration.get("url")) not in origin_set:
            issues.append(_error("auth.registration", "Use a verified registration url on an explicitly allowed HTTPS origin."))


def _validate_backup_hosts(rule, issues):
    values = rule.get("backupHosts")
    if values is None:
        return
    if not isinstance(values, list):
        issues.append(_error("backupHosts", "backupHosts must be an array of origins."))
        return
    primary = urlparse(rule.get("host", "")) if isinstance(rule.get("host"), str) else None
    if values and (primary is None or primary.scheme not in {"http", "https"} or not primary.hostname or primary.username or primary.password):
        issues.append(_error("host", "Set a valid primary host before adding backup hosts."))
    unique = set()
    for value in values:
        try:
            url = urlparse(value) if isinstance(value, str) else None
            if url is None or url.scheme not in {"http", "https"} or not url.hostname or url.username or url.password or url.path not in ("", "/") or url.query or url.fragment or (primary and primary.scheme == "https" and url.scheme != "https"):
                raise ValueError()
            origin = (url.scheme, url.hostname.lower(), url.port or (443 if url.scheme == "https" else 80))
            primary_origin = (primary.scheme, primary.hostname.lower(), primary.port or (443 if primary.scheme == "https" else 80)) if primary and primary.hostname else None
            if origin != primary_origin:
                unique.add(origin)
        except (ValueError, TypeError):
            issues.append(_error("backupHosts", "Backup hosts must be HTTP(S) origins without paths, queries, credentials, or fragments. An HTTPS primary host requires HTTPS backups."))
    if len(unique) > 8:
        issues.append(_error("backupHosts", "Configure up to eight backup hosts."))

def _validate_recommend_feed(rule: dict, issues: List[Issue]) -> dict:
    request = rule.get("recommendUrl")
    if isinstance(request, str) and request.lstrip().startswith(("{", "[")):
        try:
            request = json.loads(request)
        except json.JSONDecodeError:
            issues.append(_error("recommendUrl", "The request object must be valid JSON."))
    if request is not None and not isinstance(request, str):
        if not isinstance(request, dict) or not isinstance(request.get("url"), str) or not request["url"].strip():
            issues.append(_error("recommendUrl", "Use a URL, an @js: expression, or a request object containing url."))

    raw = rule.get("recommendFeed")
    if raw is None or raw == "":
        return {}
    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except json.JSONDecodeError:
            issues.append(_error("recommendFeed", "The parsing configuration must be a valid JSON object."))
            return {}
    if not isinstance(raw, dict):
        issues.append(_error("recommendFeed", "The parsing configuration must be an object."))
        return {}
    if not raw:
        return {}
    _require(rule, ["recommendUrl"], issues)

    feed = {}
    for key, value in raw.items():
        field = "recommendFeed." + key
        if key == "episodes":
            if not isinstance(value, dict):
                issues.append(_error(field, "episodes must be an object."))
                continue
            episodes = {}
            for selector, expression in value.items():
                if isinstance(expression, str):
                    episodes[selector] = expression
                else:
                    issues.append(_error(field + "." + selector, "The extraction rule must be a string."))
            for required in ("list", "title"):
                if not _present(episodes, required):
                    issues.append(_error(field + "." + required, "A required selector is missing."))
            if not (_present(episodes, "url") or _present(episodes, "media")):
                issues.append(_error(field + ".url|media", "Map at least url or media for each episode."))
            feed[key] = episodes
        elif isinstance(value, str):
            feed[key] = value
        else:
            issues.append(_error(field, "The field value must be a string."))

    for required in ("list", "title"):
        if not _present(feed, required):
            issues.append(_error("recommendFeed." + required, "A required selector is missing."))
    if not (_present(feed, "id") or _present(feed, "url")):
        issues.append(_error("recommendFeed.id|url", "Map at least a stable work ID or the work URL."))
    if not (_present(feed, "media") or _present(feed, "url") or "episodes" in feed):
        issues.append(_error("recommendFeed", "Provide at least media, episodes, or the work url."))
    if _present(feed, "mediaRole") and feed["mediaRole"] != "full":
        issues.append(_warning("recommendFeed.mediaRole", "Only full has a special meaning. Leave this empty for automatic detection."))
    return feed


def validate_rule(rule: dict) -> List[Issue]:
    issues: List[Issue] = []
    _validate_auth(rule, issues)
    _validate_backup_hosts(rule, issues)
    feed = _validate_recommend_feed(rule, issues)

    _require(rule, ["id", "name", "host", "contentType"], issues)

    content_type = rule.get("contentType")
    if _present(rule, "contentType") and content_type not in CONTENT_TYPES:
        issues.append(
            _error(
                "contentType",
                "Invalid content type. Use 0-5 or an alias from the field reference: manga, novel, video, audio, rss, or mixed.",
            )
        )

    open_mode = rule.get("itemOpenMode")
    if _present(rule, "itemOpenMode") and (
        not isinstance(open_mode, str)
        or open_mode.strip().lower() not in {"detail", "directcontent"}
    ):
        issues.append(_error("itemOpenMode", "Use detail or directContent."))
    direct_content = (
        isinstance(open_mode, str) and open_mode.strip().lower() == "directcontent"
    )
    audio_direct_address = (
        content_type in (3, "audio", "\u97f3\u9891")
        and not _present(rule, "contentUrl")
        and (direct_content or _present(rule, "chapterResult"))
    )

    chapter_source_order = rule.get("chapterSourceOrder")
    if _present(rule, "chapterSourceOrder") and chapter_source_order not in {
        "asc",
        "desc",
    }:
        issues.append(
            _error(
                "chapterSourceOrder",
                "chapterSourceOrder must be asc or desc.",
            )
        )

    host = rule.get("host")
    if isinstance(host, str) and host.strip():
        parsed_host = urlparse(host)
        if parsed_host.scheme not in {"http", "https"} or not parsed_host.netloc:
            issues.append(_error("host", "host must be an absolute HTTP(S) URL with a scheme and hostname."))

    search_enabled = rule.get("enableSearch", True) is not False
    discover_enabled = rule.get("enableDiscover", True) is not False
    recommendation = _present(rule, "recommendUrl")
    categories = _present(rule, "discoverUrl")
    if search_enabled:
        _require(rule, ["searchUrl", "searchList", "searchName", "searchResult"], issues)

    if recommendation:
        if not discover_enabled:
            issues.append(_error("enableDiscover", "Enable discovery to use short-drama recommendations."))
        if content_type not in (2, "video", "\u89c6\u9891"):
            issues.append(_error("contentType", "Short-drama recommendations require a video rule."))

    if discover_enabled:
        if categories or not recommendation:
            _require(rule, ["discoverUrl"], issues)
        if categories or not feed:
            _require(rule, ["discoverList", "discoverName", "discoverResult"], issues)

    multi_roads_enabled = rule.get("enableMultiRoads") is True
    if multi_roads_enabled:
        _require(rule, ["chapterRoads", "chapterRoadName"], issues)
    else:
        for field in ("chapterRoads", "chapterRoadName"):
            if _present(rule, field):
                issues.append(
                    _warning(
                        field,
                        "Enable enableMultiRoads to use this field when parsing the chapter list.",
                    )
                )

    episodes = feed.get("episodes", {})
    needs_fallback_directory = (
        _present(feed, "url") and not _present(feed, "media") and not episodes
    )
    uses_directory = (
        not recommendation
        or search_enabled
        or categories
        or not feed
        or needs_fallback_directory
    )
    if uses_directory and (not direct_content or needs_fallback_directory):
        _require(rule, ["chapterList", "chapterName"], issues)
        if not (_present(rule, "chapterResult") or _present(rule, "chapterPayload")):
            issues.append(
                _error("chapterResult|chapterPayload", "The chapter list requires at least chapterResult or chapterPayload.")
            )
    if (
        uses_directory and not audio_direct_address
        or (_present(episodes, "url") and not _present(episodes, "media"))
    ):
        _require(rule, ["contentItems"], issues)

    ad_url = rule.get("adUrl")
    if isinstance(ad_url, str) and ad_url.strip():
        parsed_ad = urlparse(ad_url)
        if parsed_ad.scheme != "https" or not parsed_ad.netloc:
            issues.append(_error("adUrl", "The ad data URL must be an absolute HTTPS URL."))
    elif ad_url is not None and not isinstance(ad_url, str):
        issues.append(_error("adUrl", "adUrl must be an HTTPS URL string."))

    for field in sorted(DEPRECATED_FIELDS.intersection(rule)):
        issues.append(_warning(field, "This field is deprecated. Omit it from new rules."))

    for field in sorted(ADDRESS_FIELDS.intersection(rule)):
        value = rule.get(field)
        if not isinstance(value, str) or not value.strip():
            continue
        stripped = value.lstrip()
        is_js = stripped.startswith("@js:")
        if field == "discoverUrl":
            unsupported_waterfall = _unsupported_waterfall_script_features(value)
            if unsupported_waterfall:
                issues.append(
                    _error(
                        field,
                        "@@DiscoverRule: uses a limited template evaluator. "
                        "Unsupported syntax: {}. Use ${{params.join(\"&\")}}, "
                        "${{values.xxx}}, ${{page}} or a simple request object.".format(
                            ", ".join(unsupported_waterfall)
                        ),
                    )
                )
            if _looks_like_eager_discover_request_object_list(value):
                issues.append(
                    _warning(
                        field,
                        "A list of {title, url, headers} objects returned by discoverUrl @js: "
                        "cannot supply category titles and fixes the page and signature at category initialization. "
                        "Have the outer JavaScript return 'Category::Name::@js:requestExpression'. "
                        "Call apiRequest() from the inner @js: when requesting the actual page.",
                    )
                )
        if field != "recommendUrl" and not is_js and stripped[:1] in {"{", "["}:
            try:
                request = json.loads(stripped)
            except json.JSONDecodeError:
                request = None
            if not isinstance(request, dict) or not (
                request.get("skip") is True
                or isinstance(request.get("url"), str) and request["url"].strip()
            ):
                issues.append(_error(field, "A static request must be a JSON object containing url or skip: true."))
        if is_js and ("$keyword" in value or "$page" in value):
            issues.append(
                _warning(
                    field,
                    "Use keyword and page directly in @js: expressions. $keyword and $page are URL template placeholders.",
                )
            )
        if not is_js and ("${keyword}" in value or "${page}" in value):
            issues.append(
                _warning(
                    field,
                    "Use $keyword and $page in plain URL templates. Reserve ${...} for JavaScript template literals in @js:.",
                )
            )

    for field in sorted(SELECTOR_FIELDS.intersection(rule)):
        value = rule.get(field)
        if not isinstance(value, str) or not value.strip():
            continue
        unsupported = _unsupported_css_pseudo_classes(value)
        if unsupported:
            issues.append(
                _error(
                    field,
                    "Unsupported CSS pseudo-class: {}. Use a supported structural pseudo-class or JavaScript.".format(
                        ", ".join(unsupported)
                    ),
                )
            )

    for field in sorted(CURRENT_NODE_VALUE_FIELDS.intersection(rule)):
        value = rule.get(field)
        if not isinstance(value, str):
            continue
        if value.strip() in CURRENT_NODE_COMPATIBILITY_READERS:
            issues.append(
                _warning(
                    field,
                    "Use text or href without a leading @ to extract from the current list node. The leading @ form is retained for compatibility.",
                )
            )

    return issues


def _load(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main(argv: List[str] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rule", type=Path, help="Path to a file containing one plain JSON rule object")
    args = parser.parse_args(argv)

    try:
        document = _load(args.rule)
    except (OSError, json.JSONDecodeError) as exc:
        print("ERROR $: Could not read valid JSON: {}".format(exc))
        return 1

    issues = validate_document(document)
    for issue in issues:
        print("{} {}: {}".format(issue.level.upper(), issue.field, issue.message))

    errors = sum(issue.level == "error" for issue in issues)
    warnings = sum(issue.level == "warning" for issue in issues)
    if errors:
        print("FAILED: {} error(s), {} warning(s)".format(errors, warnings))
        return 1

    print("OK: 0 error(s), {} warning(s)".format(warnings))
    return 0


if __name__ == "__main__":
    sys.exit(main())
