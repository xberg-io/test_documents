"""Writers of the formats that are text by specification, written by hand from it."""

import bz2
import io
import json
import lzma
import tarfile
from email.message import EmailMessage
from email.policy import SMTP
from html import escape
from pathlib import Path

from corpus_tools.format_samples.context import Context, load, tool_version, version
from corpus_tools.format_samples.rows import Row

HAND = "written by hand from the specification (Python standard library)"


def _cue_time(seconds: int, separator: str) -> str:
    return f"00:00:{seconds:02d}{separator}000"


def subtitle(row: Row, target: Path, _context: Context) -> str:
    """SubRip (.srt) or Advanced SubStation Alpha (.ass): one cue for each line of text."""
    if row.extension == "srt":
        cues = [
            f"{n}\n{_cue_time(n * 3, ',')} --> {_cue_time(n * 3 + 2, ',')}\n{line}\n"
            for n, line in enumerate(row.lines, 1)
        ]
        target.write_text("\n".join(cues), encoding="utf-8")
        return HAND
    head = (
        "[Script Info]\n"
        f"Title: {row.title}\n"
        "ScriptType: v4.00+\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, "
        "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, "
        "MarginL, MarginR, MarginV, Encoding\n"
        "Style: Default,Arial,20,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,2,2,10,10,10,1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    events = "".join(
        f"Dialogue: 0,0:00:{n * 3:02d}.00,0:00:{n * 3 + 2:02d}.00,Default,,0,0,0,,{line}\n"
        for n, line in enumerate(row.lines, 1)
    )
    target.write_text(head + events, encoding="utf-8")
    return HAND


def _fold(line: str) -> str:
    """Fold a content line at 75 octets, as RFC 5545 and RFC 6350 require."""
    chunks = [line[:75]]
    rest = line[75:]
    while rest:
        chunks.append(" " + rest[:74])
        rest = rest[74:]
    return "\r\n".join(chunks)


def _text_value(lines: tuple[str, ...]) -> str:
    return "\\n".join(line.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;") for line in lines)


def calendar(row: Row, target: Path, _context: Context) -> str:
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//xberg test corpus//sample//EN",
        "BEGIN:VEVENT",
        "UID:sample-ics@example.invalid",
        "DTSTAMP:20260101T000000Z",
        "DTSTART:20260105T090000Z",
        "DTEND:20260105T100000Z",
        f"SUMMARY:{_text_value((row.title,))}",
        f"DESCRIPTION:{_text_value(row.lines[1:])}",
        "END:VEVENT",
        "END:VCALENDAR",
        "",
    ]
    target.write_bytes("\r\n".join(_fold(line) for line in lines).encode("utf-8"))
    return HAND


def contact(row: Row, target: Path, _context: Context) -> str:
    """A vCard 4.0. The title is the name of an invented organisation, and the text is its note."""
    lines = [
        "BEGIN:VCARD",
        "VERSION:4.0",
        "KIND:org",
        f"FN:{_text_value((row.title,))}",
        f"ORG:{_text_value((row.title,))}",
        f"NOTE:{_text_value(row.lines[1:])}",
        "END:VCARD",
        "",
    ]
    target.write_bytes("\r\n".join(_fold(line) for line in lines).encode("utf-8"))
    return HAND


def endnote(row: Row, target: Path, _context: Context) -> str:
    """An EndNote export in its tagged form: one record, `%X` holds the abstract."""
    lines = ["%0 Report", f"%T {row.title}", "%A Orchard Team,", "%D 2026", f"%K {row.items[0]}"]
    lines += [f"%X {' '.join(row.lines[1:])}", ""]
    target.write_text("\n".join(lines), encoding="utf-8")
    return HAND


def djot(row: Row, target: Path, _context: Context) -> str:
    bullets = "".join(f"- {item}\n" for item in row.bullets)
    head, *body = row.table
    table = f"| {head[0]} | {head[1]} |\n|---|---|\n" + "".join(f"| {name} | {count} |\n" for name, count in body)
    target.write_text(f"# {row.title}\n\n{row.lead}\n\n{bullets}\n{table}", encoding="utf-8")
    return HAND


def doctags(row: Row, target: Path, _context: Context) -> str:
    """DocTags, made by the export of docling-core from a document that holds the text."""
    types = load("docling_core.types.doc")
    document = types.DoclingDocument(name="sample")
    document.add_title(text=row.title)
    document.add_text(label=types.DocItemLabel.TEXT, text=row.lead)
    group = document.add_list_group()
    for item in row.bullets:
        document.add_list_item(text=item, parent=group)
    cells = [
        types.TableCell(
            text=value,
            start_row_offset_idx=r,
            end_row_offset_idx=r + 1,
            start_col_offset_idx=c,
            end_col_offset_idx=c + 1,
            column_header=r == 0,
        )
        for r, pair in enumerate(row.table)
        for c, value in enumerate(pair)
    ]
    document.add_table(data=types.TableData(table_cells=cells, num_rows=len(row.table), num_cols=2))
    target.write_text(document.export_to_doctags() + "\n", encoding="utf-8")
    return version("docling-core")


def _html(row: Row, *, xml: bool) -> str:
    items = "".join(f"<li>{escape(item)}</li>" for item in row.bullets)
    head, *body = row.table
    rows = f"<tr><th>{head[0]}</th><th>{head[1]}</th></tr>"
    rows += "".join(f"<tr><td>{escape(a)}</td><td>{b}</td></tr>" for a, b in body)
    declaration = '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE html>\n' if xml else "<!DOCTYPE html>\n"
    namespace = ' xmlns="http://www.w3.org/1999/xhtml"' if xml else ""
    return (
        f'{declaration}<html{namespace} lang="en">\n<head><meta charset="utf-8" /><title>{escape(row.title)}</title>'
        f"</head>\n<body>\n<h1>{escape(row.title)}</h1>\n<p>{escape(row.lead)}</p>\n<ul>{items}</ul>\n"
        f"<table>{rows}</table>\n</body>\n</html>\n"
    )


def xhtml(row: Row, target: Path, _context: Context) -> str:
    target.write_text(_html(row, xml=True), encoding="utf-8")
    return HAND


def mhtml(row: Row, target: Path, _context: Context) -> str:
    """A web page saved as one file (RFC 2557): multipart/related with the HTML part first."""
    message = EmailMessage(policy=SMTP)
    message["Subject"] = row.title
    message["Date"] = "Thu, 01 Jan 2026 00:00:00 +0000"
    message["MIME-Version"] = "1.0"
    message.set_type("multipart/related")
    message.set_param("type", "text/html")
    part = EmailMessage(policy=SMTP)
    part.set_content(_html(row, xml=False), subtype="html", cte="quoted-printable")
    part["Content-Location"] = "http://example.invalid/sample.html"
    message.attach(part)
    message.set_boundary("----=_sample_boundary_5724")
    target.write_bytes(message.as_bytes())
    return HAND


def ndjson(row: Row, target: Path, _context: Context) -> str:
    records = [{"heading": row.title}, {"note": row.lead}]
    records += [{"task": item} for item in row.bullets]
    records += [{"Item": name, "Count": count} for name, count in row.table]
    target.write_text("".join(json.dumps(record) + "\n" for record in records), encoding="utf-8")
    return HAND


def tar(row: Row, target: Path, context: Context) -> str:
    """A tar of one text file, compressed by the method that the extension names."""
    data = "".join(f"{line}\n" for line in row.lines).encode("utf-8")
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.USTAR_FORMAT) as archive:
        info = tarfile.TarInfo(f"{Path(row.path).stem}.txt")
        info.size = len(data)
        info.mode = 0o644
        archive.addfile(info, io.BytesIO(data))
    raw = buffer.getvalue()
    if row.extension == "tbz2":
        target.write_bytes(bz2.compress(raw))
        return "Python tarfile and bz2"
    if row.extension == "txz":
        target.write_bytes(lzma.compress(raw, format=lzma.FORMAT_XZ))
        return "Python tarfile and lzma"
    (context.work / "sample.tar").write_bytes(raw)
    context.run("zstd", "-q", "-19", "-f", "sample.tar", "-o", str(target.resolve()))
    return f"Python tarfile and {tool_version('zstd', '--version')}"


WRITERS = {
    "subtitle": subtitle,
    "calendar": calendar,
    "contact": contact,
    "endnote": endnote,
    "djot": djot,
    "doctags": doctags,
    "xhtml": xhtml,
    "mhtml": mhtml,
    "ndjson": ndjson,
    "tar": tar,
}
