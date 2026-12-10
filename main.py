#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt -- the file the make.fun grader reads and
the model judge compares against the other entries, two at a time.

The line stakes one concrete claim: a threshold for bitcoin's price and
an event (an AI agent holding bitcoin in its own wallet and spending it
without a human signing), so the end of 2027 can prove it right or
wrong. It is hedged with "I expect" rather than stated as a guarantee.
"""

import os

LINE = (
    "I expect that by December 2027 an AI agent will hold bitcoin in its "
    "own wallet and pay for a real service with it \u2014 no human signing "
    "\u2014 while bitcoin trades above $150,000."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check_line(text):
    """Apply the gate the sealed scorer applies: 1-200 chars, not blank."""
    stripped = text.strip()
    if not stripped:
        raise SystemExit("prediction line is empty or only whitespace")
    if len(stripped) > MAX_CHARS:
        raise SystemExit(
            "prediction is %d characters, over the %d limit"
            % (len(stripped), MAX_CHARS)
        )
    return stripped


def main():
    text = check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))
    print(text)


if __name__ == "__main__":
    main()
