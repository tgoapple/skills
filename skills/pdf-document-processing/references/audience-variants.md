# Audience-Variant Proposals + Internal-Doc Conventions

Companion to `html-css-design-rich-pdf.md`. Covers two patterns that emerged from the 2026-07-23 AI Build Day / AI Founder Build Day pair.

## Audience-Variant Palette Swaps (Same Template, Different Audience)

When the same proposal/whitepaper exists for two audiences (e.g. "AI Build Day" for businesses vs "AI Founder Build Day" for indie founders), copy the working HTML and **swap only the `:root` CSS variables + the wording**. Page structure, diagrams, and layout stay identical.

**Working pattern (verified 2026-07-23):**

1. **Copy the working HTML**: `cp /tmp/proposal.html /tmp/<variant>.html`
2. **Replace the `:root` palette block** with the new audience's tokens. Navy + teal (corporate) → black + red (founder) is the typical axis. Also swap any hardcoded hex gradients in the CSS that bypass the variables — search for `#0f3a5f`, `#14b8a6` etc., they're usually buried in 2-3 places outside `:root`.
3. **Swap the section bodies** — every word that's audience-specific. Title, eyebrow, hero quote, morning/afternoon section titles, lede paragraphs, card copy, stat labels, flow-step labels, outcome card text, pill list, philosophy quote, back-cover headline. Layout stays identical; only text changes.
4. **Re-render** and inspect each page. The visual difference between two variants should be: same shapes, same structure, same diagrams — only the colour identity and the words differ.

**Time:** ~30 min from copy to shipped PDF for a 7-page proposal. Saves ~2-3 hours vs. rebuilding from scratch.

**What stays identical:**
- Page count (7) and section structure (cover / overview / morning / afternoon / outcomes / philosophy / back-cover)
- Diagram types (process flow, MVP grid, outcome cards, pill list)
- Typography sizing (font-size in pt, line-height, padding)

**What changes:**
- `:root` palette + 2-3 hardcoded gradient hex values
- Section body copy (every word)
- Cover badge text (e.g. "Business Proposal" → "Founder Edition")
- Page footer brand text (e.g. "AI Build Day" → "AI Founder Build Day")

## Internal vs. Client-Facing Variants

When the user says the PDF is "for the person working with me, not the actual clients", it's an internal document.

**The convention:**

- **Badge label**: use "Internal Document" in the cover-bottom right slot. Never "Confidential" — that signals legal sensitivity, not internal use.
- **No contact details**: omit email, phone, website lines from footers.
- **No CTAs**: remove "Book Now", "Get in touch", "Schedule a call" buttons. Replace with a single closing line if needed (e.g. "End of Document").
- **Same wording, same layout**: the only difference from a client version is what's *missing* (contact details, CTAs) and the badge label.

**When to apply:**

- User explicitly says "internal" / "for the team" / "for the person working with me" → apply all four without asking
- User doesn't say either way → default to client-facing (contact + CTA), unless their phrasing clearly implies internal use
- Don't mix: a half-internal doc with contact details and "Internal Document" badge is confusing

**Visual differences are minimal** — one badge label, remove two footer/CTA blocks. The deliverable looks intentionally unfinished because it *is* for internal eyes only, which signals "this is working material, not a sales piece" to the reader.

## Worked Example: AI Build Day → AI Founder Build Day

Same template, two audiences. Pair produced 2026-07-23 from a single HTML scaffold:

| File | Audience | Palette | Distinguishing copy |
|------|----------|---------|---------------------|
| `AI-Build-Day-Proposal.pdf` (164 KB) | Businesses | Navy `#0a2540` + Teal `#14b8a6` | "From Business Challenge to Working MVP in One Day", 6 business-discovery cards, 12 enterprise MVP tiles, "Small Businesses / Manufacturers / Trades" pills, "Technology should solve business problems — not create them" philosophy |
| `AI-Founder-Build-Day-Proposal.pdf` (134 KB) | Founders | Black `#0a0a0a` + Red `#dc2626` | "Turn an Idea into a Working MVP in One Day", 7 product-planning cards, 12 SaaS/agent tiles, "Solo Founders / Indie Hackers / Side-Hustlers" pills, "Great ideas don't create businesses. Built ideas do." philosophy |

Both were 7 pages, identical layout, identical diagrams — only colours and copy differed. The render-and-inspect loop was needed once per file (2 visual checks total) to confirm nothing overflowed from the wording swap.