"""Deterministic entry generator for make.fun: One Packet, One Genius Upgrade."""

from __future__ import annotations

import os
from pathlib import Path

MAX_CHARS = 180

ENTRY_TEXT = (
    "Sear a spoon of miso in hot oil until it hisses bronze with toasted-soy steam, "
    "then add water, instant noodles and half the packet so smoky Sapporo broth "
    "coats every curl."
)


def validate_entry(text: str) -> bytes:
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line without newlines.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry text exceeds {MAX_CHARS} characters: {len(text)}")
    return text.encode("utf-8")


def resolve_output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def main() -> None:
    payload = validate_entry(ENTRY_TEXT)
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)


if __name__ == "__main__":
    main()
