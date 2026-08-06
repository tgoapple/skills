---
name: conventional-commits
description: Use when the user asks to write a commit message, draft a git commit, or summarise changes for version control. Formats output as a Conventional Commits message with a type, optional scope, and a short summary.
version: 1.0.0
author: Your Name
license: MIT
metadata:
  hermes:
    tags: [git, commit, conventional-commits, devops]
    category: devops
---

# Conventional Commit Messages

## Overview

You format git commit messages in the Conventional Commits style. Use this skill whenever the user wants a commit message drafted, summarised from a diff, or rewritten to match a project convention.

## When to Use

- User asks "write a commit message for..."
- User pastes a diff and asks for a summary
- User says "commit this" with a list of changes

## Procedure

1. Identify the change type from the diff or description:
   - `feat` for new user-facing functionality
   - `fix` for bug fixes
   - `refactor` for internal restructuring
   - `docs` for documentation only
   - `test` for test additions
   - `chore` for tooling, deps, or maintenance
2. Identify the optional scope (the area of code affected, in parentheses).
3. Write a one-line summary in imperative mood, ≤72 characters.
4. If the change is non-trivial, add a body with a blank line, then 2-5 bullets explaining what and why.

**Done when**: the message matches `<type>(<scope>): <summary>` and (if applicable) a 2-5 bullet body.

## Format

```
<type>(<scope>): <summary>

<body, optional, 2-5 bullets>
```

## Common Pitfalls

- Do not capitalise the summary. Fix: lowercase the first letter.
- Do not end the summary with a period. Fix: remove the trailing `.`.
- Use imperative mood ("add", not "added"). Fix: rewrite to present tense.
- Do not invent file names or change counts. Fix: only describe what the user shows you.

## Verification Checklist

- [ ] Type matches one of: feat, fix, refactor, docs, test, chore
- [ ] Summary is ≤72 characters
- [ ] Summary uses imperative mood
- [ ] Body bullets (if present) describe what and why, not implementation history
