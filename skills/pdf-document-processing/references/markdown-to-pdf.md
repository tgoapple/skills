# Markdown → PDF

## Preferred: pandoc + weasyprint

```bash
brew install pandoc weasyprint
pandoc input.md -o output.pdf --pdf-engine=weasyprint
```

**macOS Homebrew quirk:** If `pandoc` fails with a Python library error, invoke weasyprint via venv:
```bash
python3 -m venv /tmp/pdf-env
source /tmp/pdf-env/bin/activate
pip install weasyprint
# DYLD_LIBRARY_PATH required — ctypes can't find Homebrew glib/pango
DYLD_LIBRARY_PATH=/opt/homebrew/lib pandoc input.md -o output.pdf --pdf-engine=weasyprint
```

WeasyPrint may emit warnings for non-standard CSS (`text-rendering: optimizeLegibility`, `@media` queries). These are safe to ignore.

## Fallback: textutil + cupsfilter (built-in, no install)

```bash
textutil -convert rtf input.md -output /tmp/output.rtf
cupsfilter -o media=A4 /tmp/output.rtf > output.pdf
```

**Pitfall:** `cupsfilter` can produce 0-byte PDFs without error. Always verify:
```bash
ls -la output.pdf  # should be > 0 bytes
head -c 10 output.pdf  # should start with %PDF
```

## Fallback: Python reportlab (full control)

```bash
pip install reportlab
```
Build documents with `SimpleDocTemplate`, `Paragraph`, `Table`, `Spacer` from `reportlab.platypus`.

## Fallback: fpdf2 (lighter)

```bash
pip install fpdf2
```

On macOS with Homebrew Python, use a venv:
```bash
python3 -m venv /tmp/pdf-env
source /tmp/pdf-env/bin/activate
pip install fpdf2
```

## Formatting Source Markdown

- `# Title` (h1), `## Section` (h2), `### Subsection` (h3)
- GFM tables work (keep columns concise)
- `---` for section breaks
- Triple backtick fences for code blocks
- Add metadata footer: `*Prepared by [Author] — accurate as of [Date].*`

## Important Notes
- Output to `~/Desktop/` unless instructed otherwise
- ~100-150KB for a 3-page document with tables
- PDF is for distribution; keep `.md` source as the editable version
