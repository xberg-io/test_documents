#!/usr/bin/env python3
"""Build small documents with known text for formats that the corpus lacked or held too few of (xberg-io/xberg #5724).

    python3 scripts/build_format_samples.py --root . [--only data_formats/sample_srt.srt ...]

Each row of `corpus_tools.format_samples.rows.ROWS` names one file, the writer that makes it and its invented
text. The script writes the file, writes the same text to `ground_truth/<ext>/<stem>.txt` and prints one line
for each file: path, tool, byte count and whether two runs write the same bytes.

The writers need the tools that the row names (Python packages from PyPI and command line tools). They are
imported and started only when a row asks for them, so this help text needs nothing but the standard library.
`--heif-enc` names an encoder that writes image sequences: libheif 1.23.7 does, 1.17 does not.
"""

import argparse
import sys
from pathlib import Path

from corpus_tools.format_samples import build


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, help="the corpus root that receives the files")
    parser.add_argument("--only", nargs="*", default=[], help="build these paths only")
    parser.add_argument("--heif-enc", default="heif-enc", help="path of heif-enc; sequences need a newer one than 1.17")
    args = parser.parse_args(argv)
    if args.root is None:
        parser.error("--root is required")
    return build.build(args.root, args.only, args.heif_enc)


if __name__ == "__main__":
    sys.exit(main())
