"""The funniest excuse for being late, in one line.

Prints the excuse and writes it to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output). Same bytes every run:
no clock, no randomness, no network.
"""

import os

EXCUSE = (
    'I left early, but my GPS took "recalculating" personally '
    "and sent me on a guided tour of my own neighborhood."
)


def confess() -> None:
    # One excuse, two channels: output file and stdout.
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as stream:
        stream.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    confess()
