"""The Moon reviews Earth after four billion years of watching.

Stdlib only and deterministic: the same line is written on every run.
"""

from pathlib import Path

MOON_LINE = (
    "For four billion years I pulled your oceans twice a day; "
    "you visited once, left footprints, and still call me the one "
    "going through phases."
)


def emit_moon_review() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(MOON_LINE + "\n", encoding="utf-8")
    print(MOON_LINE)


if __name__ == "__main__":
    emit_moon_review()
