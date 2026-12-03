"""Entry for Wallet Horoscopes for Next Week.

Writes one fixed horoscope line to /output/entry.txt when that
directory exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry text: 70 characters, 11 words, inside the 1 to 140 gate.
LINE = "Tuesday, the airdrop checker blesses the wallet you deleted last year."


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
