"""Write the stored bug-report subject line to the output directory."""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    # Validate the stored line against the gate before copying it out:
    # UTF-8 text, 1-200 characters, a single non-blank line.
    text = source.read_bytes().decode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry.txt must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry.txt must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt must be a single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    shutil.copyfile(source, destination)
    # Read the copy back and confirm it is byte-identical to the source,
    # so a truncated or altered write can never pass silently.
    if destination.read_bytes() != source.read_bytes():
        raise OSError("output entry.txt does not match the stored entry.txt")


if __name__ == "__main__":
    main()
