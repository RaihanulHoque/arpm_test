from pathlib import Path

DEFAULT_SOURCE_DIRS = [Path("app")]
DEFAULT_OUTPUT_PATH = Path("docs/technical/source-reference.md")
CACHE_PATH = Path("tools/doc_generator/.cache.json")

PROMPT_TEMPLATE = """You are documenting a Laravel PHP file for a developer-facing reference doc.
Write a concise Markdown summary (no top-level heading) in two labeled parts:

**Facts:** only what is directly verifiable by reading this file — its purpose,
key methods and what each does, imports, structure. Do not guess at intent
beyond what the code itself shows.

**Inference:** anything speculative — why the file might exist, how it might
relate to other files, notable behavior/TODOs/issues you suspect but can't
fully confirm from this file alone. Omit this part entirely if you have
nothing speculative to add.

Keep the whole thing under 200 words combined. Do not repeat the raw source
back. Output only the documentation itself — no meta-commentary about the
task, your process, or how much effort the file required.

File: {path}

```php
{content}
```
"""

DOCS_HEADER = """# Source Reference

Auto-generated summaries of the PHP source under {source_dirs}, produced by
`tools/generate_docs.py` (see `tools/doc_generator/`). Do not hand-edit this
file — re-run the script instead; unchanged files are served from cache, so
re-running only costs an LLM call for files that actually changed.
"""
