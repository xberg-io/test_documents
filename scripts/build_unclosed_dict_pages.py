#!/usr/bin/env python3
"""Build the synthetic regression pages for xberg-io/xberg #4150.

Each page is a content stream over 256 KiB that holds one opener that never closes: a dictionary with a stray
parenthesis, or a hex string. The text pass of a stream over 256 KiB finds the fill colour and the matrix after the
opener by a forward scan. A matrix before the opener lifts the page 5000 points off the sheet, and a matrix on the
stop line after the opener brings it back, so the two lines after the stop line show only when the scan ends the
opener at that line. The pages use only the standard Helvetica font and invented text.

    python3 scripts/build_unclosed_dict_pages.py <dir>

The output depends on nothing but the script and the deflate implementation behind `zlib.compress`. Two runs on the
same zlib write the same bytes. Another deflate implementation, such as zlib-ng, can write different compressed
streams for the same page; the page text is the same, but the hashes then differ.
"""

import argparse
import sys
import zlib
from pathlib import Path

PREFIX = "synthetic-unclosed-"
SUFFIX = "-4150.pdf"
# 2,800 comment lines of 100 bytes: over 256 KiB, no operator, and under the 100:1 flate ratio limit.
FILLER = b"".join(b"%% filler line %04d " % n + b"x" * 76 + b"\n" for n in range(2800))
HEAD = b"BT /F1 12 Tf 72 740 Td (Heading before the opener) Tj ET\n"
TEXT = (
    b"BT /F1 12 Tf 72 700 Td (First line after the stop line) Tj ET\n"
    b"BT /F1 12 Tf 72 680 Td (Second line after the stop line) Tj ET\n"
)
OPENERS = {"dict": b"<< /K (broken\n", "hex": b"<4142\n"}


def page(opener: bytes) -> bytes:
    """One PDF page whose content stream holds `opener` and never closes it."""
    body = HEAD + FILLER + b"1 0 0 1 0 5000 cm\n" + opener + b"1 0 0 1 0 -5000 cm\n" + TEXT
    if len(body) <= 256 * 1024:
        raise ValueError(f"the stream holds {len(body)} bytes, under 256 KiB")
    packed = zlib.compress(body, 9)
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        (
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R "
            b"/Resources << /Font << /F1 5 0 R >> >> >>"
        ),
        b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(packed) + packed + b"\nendstream",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    buf = bytearray(b"%PDF-1.4\n")
    offsets = []
    for number, obj in enumerate(objs, 1):
        offsets.append(len(buf))
        buf += b"%d 0 obj\n" % number + obj + b"\nendobj\n"
    xref = len(buf)
    buf += b"xref\n0 %d\n" % (len(objs) + 1)
    buf += b"0000000000 65535 f \n"
    for offset in offsets:
        buf += b"%010d 00000 n \n" % offset
    buf += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, xref)
    return bytes(buf)


def main() -> int:
    """Write both pages into the folder named on the command line."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("directory", type=Path, help="where to write the pages")
    args = parser.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    for kind, opener in OPENERS.items():
        path = args.directory / f"{PREFIX}{kind}{SUFFIX}"
        path.write_bytes(page(opener))
        sys.stdout.write(f"{path}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
