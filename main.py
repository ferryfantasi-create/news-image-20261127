"""Ship the finished 27 November 2026 news picture.

The picture, entry.png, sits beside this file: it was painted ahead
of time by draw_image.py. All this program does is move that exact
file into the directory the grader reads, /output by default (or the
directory named by MAKEFUN_OUTPUT_DIR). Standard library only, no
network, and the same bytes on every run.
"""
import os
import shutil
import sys
from pathlib import Path


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print("entry.png is missing from the repository", file=sys.stderr)
        raise SystemExit(1)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
