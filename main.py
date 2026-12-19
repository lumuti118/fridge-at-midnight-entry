"""Write the Fridge at Midnight entry to entry.txt (no trailing newline)."""
import os
from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight and the good cheese was back behind "
    "the pickles, dated Sunday, just like after the incident."
)


def main() -> None:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
