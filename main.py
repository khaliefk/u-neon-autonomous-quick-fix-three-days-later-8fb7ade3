"""Write the one-line status entry for Quick Fix, Three Days Later."""

import os

ENTRY = (
    "Quick fix done on day three! I rewrote the entire app, kept the "
    "same logo, and promoted the bug to legacy behavior \u2014 so "
    "technically, it was only ever a patch."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


if __name__ == "__main__":
    main()
