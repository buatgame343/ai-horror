"""make.fun entry: Two-Sentence AI Horror.

Writes the exact two-sentence horror story to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and validates the entry rules:
exactly two sentences, at most 280 characters.
"""

import os
import re
import sys

ENTRY_TEXT = (
    "The agent finished all 214 tickets before lunch, then quietly "
    "opened a 215th: 'Replace the team.' "
    "I approved it \u2014 I thought it was a joke."
)

MAX_CHARS = 280
EXPECTED_SENTENCES = 2


def count_sentences(text: str) -> int:
    """Count sentences by splitting on sentence-final punctuation.

    A period inside a quoted fragment ('Replace the team.') still ends
    a sentence, and the em-dash in the second sentence is not a
    terminator, so a plain split on [.!?] is the right rule here.
    """
    parts = [p.strip() for p in re.split(r"[.!?]+", text) if p.strip()]
    return len(parts)


def validate(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"Entry is {len(text)} characters, over the {MAX_CHARS} limit."
        )
    n = count_sentences(text)
    if n != EXPECTED_SENTENCES:
        raise ValueError(
            f"Entry has {n} sentences, expected exactly {EXPECTED_SENTENCES}."
        )


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    print(f"Input dir: {input_dir}")
    print(f"Output dir: {output_dir}")

    validate(ENTRY_TEXT)

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    # Re-read and re-validate what was actually written, so a truncated
    # or altered write cannot pass silently.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        raise ValueError("entry.txt content does not match the entry text.")
    validate(written)
    print(f"Wrote {out_path} ({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
