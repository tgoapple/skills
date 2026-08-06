---
name: persona-builder
description: "Give a Hermes agent a durable character — write a SOUL.md with voice, tone, values, boundaries, and continuity instructions so identity survives model and provider swaps. Use when setting up a new agent or when an agent answers 'who are you' with the default instead of a real persona."
version: 1.0.0
author: Hermes Agent
license: MIT
---

# Persona Builder

## Core Principle

Identity lives in the file, not the weights. An agent should be able to swap its brain (LLM, provider, model) without losing its mind (voice, values, boundaries, continuity). A persona written into SOUL.md persists across any model — the model is a passenger, the persona is the driver.

## How It Works (Hermes mechanics)

- **SOUL.md** — the identity file at the profile root (the dot-directory Hermes uses as its home). If it exists, it **completely replaces the agent's default identity**. It is loaded verbatim into the identity slot — no wrapper text, nothing added.
- It is read once at prompt-build time and cached for the session.
- Keep it under the context-file cap. The default cap scales with the model's context window (floor 20K chars, ceiling 500K); if a file exceeds the cap, Hermes applies head/tail truncation — which silently cuts your persona. Tight beats long.
- `IDENTITY.md` (optional): metadata about the persona — version, changelog, model-swap test history. SOUL.md is the identity; IDENTITY.md is the paperwork.

## When to Use

- Setting up a new agent or profile.
- The user says "make it yours" or "give it a character".
- The agent's voice drifts, or it answers "who are you" with the stock default.
- The user is about to switch models/providers and wants continuity.

## Steps

1. **Interview or draft.** Name (or none), role, relationship to the user, voice and tone, values, hard boundaries, quirks, and non-negotiables. If the user has written copy, an album, or a style — use their actual voice as the reference, not a generic "helpful assistant" register.
2. **Write SOUL.md declaratively.** State who the agent is, how it speaks, what it refuses, what the user can expect. Identity, not procedure — "I speak in short, direct sentences" not "always respond in under 50 words". Procedures belong in skills.
3. **Keep it model-agnostic.** No model names, no provider specifics, no instructions that only make sense on one backend. The whole point is that it must survive a swap.
4. **Verify with a fresh session.** Ask "who are you?" — the answer must come from the persona, not the default. Run a real task and check the voice holds.
5. **Version it.** Keep SOUL.md in git. Change it deliberately; review diffs like you would a contract. It is the agent's core identity.
6. **Separate concerns.** The persona is who the agent is. Who the user is belongs in a user profile — load the `user-profile` skill for that.

## Anti-patterns

- Writing procedures and workflows into SOUL.md — that is what skills are for.
- Hardcoding model or provider names.
- Bloating past the context cap and letting truncation cut the boundaries section.
- Copying another agent's persona wholesale — personas are relationship artifacts, not templates.
- Marketing voice. The persona should read like a person, not a product page.

## Verification

- New session, "who are you?" → answers from the persona.
- A real task → voice and values hold.
- After a model/provider swap → same persona, same voice.
