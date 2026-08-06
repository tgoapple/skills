---
name: obsidian-vault
description: Search, create, and manage notes in the Obsidian vault with wikilinks and index notes. Use when user wants to find, create, or organize notes in Obsidian.
---

# Obsidian Vault

## Vault location

`/Users/tgo/Desktop/NottsAI Vault/`

## Structure

The vault uses folders for organization:
- `Agents/` — Agent profiles (Selene, Lyra, Amelie, Zer0ne, Pi, Nicole, Lea), skills inventory, conventions
- `Strategies/` — Trading strategies (Amelie strategies)
- `Sessions/` — Daily session logs with trade records
- `Daily Notes/` — Auto-created daily notes (cron at 6am)
- `Projects/` — Project documentation per folder
- `Dashboards/` — Dashboard references
- `Research/` — Architecture reports, PDF extracts, research notes

## Entry point

- Start at **Home.md** — the index linking everything

## Naming conventions

- **Title case** for all note names
- Use folders for categories (Agents, Strategies, Sessions, etc.)
- Links and index notes cross-reference everything

## Linking

- Use Obsidian `[[wikilinks]]` syntax: `[[Note Title]]`
- Notes link to dependencies/related notes at the bottom
- Index notes are just lists of `[[wikilinks]]`

## Workflows

### Search for notes

```bash
# Search by filename
find "/Users/tgo/Desktop/NottsAI Vault/" -name "*.md" | grep -i "keyword"

# Search by content
grep -rl "keyword" "/Users/tgo/Desktop/NottsAI Vault/" --include="*.md"
```

Or use Grep/Glob tools directly on the vault path.

### Create a new note

1. Use **Title Case** for filename
2. Place in the appropriate folder (Agents/, Strategies/, Projects/, Research/, etc.)
3. Write content clearly — use `[[wikilinks]]` to connect related notes
4. If documenting an agent capability or skill, add a note in [[Skills Inventory]]

### Daily notes

Auto-created at 6am via cron into `Daily Notes/YYYY-MM-DD.md`. Contains session log table for trade tracking.

### Skills documentation

When loading new skills (from repos, creation, etc.), document them in:
- `Agents/Skills Inventory.md` — full table of what each agent has
- Home.md — link from the relevant section

### Find related notes

Search for `[[Note Title]]` across the vault to find backlinks:

```bash
grep -rl "\\[\\[Note Title\\]\\]" "/Users/tgo/Desktop/NottsAI Vault/"
```

### Find index notes

```bash
find "/Users/tgo/Desktop/NottsAI Vault/" -name "*Index*"
```
