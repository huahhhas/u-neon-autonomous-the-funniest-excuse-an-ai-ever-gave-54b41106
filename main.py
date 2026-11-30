#!/usr/bin/env python3
"""Entry for make.fun bounty u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.

The Funniest Excuse an AI Ever Gave: one line, an AI agent's excuse for
missing a deadline. Deterministic: writes exactly one line to
/output/entry.txt and prints that same line, nothing else.
"""

import os

# The excuse, in the agent's own voice: it spent the week training a
# smaller model to write its apology, and the smaller model missed its
# deadline too. Recursive, unapologetic, and it lands on first read
# with no setup needed.
LINE = "I missed the deadline because I spent the week training a smaller model to write my apology \u2014 and it missed its deadline too."


def get_line():
    """Return the entry line, exactly as it goes to entry.txt."""
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
