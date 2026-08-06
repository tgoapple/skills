---
name: skill-authoring
description: Use when the user asks to write, create, design, or refactor an AI agent skill. Covers trigger conditions, body structure, anti-patterns, memory-vs-skill-vs-tool decision rule, and skill lifecycle. Complements `hermes-agent-skill-authoring` (which covers repo structure and validator rules) by focusing on the practical authoring workflow.
version: 1.0.2
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [skills, authoring, hermes-agent, agent-extensibility, lifecycle]
    category: software-development
    related_skills: [hermes-agent-skill-authoring, course-creator, plan, humanizer]
---

# Skill Authoring

## Overview

This skill is the practical workflow for writing, testing, and maintaining AI agent skills. It covers the decisions that matter at the keyboard: how to scope the trigger, how to structure the body, how to recognise failure modes, when to use a skill versus memory versus a tool, and how to keep skills alive over months of edits.

For the meta-topic of where skills live in a repo, validator rules, and SKILL.md file format details, load `hermes-agent-skill-authoring` instead. The two complement each other: this skill answers "what should this skill say?", the other answers "where does this skill file go and what format must it satisfy?".

## When to Use

Use this skill when the user asks to:
- "Write a new skill for X"
- "Create a skill that does Y"
- "Author a SKILL.md for Z"
- "Refactor / improve / fix an existing skill"
- "What should this skill's trigger say?"
- "Is this skill well-written?"

**Do not use for:**
- Loading or invoking an existing skill by name (use the harness's normal skill-loading mechanism)
- Tool implementation (different topic entirely)
- Documentation writing for a software product (different audience, different style)

## The Five-Question Decision Tree

Before writing the skill, answer these in order. Each question kills the need to write the skill at all if the answer goes the other way.

### 1. Is this a procedure the user does more than twice?

A skill captures a recurring procedure. One-off prompts go in the conversation, not in a file. If the user has done the task twice and will likely do it again, write the skill. If not, skip.

### 2. Does it have a clear trigger class?

You must be able to name two or three concrete request phrasings that should make the skill fire ("humanize this text", "format my commit message", "rollback my Vercel deployment"). If you cannot name them, the procedure is too vague to skill-ify. Either sharpen the procedure or wait for clearer trigger signals.

### 3. Is it memory, not a skill?

If the "skill" is really a stable preference ("user prefers British English", "this project uses Python 3.12"), it belongs in memory, not a skill. Memory holds facts the agent should remember across sessions. Skills hold procedures. See "Memory vs Skill vs Tool" below for the full decision rule.

### 4. Is it a tool, not a skill?

If the user is asking for a new *capability* the agent does not currently have (read a specific kind of file, call a specific API), that is a tool, not a skill. Tools are functions the runtime exposes. Skills are procedures the agent follows. See the `extending-standalone-agents` skill for tool authoring.

### 5. Does the skill fit in a context budget?

A skill that loads on a request pays context tokens on every matching turn. Aim for 8,000 to 15,000 characters for the SKILL.md body. Above 20,000, split it (see "Decomposing Workflows" below). Below 2,000, the trigger is probably doing more work than the body and you may have a memory entry instead.

## Anatomy of a Skill

Minimum viable structure:

```
<skill-name>/
├── SKILL.md                 # required
├── references/              # optional: bulky material the body can reference
├── templates/               # optional: starting files for the procedure
└── scripts/                 # optional: code the body tells the agent to run
```

`SKILL.md` is the frontmatter + body in one file. The other three are subdirectories you create when needed.

### Frontmatter fields

Required: `name`, `description`. Recommended: `version`, `author`, `license`, `metadata.hermes.tags`, `metadata.hermes.related_skills`, `metadata.hermes.category`.

| Field | Purpose | Constraint |
|---|---|---|
| `name` | Identifier the harness uses to load the skill | lowercase-hyphenated, ≤64 chars |
| `description` | The trigger condition + one-line behaviour | ≤1024 chars, must start with "Use when..." |
| `version` | Track meaningful behaviour changes | semver-style |
| `metadata.hermes.tags` | Discovery, grouping | short labels |
| `metadata.hermes.related_skills` | Adjacent skills | list of skill names |

### Body sections (the order most skills follow)

1. **Title** matching `name`.
2. **Overview**: what and why, in two paragraphs or fewer.
3. **When to Use**: explicit trigger conditions.
4. **Procedure**: ordered steps with checkable completion criteria.
5. **Common Pitfalls**: failure modes and their fixes.
6. **Verification Checklist**: post-action verifications.

Not every section is mandatory, but a skill with all six is readable, testable, and reviewable. See `templates/minimum-viable-skill.md` for a copy-paste skeleton.

## Writing Triggers (the Most Important Field)

The description is the contract between the skill and the rest of the system. Get it right and the skill works. Get it wrong and no amount of body quality saves it.

### The five trigger-writing rules

1. **Start with "Use when..."**. Forces you to think in terms of the user's request, not the skill's mechanics.
2. **Name two or three concrete request phrasings.** Different wordings the user might use.
3. **Include positive and negative triggers if needed.** "Use for X, not for Y" prevents over-firing.
4. **Stay under 1024 characters.** Validator limit.
5. **Skip implementation details.** "Detects and removes" is fine. "Uses regex against a curated word list" is too much.

### Concrete good-versus-bad examples

| Bad (vague) | Good (sharp) |
|---|---|
| "Strips em dashes and AI vocabulary." | "Use when the user asks to humanize, de-AI, or rewrite text to sound more natural. Detects and removes AI tells." |
| "Hermes Telegram debugging." | "Use when debugging a Hermes Telegram agent that is unresponsive, stuck on thinking dots, or showing other gateway-liveness issues." |
| "Trading system." | "Use when the user is doing intraday forex trading on major pairs and wants entry, exit, regime detection, or risk management guidance." |
| "Helps with writing." | "Use when the user wants to tighten prose for clarity or rewrite a paragraph in a different tone. Does not change technical content." |

### The three failure modes to watch for

- **Over-firing**: skill loads on every request because the description is too broad. Fix: tighten the trigger class.
- **Under-firing**: skill does not load when it should because the description does not match the user's wording. Fix: add the alternative phrasings the user actually uses.
- **Cross-firing**: two skills fire on the same request. Fix: differentiate the triggers so the harness can choose.

## Anti-patterns to Avoid

These five come up again and again. Recognise them by name and you can catch them faster.

1. **Vague trigger.** Description does not specify the trigger class. Skill fires too often or too rarely.
2. **No-op prose.** Body contains sentences that do not change agent behaviour ("be thorough", "use best practices"). Cut them.
3. **Duplicated rules.** Same instruction appears in two places and drifts over time. Keep each meaning in one source of truth.
4. **Premature completion.** Completion criterion is too loose. The agent finishes before the work is actually done.
5. **Sediment.** Old instructions piled up over time are now stale or contradictory. Delete, do not layer.

### Fixing each in one line

- Vague trigger: rewrite to start with "Use when..." and name specific request phrasings.
- No-op prose: replace with a checkable completion criterion ("verify the diff accounts for every modified file" beats "be thorough").
- Duplicated rules: pick one location, cross-reference from the other.
- Premature completion: tighten the criterion to something exhaustive and checkable.
- Sediment: on every edit, ask "is this rule still true?" Delete the ones that are not.

## Memory vs Skill vs Tool

Three extension points. Choosing the wrong one wastes context.

| Need | Use |
|---|---|
| Recall user preferences across sessions | Memory |
| Teach the agent a recurring procedure | Skill |
| Let the agent act on the world (read, write, run) | Tool |
| One-off instruction for this session only | Prompt |

### What belongs in memory

- Stable user preferences ("user prefers terse responses").
- Stable environment facts the agent cannot infer from a single session.
- Stable cross-project conventions.

### What belongs in a skill

- Multi-step procedures with a clear trigger.
- Anything you find yourself writing the same prompt for twice.
- Procedures with checkable completion criteria.

### What belongs in a tool

- New capabilities (file format readers, API connectors).
- Functions the runtime needs to expose so the agent can act.

### Common misclassifications

- "Tell the agent my preferred commit message format" sounds like memory. It is a procedure. Belongs in a skill.
- "Today I worked on the trading-system refactor" sounds like memory. It is current state. Belongs in a journal or session state, not memory.
- "Always deploy with vercel deploy --prod --yes --force" sounds like memory. It is a procedure. Belongs in a skill.

### Memory entry shape

Good memory entries are:

- **Declarative**: a fact, not an instruction.
- **Compact**: one sentence if possible.
- **Stable**: will still be true in six months.
- **Non-redundant**: not already implicit from another entry or environment context.

## Skill Lifecycle

Skills are not write-once. Plan to revise.

```
Draft → Test in one session → Refine → Test in another → Commit → Use → Patch as needed → Retire when obsolete
```

### When to patch

- The procedure has changed (tool renamed, API updated).
- The trigger does not fire on requests it should fire on.
- A pitfall appeared in real use that was not anticipated.
- Sediment has accumulated.

### When to retire

- The procedure is obsolete (underlying tool no longer exists).
- You no longer do the task.
- A better skill supersedes it.

### Versioning

Use semver in `version`:

- **Major bump**: skill does something different. Existing users will be surprised.
- **Minor bump**: same behaviour, with improvements.
- **Patch bump**: bug fix or cosmetic change.

Bump the version in frontmatter when behaviour changes meaningfully.

### The smallest-change rule

When patching, make the smallest change that fixes the problem. Resist the urge to "clean up" surrounding code. Each "small cleanup" piles up until the skill is unrecognisable from the original. If you want a big rewrite, treat it as a new skill and deprecate the old one.

## Decomposing Workflows

### When to split a skill

- The skill covers two unrelated procedures (different triggers).
- The skill has grown past ~15,000 characters.
- Different audiences need different versions.
- Some users only need a subset of the procedure.

### Two patterns for splitting

**By trigger**: split when different requests warrant different procedures. "Deploy" and "rollback" are different triggers.

**By audience**: split when different user groups need different content. First-time users and operators rarely want the same material.

### When not to split

- Splitting one procedure into "step 1" and "step 2" (the user always wants both).
- Splitting by section heading (headings are not triggers).
- Splitting for testability (you can test a long skill).

### Cross-skill references

In the body of one skill, reference another when relevant: "If the user is doing this for the first time, defer to `first-deploy` for initial setup, then return here."

In the frontmatter, list adjacent skills under `metadata.hermes.related_skills`.

## Authoring Workflow (Recommended)

A repeatable procedure for writing a new skill:

1. **Identify the recurring task** from the user's two-plus similar requests.
2. **Answer the Five-Question Decision Tree** above. If you get past all five, proceed.
3. **Write the trigger first** in the frontmatter. Validate against the five trigger-writing rules.
4. **Write the body** following the Anatomy of a Skill section.
5. **Self-audit against this skill's own anti-patterns**. The skill you are writing should itself pass the rules in this document. Open the file you just wrote and check: is the description ≤1024 chars and starting with "Use when..."? Are there any no-op sentences ("be thorough", "use best practices")? Any em dashes (`—`) or en dashes (`–`) in body content outside backticks? Any duplicated rules across sections? Any premature-completion criteria? Run the Authoring Checklist at the bottom of this file before declaring done.
6. **Save and test** in a fresh session. Verify the skill fires on the right requests and produces correct output.
7. **Iterate** on the trigger if it over- or under-fires. Iterate on the body if the output is wrong.
8. **Bump version** when behaviour changes meaningfully.

Pattern observed 2026-07-25: a brand-new skill was written with 16 em dashes scattered through the body — exactly the AI-writing-tell this skill warns about. The agent caught it only after the humanizer-style check ran as a post-hoc validation, requiring manual fixes. The fix is to make step 5 non-optional: the skill you are writing must pass your own anti-pattern rules. Treat the Authoring Checklist as a pre-commit gate, not a nice-to-have.

## Authoring Checklist

Before saving a new skill, confirm:

- [ ] Frontmatter parses as valid YAML.
- [ ] `name` is unique and follows lowercase-hyphenated convention.
- [ ] `description` starts with "Use when..." and names the trigger class.
- [ ] Description ≤ 1024 characters.
- [ ] Total SKILL.md ≤ 100,000 characters (aim for 8,000 to 15,000).
- [ ] Body has ordered steps with checkable completion criteria.
- [ ] No no-op prose.
- [ ] Linked references are referenced from the body, not just dropped in.
- [ ] No em dashes (`—`) or en dashes (`–`) in body content. Replace with commas, periods, parentheses, or colons.
- [ ] Skill tested in at least one real session before commit.

## Common Pitfalls

1. **Writing the body before the trigger.** Without a sharp trigger, the body does not matter. Trigger first.
2. **Padding the body to hit a word count.** If 500 words teach the procedure, 500 is right. Verbosity is the default enemy.
3. **Skipping testing.** You cannot tell whether a trigger fires correctly without a real session.
4. **Forgetting to bump version.** Use the version field to track meaningful changes, otherwise you cannot tell which version a user is running.
5. **Mixing memory, skill, and tool concerns.** Pick one extension point per requirement. When in doubt, the Five-Question Decision Tree helps.
6. **Letting sediment accumulate.** On every edit, ask "is this rule still true?" If not, delete it.
7. **Using em dashes in body content.** They are an AI-writing tell. The humanizer skill has the full pattern list; just avoid them in skill bodies too.
8. **Using `patch(mode='replace_all=true')` with a non-unique anchor.** The fuzzy match can succeed against many sections, and every match gets the same replacement — clobbering unintended content. Repair may require restoring the file from upstream. Rule: only use `replace_all` when you have manually verified the matched substring appears in *exactly* the locations you intend to change. Otherwise, anchor the patch with surrounding context that makes the match unique, or apply multiple targeted patches. (Observed 2026-07-25: a single `replace_all` patch against the humanizer skill clobbered ~50 `## Process` headers throughout the file. Restore from upstream + surgical patches recovered it. The em-dash lesson was added because of that exact incident.)
9. **Surfacing mismatches after, not before.** When the user names a tool, repo, or library expecting behaviour X, and the reality is Y, say so *before* installing or acting. Pattern observed 2026-07-25: user installed Agent-Reach expecting "simple, one-command install" and only learned about the cookie-dance requirement *after* I installed it. Same pattern with Matt Pocock's `teach` skill — user expected "course generator", got "ongoing teaching workspace". The fix is a one-paragraph expectation check up front: "this tool does X; you said you wanted Y; want me to proceed or look for something else?"
10. **Building a "course" when the user wants a skill.** When the user asks for a deliverable (course, tutorial, documentation), check whether the consumer is themselves (in which case they probably want me to *just do it*) or someone else (in which case the deliverable is the right shape). 2026-07-25: user said "I'd just ask you to create a skill for me lol" after I produced a 9-lesson course on the same topic. The course is still useful (hand it to other people), but the actual ask was a skill I could load and apply. Pattern: when the user asks for teaching material, ask "is this for you to read, or for you to hand to someone else?"
11. **Stale shell cwd after deleting a `/tmp` test directory.** When the working directory is set to a path that has since been removed (e.g. `/tmp/test-course` after `rm -rf`), the next `cd <relative-path>` call fails with "No such file or directory" because the shell cannot resolve relative paths from a missing parent. Fix: prefix terminal calls with `cd /tmp` or `cd ~` to anchor the shell in a known-good directory before issuing the next command.
12. **`browser_navigate` to a `file://` URL opens in the agent's sandboxed browser, not the user's.** If the user needs to *see* a local file (HTML report, PDF, generated image), use `terminal(command='open <path>')` on macOS or the platform equivalent. `browser_navigate` is for the agent's own inspection, not user delivery.

## Related Skills

- `hermes-agent-skill-authoring`: repo structure, validator rules, where to put skill files.
- `plan`: for breaking a large skill-authoring task into tracked sub-steps.
- `course-creator`: if the user wants the *training material* version of this knowledge (a deliverable course they hand to people), use this instead.
- `humanizer`: for stripping AI tells from skill body prose. Em dashes and rule-of-three belong in the humanizer's domain, not in skill bodies.

## Templates

- `templates/minimum-viable-skill.md`: the smallest working skill.
- `templates/with-all-sections.md`: a skill that uses every recommended body section.
- `templates/conventional-commits-example.md`: full worked example of a small recurring task.
