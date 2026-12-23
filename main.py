"""A desk mug sends one increasingly desperate afternoon text.

The mug has watched its owner hydrate everyone and everything
except the one vessel actually built for coffee.
"""

from pathlib import Path

TEXT_FROM_THE_MUG = (
    "hey. it's 3pm, i'm bone-dry, and you've refilled your water "
    "bottle twice. i can see the coffee machine from here. "
    "don't make me text your calendar."
)
TEXTING_LIMIT = 160


def deliver() -> None:
    """Drop the mug's plea where the afternoon judge will find it."""
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        destination = Path("entry.txt")
    destination.write_text(TEXT_FROM_THE_MUG, encoding="utf-8")


if __name__ == "__main__":
    deliver()
