"""The Funniest One-Line Excuse for Being Late (make.fun).

Writes exactly one line of text (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, standard library only.
"""

import os

ENTRY = "The 8:12 bus came early, saw me running, and left anyway. The driver waved like I'd slipped him ten bucks."


def _validate_gate(text: str) -> None:
    """Enforce the kit gate: 1-200 chars, one line, not only whitespace."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def _resolve_output_dir() -> str:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    return out_dir


def main() -> None:
    _validate_gate(ENTRY)
    out_dir = _resolve_output_dir()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
