# Dev Commands

## Application

- `php artisan serve` — run the app locally
- `composer install` — install PHP dependencies
- `npm install && npm run dev` — install/run frontend assets (Vite)
- `php artisan migrate` — run migrations
- `php artisan test` / `vendor/bin/phpunit` — run tests
- `vendor/bin/pint` — code style fixer (Laravel Pint, dev dependency; also runs automatically after Claude Code edits PHP files via a `PostToolUse` hook)

## Documentation site (this site)

```bash
# one-time setup
python -m venv .venv
.venv/Scripts/activate   # Windows; use `source .venv/bin/activate` on macOS/Linux
pip install -r requirements.txt

# day to day
mkdocs serve    # live-reloading local preview at http://127.0.0.1:8000
mkdocs build --strict   # build the static site, fail on warnings (broken links, nav issues)
```

Pushing to the branch configured in `.github/workflows/docs.yml` (currently `main` — adjust to your actual default branch) builds and publishes this site to GitHub Pages automatically.
