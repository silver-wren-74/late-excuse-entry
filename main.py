#!/usr/bin/env python3
"""Funniest Late Excuse — One Sentence (Make.fun entry).

Writes exactly one sentence — an excuse for arriving late to a meeting —
to /output/entry.txt. Gate per RULES: 1-199 characters, one sentence.

Draft v1 (kept here as the pre-revision version):
    "Sorry I'm late, but my Roomba blocked the front door and wouldn't
     let me out until I promised it a raise."
The draft had the right seed (a household robot holding its owner
hostage) but only one beat and a flat ending, so it went through one
deliberate revision pass against the judging criteria before shipping.

Revision (final line below), aimed at the pairwise criteria in order:
  * Excuse first: it still opens as a plain spoken apology, "Sorry I'm
    late", so it reads as a real excuse before it turns absurd.
  * Absurd escalation in three beats: the Roomba "unionized overnight"
    (fresh, specific), then barricaded the front door "with the couch"
    (a concrete visual prop instead of a generic blocked door).
  * Tight twist ending: the release price is not money but "weekends
    off and first pick of the dust" — the machine's final demand is
    first choice of the very thing it was built to eat, which lands as
    the punchline and closes the sentence in one breath.
  * Spoken rhythm: commas pace it like something actually blurted out
    in a doorway, and at 170 characters it stays well inside the gate.
"""

import os

LINE = (
    "Sorry I'm late — my Roomba unionized overnight, barricaded the "
    "front door with the couch, and only let me out after I promised "
    "it weekends off and first pick of the dust."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
