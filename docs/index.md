# arpm_test

A Laravel 11 skeleton application (based on `laravel/laravel`) that has not been substantially customized yet. The only application-specific work present is an in-progress **order listing refactor exercise** in `app/Http/Controllers/`, which is not yet wired into routes or backed by real models/migrations.

- **Framework:** Laravel `^11.9`, PHP `^8.2`
- **Frontend build:** Vite `^5.0` (default Laravel/Vite scaffold, no custom assets yet)
- **Database:** MySQL (`DB_CONNECTION=mysql` in `.env`) — only the framework's default migrations exist (`users`, `cache`, `jobs`)
- **Testing:** PHPUnit `^11.0`, default `ExampleTest` only (Feature + Unit)

See [Current State & WIP](technical/current-state.md) for what's in progress, [Project Structure](technical/structure.md) for a directory map, [Dev Commands](technical/dev-commands.md) to get running locally, and [Conventions](technical/conventions.md) for coding conventions. For the full picture, also see [Architecture](technical/architecture.md), the [User Guide](user-guide/viewing-orders.md), the [Non-technical Overview](non-technical/overview.md), and the [API Reference](api/orders.md).

!!! note "Relationship to CLAUDE.md"
    The project also has a `CLAUDE.md` at the repo root, maintained by the `document-project` Claude Code skill. That file is optimized for quickly orienting an AI coding assistant in a single pass. This site is the human-facing, long-form counterpart — update both when the project changes structurally.
