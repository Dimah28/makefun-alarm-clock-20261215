"""Write the one-line 5 A.M. text an alarm clock sends its owner."""

import os
from pathlib import Path

ENTRY = (
    "Morning. I told the coffee maker what you said about it last night, so "
    "getting up now is in everyone's interest."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
