# Operating Manual / Institutional Documentation Pattern

A reusable structure for creating comprehensive multi-section lab, team, or project operating manuals as PDFs. This is the pattern used for the TGO Autonomous Systems Lab Operating Manual (v0.1).

## When to Use

- User asks for a "lab operating manual", "team handbook", "project operating manual", "institutional bible", "single source of truth" document
- The document needs to capture: who/what the team is, what they run, what they're building, where they're going, and what they've learned
- The document is explicitly a *living* record — expected to grow and be updated over time

## Document Structure

### Core Sections (13-section pattern)

| # | Section | Content |
|---|---------|---------|
| 1 | Mission & Philosophy | Mission statement, core principles, research domains |
| 2 | Team Roster | Every person/agent with role, framework, platforms, domains — styled as individual cards |
| 3 | Technology Stack | LLM providers, infrastructure frameworks, tools & services — in tables |
| 4 | Architecture | System diagrams (ASCII), architecture decision rules, communication layer |
| 5 | Annual Roadmap | Quarter-by-quarter theme + key objectives |
| 6 | Quarterly Objectives | Tracked goals with owner and status badges |
| 7 | Active Research Projects | Project breakdown with component-level status tracking |
| 8 | Paper Pipeline | Ideas to drafts to publications pipeline table |
| 9 | Presentation & Workshop Schedule | Upcoming talks and workshops table |
| 10 | Software Projects | All active repos and tools with owner + status |
| 11 | Version History | Version table for each major component |
| 12 | Research Log & Experiment Register | Sequentially numbered experiments with hypothesis, result, status |
| 13 | Lessons Learned | Permanent record of every build, talk, experiment failure — styled as callouts |

### Optional Additional Sections

- Governance / Decision-making process
- Communication protocols
- Onboarding guide
- Security & access policies
- Budget / resource tracking

## HTML+CSS Architecture (for WeasyPrint)

Use the HTML+CSS+weasyprint approach from `html-css-design-rich-pdf.md`. The operating manual adds these specific patterns:

### Cover Page

Full-page cover with centered layout. Use `page-break-after: always` and `display: flex; flex-direction: column; justify-content: center; align-items: center; min-height: 22cm`. Include: lab name, title, subtitle, version badge, date/author/classification metadata.

### Table of Contents

A `page-break-after: always` div with a styled list of links. Use `toc-section` and `toc-sub` CSS classes for hierarchy. WeasyPrint supports internal `#id` links.

### Agent Roster Cards

Use a flex-wrap grid of styled cards, not a table. Each card has: name (h3), role (muted), framework/platform, domains. Use `page-break-inside: avoid` to keep cards intact. Agents that aren't agents (advisors, humans) go in a standalone section below the grid, not in a card.

### Status Badges

Small inline labels using `span.status` classes: `.active` (green), `.pending` (orange), `.draft` (blue), `.completed` (purple). These appear in tables and Q&A sections.

### Architecture Diagrams

Use `<pre>` blocks with ASCII art, not images. Keep diagrams simple and readable at 8.5pt monospace. PNG diagrams are an option if ASCII becomes unwieldy, but prefer ASCII for version-control friendliness.

### Callouts for Lessons Learned

Use a `div.callout` with `border-left` accent. Sub-variants: `.warning` (red border, red-tinted background), `.tip` (blue border, blue-tinted). Apply `page-break-inside: avoid` so callouts don't split across pages.

### Tables with Styling

Tables use dark headers, alternating row backgrounds (`nth-child(even)`), compact padding. Set `page-break-inside: avoid`. WeasyPrint handles full-width tables reliably.

### Page Footer

A small footer on the last page (or every page if using `@page @bottom-center`) with document name, version, date, lab name.

## Status Badge Conventions

- **active** (green) — currently being worked on
- **pending** (orange) — not started, planned
- **draft** (blue) — idea phase, not yet actionable
- **completed** (purple) — finished and documented

## Living Document Workflow

1. Keep the `.html` source file as the editable version (save alongside the PDF on Desktop)
2. The `.pdf` is the distribution format
3. When corrections come in (roster changes, new projects, updated lessons learned):
   - Patch the HTML source (specific sections only)
   - Re-render with weasyprint
   - Bump the version number
4. Version scheme: `v0.1`, `v0.2` for drafts, `v1.0` for first stable/public release
5. The HTML source is the edit master; the PDF is regenerated on each update

## Generation Command

```
source /tmp/pdf-venv/bin/activate
DYLD_LIBRARY_PATH=/opt/homebrew/lib \
  python3 -m weasyprint \
  source.html \
  ~/Desktop/manual.pdf
```

See `references/markdown-to-pdf.md` for the DYLD_LIBRARY_PATH note (macOS Homebrew quirk with ctypes and glib/pango).

## Example

The TGO Autonomous Systems Lab Operating Manual (v0.1, July 2026) was the first document produced with this pattern. It contains 13 sections across 22 A4 pages, rendered from a 38KB HTML source.
