"""Write the contest entry as one UTF-8 line."""

import os
from pathlib import Path


ENTRY = 'I followed "let the kids scatter Dad\'s ashes." He\'s a sandcastle now.'


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
