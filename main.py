"""One-line cat review generator for make.fun.

Writes the honest review a cat would give its human -- one line, at most
120 characters -- to /output/entry.txt. Deterministic: the same bytes on
every run. Standard library only; no network, no clock, no input files.
"""

import os

TEXT = (
    "Complaint #3am: locked out of my bedroom, then a noise complaint "
    "about my 3am aria. The aria now performs on his pillow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
