"""Entry script for the 'Last Words at One Percent' competition.

Reads the single-line entry from ``line.txt`` alongside this script and writes
a deterministic, byte-for-byte copy to ``entry.txt`` inside
``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with ``0644`` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Treat an unset or empty MAKEFUN_OUTPUT_DIR identically as /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt to entry.txt in the configured output directory."""
    # Resolve line.txt relative to this file so execution works from any cwd.
    line_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = line_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    # Write raw bytes to preserve exact UTF-8 encoding and trailing newline deterministically.
    entry_path.write_bytes(entry_bytes)
    # Ensure world-readable permissions for the grading environment.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
