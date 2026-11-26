#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office.

Writes one brutally honest but still polite out-of-office auto-reply —
exactly one sentence, 1-200 characters — to /output/entry.txt, for the
make.fun bounty u-po-pu-the-painfully-honest-out-of-office-63e7ca0b.

The reply admits the truth every employee knows privately (the inbox
will be a mountain on return, replies come in order of what catches
fire first) while staying warm and professional enough that a manager
would let it stand. One sentence, no trailing complaint list: the
turn of phrase — answering "in the order things catch fire" — is the
whole joke, and "politely, and slightly late" keeps it employed.
"""

import os

REPLY = (
    "I'm away until Monday; honestly, my inbox will still be a mountain "
    "when I return, so I'll reply in the order things catch fire — "
    "politely, and slightly late."
)


def main():
    # Gate the sealed scorer enforces: 1-200 chars, a single line.
    line = REPLY.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("reply must be 1-200 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("reply must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
