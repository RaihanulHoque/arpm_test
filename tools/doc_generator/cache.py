import hashlib
import json
from pathlib import Path


def hash_content(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def load_cache(cache_path: Path) -> dict:
    if not cache_path.exists():
        return {}
    return json.loads(cache_path.read_text(encoding="utf-8"))


def save_cache(cache_path: Path, cache: dict) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(cache, indent=2, sort_keys=True), encoding="utf-8")


def get_cached_summary(cache: dict, rel_path: str, content_hash: str) -> str | None:
    entry = cache.get(rel_path)
    if entry and entry.get("hash") == content_hash:
        return entry.get("summary")
    return None


def prune_stale(cache: dict, current_rel_paths: set[str]) -> dict:
    return {path: entry for path, entry in cache.items() if path in current_rel_paths}
