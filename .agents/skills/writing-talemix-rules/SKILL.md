---
name: writing-talemix-rules
description: Write, validate, or debug TaleMix JSON source rules for novels, manga, video, and audio using the rule manual and local examples.
---

# Writing TaleMix rules

1. Read [the rule manual](../../../docs/en/rules/README.md) and pick the relevant chapter. Use the English manual as the primary reference.
2. Start from an example for the relevant content type in the [rule manual](../../../docs/en/rules/07-examples.md). The [public import bundle](../../../rule_example/all.json) contains real source examples. Use a unique rule ID, prefer documented English content types such as manga, novel, video, and audio, and keep JSON keys and selector syntax unchanged.
3. Consult the documented fields for search, discovery, chapter lists, and content. Verify each stage on a source the user is authorized to access. Start with HTTP (`fetchMode: "http"`). If a request fails or a selector matches nothing, check the HTTP status code, the actual response body, and the User-Agent TaleMix sent. A response can contain a challenge, redirect destination, or error page instead of the expected HTML or JSON. Compare User-Agents on the same URL with the same HTTP client, and verify any change in TaleMix. Switch to WebView only after confirming that HTTP cannot provide the required content. Keep credentials out of exported JSON and logs.
4. Run `python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json` from the repository root. The validator reads an ordinary rule object. Test actual requests, pagination, and media in TaleMix before sharing the rule.
