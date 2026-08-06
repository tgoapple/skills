---
name: pdf-document-processing
description: Full PDF and document lifecycle on macOS — creating PDFs from markdown, editing text/typos in existing PDFs, extracting text (OCR), splitting/merging/searching, and document conversion (DOCX, EPUB, PDF).
version: 1.2.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [pdf, document, ocr, extraction, conversion, markdown, editing]
    related_skills: [powerpoint]
---

# PDF & Document Processing

## Overview

Full document lifecycle for macOS: create PDFs from markdown, edit text in existing PDFs, extract content from PDFs/scans/DOCX, and manipulate document structure (split, merge, search). Load the specific reference file for the mode you need.

### Which Tool for Which Task

| Task | Tool | Reference |
|------|------|-----------|
| Create PDF from markdown | `pandoc` + `weasyprint` (best) or `textutil` + `cupsfilter` (built-in) | `references/markdown-to-pdf.md` |
| Create design-rich client PDF (proposal, brochure, branded report) | `weasyprint` on hand-written HTML+CSS with native SVG diagrams | `references/html-css-design-rich-pdf.md` |
| Same PDF for a second audience (palette + wording swap) | Copy HTML, swap `:root` variables + section bodies, re-render | `references/audience-variants.md` |
| Create editorial / manifesto PDF (long-form serif, pull-quotes, chapter dividers) | `weasyprint` on hand-written HTML+CSS with Georgia serif + warm paper | `references/editorial-manifesto-pdf.md` |
| Create formal academic paper PDF (abstract + numbered sections + declaration + em-dash page numbers) | `weasyprint` on hand-written HTML+CSS with Georgia serif + pure white paper + running header | `references/academic-paper-pdf.md` |
| Create browser-style keynote deck → PDF (16:9, one slide per page, scroll-snap) | `weasyprint` on hand-written HTML+CSS with viewport-height sections + page-break-after | `references/keynote-deck-pdf.md` |
| Create one-page handout / flyer (kicker + centered title + numbered rows + footer) | `weasyprint` on hand-written HTML+CSS | `templates/one-page-handout.html` |
| Create lab/team operating manual PDF (institutional documentation, 13+ section multi-page) | `weasyprint` on hand-written HTML+CSS with cover page, TOC, agent cards, status badges, callouts | `references/operating-manual-pattern.md` |
| Create 12-month operating schedule / planner PDF (annual overview + quarterly objectives + monthly weekly planners + review boxes) | `weasyprint` on hand-written HTML+CSS with dark cover, Q-divider pages, two-column month layout, priority tables, weekly hour estimates, monthly review checklists | `references/operating-schedule-pattern.md` |
| Render each PDF page to PNG for visual verification | `pdf_pages_to_png.py` (PyObjC Quartz, macOS) | `scripts/pdf_pages_to_png.py` |
| Verbatim text verification ("don't change a word") | `verbatim_check.py` (phrase-list check against rendered HTML) | `scripts/verbatim_check.py` |
| Edit text in existing PDF | `nano-pdf` CLI with natural language prompts | `references/nano-pdf.md` |
| Edit text in existing PDF (nano-pdf not available) | `pymupdf` redact + `insert_text` — see Pymupdf Text Editing section below | `references/nano-pdf.md` |
| Extract text from text-based PDF | `pymupdf` (fast, light, ~25MB) | `references/ocr-and-documents.md` |
| Extract text from scanned PDF (OCR) | `marker-pdf` (needs ~3-5GB for models) | `references/ocr-and-documents.md` |
| Split, merge, search PDFs | `pymupdf` | `references/ocr-and-documents.md` |
| Convert DOCX → Markdown | `python-docx` (parses structure, better than OCR) | `references/ocr-and-documents.md` |
| Extract from remote PDF URL | `web_extract` (no local deps) | `references/ocr-and-documents.md` |

---

## First: Try Web Extraction for Remote PDFs

If the document has a URL, always try `web_extract` first — no local dependencies needed:

```
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])
web_extract(urls=["https://example.com/report.pdf"])
```

Only use local extraction when: the file is local, web_extract fails, or you need batch processing.

---

## Common Patterns

### Split a PDF
```python
import pymupdf
doc = pymupdf.open("report.pdf")
new = pymupdf.open()
for i in range(5):
    new.insert_pdf(doc, from_page=i, to_page=i)
new.save("pages_1-5.pdf")
```

### Merge PDFs
```python
result = pymupdf.open()
for path in ["a.pdf", "b.pdf", "c.pdf"]:
    result.insert_pdf(pymupdf.open(path))
result.save("merged.pdf")
```

### Search for text across all pages
```python
import pymupdf
doc = pymupdf.open("report.pdf")
for i, page in enumerate(doc):
    results = page.search_for("revenue")
    if results:
        print(f"Page {i+1}: {len(results)} match(es)")
        print(page.get_text("text"))
```

### Edit Text in Existing PDF (Pymupdf Method)

When `nano-pdf` can't be installed (Python version mismatch), use pymupdf's redact + insert_text workflow:

```python
import pymupdf

doc = pymupdf.open("document.pdf")
page = doc[page_index]  # 0-indexed

# 1. Find blocks with coordinates
text = page.get_text("text")
blocks = page.get_text("blocks")

# 2. Redact old area (fill white)
page.add_redact_annot(pymupdf.Rect(x1, y1, x2, y2), fill=(1,1,1))
page.apply_redactions()

# 3. Insert new text at exact position
page.insert_text(pymupdf.Point(x, y), "New text", fontname="Helvetica", fontsize=8)

# 4. Save as new version
doc.save("document-v1.1.pdf")
```

**Rules:**
- Only PDF base-14 fonts: Helvetica, Helvetica-Bold, Courier, Times-Roman
- Multiple `insert_text()` calls at different y coordinates work; same point overwrites
- Always save as new file, never overwrite
- Verify with `page.get_text("text")` after editing
- Best for small surgical changes (counters, dates, status badges)
- For large edits, rebuild HTML source and re-render with weasyprint instead

---

## Arxiv Papers

```bash
# Abstract only (fast)
web_extract(urls=["https://arxiv.org/abs/2402.03300"])

# Full paper
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])

# Search
web_search(query="arxiv GRPO reinforcement learning 2026")
```

---

## Pitfalls

1. **Always try `web_extract` first** for remote PDFs — no local install required
2. **`cupsfilter` can produce 0-byte PDFs** — always verify output with `ls -la` and `head -c 10`
3. **marker-pdf needs ~3-5GB free disk** for PyTorch + models — warn user if tight
4. **PEP 668 Python environment** — on macOS with Homebrew Python, use venv or `uv pip install`:
   ```bash
   python3 -m venv /tmp/pdf-env
   source /tmp/pdf-env/bin/activate
   pip install pymupdf marker-pdf reportlab fpdf2
   ```
5. **WeasyPrint on macOS needs DYLD_LIBRARY_PATH** — Homebrew-installed glib/pango libraries aren't found by Python's ctypes by default. The `weasyprint --version` CLI works, but `python3 -m weasyprint` or `import weasyprint` fails with `cannot load library 'libgobject-2.0-0'`:
   ```bash
   # Fix — always use with venv:
   python3 -m venv /tmp/pdf-env
   source /tmp/pdf-env/bin/activate
   pip install weasyprint
   DYLD_LIBRARY_PATH=/opt/homebrew/lib python3 -m weasyprint input.html output.pdf
   ```
   The `DYLD_LIBRARY_PATH` prefix is required every time you invoke weasyprint via Python. Add it as an alias or wrapper if you use weasyprint frequently.
6. **Output directory** — PDFs go to `~/Desktop/` unless instructed otherwise
7. **Always keep a `.md` source file** as the editable version; PDF is for distribution
8. **Page numbers with nano-pdf** — may be 0-based or 1-based; if edit hits wrong page, retry with ±1
9. **WeasyPrint silent overflow** — When `weasyprint input.html output.pdf` produces more pages than expected, content has spilled across a page break (often leaving a near-empty orphan page). Don't accept the output; render to PNG via `scripts/pdf_pages_to_png.py`, inspect each page, and tighten padding/font-size/gap until the page count matches the intended structure. Common fixes: shrink section headings (`white-space: nowrap` or smaller `font-size`), reduce `.page-content` padding from `60px 70px` to `50px 60px 100px`, drop card padding from `20px` to `14px 18px`, shrink grid gap from `24px` to `12px`. Iterate 2-3 times for dense designs.
10. **Verbatim source text — verify programmatically before declaring done.** When the user provides exact wording ("use the exact wording I have given you", "do not change even one word", "verbatim"), don't trust visual inspection alone. Extract every phrase from the rendered HTML and check each one is present verbatim. Pattern: use `re.sub(r'<[^>]+>', ' ', html)` to strip tags, normalise whitespace, then check 40-60+ phrases against the result. Report `N/N phrase checks passed` in the reply — concrete evidence is more credible than "I read through the PDF carefully". See `references/academic-paper-pdf.md` for the full workflow.
11. **Homebrew Python has PyObjC, system Python doesn't** — `from Quartz import PDFDocument` works under `/opt/homebrew/bin/python3` but fails under the default `python3` on macOS. Don't install PyObjC into a venv — just call `/opt/homebrew/bin/python3` directly for `pdf_pages_to_png.py`.
12. **Operating schedule documents need distinct monthly themes, not identical templates.** When creating a 12-month planner, every month should have a unique character. Don't cargo-copy the same "Research + Engineering + Public" structure for all 12 — build up to review months, scale down during holidays, and vary the balance between research-heavy and engineering-heavy months. See `references/operating-schedule-pattern.md` for the full pattern.
13. **Tonal consistency matters for operational documents.** The user who requests a 12-month planner (not a schedule or calendar) is signalling they want operations-manager tone, not corporate or motivational. If the user says anything like "avoid corporate jargon", "no motivational language", "achievable targets", "prioritise consistency over speed" — those are first-class constraints for the full document, not just one section. Embed them in the HTML comments so they survive regeneration.
14. **Verify layout without vision: pymupdf text + geometry.** When the active model has no vision support (vision_analyze rejects the image) or you simply want a deterministic check, don't rely on eyeballing PNGs — verify programmatically. After rendering: (a) `len(pymupdf.open(pdf))` for the page count; (b) orphan detection — print `page.get_text("text")` per page; a near-empty page holding only the footer/header line means content overflowed (this is the signature of WeasyPrint silent overflow); (c) clipping check — `max(b[3] for b in page.get_text("blocks"))` vs `page.rect.height`; lowest content ending >95% down the sheet risks clipping at the print edge, ~85-90% is comfortable. Re-run the checks after every tightening iteration. This path needs no vision model at all, so it also works headless.
