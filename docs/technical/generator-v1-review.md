# Documentation Generator — v1 Review

Critical review of the output produced by `tools/generate_docs.py` (run against
`app/**/*.php`, 5 files, written into `README.md`). Each source claim below was
checked by hand against the actual file it describes.

> **Resolved in v2** (see `docs/technical/plans/2026-07-18-doc-generator-v2.md`):
> output now goes to `docs/technical/source-reference.md` instead of
> overwriting `README.md`; summaries are split into Facts/Inference; scope and
> output path are CLI args; a content-hash cache skips unchanged files. This
> page is kept as the historical record of the v1 issues found.

## Accurate

Cross-checked line-by-line against `Controller.php`, `OrderController.php`,
`NewOrderController.php`, `User.php`, and `AppServiceProvider.php` — the
generator got the factual, verifiable claims right:

- Correctly identified that **both `OrderController.php` and
  `NewOrderController.php` declare the same class**, `App\Http\Controllers\OrderController` — a real fatal-error bug, not invented.
- Correctly spotted that `last_added_to_cart` re-queries the DB per order
  (`$order->items()->orderByDesc(...)->first()`) in **both** controllers,
  which defeats the eager loading (`with(['items','customer'])`) done two
  lines above it. This is a genuine, easy-to-miss bug and the tool caught it
  in both files independently.
- Correctly noted the commented-out `MustVerifyEmail` import in `User.php`,
  the exact `$fillable`/`$hidden`/`casts()` contents, and that
  `AppServiceProvider` is an untouched stub.
- Correctly flagged missing dependencies (`Order`, `Customer`, `CartItem`,
  `Product` models; `orders.index` view) referenced by both controllers.

## Vague / low-value filler

- Controller.php and NewOrderController.php sections both end with a
  speculative "**this could be a natural place to...**" / "**intended to
  replace...**" sentence. It reads like documentation but is editorializing —
  no comment or commit evidence in the file actually says one controller
  replaces the other; the tool inferred that from context. Not wrong, but it
  should be labeled as an inference, not stated as fact.
- "Historically (pre-Laravel 11 restructure) this class included
  `AuthorizesRequests`/`ValidatesRequests` traits" (in the `Controller.php`
  section) — true, but it's general Laravel framework knowledge from the
  model's training, not anything derivable from the file itself. This is the
  clearest **confident-hallucination-adjacent** pattern in the run: correct
  in this instance, but the prompt gives the model no way to distinguish "in
  this file" from "in general," so a future run on an unfamiliar framework
  version could confidently state something false the same way.

## Coverage gap (the one you flagged)

- **The script fully overwrites `README.md`** instead of updating a section
  in place. That destroyed the entire stock Laravel README — install
  instructions, links to Laravel docs, contributing guide, security policy,
  license — none of which the generator regenerates, because it only knows
  how to write a "Source Code Reference" block. Net effect: the repo no
  longer has any onboarding/setup instructions for a new developer. This is
  the highest-priority fix.
- Scope is hardcoded to `app/**/*.php` only — `routes/`, `config/`,
  `database/migrations/` are undocumented even though they're part of "the
  codebase."

## Improvements for v2

1. **Stop clobbering README.md.** Either (a) write generated docs to their
   own file (e.g. `docs/generated/source-reference.md`) and link it from
   README instead of replacing README's content, or (b) inject/replace only
   a clearly-delimited section of README (marker comments) while preserving
   the rest (install steps, license, etc.) verbatim.
2. Separate "facts extracted from this file" from "inference/opinion" in the
   prompt and output — e.g. a distinct `**Inference:**` line — so speculative
   claims ("this file is intended to replace X") aren't presented with the
   same confidence as verifiable ones ("this file eager-loads `customer`").
3. Expand scope beyond `app/` (routes, config, migrations) or make
   `SOURCE_DIR` a CLI argument instead of hardcoded.
4. Add idempotency/diffing so re-running on unchanged files doesn't re-spend
   an LLM call per file (relevant once this grows into a scheduled/automated
   tool per the later module steps).
