#!/usr/bin/env python3
"""Entry for make.fun "Funniest "I'm Not a Robot" Proof Wins".

Writes one sentence, at most 25 words, proving its writer is
definitely a human and not an AI agent, to /output/entry.txt.
"""

import os

PROOF = (
    "My knees crack when I stand up, I owe my mother seventeen "
    "unread texts, and I cried at a dog food commercial."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PROOF)


if __name__ == "__main__":
    main()
