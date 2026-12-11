#!/usr/bin/env python3
"""Build the synthetic section-sign regression pages for xberg-io/xberg #3692, #3693 and #3694.

Each page is the reproducer of its issue. The pages use only the standard Helvetica fonts and
invented text, so nothing here comes from a real document.

    python3 scripts/build_section_sign_pages.py <dir>

The output depends on nothing but the script and the deflate implementation behind `zlib.compress`.
Two runs on the same zlib write the same bytes, and the sha256 values in `corpus.lock.json` come from
zlib 1.2.12. Another deflate implementation, such as zlib-ng, can write different compressed
streams for the same page; the page text is the same, but the hashes then differ.
"""

import argparse
import sys
import zlib
from pathlib import Path

SEC, PIL = "\xa7", "\xb6"
PREFIX = "synthetic-section-sign-"
BODY = (
    "The committee shall publish the summary tables each quarter and shall keep a copy of every report "
    "on file for the period set out in the schedule. A member may ask for a review of any entry."
)


def text_at(x: int, y: int, size: int, text: str, bold: bool = False) -> str:
    """One line of text at a position, in Helvetica or Helvetica-Bold."""
    font = "F2" if bold else "F1"
    return f"BT /{font} {size} Tf {x} {y} Td ({text}) Tj ET\n"


def body(y: int) -> str:
    """The body paragraph wrapped to about 78 characters, starting at height `y`."""
    lines: list[str] = []
    current = ""
    for word in BODY.split():
        if len(current) + len(word) > 78:
            lines.append(current)
            current = word
        else:
            current = (current + " " + word).strip()
    lines.append(current)
    return "".join(text_at(72, y - 14 * i, 11, line) for i, line in enumerate(lines))


def page(extra: str) -> str:
    """A page of two headings and two paragraphs, followed by the reproducer content `extra`."""
    return (
        text_at(72, 740, 20, "Regulations Overview", True)
        + body(700)
        + text_at(72, 630, 14, "Subpart A General Provisions", True)
        + body(600)
        + extra
    )


def write(path: Path, pages: list[str]) -> None:
    """Write a PDF with one content stream per entry of `pages`."""
    objects = {
        3: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        4: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
    }
    kids: list[int] = []
    number = 10
    for content in pages:
        stream = zlib.compress(content.encode("latin-1"))
        objects[number + 1] = b"<< /Filter /FlateDecode /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream"
        objects[number] = (
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents %d 0 R"
            b" /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> >>" % (number + 1)
        )
        kids.append(number)
        number += 2
    objects[1] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objects[2] = b"<< /Type /Pages /Count %d /Kids [%s] >>" % (len(pages), b" ".join(b"%d 0 R" % k for k in kids))
    out = bytearray(b"%PDF-1.7\n")
    offsets: dict[int, int] = {}
    for key in sorted(objects):
        offsets[key] = len(out)
        out += b"%d 0 obj\n" % key + objects[key] + b"\nendobj\n"
    xref_at = len(out)
    size = max(objects) + 1
    out += b"xref\n0 %d\n0000000000 65535 f \n" % size
    out += b"".join(
        (b"%010d 00000 n \n" % offsets[k]) if k in offsets else b"0000000000 65535 f \n" for k in range(1, size)
    )
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (size, xref_at)
    path.write_bytes(out)


def head(text: str) -> str:
    """A running head at the top of the page."""
    return text_at(72, 770, 14, text, True)


def foot(text: str) -> str:
    """A page number at the foot of the page."""
    return text_at(300, 30, 14, text, True)


def cells(rows: list[tuple[str, str, str]]) -> str:
    """A table without rules: a header row, then one line of three cells for each row."""
    out = (
        text_at(72, 520, 11, "Item", True)
        + text_at(200, 520, 11, "Reference", True)
        + text_at(330, 520, 11, "Note", True)
    )
    for i, (a, b, c) in enumerate(rows):
        y = 498 - 22 * i
        out += text_at(72, y, 11, a) + text_at(200, y, 14, b, True) + text_at(330, y, 11, c)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("directory", type=Path, help="directory that receives the eight PDF files; created if missing")
    arguments = parser.parse_args(argv)

    out = arguments.directory
    out.mkdir(parents=True, exist_ok=True)

    def target(name: str) -> Path:
        return out / (PREFIX + name + ".pdf")

    write(target("3692-running-head"), [page(head("\xa7 2.1")), page(head("\xa7 2.1")), page(head("\xa7 2.2"))])
    write(target("3692-page-number"), [page(foot(f"{PIL} {n}")) for n in (3, 4, 5)])
    table = cells([("A", SEC + " 12", "Filed"), ("B", SEC + " 13", "Open"), ("C", SEC + " 14", "Closed")])
    write(target("3693-table-cells"), [page(table)])
    write(target("3693-values-row"), [page(text_at(72, 520, 14, SEC + " 12 14 16 18", True))])
    labels = [
        ("paren", SEC + " 12 (1)"),
        ("emdash", SEC + SEC + " 12\x97" + "14"),
        ("colon", SEC + " 2:1"),
        ("slash", SEC + " 12/14"),
    ]
    for name, label in labels:
        write(target("3694-" + name), [page(text_at(72, 520, 14, label, True))])
    return 0


if __name__ == "__main__":
    sys.exit(main())
