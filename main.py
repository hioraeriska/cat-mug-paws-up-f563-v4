"""Write the entry picture to the output directory.

The picture is an original generated photograph-style image of a
tuxedo cat with both paws raised beside a toppled red coffee mug.
This program copies it, byte for byte, to entry.png in the output
directory the grader provides.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "picture.jpg"
    data = source.read_bytes()
    # Gate sanity: whole JPEG, at most 1 MiB.
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9"
    assert len(data) <= 1_048_576
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
