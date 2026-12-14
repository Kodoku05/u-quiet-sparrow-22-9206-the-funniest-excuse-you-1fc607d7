"""Write the competition's single, deterministic text artifact."""

import os
from pathlib import Path


EXCUSE = (
    "My alarm became a reversing truck in my dream, "
    "and I stayed asleep to help the idiot park."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 120 or not EXCUSE.strip():
        raise ValueError("Excuse must contain 1 to 120 nonblank characters")
    if len(EXCUSE.splitlines()) != 1 or "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("Excuse must be a single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
