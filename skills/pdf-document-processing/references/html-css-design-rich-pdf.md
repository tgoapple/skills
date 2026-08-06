# HTML+CSS → PDF via WeasyPrint (Design-Rich Client Deliverables)

Use this when the PDF needs to *look* like a designed brochure/proposal/report — not just formatted text. Markdown → PDF (see `markdown-to-pdf.md`) is for content-first docs where structure matters more than visual identity. This reference is for visual-identity-first deliverables: client proposals, pitch decks-as-PDF, branded reports, sales one-pagers.

## When to Use

- User asks for a "business proposal", "pitch deck", "brochure", "whitepaper PDF", "professional PDF", "report with diagrams"
- The deliverable needs visual hierarchy (cover page, section dividers, diagrams, callouts)
- The user provided verbatim copy that must be used exactly
- "Wow the reader" / "dynamic" / "clean and professional, not just plain text"

## Tool: WeasyPrint

`weasyprint` is on macOS via Homebrew:
```bash
brew install weasyprint
weasyprint input.html output.pdf
```

It supports: `@page` size rules, `page-break-after`, CSS Grid, Flexbox, gradients, custom fonts via `@font-face`, SVG, `position: absolute` for footer positioning, `@media` queries. CSS properties it silently ignores (no errors, just no effect): `backdrop-filter`, `box-shadow` (in some edge cases), `text-rendering: optimizeLegibility`.

## The HTML Architecture

A multi-page client PDF needs a deliberate structure. The working pattern:

```html
<!DOCTYPE html>
<html>
<head>
<style>
  @page { size: A4; margin: 0; }   /* WeasyPrint handles @page */

  .page {
    width: 210mm;                  /* A4 width */
    height: 297mm;                 /* A4 height */
    page-break-after: always;       /* each .page is one printed page */
    position: relative;
    overflow: hidden;              /* clip content at page edge */
  }

  .page-content {
    padding: 50px 60px 100px;      /* top, sides, bottom (room for footer) */
    height: 100%;
    position: relative;
  }
</style>
</head>
<body>
  <div class="page"><div class="page-content">... page 1 content ...</div></div>
  <div class="page"><div class="page-content">... page 2 content ...</div></div>
  ...
</body>
</html>
```

Then style cover/back-cover pages differently by adding modifiers:
```css
.page.cover {
  background: linear-gradient(...);
  color: white;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 50px 60px;
}
.page.back-cover {
  background: var(--navy);
  color: white;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
}
```

For page footers (page numbers, brand mark): `position: absolute` inside `.page`:
```css
.page-footer {
  position: absolute;
  bottom: 30px;
  left: 60px;
  right: 60px;
  border-top: 1px solid var(--line);
  padding-top: 10px;
  display: flex;
  justify-content: space-between;
}
```

## Sizing for A4

A4 = 210mm × 297mm = 595pt × 842pt at 72dpi.

Translate from "design pixels" to print-friendly units:
- Cover title: `font-size: 56pt` (≈ 75px on screen)
- Section heading: `font-size: 28pt`
- Lede paragraph: `font-size: 12pt`
- Body: `font-size: 10.5pt` to `11pt`
- Caption / footer: `font-size: 8pt` to `9pt`

Set `body { font-size: 11pt; line-height: 1.55; }` as the base. Use `pt` not `px` for print — `pt` is absolute and renders predictably across systems.

## Diagrams Without Images

For process flows, MVP grids, stats callouts, etc., use CSS Grid + SVG icons. They render at any zoom and don't add file size or generation dependencies.

```html
<div class="flow-steps">
  <div class="flow-step">
    <div class="step-num">1</div>
    <div class="step-icon">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2">
        <circle cx="11" cy="11" r="7"/>
      </svg>
    </div>
    <h6>Discover</h6>
    <p>Understand how the business operates today</p>
  </div>
  ...
</div>
```

```css
.flow-steps {
  display: grid;
  grid-template-columns: repeat(5, 1fr);  /* 5 steps side-by-side */
  gap: 8px;
}
.flow-step {
  background: white;
  border: 1px solid var(--line);
  border-top: 3px solid var(--teal);
  padding: 14px 10px;
  border-radius: 6px;
  text-align: center;
  position: relative;
}
.flow-step .step-num {
  position: absolute;
  top: -10px;
  left: 50%;
  transform: translateX(-50%);
  width: 22px; height: 22px;
  background: var(--teal); color: white;
  border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
}
```

For SVG icons: use simple line-art from icon libraries (Lucide, Heroicons — copy-paste the SVG path). Stroke `currentColor` lets the icon inherit text color.

## Verifying Per-Page Rendering

WeasyPrint produces a multi-page PDF; you can't see individual pages without rendering. On macOS, use PyObjC Quartz via the **Homebrew Python** (system Python doesn't have PyObjC):

```bash
# Check WeasyPrint output
weasyprint input.html output.pdf
ls -la output.pdf  # should be > 50KB for any non-trivial design

# Render each page to PNG for visual inspection
/opt/homebrew/bin/python3 -c "
from Quartz import PDFDocument, NSURL, NSImage
from AppKit import NSBitmapImageRep, NSBitmapImageFileTypePNG
import os

doc = PDFDocument.alloc().initWithURL_(
    NSURL.fileURLWithPath_('output.pdf'))
print(f'PDF has {doc.pageCount()} pages')
scale = 150 / 72.0  # 150 DPI
for i in range(doc.pageCount()):
    page = doc.pageAtIndex_(i)
    img = page.imageOfSize_forBox_withOptions_(
        (int(595 * scale), int(842 * scale)), 0, None)
    tiff = img.TIFFRepresentation()
    rep = NSBitmapImageRep.imageRepWithData_(tiff)
    data = rep.representationUsingType_properties_(
        NSBitmapImageFileTypePNG, None)
    data.writeToFile_atomically_(f'page-{i+1:02d}.png', True)
"
```

Then load each `page-XX.png` into the conversation via `vision_analyze` to check for overflow, cut-off text, footer collisions.

## The "It Overflows" Problem

Most common failure: content per page is too dense → spills to next page → leaves a near-empty orphan page. The cure:

1. **Render once**, count pages. If more pages than expected, suspect overflow.
2. **Reduce padding**: `.page-content { padding: 50px 60px 100px }` instead of `60px 70px`.
3. **Shrink font sizes by 1pt** globally. Significant vertical space reclaimed.
4. **Reduce grid gap** (`gap: 24px` → `gap: 12px`).
5. **Tighten card padding** (`padding: 20px` → `padding: 14px 18px`).
6. **Force single-line headings** with `white-space: nowrap` on the title, or reduce title `font-size`.
7. **Re-render and re-inspect**. Iterate until page count matches expectation.

If text genuinely can't fit, split the section across two pages intentionally rather than letting WeasyPrint break it ugly.

## Verbatim Copy From the User

When the user provides exact wording ("use the exact wording I have given you"), do NOT paraphrase, "improve", or reformat. Render their text as-is. This is non-negotiable for client-facing deliverables.

If they say "tidy it up but keep the meaning" — that gives license to restructure but not change content. If they say "use my exact wording" — even single character changes are off-limits.

## Working Style

- The user picks the visual direction with one word ("dynamic", "modern", "clean"). Don't ask follow-up questions about colors, fonts, or layout — execute.
- Generate the deliverable, render to verify, fix any overflow, ship the file. The output is the deliverable.
- Default output location: `~/Desktop/` unless the user says otherwise. Filename should be the project name with `.pdf` extension (e.g. `AI-Build-Day-Proposal.pdf`).
- Keep the `.html` source alongside (in `/tmp/` or similar) — the PDF is the deliverable, the HTML is the editable source.

## Known Limitations of WeasyPrint

- No JavaScript execution (use static HTML only — no React, no Vue).
- Limited font support without `@font-face` declarations; system fonts (Helvetica, Times, Arial) work reliably.
- CSS `box-shadow` and `backdrop-filter` are silently ignored (harmless warnings).
- No support for `@page :first`, `:left`, `:right` named pages — just `@page` global.
- MathML and complex CSS selectors may fail. Stick to Grid, Flex, basic selectors.

## Quick Decision Tree

```
PDF deliverable needed
├── Just formatted text?                  → markdown-to-pdf.md (pandoc + weasyprint)
├── Has client branding, diagrams, cover? → THIS FILE (HTML+CSS → weasyprint)
├── Long-form editorial / manifesto?      → references/editorial-manifesto-pdf.md (serif + warm paper + pull-quotes)
├── Two-audience variants of one template?→ references/audience-variants.md (palette + copy swap on a single template)
├── Edit text in existing PDF?            → references/nano-pdf.md
└── Extract text / split / merge?         → references/ocr-and-documents.md
```