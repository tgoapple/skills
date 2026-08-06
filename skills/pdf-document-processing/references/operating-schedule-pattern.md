# Operating Schedule / 12-Month Planner Pattern

A reusable structure for creating comprehensive 12-month operational schedules for labs, teams, or independent research operations. This is the pattern used for the TGO Autonomous Systems Lab Operating Schedule (v0.1, July 2026).

## When to Use

- User asks for an "operating schedule", "12-month planner", "operational blueprint", "roadmap with weekly plans"
- The request includes a mix of: annual overview, quarterly objectives, monthly goals, weekly planners, and review sections
- The document is explicitly a **living planner** — updated monthly or quarterly, not static
- The user says things like "something you update every week for years" or "operational blueprint rather than a to-do list"

## Document Structure

### Annual Overview (1 page)
A 12-row table mapping each month to: theme, key objectives, public engagement targets. Follow with hardware checkpoint reminder boxes.

### Quarterly Objectives (1 page per quarter)
Four pages, one per quarter. Each page has:
- Quarter label + theme
- 4 content boxes: Research, Agent Harness Engineering, Public Presence, Lab Development
- Each box has 3-5 actionable bullet points

### Monthly Sections (1-2 pages per month)
Each month follows this structure:

| Component | Content |
|-----------|---------|
| **Theme** | One-line thematic label (e.g. "Harness Foundation", "Research Sprint") |
| **Objectives** | Priority-ordered table (P1/P2/P3) with category labels |
| **Research** | Specific paper progress, reading targets, experiments |
| **Engineering** | Concrete engineering tasks, architecture reviews, prototyping |
| **Public Engagement** | Presentations, workshops, LinkedIn articles, community |
| **Administration** | Documentation, manual updates, process improvements |
| **Weekly Planner** | 4-week table: Week, Priority, Major Goal, Estimated hours |
| **Monthly Review** | Tick-box checklist for end-of-month achievements and lessons |
| **Adapt to Industry Changes** | Grey alert box: what to monitor in the AI landscape this month |

Two-column layout for monthly pages: objectives/research/engineering in left column, public/admin/planner/review in right column.

### Closing Page (1 page)
Lab branding + statement about the document being an evolving record.

## Tone & Style (Gary's Preferences)

These apply to any operational planning document for the TGO Autonomous Systems Lab:

- **Write like an operations manager** running a small but ambitious research lab. Professional but not corporate.
- **Avoid corporate jargon.** No "leverage", "synergise", "circle back", "deep dive" — just say what you mean.
- **Avoid motivational language.** No "we're going to crush it", "let's smash this quarter". The work should speak for itself.
- **Everything should feel achievable.** Each month should have 4-6 objectives at most. Don't overload weeks. Estimated hours per week: 3-8h depending on holiday/event load.
- **Prioritise consistency over speed.** Steady progress every week beats bursts of intensity followed by burnout.
- **No unrealistic targets.** If the user says "~1 presentation/month" and there are 12 months, put ~12 presentations across the year. Don't assume more.
- **Useful bare minimums.** Each section should be brief enough to actually read and act on. A weekly planner entry is "Major Goal + Est. hours" — not a full project plan.
- **Flexibility baked in.** Every month has an "Adapt to Industry Changes" section. The roadmap should change when the industry changes.
- **Print-friendly.** The PDF is meant to be printed, reviewed weekly, and annotated by hand. Leave space for manual checkmarks and notes.

## HTML+CSS Architecture (for WeasyPrint)

### Page and Layout

```css
@page {
  size: A4;
  margin: 0;
  @bottom-center {
    content: counter(page);
    /* page numbers on all pages except cover */
  }
}
@page :first { @bottom-center { content: none; } }
```

### Cover Page

Dark background (`#0a1a2b`), centred, with:
- Eyebrow label (letter-spaced, small, muted)
- Large title (32pt, light weight with `<strong>` for emphasis)
- Subtitle line
- Thin rule divider
- Meta info (date range, version)

```html
<div class="cover">...</div>
.cover {
  page-break-after: always;
  display: flex; flex-direction: column;
  justify-content: center; align-items: center;
  height: 297mm; background: #0a1a2b; color: #fff;
}
```

### Quarter Divider Pages

Dark background page breaks between sections and quarter groups:
- `page-break-after: always`
- Same dark background as cover but simpler: label + short theme line

### Monthly Page Layout

Use a two-column flex grid:

```css
.month-grid { display: flex; gap: 16pt; }
.month-grid .col { flex: 1; }
```

Left column: objectives table, research, engineering
Right column: public engagement, admin, weekly planner, review boxes, adapt section

### Objectives Table

Compact table with category labels:

```css
.obj-table td { padding: 3pt 6pt; border-bottom: 1px solid #eee; }
.obj-table .cat { color: #889; width: 2.5cm; font-size: 7.5pt; text-transform: uppercase; letter-spacing: 1pt; }
```

### Weekly Planner Table

Full-width with priority highlighting:

```css
.week-table th { background: #0a1a2b; color: #fff; font-size: 7.5pt; }
.week-table .w-num { font-weight: 700; text-align: center; }
.week-table .w-pri { background: #fffbe6; } /* priority week highlight */
.week-table td { padding: 4pt 6pt; border-bottom: 1px solid #ddd; }
.week-table tr:nth-child(even) td { background: #f9f9f9; }
```

### Review Box

Bordered box for monthly/quarterly review checklists:

```css
.review-box { border: 1px solid #ddd; padding: 10pt 12pt; page-break-inside: avoid; }
.review-grid { display: flex; gap: 12pt; }
.review-grid .col ul { list-style: none; }
.review-grid .col ul li { padding: 2pt 0; border-bottom: 1px dotted #eee; }
```

### Adapt Box

Grey alert box for industry-change monitoring:

```css
.adapt-box {
  background: #f5f7fa; border-left: 3px solid #4a7a9a;
  padding: 8pt 10pt; font-size: 8pt; page-break-inside: avoid;
}
```

### Hardware Checkpoint Box

Dashed-border, centred, muted text:

```css
.hw-box { border: 1px dashed #aaa; padding: 8pt 10pt; font-size: 8pt; text-align: center; color: #666; }
```

### Page Footer

Inline on each content page (not on cover/dividers):

```css
.page-footer-text {
  position: absolute; bottom: 1cm; left: 2cm; right: 2cm;
  font-size: 7pt; color: #aaa; border-top: 1px solid #eee;
  text-align: center;
}
```

## Priority Conventions

- **Priority 1** — Must complete this month. Non-negotiable.
- **Priority 2** — Should complete. Important but can slip to next month.
- **Priority 3** — Good to have. Nice-to-improve rather than critical.

## Estimated Hour Conventions

- Presentation prep: 6-8h (varies by topic familiarity)
- Paper sprint (full draft): 8h
- Architecture review: 4-6h
- Engineering sprint: 5-7h
- Content writing (LinkedIn article): 2-3h
- Monthly review/retro: 3-5h
- Holiday/light weeks: 3h

## Monthly Review Checkboxes

Each month ends with a tick-box review:

```html
<div class="review-box">
  <h3>Achievements</h3>
  <ul>
    <li>☐ Presentation delivered</li>
    <li>☐ Paper progress made</li>
    <li>☐ Engineering milestone hit</li>
  </ul>
</div>
```

These are intentionally left as unchecked HTML (print-friendly). The user fills them in by hand each month.

## Confirmed Dates Handling

Embed confirmed dates directly into the relevant month's section (not into the annual overview):
- Bold the date inline (e.g. `<strong>6 Aug:</strong> Presentation`)
- Add a note under Public Engagement
- The annual overview table gets a "Public" column with one-line notes

## What NOT to Do

- Don't put every objective in every month — 12 months of identical "do research, do engineering" is noise, not a plan. Each month needs a distinct character.
- Don't assume dedicated premises. Treat the "move to dedicated premises in ~12 weeks" as an optional milestone. Don't mention it in the schedule unless it happens.
- Don't overload any single week with more than 8-10h of lab work. Real life and day jobs exist.
- Don't use progress bars, charts, or other visual widgets that won't survive regeneration. Tables and checkboxes are the right level of fidelity.
- Don't assume new hardware purchases. Include hardware checkpoint boxes asking "Has hardware become the bottleneck?" — only recommend upgrades when the answer is yes.

## Generation Command

```bash
source /tmp/pdf-venv/bin/activate
DYLD_LIBRARY_PATH=/opt/homebrew/lib \
  python3 -m weasyprint \
  schedule.html \
  ~/Desktop/ai-lab-operating-schedule.pdf
```

## Version Scheme

Same as the operating manual: `v0.1`, `v0.2` for drafts, `v1.0` for first stable/public. Bump on meaningful replan/restructure, not on minor corrections.

## Relationship to operating-manual-pattern.md

These two documents serve different purposes and are complementary:

| Aspect | Operating Manual | Operating Schedule |
|--------|-----------------|-------------------|
| What it captures | Static truth — who, what, how | Dynamic plan — when, in what order |
| Update cadence | As-needed (when things change) | Monthly/quarterly (cyclical) |
| Sections | Mission, roster, stack, projects | Annual overview, quarterly objectives, monthly weeks |
| Tone | Authoritative reference | Operational planning |
| Sections like | "Current tech stack", "Agent roster", "Version history" | "Weekly planner", "Monthly review", "Adapt to industry changes" |
