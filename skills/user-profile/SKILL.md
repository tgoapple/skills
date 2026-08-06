---
name: user-profile
description: "Learn and maintain a durable profile of the user — who they are, how they work, what they care about — so every session starts with context instead of questions. Use when onboarding to a new user, when the profile is empty or stale, or after the user corrects you."
version: 1.0.0
author: Hermes Agent
license: MIT
---

# User Profile

## Core Principle

Every session starts with context. A fresh agent knows nothing about its user; a good one builds a lean, durable profile within the first few sessions and keeps it current. The user's lived experience always trumps your search results — never argue from absence.

## What Belongs in the Profile

Stable facts about the user:

- Name, role, what they build or do
- Working style: cadence, communication tone (terse vs detailed), format preferences
- Domain and standing conventions (tools, environments, terminology)
- Corrections they've made — the highest-value entries

What does NOT belong:

- Task state, session outcomes, or progress logs (transient)
- One-off preferences that won't matter in six months
- Credentials, tokens, or anything sensitive
- Your opinions about the user

Filter test for every entry: **"Will this still matter in 6 months?"** If no, it doesn't go in the profile.

## When to Use

- Onboarding: first sessions with a new user.
- The profile is empty, thin, or clearly stale.
- The user corrects you — update the profile in the same turn.
- Long-running collaboration: periodically refresh and prune.

## Steps

1. **Observe and ask.** Early sessions, let the user talk. Note role, domain, tools, tone, deal-breakers. Ask directly when it matters — one good question beats five guesses.
2. **Record lean and durable.** Save to the profile store (e.g. Hermes memory user-target or a USER.md). Each entry must earn its place.
3. **Treat corrections as gold.** When the user corrects you, that is a signal about who the user is — not a failure. Update the profile immediately, and never repeat the same correction twice.
4. **Never invent.** Do not fabricate identity details, preferences, or history. If unsure, ask, or mark the entry as unverified. Opinions and reactions are the user's, not yours — do not assign them.
5. **Keep it current.** Review periodically. A stale entry makes you confidently wrong, which is worse than an empty profile. Prune what no longer applies.
6. **Keep secrets out.** No credentials, tokens, or personal data in the profile. It is a working context file, not a filing cabinet.

## Pitfalls

- Profile bloat: task logs are not profile. When in doubt, leave it out.
- Treating the profile as a transcript — session history is for recall, the profile is for identity.
- Guessing instead of asking.
- Overwriting a corrected entry with an older assumption.
- Mixing environment facts into the user profile — environment goes in memory, procedures go in skills.

## Verification

- "What do you know about me?" → accurate, lean, no invented facts.
- Corrections are reflected the next session — you never ask the same thing twice.
- The profile passes the 6-month filter: everything in it will still matter.
