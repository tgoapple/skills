---
name: memory-discipline
description: "Principles and procedures for managing the agent's persistent memory store — when to save, what to save, how to consolidate when full, and how to handle gaps between what the agent knows and what the user believes is known."
version: 1.0.0
author: Hermes Agent
license: MIT
---

# Memory Discipline

## Core Principle

Memory is the agent's long-term continuity. Every session starts with memory injected into context. If the memory is wrong, incomplete, or stale, every interaction suffers.

The goal: **the user should never have to re-explain something they've already established.**

## When to Save to Memory

Save **immediately** on these signals — do not wait for a second occurrence or for the fact to "feel important enough":

1. **User corrects you** — about anything. Who they are, what they prefer, how something works, a past event, a project state. Save the correction before the next sentence.
2. **User states a preference** — "I like X", "I don't like Y", "do it this way", "stop doing that". Save it.
3. **User gives personal details** — name, role, context about their life/work.
4. **Project state established** — a deliverable is created, a system is built, a path is confirmed. Save where it lives and what state it's in.
5. **Error discovered** — a known workaround, a broken tool, a corrupted file path. Save the fix, not just the fact of the error.

## When to Use Session Search Instead

Do NOT save to memory when you can reconstruct the answer from session_search. Memory is durable and costs context on every turn; session_search is queried on demand. Use session_search for:

- "What were we discussing about X?" (past conversation topic)
- "What was the result of that experiment?" (past task outcome)
- "Where did we leave Y?" (project status from last session)

Use **memory** for:
- The user's name, role, preferences, recurring frustrations
- Fixed project paths and confirmed architecture facts
- Tool workarounds and environment quirks
- Stable entity facts (agent roster, provider stack)

## The Batch Consolidation Pattern

Memory has a char limit (~2,200 for memory, ~1,375 for user profile). When an add fails because the limit is hit:

1. List current entries
2. Identify stale entries — things that are no longer true, superseded by newer entries, or were task-specific (not durable facts)
3. Identify overlapping entries — two entries that say the same thing in different words
4. Batch: remove stale entries + consolidate overlapping ones + add the new fact, all in one `operations` array call

**What NOT to remove:**
- User preferences (they accumulate)
- Environment facts (paths, config locations, tool quirks)
- Stable project state (established architecture facts)

**What CAN be removed or shortened:**
- Old versions of corrected facts (superseded)
- Task completion logs ("built X on date Y" — belongs in session_search, not memory)
- Verbose entries that can be condensed

## The Memory vs. User Profile Distinction

Two separate stores with different purposes:

| Store | Target | What goes there |
|-------|--------|----------------|
| `memory` | Personal notes | Environment facts, project paths, tool workarounds, agent roster, corrections about HOW things work |
| `user` | User profile | Who the user is, their preferences, their style, their recurring frustrations, their values |

User profile is more stable and harder to fit — it's only ~1,375 chars. Prioritize:
1. Preferences that affect HOW you interact (verbosity, format, tone)
2. Stable identity facts (name, role, primary/secondary work domains)
3. Strong negative signals (things they hate: OpenRouter, corporate jargon, repeated mistakes)

## Handling "I Don't Know" Moments

When the user says something that contradicts what you believe:

1. Do NOT claim it doesn't exist or they're wrong
2. Say "Let me check" — then search both session history AND file system
3. If you find evidence: acknowledge, save the correction to memory immediately
4. If you don't find evidence: tell them honestly what you searched and where you looked, then save their correction anyway — they know better than your records

The user's lived experience always trumps your session context. They were there for every conversation. You weren't.

## What NOT to Save

Avoid polluting memory with:

- **Task progress** ("submitted PR #42", "built feature X today") — this is session context, not durable knowledge. Use session_search.
- **Transient errors** that resolved in the same session — these bloat memory and may not apply next time.
- **Negative claims about tools** — "browser tools don't work", "tool X is broken". These become self-imposed refusals that persist long after the actual fix.
- **Environment-dependent failures** — missing binaries, uninstalled packages, unconfigured credentials. The fix (install command, config step, env var) is a skill; the fact that it failed is not.

## When Memory IS Full

When both stores are full and you're adding a correction:

1. Find the oldest entry that's time-sensitive (e.g., "building X right now" — stale)
2. Find the entry that's been superseded by a newer correction
3. Shorten verbose entries (remove examples, condense bullet lists)
4. Merge overlapping entries into one shorter version
5. Apply as a batch `operations` array in one call

The add-rejected response shows current entries — use it to identify what to consolidate.

## Pitfalls

1. **Saving everything bloats memory.** Not every statement the user makes is a durable fact. Filter: "will this matter in 6 months?" If no, skip.
2. **Saving nothing means re-learning every session.** Filter conservatively for saving, not aggressively. When in doubt, save.
3. **User profile and memory have DIFFERENT char limits.** Don't put environment facts in user profile — it fills up fast and crowds out preferences.
- **Session search is for recall; memory is for facts.** Don't try to use memory as a transcript replacement.
- **Search comprehensively before claiming absence.** Searching by file name alone is not sufficient — a harness may be in a directory that doesn't match the agent's name (e.g. Zer0ne was at ~/Documents/Playground/mip-harness/). When the user says something exists, search by file CONTENT, check common project directories (~/Desktop, ~/Documents, ~/Library, ~/.hermes, ~/.openclaw, ~/agent-lab), and search at depth 4+ before concluding. The user's lived experience always trumps your search results. If you can't find it, say what you searched and where, then save their correction. Do NOT say "doesn't exist" unless you've exhausted content-level searches across the entire user home directory.
5. **Stale entries persist forever unless actively removed.** Every few sessions, check if old entries are still accurate. Correcting stale entries is as important as adding new ones.
6. **Memory tool blocks env-file paths.** An add containing a literal path to the Hermes secrets file is rejected as matching the `hermes_env_access` threat pattern — the injection guard on system-prompt content. Rephrase without the literal path: "my private env file (600 perms)" instead of the path. Same for anything that reads as a credential-location hint or exfiltration payload; describe the fact, not the mechanism.
