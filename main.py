"""Phone Dies at 1% — one-line joke entry."""

import os

ENTRY = "At 1%, my bank texted a code to prove I'm me — to the phone about to make me nobody."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
