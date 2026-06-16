from __future__ import annotations
import hashlib
from pathlib import Path
from slugify import slugify

def safe_slug(value: str, fallback: str = "movie-project") -> str:
    return slugify(value or fallback) or fallback

def file_sha256(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
