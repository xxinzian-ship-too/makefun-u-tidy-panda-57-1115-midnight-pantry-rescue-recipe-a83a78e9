#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards

Writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output), after gate
checks on emptiness, length, word count, and UTF-8 encodability.
Stdlib only.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "MIDNIGHT GARLIC-BUTTER NOODLES (serves 1, 10 minutes)\n"
    "Ingredients: dry spaghetti or instant noodles 90 g; butter 20 g; garlic 2 cloves, sliced; soy sauce 15 ml; sugar 3 g; chilli flakes 1 g; frozen peas 60 g; egg 1 (optional); pasta water 60 ml; black pepper.\n"
    "Ratio to remember: 90 g noodles : 20 g butter : 15 ml soy : 60 ml pasta water.\n"
    "1. Boil noodles in salted water; add peas for the last 2 minutes. Save 60 ml pasta water.\n"
    "2. Melt butter on low; fry garlic 60 seconds until pale gold, never brown.\n"
    "3. Add soy, sugar, chilli and pasta water; simmer 30 seconds into a glossy sauce.\n"
    "4. Toss noodles and peas through the sauce 1 minute until coated and shiny.\n"
    "5. Top with a fried or jammy egg and plenty of black pepper.\n"
    "Pro tip: the starchy pasta water is the sauce - skip it and you get greasy noodles, not gloss."
)
MAX_CHARS = 1000
MAX_WORDS = None
OUT_NAME = "entry.txt"  # handwritten dec17


def gate_error(text):
    if not text or not text.strip():
        return "empty text"
    if MAX_CHARS is not None and len(text) > MAX_CHARS:
        return f"text too long: {len(text)} chars > {MAX_CHARS}"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return f"too many words: {len(text.split())} > {MAX_WORDS}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"not valid utf-8: {exc}"
    return None


def write_entry(text, out_dir):
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    target = out_path / OUT_NAME
    tmp = out_path / (OUT_NAME + ".tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(target)
    if target.read_text(encoding="utf-8") != text + "\n":
        raise RuntimeError("read-back verification failed")
    return target


def main():
    error = gate_error(TEXT)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(TEXT, out_dir)
    except OSError as exc:
        print(f"write failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
