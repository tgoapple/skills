#!/usr/bin/env python3
"""
Verbatim phrase-check for rendered HTML/PDF deliverables.

When the user provides exact wording and asks for a document to be produced
without modification, this script:
  1. Extracts every text run from the rendered HTML (strips tags, normalises whitespace)
  2. Checks each required phrase appears verbatim
  3. Reports N/N passed with concrete evidence

Usage:
  python3 verbatim_check.py <html_file> <phrases_json_file>
  python3 verbatim_check.py <html_file> -       # read phrases from stdin, JSON

The phrases JSON is a list of {"text": "...", "label": "..."} objects.

This is the pattern from the 2026-07-24 AI paper session where the user
explicitly said "do not change even one word" — every phrase in their source
was checked programmatically before declaring the deliverable complete.
"""

import sys
import re
import json


def extract_text_from_html(html: str) -> str:
    """Strip HTML tags and normalise whitespace to a single line."""
    text = re.sub(r"<[^>]+>", " ", html)
    text = re.sub(r"&nbsp;", " ", text)
    text = re.sub(r"&amp;", "&", text)
    text = re.sub(r"&lt;", "<", text)
    text = re.sub(r"&gt;", ">", text)
    text = re.sub(r"&quot;", '"', text)
    text = re.sub(r"&#39;", "'", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def load_phrases(path: str) -> list:
    """Load phrases from JSON file or stdin (if path is '-')."""
    if path == "-":
        raw = sys.stdin.read()
    else:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read()
    data = json.loads(raw)
    if isinstance(data, dict) and "phrases" in data:
        return data["phrases"]
    return data


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 1

    html_path = sys.argv[1]
    phrases_path = sys.argv[2]

    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()

    text = extract_text_from_html(html)
    phrases = load_phrases(phrases_path)

    passed = 0
    failed = []
    for entry in phrases:
        needle = entry["text"] if isinstance(entry, dict) else entry
        label = entry.get("label", needle[:40]) if isinstance(entry, dict) else needle[:40]
        if needle in text:
            passed += 1
        else:
            failed.append((needle, label))

    total = len(phrases)
    print(f"Checked: {total}")
    print(f"Passed:  {passed}")
    print(f"Failed:  {len(failed)}")
    for needle, label in failed:
        snippet = (needle[:60] + "...") if len(needle) > 60 else needle
        print(f"  MISSING: {label} - '{snippet}'")

    if not failed:
        print("ALL CHECKS PASSED — every required phrase is verbatim in the HTML.")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())