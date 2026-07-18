---
name: document-project
description: Analyze this project's codebase and create or update CLAUDE.md so it accurately documents the project. Use when the user runs /document-project, asks to "document the project", "update the docs", "refresh CLAUDE.md", or after a significant structural change (new models, routes, migrations, modules, dependencies) when project documentation may be stale.
---

# Document Project

Keep `CLAUDE.md` at the project root an accurate, current description of this codebase. This skill is idempotent: running it repeatedly should converge on an accurate document, not append duplicate content.

## Steps

1. **Check whether `CLAUDE.md` exists at the project root.**

2. **Survey the current codebase** regardless of whether the file exists. At minimum, check:
   - `composer.json` / `package.json` (or equivalent manifest) for framework, language version, and dependencies.
   - Top-level directory structure (`app/`, `routes/`, `database/migrations/`, `resources/views/`, `tests/`, etc. — adjust to whatever this stack actually uses).
   - `app/Models/` (or equivalent) vs. what controllers/services actually reference — flag models/classes that are referenced but don't exist yet, and vice versa.
   - `routes/*.php` (or equivalent routing config) — which controllers/endpoints are actually wired up vs. dead code that exists but isn't reachable.
   - `database/migrations/` — which tables actually exist vs. what the code assumes exists.
   - `.env` / `.env.example` for stack choices (DB driver, queue driver, cache driver) — don't read secrets, just config keys.
   - Test directories — what's covered vs. only default/example tests.
   - Any duplicate class names, commented-out "old" implementations left in place, or other WIP markers worth calling out as known issues.
   - Recent git history (`git log --oneline -20`, `git status`) for context on what's actively in flux.

3. **If `CLAUDE.md` does not exist**, create it with these sections (adapt names/order to what's actually useful for this project; don't force empty sections):
   - `## Overview` — one paragraph: what this project is, its stack, and its current maturity (skeleton vs. active product).
   - `## Current state / work in progress` — anything half-built, wired-but-broken, or duplicated; call out known issues explicitly (e.g., colliding class names, missing migrations for referenced models, unwired routes).
   - `## Structure` — a short directory map with one-line annotations, not an exhaustive file listing.
   - `## Dev commands` — how to install, run, test, and lint, taken from actual manifest scripts, not generic boilerplate.
   - `## Conventions` — only project-specific conventions actually observable in the code (naming, layering, where business logic lives). Omit if there's nothing beyond framework defaults yet.

4. **If `CLAUDE.md` already exists**, update it in place rather than rewriting from scratch:
   - Re-verify every factual claim in the existing file against the current codebase (file paths, class names, wired/unwired routes, migrations, dependency versions).
   - Correct anything stale or wrong.
   - Add sections/notes for new code that isn't documented yet (new models, controllers, routes, migrations, modules).
   - Remove "current state / WIP" notes once the underlying issue is resolved (e.g., once a duplicate class is renamed, once routes are wired, once migrations land) — don't let stale warnings accumulate.
   - Preserve any manually-written sections that aren't derivable from the code (e.g. deployment notes, external service context, team conventions) unless they're now contradicted by what you observe.
   - Keep the "Keeping this file current" pointer to this skill at the bottom.

5. **Report a short summary** of what changed (or confirm nothing needed updating) — don't just say "done."

## Non-goals

- Don't rewrite `README.md` — that's user-facing/framework boilerplate, a different audience from `CLAUDE.md`.
- Don't document implementation trivia that's better read from the code itself (e.g. don't transcribe every method signature). Optimize for what a future Claude Code session needs to orient quickly, not exhaustiveness.
- Don't invent structure or conventions that aren't actually present yet just to fill out a section.
