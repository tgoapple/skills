# Browser-Style Keynote Deck → PDF (16:9, One Slide Per Page)

Use this when the user wants a **presentation deck** (keynote, talk, pitch) that's *meant to be viewed in a browser* (full-screen, scroll-snap, animations) but ALSO needs a PDF deliverable (one slide per page, 16:9). Examples: a personal talk template, a sales pitch deck, a conference submission deck.

This is distinct from `html-css-design-rich-pdf.md` (which is A4-printable portrait PDFs for client deliverables — proposals, brochures, reports). A deck is full-bleed landscape; a proposal is sized for paper.

## What the user is asking for

When the user inputs a full slide-by-slide outline (titles, subtitle lines, visual directions per slide) and asks for "the visual deck" or "the slides" or "build me a talk deck", they want:

- One section per slide, each slide is a full viewport in the browser
- Apple-keynote / OpenAI-keynote aesthetic: dark theme, generous whitespace, minimal text, geometric accents
- A PDF fallback where each slide is one page, 16:9
- Scroll-snap on the browser version so the deck behaves like a real deck
- Subtle animations (fade-up on entry, hover states on cards)

The user provides the script. Your job is to make it look like a keynote.

## The HTML Architecture

```html
<style>
  @page { size: 1280px 720px; margin: 0; }  /* 16:9 in CSS pixels */

  html, body { background: #0b0d12; color: #fff; overflow-x: hidden; }
  body { scroll-snap-type: y mandatory; scroll-behavior: smooth; }

  .slide {
    width: 100vw;
    height: 100vh;
    min-height: 720px;
    scroll-snap-align: start;
    position: relative;
    display: flex; flex-direction: column;
    justify-content: center; align-items: center;
    padding: 50px 80px;
    background: var(--bg);
    overflow: hidden;
    page-break-after: always;  /* PDF: each slide is one page */
    break-after: page;
    box-sizing: border-box;
  }
</style>

<body>
  <nav class="progress" id="progress"></nav>  <!-- right-edge dot nav -->
  <section class="slide title-slide">...</section>
  <section class="slide center-slide">...</section>
  <section class="slide">...</section>
  ...
</body>
```

Adding `<script>` for keyboard nav (`↑/↓/PageUp/PageDown`) and click-to-jump on the progress dots is a small touch that makes the browser version feel like a real deck.

## Page Count Magic Number

The test: PDF page count must equal HTML slide count. If it's off by one or two, an invisible overflow is splitting a slide across two pages.

**Diagnose:**
```bash
/opt/homebrew/bin/python3 -c "
from Quartz import PDFDocument
from Foundation import NSURL
doc = PDFDocument.alloc().initWithURL_(NSURL.fileURLWithPath_('deck.pdf'))
print(f'Pages: {doc.pageCount()}')
"
```
Compare with `grep -c '<section class="slide' deck.html`.

**Fixes — apply in this order until page count matches:**

1. **Tighten global typography** — drop `h1` from 84px → 64px, `h2` from 56px → 44px, `lede` from 26px → 22px. Most slides immediately reclaim ~15% vertical space.
2. **Shrink the worst-offending slide's content**:
   - Grid cards: `padding: 22px 24px` → `padding: 16px 20px 18px`, gap 20px → 16px, max-width 1100px
   - Skill lists: `padding: 8px 0` → `padding: 3px 0`, font-size 14px → 13px
   - Long checklists: `padding: 16px 0` → `padding: 9px 0`, font-size 22px → 18px
3. **Reduce slide padding** — `padding: 80px 100px` → `padding: 50px 80px`
4. **Compact the demo slide** — if a slide has a hub-spoke diagram + transition text, use `height: 340px` for the diagram, not 440px
5. **The slide-16 pitch finale** — drop `font-size: 80px` to `64px` for the "future isn't one super AI" type two-line statements

**Iterate 2-3 times.** Each pass is fast because the rebuild + page-count check is 5 seconds.

## Pixel-to-PDF Gotcha

Browsers render at 96 DPI. WeasyPrint converts `width: 100vw` to `100% of page width`. If you set `@page { size: 1280px 720px }`, WeasyPrint renders the page as 1280×720 **CSS pixels** but the actual PDF page is measured in points (1pt = 1/72 inch). The result: PDF page = 960×540 points (1280×720 at 96 DPI = 13.33×7.5 inches converted to points = 960×540). The aspect ratio is preserved (16:9), which is what matters.

**Don't expect the PDF page dimensions to match the CSS pixel values.** Expect 16:9. That's why vision_analyze on rendered pages works — the aspect ratio is right.

## The Accent-Rule Centering Trap

```css
.accent-rule {
  width: 64px;
  height: 2px;
  background: var(--accent);
  margin-bottom: 32px;  /* PITFALL: no `margin: 0 auto` */
}
```

A block element with `width: 64px` and no `margin: 0 auto` will sit **left-aligned** inside its parent even when the parent has `text-align: center`. The accent rule will appear top-left of the title even though the title is centered. Fix: `margin: 0 auto 32px`.

## Visual Elements That Work

- **Hub-and-spoke** for "your AI team" diagrams — 1 center circle + 4 satellite circles at top/right/bottom/left, labels in each
- **Convergence diagram** for "models → harness" — 6 chips at fixed positions, SVG `<line>` elements from each chip to a central circle. Set `viewBox` and `preserveAspectRatio="xMidYMid meet"` on the SVG
- **3×2 or 3×3 card grids** with circular avatar, name, role in accent color, skills list — use `min-height: 32px` on the role slot to keep card heights aligned when roles wrap to 2 lines
- **Timeline** with blue dots, accent-gradient vertical line, time label in caps, event name in serif
- **Strikethrough → replacement** for "old → new" beats — `text-decoration: line-through` on the old, accent color on the new

## Visual Elements That Don't Work in WeasyPrint

- `aspect-ratio: 1` (icon cells collapse) — use explicit `width` + `height` instead
- `inset: 0` on absolute elements (silently ignored in some configurations) — use `top: 0; left: 0; right: 0; bottom: 0`
- `backdrop-filter` (silently ignored, harmless warning)
- `box-shadow` in some edge cases (silently ignored)
- `@keyframes` animations (rendered statically — fine for the PDF, fine for browsers, but no motion in PDF)

## Content Discipline (Lessons From Real Sessions)

The rendering architecture above is necessary but not sufficient. The visual deck can render perfectly and still be wrong. The following content pitfalls all fired in real sessions — each one cost a correction round.

### 1. NEVER Invent Entities That Don't Exist in the User's World

LLMs default to "fill in the plausible-sounding gap" when the user hasn't named something. In a deck where the user supplies the outline, this manifests as: inventing agent names, inventing product names, inventing statistics, inventing team members. The user catches these immediately because they know their world; they don't know what you invented.

**Pattern observed (2026-07-24):** The user asked for an AI-team slide. They gave explicit names for the team: Nicole, Pi, Selene, Lyra, Amelie, Zer0ne. The agent loop invented "Orbit" as a placeholder in the hub-and-spoke diagram. The user correction was: "Orbit does not exist" — followed by "multiple mistakes, it full of AI SLOP." The deck had to be rebuilt from scratch.

**Rules:**
- If the user supplies a name, use it. Don't paraphrase, don't synonym-replace, don't "improve."
- If the user does NOT supply a name, ask. Don't invent.
- This applies to: agent names, product names, job titles, department names, team-member names, customer names, company names, statistics, quotes, dates, events. Anything where the wrong value is a factual error.
- Generic labels are fine when the user hasn't specified ("Specialist 1", "Team Member A") — they're not invented, they're placeholder.

### 2. Don't Repeat the Same Point Twice on One Slide

When the slide has a lede line AND a visual element that says the same thing, the audience reads it twice. The visual should *show* what the lede *says*, not restate it.

**Pattern observed (2026-07-24):** A slide on "AI will perform work" had:
- Lede: "It will perform work."
- Visual: a "Question → Answer" struck-through pair, with "Perform work" in blue below.

The "Perform work" appeared twice. The user noticed: "you have said ai will perform work twice." The visual was redundant — the lede already made the point.

**Rules:**
- The lede TELLS the audience something. The visual SHOWS them. If they say the same thing, drop one.
- Strike-through pairs work for transformation beats ("old approach → new approach") where the two lines are different. They do NOT work for "make a statement visually" beats — that's just the statement, repeated.
- If the visual is just decoration ("five verb pills" with no new content), ask whether the slide needs the decoration at all. Often the lede is enough.

### 3. Reveal Slides Must Not Spoil Themselves

If the talk has a reveal moment ("and this is actually what I'm already running"), the slides BEFORE the reveal must not name the entities that the reveal exposes. The audience should feel the talk is hypothetical until the reveal lands.

**Pattern observed (2026-07-24):** The user asked for a deck where the reveal is "I already have an AI team doing this for me." The earlier build had:
- Slide 3 (hub-and-spoke): "Nicole, Lyra, Amelie, Selene" as the spokes — names shown long before the reveal slide
- Slide 6 (eyebrow): "Nicole's morning briefing" — tagged the entity before the reveal

The user correction: "remove any direct reference to any of my agents before the reveal slide." The fix was: replace names with generic labels on early slides ("Specialist 1 / 2 / 3 / 4"), use generic phrasing ("our agent has prepared the day", "the morning briefing") until the reveal slide lands.

**Rules:**
- Before the reveal: use generic phrasing ("the system", "the agent", "the harness", "the team", "Specialist N") OR describe the concept without naming entities.
- The reveal slide: drop the names. "On my own computer, my team communicating via Telegram..." — the audience realises the abstract is now concrete.
- After the reveal: the team list, the workflow details, the specific names — all unlocked.
- **Test:** if a slide early in the deck would let the audience identify any specific name/agent/company that's supposed to be revealed, the reveal is spoiled.

### 4. Preserve the Accent Even When the Line Is Soft

When the user explicitly asks for a line in accent colour (electric blue), keep it there. Do not "drop the colour" because the line reads softly to you. The user reads their own deck out loud; they know what accent they want.

**Pattern observed (2026-07-24):** When replacing a punchy line ("Not because of one new AI model. Because of how AI works together.") with a softer one ("Let's consider what that might look like."), I dropped the accent colour to match the softer tone. The user correction: "no dont frop the blue."

**Rules:**
- Accent colour is a per-request decision, not a per-line softening heuristic.
- If the user didn't ask to drop the accent, keep it.
- If unsure whether to keep or drop the accent on a line, keep it. The user will tell you to remove it if they want it removed.

## Working Style

- **The user provides the full outline** — slide titles, subtitle lines, visual directions, and design brief. They don't want you to ask 4 questions about palette. Pick and execute.
- **"Go with what you think is best, we can edit if necessary"** is the standard hand-off. Don't ask clarifying questions about palette or layout — pick one and ship.
- The deliverable is two files: the HTML (browser-experience source) and the PDF (printable / shareable). Default location: `~/Desktop/`. Filename: kebab-case of the deck title with `.html` and `.pdf` extensions.
- Keep the iterative rendering loop tight: write → render → page-count → vision_analyze 2-3 worst slides → fix → repeat. Each iteration is fast.

## Quick Verification Checklist

After the deck is built, check:

1. **PDF page count == HTML slide count.** If not, see the "Fixes" section above.
2. **Look at the title slide, the densest slide, and the closing slide** in vision_analyze. If those three look right, the rest probably does too.
3. **Spot-check that `page-break-after: always` is on `.slide`** — without it, the page count is unpredictable.
4. **The accent rule is centered** on slides that use it (margin: 0 auto).
5. **No content is cut off at the bottom** of any slide. If the closing line of a slide is barely visible, the slide is overflowing.

## When NOT to Use This

- User wants a "proposal" or "report" — use `html-css-design-rich-pdf.md` (A4 portrait, printable)
- User wants a "whitepaper" or "long-form document" — use `editorial-manifesto-pdf.md` or `academic-paper-pdf.md`
- User wants a real .pptx file — out of scope; convert HTML deck to PDF and share that, or use a real PowerPoint tool
