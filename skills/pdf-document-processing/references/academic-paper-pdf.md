# Academic Paper PDF (Formal Scholarly Layout)

Companion to `html-css-design-rich-pdf.md` and `editorial-manifesto-pdf.md`. Covers a **fourth design class**: a formal academic paper / working paper / position paper — where the conventions are centered numbered headings, italic components, a running header with paper title + author, em-dash page numbers, a declaration/disclaimer block, and pure single-column body. Not a magazine-style editorial, not a designed client proposal — a typeset scholarly document.

## When to Use This Pattern

| Signal in the user's request | Pattern |
|---|---|
| "business proposal", "pitch deck", "brochure", "client deliverable" | Proposal (`html-css-design-rich-pdf.md`) |
| "manifesto", "statement of intent", "vision document", "essay", "long-form editorial" | Editorial (`editorial-manifesto-pdf.md`) |
| Two-audience variants of one template | Audience variants (`audience-variants.md`) |
| **"academic paper", "white paper", "working paper", "formal paper", "scholarly document", "research paper", "position paper"** | **Academic (this file)** |
| **"formal initial paper", "foundational paper", "set the position formally"** | **Academic (this file)** |
| **Document with abstract + numbered sections (1, 2, 3...) + conclusion + bibliography/declaration** | **Academic (this file)** |
| **Strict verbatim text ("don't change even one word", "use my exact wording")** | **Academic (this file) — verify with the phrase-check pattern below** |

Academic = "this document carries scholarly weight and may be cited or referenced formally". Editorial = "this is a personal vision statement". Proposal = "this is a sales/engagement piece".

## Visual Language

Academic PDFs are deliberately restrained. The visual hierarchy is purely typographic — no icons, no diagrams, no colour blocks.

1. **Pure white paper background** (`#ffffff`). Not off-white like editorial — academic papers print on white.
2. **Single ink colour** — black (`#1a1a1a`) for headings and body, with a soft grey (`#4a4a4a`) for eyebrows and footers.
3. **Serif body type** — Georgia or Times New Roman. Same as editorial, but tighter line-height (1.6-1.7) and smaller body size (11pt).
4. **Centered numbered headings** — "1. Introduction", "2. From Prompt Engineering..." in bold serif, centered. Never left-aligned.
5. **Centered paper title** — bold serif at ~24pt, centered, with hairline rules above/below to separate from author and metadata.
6. **Running header** on every body page: paper title in sans-serif caps (8pt, letter-spaced 2-3px) on the left/center, author name in italic serif on the right, separated by a single horizontal rule.
7. **Em-dash page numbers** — "— 1 —", "— 2 —" centered at the bottom. Classic academic style; never use plain numerals like "1" or "Page 1 of 5".
8. **Italic components** — short lists of components, principles, or capabilities are italicised (matching the user's source text style), prefixed with em-dashes.
9. **Declaration / disclaimer box** at the end — thick navy left border (or black), sans-serif uppercase heading, paragraph body. Sets the document's evidentiary frame.
10. **No diagrams, no icons, no gradients, no colour blocks** — none of that belongs here. The document is text. Whitespace is the only ornament.

## Typography Scale (pt, for A4)

```
Paper title (centered):     22-26pt bold serif
Author name:                14pt serif
Section heading:            12-13pt bold serif, centered
Subsection heading:         11pt bold italic serif
Abstract heading:           9pt sans-serif uppercase, letter-spaced
Lede / abstract body:       10.5-11pt serif, line-height 1.6-1.7
Body paragraph:             11pt serif, line-height 1.65-1.7
Italic components:          11pt italic serif
Running header:             8pt sans-serif caps, letter-spaced 2-3px
Page number:                9pt, em-dashes around numeral
Declaration heading:        8pt sans-serif uppercase, letter-spaced 2px
```

Use `pt` not `px`. Line-height 1.6-1.7 for body, tight tracking for display headings.

## Page Architecture

```html
<!-- TITLE PAGE -->
<div class="page">
  <div class="page-content title-page">
    <div class="paper-eyebrow">A Working Paper · 2026</div>
    <div class="paper-title">Beyond the Language Model:<br>Reflections on...</div>
    <div class="paper-author">Gary Clucas</div>
    <div class="paper-rule"></div>
    <div class="paper-meta">Independent Research</div>
    <div class="paper-footer">Founding Document · Organization</div>
  </div>
</div>

<!-- BODY PAGE (title + author appear in running header, NOT on page) -->
<div class="page">
  <div class="page-content body-page-content">
    <div class="running-header">Paper Title &nbsp;·&nbsp; <em>Author Name</em></div>

    <h2 class="section-heading">1. Introduction</h2>
    <p>Body paragraph...</p>

    <h2 class="section-heading">2. Section Two</h2>
    <p>Body paragraph...</p>

    <ul class="component-list">
      <li>italic component 1</li>
      <li>italic component 2</li>
    </ul>

    <p>Body paragraph...</p>

    <div class="page-num">— 2 —</div>
  </div>
</div>

<!-- DECLARATION PAGE -->
<div class="page">
  <div class="page-content body-page-content">
    <div class="running-header">Paper Title &nbsp;·&nbsp; <em>Author Name</em></div>

    <h2 class="section-heading">8. Conclusion</h2>
    <p>Body...</p>
    <p style="font-style: italic;">Closing italic line.</p>

    <div class="declaration-box">
      <div class="declaration-heading">Declaration</div>
      <p>Declaration text — sets the document's evidentiary frame.</p>
    </div>

    <div class="page-num">— N —</div>
  </div>
</div>
```

```css
@page { size: A4; margin: 0; }

:root {
  --ink: #1a1a1a;
  --body: #2c2c2c;
  --paper: #ffffff;       /* pure white — academic convention */
  --rule: #c8c8c8;
  --accent: #4a4a4a;      /* soft grey for eyebrows + footers */
}

body {
  font-family: 'Georgia', 'Times New Roman', serif;
  color: var(--body);
  font-size: 11pt;
  line-height: 1.7;
  background: var(--paper);
  -webkit-font-smoothing: antialiased;
}

.page {
  width: 210mm;
  height: 297mm;
  page-break-after: always;
  position: relative;
  overflow: hidden;
  background: var(--paper);
}

.page-content {
  padding: 60px 75px 70px;
  height: 100%;
  position: relative;
}

/* TITLE PAGE */
.title-page {
  display: flex;
  flex-direction: column;
  padding: 110px 80px 80px;
}
.paper-eyebrow {
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 9pt;
  letter-spacing: 4px;
  text-transform: uppercase;
  color: var(--accent);
  font-weight: 600;
  margin-bottom: 24px;
  text-align: center;
}
.paper-title {
  font-size: 24pt;
  font-weight: 700;
  line-height: 1.25;
  color: var(--ink);
  text-align: center;
  letter-spacing: -0.005em;
  max-width: 90%;
  margin: 0 auto 32px;
}
.paper-author {
  font-size: 14pt;
  color: var(--ink);
  text-align: center;
  margin-bottom: 60px;
}
.paper-rule {
  width: 60px;
  height: 1px;
  background: var(--ink);
  margin: 0 auto 50px;
}
.paper-meta {
  text-align: center;
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 9pt;
  color: var(--accent);
  line-height: 1.7;
  margin: 0 auto;
  max-width: 70%;
}
.paper-footer {
  margin-top: auto;
  padding-top: 30px;
  text-align: center;
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 8pt;
  color: var(--accent);
  letter-spacing: 1.5px;
  text-transform: uppercase;
  border-top: 1px solid var(--rule);
}

/* BODY PAGES */
.body-page-content { padding: 60px 80px 70px; }

.running-header {
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 8pt;
  color: var(--accent);
  text-align: center;
  letter-spacing: 1.5px;
  text-transform: uppercase;
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
  padding: 6px 0;
  margin-bottom: 28px;
}
.running-header em {
  font-family: 'Georgia', serif;
  font-style: italic;
  text-transform: none;
  letter-spacing: 0;
  font-size: 9pt;
}

h2.section-heading {
  font-size: 12.5pt;
  font-weight: 700;
  color: var(--ink);
  margin: 22px 0 12px;
  text-align: center;
  letter-spacing: 0;
}

p {
  margin-bottom: 11px;
  color: var(--body);
  text-align: left;
}

/* ITALIC COMPONENT LIST (em-dash bullets, italic items) */
ul.component-list {
  list-style: none;
  margin: 8px 0 12px 32px;
}
ul.component-list li {
  padding: 2px 0 2px 24px;
  color: var(--body);
  font-style: italic;
  position: relative;
}
ul.component-list li::before {
  content: '—';
  position: absolute;
  left: 0;
  color: var(--accent);
}

/* PAGE NUMBERS */
.page-num {
  position: absolute;
  bottom: 36px;
  left: 0;
  right: 0;
  text-align: center;
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 9pt;
  color: var(--accent);
}

/* DECLARATION BOX */
.declaration-box {
  margin: 24px 0;
  padding: 18px 22px;
  border: 1px solid var(--rule);
  border-left: 2px solid var(--ink);
  background: #fafafa;
  font-size: 10pt;
  line-height: 1.6;
  color: var(--body);
}
.declaration-heading {
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 8pt;
  font-weight: 700;
  letter-spacing: 2px;
  text-transform: uppercase;
  color: var(--ink);
  margin-bottom: 8px;
}
```

## Component Patterns

### Italic component list (the "persistent memory / knowledge management / tool integration" cadence)

For short lists of capabilities or components in the user's source text — they're often italicised in academic writing:

```html
<ul class="component-list">
  <li>persistent memory</li>
  <li>knowledge management</li>
  <li>external tool integration</li>
  <li>workflow orchestration</li>
  <li>planning</li>
  <li>evaluation</li>
  <li>contextual awareness</li>
  <li>human feedback</li>
  <li>continual refinement</li>
</ul>
```

Each item is rendered italic with an em-dash bullet (—). This matches the user's source style — when they provided a list of 9 components in the source paper, they were italicised; preserve that.

### Italic closing lines (the "As a starting point rather than a destination" rhythm)

For multi-line italic closings at the end of the conclusion:

```html
<p style="font-style: italic; margin-bottom: 4px;">As a starting point rather than a destination.</p>
<p style="font-style: italic; margin-bottom: 4px;">As an invitation to build, to question and to learn.</p>
```

Use `style="font-style: italic; margin-bottom: 4px;"` inline on each `<p>` — minimal margin between adjacent italic lines, normal margin around the block.

### Numbered academic questions (the "How should X be formally defined?" research questions)

For future-research question lists:

```html
<ul class="component-list">
  <li>How should agent harnesses be formally defined?</li>
  <li>Which architectural components contribute most significantly to practical performance?</li>
  <li>How can agent harnesses be evaluated consistently?</li>
</ul>
```

Same italic + em-dash treatment as the component list, but with full-sentence questions. The italic styling signals "open research question" without needing separate numbering.

## The Verbatim-Text Verification Pattern (CRITICAL for academic papers)

Academic papers often come with explicit "do not change a word" instructions. The verification step is non-negotiable — without it, you cannot prove the deliverable matches the source.

**When the user says any of:** "use the exact wording", "do not change even one word", "verbatim", "exact wording i have given you", "don't modify any text"

**The verification workflow:**

1. **Build the HTML** with all source text inline, in order
2. **Render to PDF** via `weasyprint`
3. **Extract every phrase from the rendered HTML**, strip tags, normalise whitespace
4. **Programmatically check** every required phrase appears verbatim in the rendered output

```python
import re

with open('/tmp/paper.html', 'r') as f:
    html = f.read()

# Extract all text content, stripping HTML tags
text = re.sub(r'<[^>]+>', ' ', html)
text = re.sub(r'&nbsp;', ' ', text)
text = re.sub(r'&amp;', '&', text)
text = re.sub(r'\s+', ' ', text).strip()

# Required phrases from the user's source
checks = [
    ("Phrase from section 1, paragraph 1", "Sec 1 p1"),
    ("Phrase from section 1, paragraph 2", "Sec 1 p2"),
    ("First item in the component list", "Component list item 1"),
    # ... 40-50+ phrases covering every section, every list item, every italic line
]

passed = 0
failed = []
for needle, label in checks:
    if needle in text:
        passed += 1
    else:
        failed.append((needle, label))

print(f"Checked: {len(checks)}")
print(f"Passed: {passed}")
print(f"Failed: {len(failed)}")
for needle, label in failed:
    print(f"  MISSING: {label} - '{needle[:60]}...'")
```

**Aim for 40-60+ phrase checks** — one per paragraph plus every list item plus every italic line plus every section heading. The user's verification tolerance is essentially "100% match or you failed"; oversampling the check gives the user confidence.

**Report the result plainly** in the reply: `46/46 verbatim checks passed` is more credible than `I read through the PDF carefully`.

**What this catches:** dropped commas, dropped words, auto-correction typos, missing punctuation, words reordered during markup editing, accidental rephrasing. All of these are realistic failure modes when copy-pasting long verbatim blocks into HTML.

## Page-Break Pitfall: Long Sections Causing Orphan Pages

Academic papers are denser than proposals or editorials — long body paragraphs + italic lists + numbered sections can easily overflow pages and create near-empty orphan pages.

**Symptom:** `PDF has N+1 pages` when you expected N. Page N has only the last 2-3 lines of a section, page N+1 has the next section.

**Fix sequence (in order of effectiveness):**

1. **Shrink section heading margins** — `margin: 32px 0 16px` → `margin: 22px 0 12px` saves ~10px per heading
2. **Shrink body paragraph margins** — `margin-bottom: 14px` → `margin-bottom: 11px` saves ~3px per paragraph
3. **Shrink running-header bottom margin** — `margin-bottom: 36px` → `margin-bottom: 28px` saves ~8px per page
4. **Shrink list item padding** — `padding: 4px 0` → `padding: 2px 0` saves ~2px per list item
5. **Re-render and re-inspect** — repeat until page count matches expectation

If after all tightening the page count is still off by one, the section genuinely needs two pages — split it intentionally rather than fighting WeasyPrint's break logic.

## Workflow

1. Build HTML in `/tmp/<filename>.html` using the academic template
2. `weasyprint <filename>.html <filename>.pdf`
3. Render each page to PNG via `/opt/homebrew/bin/python3` + PyObjC Quartz
4. Inspect each page with `vision_analyze` — check for overflow, footer collision, orphan pages
5. If orphan pages exist, tighten heading + paragraph margins, re-render, re-inspect (1-2 iterations)
6. Run the **verbatim phrase check** before declaring done
7. Copy final PDF to `~/Desktop/`

## Known Limitations of Academic Layouts in WeasyPrint

- Drop caps via `::first-letter { float: left }` crash — inline the first letter manually
- No automatic widow/orphan control beyond WeasyPrint's defaults
- No running headers/footers — each page's footer/page-number must be inlined as `position: absolute` content
- Hyphenation is conservative; long words may push line lengths unevenly
- Complex CSS selectors (`:has()`, `:is()`) may fail — stick to class selectors

## Worked Example: Beyond the Language Model (2026-07-24)

7-page academic paper PDF. Distinct from the editorial manifesto in every respect:

| Aspect | Editorial (AI Lab) | Academic (Paper) |
|---|---|---|
| Paper | Warm off-white `#faf8f4` | Pure white `#ffffff` |
| Body line-height | 1.65 | 1.7 |
| Section headings | Left-aligned, 28pt | Centered, 12.5pt |
| Page numbers | Plain numerals "05" | Em-dash numerals "— 5 —" |
| Running header | Brand mark + page number | Paper title (caps) + author (italic) |
| Closing | Centered finale page + signature | Declaration box with left border |
| Use case | Vision / alignment | Scholarly position / citation |

Same WeasyPrint pipeline, completely different design language. The user explicitly said "do not change even one word" — drove the verbatim-text verification pattern. The final PDF passed 46/46 phrase checks.

## Decision Tree (Updated)

```
PDF deliverable needed
├── Just formatted text?                  → markdown-to-pdf.md (pandoc + weasyprint)
├── Has client branding, diagrams, cover? → html-css-design-rich-pdf.md
├── Long-form editorial / manifesto?      → editorial-manifesto-pdf.md
├── Two-audience variants of one template?→ audience-variants.md
├── Academic / working paper / formal scholarly document?
│                                          → THIS FILE (academic-paper-pdf.md)
├── Strict verbatim text ("don't change a word")?
│                                          → THIS FILE + the verbatim verification pattern
├── Edit text in existing PDF?            → nano-pdf.md
└── Extract text / split / merge?         → ocr-and-documents.md
```