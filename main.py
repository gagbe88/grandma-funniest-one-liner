#!/usr/bin/env python3
"""Grandma's funniest one liner.

The script holds a shortlist of lines written in a grandmother voice, checks the
chosen one against the length cap, and writes it to /output/entry.txt with a
local fallback. The shortlist stays in the file so the choice is auditable.
"""

import os
import sys

LIMIT = 115
HARD_LIMIT = 120

# Shortlist, all in the same voice. The winner is the one that puts a whole
# scene in your head in one breath and lands the laugh on the last three words.
CANDIDATES = [
    "I told the church you fixed my sink. Now four ladies need one fixed, the priest's mother first. Bring tools.",
    "I told the whole church you fixed my sink. Now four ladies need a sink fixed. Bring tools.",
    "I lit a candle for you, then I heard about the car, so I lit the whole rack.",
    "You look thin. Sit down. I have soup and opinions and you are getting both.",
    "Your cousin named her baby after a car. You were always the sensible one, so don't.",
    "I don't have a favorite, but I do keep a list, and the list has a top three.",
    "Eat something, sweetheart. The wind is going to file a complaint about you.",
    "Your grandfather would have loved that haircut. He was a fool, but he was a loving fool.",
    "I prayed for you every night, then you got that tattoo, so now I pray in the morning too.",
    "If you are not going to marry her, at least return the good dish. It was my mother's.",
    "I made enough soup for nine and the neighbors have started locking their doors.",
]

# The sink line wins. It brags about you, volunteers you for a weekend of work,
# names the one customer who cannot be argued with, and shuts the conversation
# with a two word order.
WINNER = 0

FORBIDDEN = ("http", "www.", "\u2014", "\u2013", " - ")


def validate(line):
    if len(line) > LIMIT:
        raise SystemExit("line is %d characters, limit is %d" % (len(line), LIMIT))
    for bad in FORBIDDEN:
        if bad in line.lower():
            raise SystemExit("line contains %r" % bad)
    if not line.strip():
        raise SystemExit("line is empty")
    return line


def output_paths():
    here = os.path.dirname(os.path.abspath(__file__))
    return ["/output/entry.txt", os.path.join("output", "entry.txt"),
            os.path.join(here, "output", "entry.txt")]


def main():
    line = validate(CANDIDATES[WINNER])
    written = None
    for path in output_paths():
        try:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, "w") as fh:
                fh.write(line + "\n")
            written = path
            break
        except OSError as exc:
            print("could not write %s: %s" % (path, exc), file=sys.stderr)
    if written is None:
        raise SystemExit("no writable output location")
    print(written)
    print(line)
    print("%d characters, hard cap %d" % (len(line), HARD_LIMIT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
