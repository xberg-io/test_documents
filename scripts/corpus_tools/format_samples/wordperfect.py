"""WordPerfect 5.1 and 6.1 documents written by hand from the file format (checked with wpd2text of libwpd).

Both start with the 16-byte WPC prefix: `FF 57 50 43`, the offset of the document area, the product (1), the file
type (0x0A, a document), the major and minor version, the encryption word and a reserved word. In 5.x the text is
ASCII with 0x0A for a hard return. In 6.x a space is 0x80 and a hard return is 0xCC, and the reserved word points to the
index header, which holds no packet here.
"""

import struct
from pathlib import Path

from corpus_tools.format_samples.context import Context, tool_version
from corpus_tools.format_samples.rows import Row


def _prefix(document_offset: int, major: int, minor: int, last_word: int) -> bytes:
    return b"\xffWPC" + struct.pack("<IBBBBHH", document_offset, 1, 0x0A, major, minor, 0, last_word)


def _wp5(row: Row) -> bytes:
    body = b"".join(line.encode("ascii") + b"\x0a" for line in row.lines)
    return _prefix(16, 0, 1, 0) + body


def _wp6(row: Row) -> bytes:
    body = b"".join(line.encode("ascii").replace(b" ", b"\x80") + b"\xcc" for line in row.lines)
    index = struct.pack("<HH", 0, 1) + bytes(10)
    offset = 16 + len(index)
    return _prefix(offset, 2, 1, 16) + index + body


def wordperfect(row: Row, target: Path, context: Context) -> str:
    data = _wp5(row) if row.extension == "wp5" else _wp6(row)
    target.write_bytes(data)
    read = context.run("wpd2text", str(target.resolve()))
    if missing := [line for line in row.lines if line not in read]:
        raise ValueError(f"wpd2text does not read {missing}")
    return f"written by hand; checked with {tool_version('wpd2text', '--version')}"


WRITERS = {"wordperfect": wordperfect}
