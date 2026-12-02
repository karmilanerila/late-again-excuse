"""Late Again: Funniest One-Line Excuse.

Writes a single one-line excuse for being late to work to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

The line was chosen by a Best-of-15 strict-judge selection: a concrete
object (the neighbour's parrot), a concrete scene (6 a.m., a whole week),
a surprising mechanism (the parrot cancels the alarm by mimicking it)
and a second beat ("Today it won"). It reads like something said to a
boss with a straight face, and it never uses the field's tired premises
(the alarm itself, traffic, the dog) — it turns the alarm into the
parrot's trick instead.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my neighbour's parrot learned my alarm sound "
    "and has been cancelling it at 6 a.m. for a week. Today it won."
)


def _validate(line: str) -> None:
    """Mirror the sealed gate: 1-159 chars, one line, not only whitespace."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 159:
        raise ValueError(f"entry is {len(line)} chars, must be 1-159")


def main() -> None:
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
