# Permissions

`.claude/settings.json` carries a `permissions` block scoped to exactly what the
documentation-automation workflow (the generator, its hooks, its skill) needs —
nothing broader. This page records what's allowed, what's explicitly denied,
and why, so the reasoning doesn't have to be re-derived later.

## Allowed

| Rule | Why |
|---|---|
| `Bash(python tools/generate_docs.py*)` | The doc generator itself (`--source`/`--output`/`--force` all covered by the prefix wildcard). This is the core automated action the whole workflow exists to run. |
| `Bash(php tools/hooks/post_edit_docs.php*)` | The `PostToolUse` hook script that triggers doc regeneration after PHP edits under `app/`. Pre-approved so it can also be invoked directly (as done during testing in the hook's setup) without a prompt each time. |
| `Bash(vendor/bin/pint*)` | The formatter the existing `PostToolUse` hook already runs automatically after every PHP edit. Pre-approving it avoids a redundant prompt for something that already runs unattended on every edit. |
| `Bash(php artisan scribe:generate*)` | Regenerates the Scribe API reference docs. Read-only with respect to source code — it only writes to `.scribe/`. |
| `Bash(python -m py_compile*)` | Syntax-checks the generator package after changes. No side effects beyond producing `.pyc` cache files. |

## Explicitly denied

These aren't things the doc-generation workflow would ever need — they're
denied outright so a future broadening of the allow list (e.g. someone adding
`Bash(git *)` for convenience) can't accidentally reintroduce them:

| Rule | Why |
|---|---|
| `Bash(rm -rf*)` | No automated step here ever needs recursive force-delete. |
| `Bash(git push*)` | Pushing is a deliberate, human-confirmed action — never something a doc/format hook should trigger as a side effect. |
| `Bash(git reset --hard*)` / `Bash(git clean*)` | Both discard working-tree state; nothing in this workflow should ever need to. |
| `Edit(vendor/**)` | Composer-managed; hand-edits would be silently lost on the next `composer install` and mask real dependency issues. |
| `Edit(.env)` | Holds local secrets/config; no doc-generation or formatting step has any legitimate reason to touch it. |

## What's deliberately *not* pre-approved

`mkdocs build`/`mkdocs serve` and general `git`/`composer`/`npm` commands are
left out of `allow` on purpose — they're manual dev commands, not part of the
hook- or skill-triggered automation, so they stay in the normal
prompt-before-running flow rather than being blanket-approved.

## Where this is enforced

- **`allow`/`deny`** in `.claude/settings.json` govern what Claude Code (this
  session, or any future one on this repo) can run without a permission
  prompt.
- **Hooks** (`.claude/settings.json`'s `hooks.PostToolUse`) run outside this
  permission system entirely — they're executed directly by the harness, not
  through the Bash tool — which is why the hook script itself doesn't need an
  `allow` entry to *fire automatically*; the entry above is only for
  *manually* invoking it.
- **The `/generate-docs` skill** (`.claude/skills/generate-docs/SKILL.md`) has
  its own narrower `allowed-tools: Bash(python tools/generate_docs.py)` and
  `disable-model-invocation: true`, so Claude can never trigger it on its own
  — only a human typing `/generate-docs` can.
