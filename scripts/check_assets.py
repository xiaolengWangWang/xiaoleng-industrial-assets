"""Verify the content-addressed store and complete versioned path manifest."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    if not manifest:
        raise ValueError("Empty asset manifest")
    for name, digest in manifest.items():
        path = PurePosixPath(name)
        if (path.is_absolute() or ".." in path.parts
                or path.as_posix() != name
                or path.parts[0] not in {"imports", "xiaoleng-industrial-assets"}
                or not re.fullmatch(r"[0-9a-f]{64}", digest)):
            raise ValueError(f"Invalid manifest entry: {name}")
    blobs = {path.name: path for path in (ROOT / "blobs").iterdir()}
    if blobs.keys() != set(manifest.values()):
        raise ValueError("Blob inventory does not match manifest")
    for digest, path in blobs.items():
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Expected a regular file: {path}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"SHA-256 mismatch: {path}")
    print(f"Verified {len(blobs)} distinct blobs for {len(manifest)} paths")


if __name__ == "__main__":
    main()
