---
name: writing-talemix-rules
description: Write, validate, or debug TaleMix JSON source rules for novels, manga, video, and audio using the rule manual and local examples.
---

# Writing TaleMix rules

1. Read [the rule manual](../../../docs/en/rules/README.md) and pick the relevant chapter. Use the English manual as the primary reference.
2. Start from a [local example](../../../rule_example/all.json) matching the content type. Use a unique rule ID, prefer documented English content types such as manga, novel, video, and audio, and keep JSON keys and selector syntax unchanged.
3. Consult the documented fields for search, discovery, chapter lists, and content. Verify each stage on a source the user is authorized to access. Use WebView only when the covered request requires it, and keep credentials out of exported JSON and logs.
4. Run `python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json` from the repository root. The validator reads an ordinary rule object. Test actual requests, pagination, and media in TaleMix before sharing the rule.
