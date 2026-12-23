"""Write the elevator excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Mrs. Alvarez has carried soup to floor 8 every Friday for three years, "
    "never once for me, so I stopped between 7 and 8 to smell what loyalty "
    "tastes like."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be exactly one line")
    if not ENTRY.strip() or ENTRY != ENTRY.strip():
        raise ValueError("entry must not be blank or padded")
    if ENTRY.startswith('"') and ENTRY.endswith('"'):
        raise ValueError("entry must not be wrapped in quotation marks")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
