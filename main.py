#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Prints one line: the noodles reviewing the person who keeps eating them.
Deterministic, no arguments, no network, no randomness.
"""

import os
import stat

# One star, because the noodles have seen this exact night before --
# the egg is optimism, the sink is the dining room, Friday is the plan.
LINE = (
    "\u2605\u2606\u2606\u2606\u2606 \u2014 Third breakup this year and I'm still "
    "his emergency contact; he added one egg, called it \u201cprotein,\u201d and "
    "ate me standing over the sink at 2 a.m. while applying to jobs he'll "
    "quit by Friday \u2014 see you tomorrow, regular."
)


def write_output(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


def main():
    print(LINE)
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            write_output(target)
        except OSError:
            # A read-only or foreign-owned output location must never
            # crash the entry; stdout already carries the line.
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
