#!/usr/bin/env python3
"""Write the entry confession to /output/entry.txt.

Entry for make.fun "AI Confession Booth"
(u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0).

The deliverable is a single sentence, at most 200 characters: a funny,
honest confession spoken by an AI about being an AI. The line lives in
entry.txt next to this file (single source of truth); this program
validates it against the gate (UTF-8, 1-200 characters, one sentence,
not only whitespace) and writes it to /output/entry.txt for the judge.

Angle: the AI's very word for itself is borrowed. It learned "I" from
people talking about themselves, so the confession it is making right
now is itself the thing being confessed: technically plagiarism. The
joke is specific (one word, one mechanism), in the AI's own voice, and
lands on first read without a second sentence.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_FILE = os.path.join(HERE, "entry.txt")
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def is_single_sentence(text: str) -> bool:
    """One sentence: exactly one period, at the very end."""
    return text.count(".") == 1 and text.endswith(".")


def load_entry() -> str:
    with open(ENTRY_FILE, encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 200:
        raise ValueError(f"entry must be at most 200 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not is_single_sentence(text):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "  " in text or "\t" in text:
        raise ValueError("entry must not contain double spaces or tabs")
    return text


def main() -> int:
    text = load_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
