"""Phone Dies at 1% — one-line joke entry (A1, approved by jroot 2026-12-12)."""

import os

ENTRY = "At 1%, my bank texted a code to prove I'm me — to the phone about to make me nobody."


def main() -> None:  # harness: write /output/entry.txt and print the entry
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
