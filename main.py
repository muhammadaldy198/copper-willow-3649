"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself journaling will clear my head, then at 7:16 I write "
    "'tired' three ways and underline it like a conclusion."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
