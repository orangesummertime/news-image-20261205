"""Copy the entry image into the grader's output directory.

The image (entry.png, sitting next to this script) is the entry: a
single front-page picture summing up the world news of 5 December
2026. This program just places it where the grader expects it,
as /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    dest = OUTPUT_DIR / "entry.png"
    shutil.copyfile(SOURCE, dest)

    data = dest.read_bytes()
    print(f"wrote {dest}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
