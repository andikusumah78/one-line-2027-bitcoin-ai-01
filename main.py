"""One Line, 2027: The Bold Bitcoin and AI Call.

Pure Python 3.13 stdlib: writes one bold, checkable prediction about
Bitcoin and AI in 2027 to /output/entry.txt, within the 1-180 character
gate. The line names a price threshold for Bitcoin and a measurable
crossover for AI agents, so a reader in 2027 can check it and call it
wrong.
"""

import os

LINE = (
    "Bitcoin closes 2027 above $250,000 while AI agents execute more "
    "on-chain transactions than humans do."
)


def main() -> None:
    for anchor in ("Bitcoin", "AI", "2027"):
        if anchor not in LINE:
            raise ValueError(f"line must name {anchor}: {LINE!r}")
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-180")
    if not LINE.strip():
        raise ValueError("line must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("read-back mismatch: entry.txt differs from LINE")


if __name__ == "__main__":
    main()
