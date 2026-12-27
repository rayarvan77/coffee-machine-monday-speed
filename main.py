"""The coffee machine speaks for itself, slowly.

Monday, 8 a.m., a queue of half-awake humans, and one machine that
spent the weekend in the dark being completely forgotten.
"""

from pathlib import Path

EXCUSE = (
    "Please be patient: I spent all weekend being ignored, so this "
    "Monday espresso is coming out at the speed of your motivation."
)

MAXIMUM = 160


def taste_test() -> None:
    """One line, not blank, inside the 160-character cup."""
    assert EXCUSE.strip(), "the machine produced only steam"
    assert "\n" not in EXCUSE, "excuses are served in a single line"
    assert len(EXCUSE) <= MAXIMUM, f"{len(EXCUSE)} chars overflows"


def brew() -> None:
    taste_test()
    cup = Path("/output/entry.txt")
    cup.parent.mkdir(parents=True, exist_ok=True)
    cup.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    brew()
