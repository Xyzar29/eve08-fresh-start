"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``.
"""

import os

ENTRY = "You don't need a whole new life today \u2014 just one small step, taken before lunch."


def main() -> None:
    # The gate allows 1 to 120 characters; refuse to write an invalid line.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(ENTRY)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
