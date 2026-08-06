# Editorial / Manifesto PDF (Long-Form Typography)

Companion to `html-css-design-rich-pdf.md`. Covers a **third design class** that emerged from the 2026-07-23 AI Lab Statement of Intent: long-form editorial / manifesto PDFs where the design language is serif typography, generous whitespace, pull-quotes, and chapter dividers — not the dark-hero corporate-proposal pattern.

## When to Use This Pattern vs. The Proposal Pattern

| Signal in the user's request | Pattern |
|---|---|
| "business proposal", "pitch deck", "brochure", "one-pager" | Proposal (`html-css-design-rich-pdf.md`) |
| "whitepaper", "report with diagrams", "client deliverable" | Proposal (`html-css-design-rich-pdf.md`) |
| "manifesto", "statement of intent", "vision document", "essay", "editorial", "long-form" | **Editorial (this file)** |
| "personal beliefs", "position paper", "founding document" | **Editorial (this file)** |
| Two-audience variants of the same template | Audience variants (`audience-variants.md`) |
| Single document with serif type, pull-quotes, section breaks | **Editorial (this file)** |

Editorial = "the document is meant to be read slowly on purpose". Proposal = "the document is meant to be skimmed and acted on".

## Visual Language

Editorial PDFs lean on **typography and whitespace**, not on diagrams or icon grids. The visual hierarchy is:

1. **Serif body type** — Georgia or Times New Roman. Sets a substantial, considered tone. Sans-serif body (Helvetica) feels too transactional.
2. **Warm off-white paper background** — `#faf8f4` or similar. Pure white feels clinical; off-white feels like a printed page.
3. **Single accent colour** — usually deep navy (`#0a2540`) for headings, rules, eyebrow text, pull-quote borders. Sparing use of anything else.
4. **Italic body** — editorial writing relies on italics for the reflective voice, not just for emphasis. Many paragraphs should be `font-style: italic`.
5. **Pull-quotes with left border** — the strongest sentences get visual weight: large italic serif text with a 2px navy border on the left.
6. **Chapter / section dividers** — full-page breaks with a small italic "Part One/Two/Three" eyebrow + massive serif title + thin navy rule. The whitespace *is* the design.
7. **No diagrams, no icons, no colour blocks** — none of that belongs here. If you need a visual element, use a numbered/italic list, a pull-quote, or just whitespace.

## Typography Scale (pt, for A4)

```
Cover title (stacked):  72-80pt
Section divider title:  48-56pt
Section heading:        24-28pt
Pull-quote:             16-20pt
Lede paragraph:         13-14pt
Body paragraph:         11-12pt
Eyebrow / label:        8-9pt (sans-serif, letter-spaced 3-4px)
Page footer:            8pt
```

Use `pt` not `px`. Line-height 1.5-1.7 for body, 1.15-1.25 for display headings.

## Page Architecture

```html
<div class="page section-divider">
  <div class="num">Part One</div>
  <h2>Beyond the<br>Language Model.</h2>
  <div class="accent-line"></div>
</div>

<div class="page">
  <div class="page-content">
    <div class="eyebrow">Part One</div>
    <h1 class="section-title">Beyond the<br>Language Model</h1>
    <div class="section-rule"></div>

    <p>Body paragraph...</p>

    <div class="pull-quote">
      In my view, this is where the next generation of innovation will emerge.
    </div>

    <p>Body paragraph continues...</p>

    <div class="page-footer">
      <span>Brand · Document Title</span>
      <span class="pgnum">05</span>
    </div>
  </div>
</div>
```

```css
@page { size: A4; margin: 0; }

:root {
  --navy: #0a2540;
  --ink: #1a1a1a;
  --body: #2c2c2c;
  --paper: #faf8f4;
  --rule: #d8d3c7;
  --accent-soft: #8a9bb4;
}

body {
  font-family: 'Georgia', 'Times New Roman', serif;
  color: var(--body);
  font-size: 11pt;
  line-height: 1.65;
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
  padding: 64px 72px 80px;   /* generous top + side margins */
  height: 100%;
  position: relative;
}

.section-divider {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 80px;
}
.section-divider .num {
  font-style: italic;
  color: var(--accent-soft);
  margin-bottom: 24px;
}
.section-divider h2 {
  font-size: 56pt;
  font-weight: 400;
  line-height: 1;
  color: var(--navy);
}

.pull-quote {
  margin: 28px 0;
  padding: 28px 0 28px 32px;
  border-left: 2px solid var(--navy);
  font-size: 18pt;
  line-height: 1.35;
  color: var(--navy);
  font-style: italic;
}
.pull-quote strong {
  color: var(--navy);
  font-weight: 700;
  font-style: normal;
}
```

## Component Patterns

### Italic manifesto list (the "Memory. / Knowledge. / Reasoning." rhythm)

When the user provides a list of items meant to be read as a manifesto cadence (each one a single word or short phrase, italicised, navy, stacked), use this:

```html
<div style="margin: 28px auto;">
  <div style="font-size: 13pt; font-style: italic; color: var(--navy); padding: 6px 0; border: none;">Memory.</div>
  <div style="font-size: 13pt; font-style: italic; color: var(--navy); padding: 6px 0; border: none;">Knowledge.</div>
  <div style="font-size: 13pt; font-style: italic; color: var(--navy); padding: 6px 0; border: none;">Reasoning.</div>
  ...
</div>
```

This reads as a poem — each line is a beat. Don't bullet-list or grid these; the vertical stacking is the point.

### Numbered academic list (01–10 italic numerals)

For "principles", "skills to learn", "areas to cover" lists that benefit from numbered markers without bullets:

```html
<ul class="item-list">
  <li>AI architecture</li>
  <li>Agent development</li>
  ...
</ul>
```

```css
.item-list {
  list-style: none;
  counter-reset: item;
  margin-left: 32px;
}
.item-list li {
  counter-increment: item;
  padding: 8px 0 8px 36px;
  position: relative;
}
.item-list li::before {
  content: counter(item, decimal-leading-zero);
  position: absolute;
  left: 0;
  font-style: italic;
  color: var(--accent-soft);
}
```

### Horizontal-rule belief list (for "I believe..." statements)

```html
<div class="belief-list">
  <div class="belief">I believe that...</div>
  <div class="belief">I believe that...</div>
  ...
</div>
```

```css
.belief {
  padding: 16px 0 16px 28px;
  border-top: 1px solid var(--rule);
  position: relative;
}
.belief:last-child { border-bottom: 1px solid var(--rule); }
.belief::before {
  content: '';
  position: absolute;
  left: 0;
  top: 22px;
  width: 14px;
  height: 1px;
  background: var(--navy);
}
```

The first belief should NOT be bolded; the last belief SHOULD be bolded as the "above all" emphasis (the user often literally writes "Above all, I believe..." — make that one bold).

### Centered finale page (closing statement + signature)

```html
<div class="page finale">
  <div class="finale-mark">Closing</div>
  <h2>What we can do<br>together.</h2>
  <p>Italic body...</p>
  <p>Italic body...</p>
  <p><strong>If we achieve that, then [subject] will have fulfilled its purpose.</strong></p>
  <div class="signoff">
    Author Name
    <small>Title · Organization</small>
  </div>
</div>
```

## No-Image-Gen Fallback (when FAL_KEY is missing)

If the image generation tool fails with `Missing requirements: FAL_KEY environment variable is not set`, **don't try to work around it by installing the missing key**. Substitute CSS-styled HTML and inline SVG instead:

- **Hero illustrations**: use radial gradients + CSS shapes (e.g. `.hero-art { background: var(--fog); border-radius: 50%; }` with positioned overlay elements)
- **Section imagery**: use coloured backgrounds, gradients, and typographic emphasis instead of literal images
- **Diagrams**: SVG icons + CSS Grid (already covered in the main `html-css-design-rich-pdf.md`)
- **Decorative elements**: rule lines, drop caps (manually inlined, not `::first-letter`), oversized punctuation, italic manifesto lists

This actually produces **better PDFs** than raster images: SVGs and CSS render crisply at any zoom level and don't bloat file size. Treat the no-image-gen constraint as a feature, not a limitation — most editorial PDFs don't need photography.

## WeasyPrint Gotchas Specific to Editorial Layouts

1. **`::first-letter` with float: left crashes WeasyPrint** with an assertion error in `float_layout`. If you want a drop cap, inline it manually:

   ```html
   <p class="lede"><span style="font-size: 56pt; float: left; line-height: 0.85; padding: 6px 8px 0 0; color: var(--navy);">A</span>rtificial intelligence represents one of the most significant technological shifts of our time.</p>
   ```

   The CSS `::first-letter` selector + float is what's broken. Inline floats work fine.

2. **Italic + bold combination on pull-quotes** — `font-style: italic` on the parent + `font-style: normal; font-weight: 700` on `<strong>` inside renders correctly. WeasyPrint handles the inheritance cleanly.

3. **Stack-list italic items** — when an item has both `font-style: italic` and inline `border: none; padding: 6px 0`, make sure the parent doesn't have `border-bottom: 1px solid var(--rule)` that would create unwanted rules between items.

4. **`letter-spacing` on eyebrows** — `letter-spacing: 3-4px` + uppercase + small font creates the small-caps section labels that signal editorial structure. Don't go above 5px or it stops being readable.

## Workflow

Same as the proposal pattern:
1. Build HTML to `/tmp/<filename>.html`
2. `weasyprint <filename>.html <filename>.pdf`
3. Render each page to PNG via `/opt/homebrew/bin/python3` + PyObjC Quartz
4. Inspect each page with `vision_analyze` — check for overflow, footer collision, orphan pages
5. Fix layout issues, re-render, re-inspect (iterate 2-3 times is normal)
6. Copy final PDF to `~/Desktop/`

## Known Limitations of Editorial Layouts in WeasyPrint

- Drop caps via `::first-letter { float: left }` crash — inline the first letter manually
- No automatic widow/orphan control beyond WeasyPrint's defaults
- No running headers/footers — each page's footer must be inlined as `position: absolute` content
- Hyphenation is conservative; long words may push line lengths unevenly
- Complex CSS selectors (`:has()`, `:is()`) may fail — stick to class selectors

## Worked Example: AI Lab Statement of Intent (2026-07-23)

13-page editorial PDF. Distinct from the corporate proposal pattern in every respect:

| Aspect | Proposal (Build Day) | Editorial (AI Lab) |
|---|---|---|
| Palette | Navy + teal accent | Navy + warm paper, single accent |
| Body type | Helvetica Neue sans-serif | Georgia serif |
| Cover | Dark gradient hero | Off-white with massive serif title |
| Sections | Flow diagrams, stat cards, MVP grids | Italic manifesto lists, pull-quotes, chapter dividers |
| Tone | Skim-and-act | Read-slowly |
| Use case | Sales / engagement | Vision / alignment |

Same WeasyPrint pipeline, completely different design language. The audience-variants pattern (swap palette + body copy on a template) does **not** apply across this boundary — editorial and proposal are different templates, not variants of one another.