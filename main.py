"""Planet Earth v2.0 Patch Notes.

A deterministic, standard-library-only program that writes a single
original patch note to /output/entry.txt, in the voice of a software
changelog for Planet Earth version 2.0: a fix that finally shipped, and
a known issue the planet still carries.

The note is fixed text. No input, no network, no randomness, so the
same bytes are produced on every run.
"""

import os

# The patch note: straight engineer's face. The fix recasts a true,
# mildly annoying fact of life (a phone dying at 2% instead of 0%) as
# a shipped bugfix, and the known issue (chargers always one room
# away) keeps the changelog fiction going.
NOTE = (
    "v2.0: Fixed a bug where your phone battery died at 2% instead "
    "of 0%. Known issue: chargers remain exactly one room away at "
    "all times."
)

# The gate for this bounty: 1 to 180 characters.
GATE_MAX = 180


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = NOTE
    assert 1 <= len(text) <= GATE_MAX, f"note is {len(text)} chars"
    assert text.strip(), "note must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
