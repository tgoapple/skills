# nano-pdf — Natural Language PDF Editing

## Prerequisites

```bash
uv pip install nano-pdf  # or: pip install nano-pdf
```

## Usage

```bash
nano-pdf edit <file.pdf> <page_number> "<instruction>"
```

## Examples

```bash
nano-pdf edit deck.pdf 1 "Change the title to 'Q3 Results' and fix the typo in the subtitle"
nano-pdf edit report.pdf 3 "Update the date from January to February 2026"
nano-pdf edit contract.pdf 2 "Change the client name from 'Acme Corp' to 'Acme Industries'"
```

## Notes
- Page numbers may be 0-based or 1-based depending on version — retry with ±1 if wrong page
- Always verify output file size after editing
- Uses an LLM under the hood — requires an API key
- Good for text changes; complex layout modifications may need a different approach
