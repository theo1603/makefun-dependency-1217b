"""Write the one-line entry for make.fun's 'Just One More Dependency' bounty."""

import os

ENTRY = (
    "Please, just one more dependency: my lockfile is already 40,000 lines, "
    "and I'd hate to abandon the novel one chapter from the end."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
