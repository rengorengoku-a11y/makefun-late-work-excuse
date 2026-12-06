#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Prints exactly one funny late-for-work excuse, deterministically.
Pure Python 3.13 standard library, no dependencies, no randomness:
the same line comes out every single run.
"""

EXCUSE = (
    "My dog ate my car keys, buried the spare in the garden, and is now "
    "guarding that spot like a dragon on a pile of gold — except the gold "
    "is my punctuality."
)


def main() -> None:
    print(EXCUSE)


if __name__ == "__main__":
    main()
