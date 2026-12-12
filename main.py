"""Writes my one-line excuse for being late to the entry file."""

# Bedding: 1, dignity: 0. The excuse at least is honest about it.

import os

# The whole confession, kept under the competition's ceiling.
MY_EXCUSE = (
    "Sorry I'm late - my sock got stuck inside the fitted sheet, "
    "and I refused to lose to bedding twice in one week."
)
CEILING = 120


def deliver() -> None:
    if len(MY_EXCUSE) > CEILING:
        raise ValueError(f"excuse runs {len(MY_EXCUSE)} chars, over {CEILING}")
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MY_EXCUSE + "\n")


if __name__ == "__main__":
    deliver()
