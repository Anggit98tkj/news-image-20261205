#!/usr/bin/env python3
"""Entry program for news-image-20261205.

Copies the front-page image held in this repository to the output path
the grader provides. Standard library only, no network, deterministic:
the same bytes are written on every run.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    if not src.is_file():
        print(f"missing image: {src}", file=sys.stderr)
        return 1
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
