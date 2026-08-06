# OCR & Document Extraction (PDF, Scanned Docs, EPUB)

## Decision Tree

| Feature | pymupdf (~25MB) | marker-pdf (~3-5GB) |
|---------|-----------------|---------------------|
| Text-based PDF | ✅ | ✅ |
| Scanned PDF (OCR) | ❌ | ✅ |
| Tables | ✅ (basic) | ✅ (high) |
| Equations/LaTeX | ❌ | ✅ |
| Code blocks | ❌ | ✅ |
| Forms | ❌ | ✅ |
| Reading order | ❌ | ✅ |
| Markdown output | ✅ (pymupdf4llm) | ✅ (native) |
| Speed | Instant | ~1-14s/page (CPU) |
| Install size | ~25MB | ~3-5GB |

**Decision**: Use pymupdf unless you need OCR, equations, forms, or complex layout.

## pymupdf (default — lightweight)

```bash
pip install pymupdf pymupdf4llm
```

Basic extraction:
```bash
python3 -c "
import pymupdf
doc = pymupdf.open('document.pdf')
for page in doc:
    print(page.get_text())
"
```

Markdown output:
```bash
python3 -c "
from pymupdf4llm import to_markdown
md_text = to_markdown('document.pdf')
print(md_text)
"
```

## marker-pdf (OCR, equations, scanned docs)

```bash
pip install marker-pdf
```

Check disk space first (~5GB needed):
```bash
df -h ~
```

Usage:
```bash
marker_single document.pdf --output_dir ./output
marker /path/to/folder --workers 4    # Batch
```

## DOCX Conversion

For Word docs, use `python-docx` (parses structure, better than OCR):
```bash
pip install python-docx
```

## For PowerPoint
See the `powerpoint` skill (uses `python-pptx`).

## Scripts

The `scripts/` directory contains:
- `extract_pymupdf.py` — Multi-mode: plain text, markdown, tables, images, metadata, page ranges
- `extract_marker.py` — marker-pdf with JSON output, LLM boost, OCR support

Both accept `--help` for full usage.
