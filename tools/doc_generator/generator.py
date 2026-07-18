from pathlib import Path

from .cache import get_cached_summary, hash_content, load_cache, prune_stale, save_cache
from .claude_client import ask_claude
from .config import CACHE_PATH, DOCS_HEADER, PROMPT_TEMPLATE


def find_source_files(source_dirs: list[Path]) -> list[Path]:
    files: list[Path] = []
    for source_dir in source_dirs:
        files.extend(source_dir.rglob("*.php"))
    return sorted(set(files))


def summarize_file(path: Path, cache: dict, force: bool) -> str:
    rel = path.as_posix()
    content = path.read_text(encoding="utf-8")
    content_hash = hash_content(content)

    if not force:
        cached = get_cached_summary(cache, rel, content_hash)
        if cached is not None:
            print(f"Cached, skipping {rel}")
            return cached

    print(f"Documenting {rel} ...")
    prompt = PROMPT_TEMPLATE.format(path=rel, content=content)
    summary = ask_claude(prompt)
    cache[rel] = {"hash": content_hash, "summary": summary}
    return summary


def generate(source_dirs: list[Path], output_path: Path, force: bool = False) -> int:
    files = find_source_files(source_dirs)
    if not files:
        dirs = ", ".join(d.as_posix() for d in source_dirs)
        print(f"No PHP files found under {dirs}")
        return 1

    cache = {} if force else load_cache(CACHE_PATH)

    source_dirs_str = ", ".join(f"`{d.as_posix()}/`" for d in source_dirs)
    sections = [DOCS_HEADER.format(source_dirs=source_dirs_str)]

    for path in files:
        summary = summarize_file(path, cache, force)
        sections.append(f"## `{path.as_posix()}`\n\n{summary}\n")

    cache = prune_stale(cache, {p.as_posix() for p in files})
    save_cache(CACHE_PATH, cache)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(sections), encoding="utf-8", newline="\n")
    print(f"\nWrote {output_path} ({len(files)} file(s) documented).")
    return 0
