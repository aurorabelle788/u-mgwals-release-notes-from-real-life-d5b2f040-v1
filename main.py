#!/usr/bin/env python3
"""Release Notes From Real Life — entrypoint.

Writes one brutally honest changelog line (<=160 chars) for an everyday
habit / minor life bug to /output/entry.txt. Stdlib only, no network,
no input, fully deterministic.
"""

import os

ENTRY = (
    "v4.2.0 \u2014 Deprecated: willpower after 22:00. "
    "Replacement: the 23:47 snack drawer. No migration path."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    # Gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1-160 characters that is not only whitespace. Fail loudly here
    # rather than shipping an invalid entry.
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate needs 1-160"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
