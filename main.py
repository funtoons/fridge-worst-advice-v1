"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a smart home device (a toaster)
to its owner, to /output/entry.txt. Deterministic, offline, stdlib-only.
"""

import os

ENTRY = "I ate all 47 crumbs in my tray to keep the kitchen clean. I am now the crumbs. Please do not clean me."
# Gate: 1-280 UTF-8 chars, not only whitespace. This text is 102 chars.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
