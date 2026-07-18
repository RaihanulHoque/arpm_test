# arpm_test

## Overview

A Laravel 11 skeleton application (based on `laravel/laravel`) that has not been substantially customized yet. The only application-specific work present is an in-progress **order listing refactor exercise** in `app/Http/Controllers/`, which is not yet wired into routes or backed by real models/migrations.

- **Framework:** Laravel `^11.9`, PHP `^8.2`
- **Frontend build:** Vite `^5.0` (default Laravel/Vite scaffold, no custom assets yet)
- **Database:** MySQL (`DB_CONNECTION=mysql` in `.env`) — only the framework's default migrations exist (`users`, `cache`, `jobs`)
- **Testing:** PHPUnit `^11.0`, default `ExampleTest` only (Feature + Unit)

## Current state / work in progress

`app/Http/Controllers/` contains **two controllers that both declare `class OrderController`**:

- `OrderController.php` — heavily commented version with an "OLD CODES" block showing an original N+1-query implementation left in place for comparison, plus notes on the eager-loading fix applied.
- `NewOrderController.php` — a cleaner rewrite of the same logic (eager loads `customer` and `items.product`, uses `withCount('items')`, computes total amount / last-added-to-cart timestamp / completion status, sorts by `completed_at`).

**Known issue:** both files declare the same class name (`OrderController` in the `App\Http\Controllers` namespace). Loading both will cause a PHP class-redeclaration fatal error — one needs to be renamed (e.g. `NewOrderController`) or removed before this code can run.

Neither controller is functional yet because:
- `routes/web.php` only defines the default `/` welcome route — no route points at either controller.
- The models referenced (`App\Models\Order`, `Customer`, `CartItem`, `Product`) do not exist under `app/Models/` (only `User.php` is present).
- No migrations exist for `orders`, `customers`, `products`, `cart_items`, or their relationships.
- The `orders.index` Blade view referenced by both controllers does not exist under `resources/views/`.

## Structure

```
app/
  Http/Controllers/   Controller.php (base), OrderController.php, NewOrderController.php (WIP, see above)
  Models/              User.php only
  Providers/           AppServiceProvider.php
routes/
  web.php              default welcome route only
  console.php
database/
  migrations/          default users/cache/jobs tables only
resources/views/
  welcome.blade.php    only view present
tests/
  Feature/, Unit/      default ExampleTest only
tools/
  generate_docs.py     CLI entrypoint for the doc generator (see Documentation below)
  doc_generator/       generator package: config, cache, claude_client, generator
docs/                  MkDocs Material site — hand-maintained reference (see Documentation below)
  index.md, non-technical/, user-guide/, technical/, api/
config/scribe.php       Scribe config — generates API reference from routes/controllers
.scribe/                Scribe's generated intermediate output (do not hand-edit)
mkdocs.yml, requirements.txt   MkDocs site config + Python deps
.github/workflows/docs.yml    builds & deploys the MkDocs site to GitHub Pages on push to main
```

## Dev commands

- `php artisan serve` — run the app locally
- `composer install` — install PHP dependencies
- `npm install && npm run dev` — install/run frontend assets (Vite)
- `php artisan migrate` — run migrations
- `php artisan test` / `vendor/bin/phpunit` — run tests
- `vendor/bin/pint` — code style fixer (Laravel Pint; also runs automatically after Claude Code edits a `.php` file via the `PostToolUse` hook in `.claude/settings.json`)
- `php artisan scribe:generate` — regenerate the API reference docs (`.scribe/`) after routes/controllers change
- `pip install -r requirements.txt && mkdocs serve` — live-preview the docs site at `http://127.0.0.1:8000`; `mkdocs build --strict` to build (fails on broken links/nav)
- `python tools/generate_docs.py` — regenerate the per-file source summaries (see Documentation below); also runs automatically after Claude Code edits/writes a file under `app/**/*.php` via the second `PostToolUse` hook in `.claude/settings.json` (`tools/hooks/post_edit_docs.php` filters to that scope, `2>/dev/null || true` so a doc-gen failure never blocks the edit)

## Conventions

- Standard Laravel conventions apply (PSR-4 autoloading: `App\` → `app/`, `Database\Factories\` → `database/factories/`, `Database\Seeders\` → `database/seeders/`).
- No other project-specific code conventions have been established yet beyond the framework defaults.

## Documentation

This project has three separate documentation surfaces — know which one you're touching:

1. **`docs/` (MkDocs site)** — the source of truth for humans: architecture, structure, current state/WIP, conventions, user guide, API overview. Add new pages under `technical/`, `user-guide/`, `non-technical/`, or `api/` as fits, and register them in `mkdocs.yml`'s `nav`. Hand-maintained — edit directly.
2. **Scribe (`config/scribe.php`, `.scribe/`)** — auto-generated HTTP endpoint reference, regenerated by running `php artisan scribe:generate`. Never hand-edit `.scribe/` output; edit `config/scribe.php` instead and regenerate.
3. **`tools/generate_docs.py`** (implementation in `tools/doc_generator/`) — LLM-based summarizer for PHP source (default `app/**/*.php`, override with `--source`). Writes to `docs/technical/source-reference.md` (`--output` to change) — it does **not** touch `README.md`; a content-hash cache (`tools/doc_generator/.cache.json`, gitignored) skips unchanged files, and `--force` bypasses it. Output is split into **Facts** (verifiable from the file) and **Inference** (speculation), never stated with equal confidence. See `docs/technical/generator-v1-review.md` for the v1 issues this fixed, and `docs/technical/plans/` for the Plan-Mode design doc.

This file (`CLAUDE.md`) is the AI-assistant orientation doc — keep it short and current rather than duplicating the full detail already in `docs/`; link out to a `docs/` page instead of inlining long explanations.

## Permissions

`.claude/settings.json` scopes Claude Code's `allow`/`deny` list to exactly
what the doc-generation workflow needs (running the generator, its hook
script, Pint, Scribe) and explicitly denies destructive/out-of-scope actions
(`rm -rf`, `git push`, `git reset --hard`, editing `vendor/` or `.env`). See
`docs/technical/permissions.md` for the full rationale per rule.

## Keeping this file current

Run the `document-project` skill (see `.claude/skills/document-project/`) after making structural changes — it re-scans the codebase and updates this file in place.
