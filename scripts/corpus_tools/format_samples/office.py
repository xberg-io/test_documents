"""Writers of the word processor, spreadsheet, presentation and drawing formats.

The OOXML variants (.docm, .dotx, .potm, .xltx and the like) differ from the plain document by the content type of the
main part. The writers make the plain document with python-docx, openpyxl or python-pptx and set that content type,
with no macro part. LibreOffice writes the binary and OpenDocument formats with the time of the run, which
stamps.py then sets to a fixed time.
"""

import io
import re
import zipfile
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

from corpus_tools.format_samples.context import AUTHOR, FIXED_ISO, FIXED_TIME, Context, load, tool_version, version
from corpus_tools.format_samples.rows import Row

_WORD = "application/vnd.openxmlformats-officedocument.wordprocessingml"
_SHEET = "application/vnd.openxmlformats-officedocument.spreadsheetml"
_SLIDES = "application/vnd.openxmlformats-officedocument.presentationml"
_MAIN_TYPES = {
    "docm": "application/vnd.ms-word.document.macroEnabled.main+xml",
    "dotx": f"{_WORD}.template.main+xml",
    "dotm": "application/vnd.ms-word.template.macroEnabledTemplate.main+xml",
    "potx": f"{_SLIDES}.template.main+xml",
    "potm": "application/vnd.ms-powerpoint.template.macroEnabled.main+xml",
    "xlsm": "application/vnd.ms-excel.sheet.macroEnabled.main+xml",
    "xltx": f"{_SHEET}.template.main+xml",
    "xltm": "application/vnd.ms-excel.template.macroEnabled.main+xml",
}
_PLAIN_TYPES = {
    "docm": f"{_WORD}.document.main+xml",
    "dotx": f"{_WORD}.document.main+xml",
    "dotm": f"{_WORD}.document.main+xml",
    "potx": f"{_SLIDES}.presentation.main+xml",
    "potm": f"{_SLIDES}.presentation.main+xml",
    "xlsm": f"{_SHEET}.sheet.main+xml",
    "xltx": f"{_SHEET}.sheet.main+xml",
    "xltm": f"{_SHEET}.sheet.main+xml",
}


def _save_variant(data: bytes, extension: str, target: Path) -> None:
    """Write the package again with the content type of `extension` and with fixed time stamps."""
    source = zipfile.ZipFile(io.BytesIO(data))
    with zipfile.ZipFile(target, "w") as out:
        for name in source.namelist():
            body = source.read(name)
            if name == "[Content_Types].xml":
                text = body.decode("utf-8")
                if _PLAIN_TYPES[extension] not in text:
                    raise ValueError(f"the package has no {_PLAIN_TYPES[extension]} part")
                body = text.replace(_PLAIN_TYPES[extension], _MAIN_TYPES[extension]).encode("utf-8")
            if name == "docProps/core.xml":
                body = re.sub(rb"(<dcterms:(?:created|modified)[^>]*>)[^<]*<", rb"\g<1>%s<" % FIXED_ISO.encode(), body)
            info = zipfile.ZipInfo(name, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            out.writestr(info, body)


def _sign(properties: Any) -> None:
    """Replace the author, last editor and comment that a python-docx or python-pptx template holds."""
    properties.author = AUTHOR
    properties.last_modified_by = AUTHOR
    properties.comments = ""


def _docx(row: Row) -> bytes:
    document = load("docx").Document()
    document.add_heading(row.title, level=1)
    document.add_paragraph(row.lead)
    for item in row.bullets:
        document.add_paragraph(item, style="List Bullet")
    table = document.add_table(rows=len(row.table), cols=2)
    for r, pair in enumerate(row.table):
        for c, value in enumerate(pair):
            table.cell(r, c).text = value
    _sign(document.core_properties)
    buffer = io.BytesIO()
    document.save(buffer)
    return buffer.getvalue()


def _xlsx(row: Row) -> bytes:
    book = load("openpyxl").Workbook()
    book.properties.creator = AUTHOR
    book.properties.lastModifiedBy = AUTHOR
    sheet = book.active
    sheet.title = "Sample"
    for line in (row.title, row.lead, *row.bullets):
        sheet.append([line])
    for name, count in row.table:
        sheet.append([name, int(count) if count.isdigit() else count])
    buffer = io.BytesIO()
    book.save(buffer)
    return buffer.getvalue()


def _place(shape: Any, width: int, height: int, box: tuple[float, float, float, float]) -> None:
    """Put a shape at fractions of the slide: left, top, width, height."""
    left, top, wide, high = box
    shape.left, shape.top = int(width * left), int(height * top)
    shape.width, shape.height = int(width * wide), int(height * high)


def _pptx(row: Row, size: tuple[int, int] = (9144000, 6858000)) -> bytes:
    pptx = load("pptx")
    presentation = pptx.Presentation()
    presentation.slide_width, presentation.slide_height = size
    width, height = size
    slide = presentation.slides.add_slide(presentation.slide_layouts[1])
    slide.shapes.title.text = row.title
    _place(slide.shapes.title, width, height, (0.05, 0.05, 0.9, 0.2))
    _place(slide.placeholders[1], width, height, (0.05, 0.3, 0.9, 0.65))
    body = slide.placeholders[1].text_frame
    body.text = row.lead
    for item in row.bullets:
        paragraph = body.add_paragraph()
        paragraph.text = item
        paragraph.level = 1
    second = presentation.slides.add_slide(presentation.slide_layouts[6])
    shape = second.shapes.add_table(len(row.table), 2, width // 20, height // 8, width * 9 // 10, height // 2)
    for r, pair in enumerate(row.table):
        for c, value in enumerate(pair):
            shape.table.cell(r, c).text = value
    scale = width / 9144000
    if scale < 1:
        # ~keep The template sizes its fonts for a full slide; on a small slide the text would leave the page.
        points = load("pptx.util").Pt
        frames = [slide.shapes.title.text_frame, body]
        frames += [shape.table.cell(r, c).text_frame for r in range(len(row.table)) for c in range(2)]
        for frame in frames:
            for paragraph in frame.paragraphs:
                paragraph.font.size = points(max(1, round(24 * scale)))
    # ~keep The default template holds a preview picture, which LibreOffice copies into a .ppt file.
    package = presentation.part.package
    for relation in list(package.iter_rels()):
        if relation.reltype.endswith("/metadata/thumbnail"):
            package.drop_rel(relation.rId)
    _sign(presentation.core_properties)
    buffer = io.BytesIO()
    presentation.save(buffer)
    return buffer.getvalue()


def docx_variant(row: Row, target: Path, _context: Context) -> str:
    _save_variant(_docx(row), row.extension, target)
    return f"{version('python-docx')}; main content type set from ECMA-376"


def xlsx_variant(row: Row, target: Path, _context: Context) -> str:
    _save_variant(_xlsx(row), row.extension, target)
    return f"{version('openpyxl')}; main content type set from ECMA-376"


def pptx_variant(row: Row, target: Path, _context: Context) -> str:
    _save_variant(_pptx(row), row.extension, target)
    return f"{version('python-pptx')}; main content type set from ECMA-376"


_NO_THUMBNAIL = """<?xml version="1.0" encoding="UTF-8"?>
<oor:items xmlns:oor="http://openoffice.org/2001/registry">
<item oor:path="/org.openoffice.Office.Common/Save/Document"><prop oor:name="GenerateThumbnail" oor:op="fuse">
<value>false</value></prop></item>
</oor:items>
"""


def _convert(context: Context, source: Path, export: str, target: Path) -> None:
    """Convert with LibreOffice in a profile of its own, so that no other process shares it.

    The profile turns off the preview picture, which makes a .ppt file several times as large as its text.
    """
    extension = export.split(":", 1)[0]
    settings = context.work / "profile" / "user" / "registrymodifications.xcu"
    settings.parent.mkdir(parents=True, exist_ok=True)
    settings.write_text(_NO_THUMBNAIL, encoding="utf-8")
    profile = f"-env:UserInstallation=file://{context.work}/profile"
    context.run("soffice", profile, "--headless", "--convert-to", export, "--outdir", str(context.work), str(source))
    made = context.work / f"{source.stem}.{extension}"
    target.write_bytes(made.read_bytes())


_FODT = """<?xml version="1.0" encoding="UTF-8"?>
<office:document xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
 xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
 xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0"
 office:version="1.3" office:mimetype="application/vnd.oasis.opendocument.text">
<office:body><office:text>
<text:h text:outline-level="1">{title}</text:h>
<text:p>{lead}</text:p>
<text:list>{items}</text:list>
<table:table table:name="Counts"><table:table-column table:number-columns-repeated="2"/>{rows}</table:table>
</office:text></office:body>
</office:document>
"""


def _table_rows(row: Row) -> str:
    return "".join(
        "<table:table-row>"
        + "".join(f"<table:table-cell><text:p>{escape(value)}</text:p></table:table-cell>" for value in pair)
        + "</table:table-row>"
        for pair in row.table
    )


def _list_items(row: Row) -> str:
    return "".join(f"<text:list-item><text:p>{escape(item)}</text:p></text:list-item>" for item in row.bullets)


def flat_text(row: Row, target: Path, context: Context) -> str:
    """A flat OpenDocument text, written by hand, so that it holds no styles. LibreOffice reads it back as a check."""
    target.write_text(
        _FODT.format(title=escape(row.title), lead=escape(row.lead), items=_list_items(row), rows=_table_rows(row)),
        encoding="utf-8",
    )
    source = context.work / "check.fodt"
    source.write_bytes(target.read_bytes())
    _convert(context, source, "txt:Text", context.work / "check.txt")
    read = (context.work / "check.txt").read_text(encoding="utf-8-sig")
    missing = [line for line in (row.title, row.lead) if line not in read]
    if missing:
        raise ValueError(f"LibreOffice does not read {missing}")
    return f"written by hand from ODF 1.3; checked with {tool_version('soffice', '--version')}"


_EXPORTS = {
    "ott": "ott:writer8_template",
    "fods": "fods:OpenDocument Spreadsheet Flat XML",
    "ppt": "ppt:MS PowerPoint 97",
    "pot": "pot:MS PowerPoint 97 Vorlage",
    "pps": "pps:MS PowerPoint 97 AutoPlay",
    "xlt": "xlt:MS Excel 97 Vorlage/Template",
}


def _via_libreoffice(row: Row, target: Path, context: Context, source_name: str, data: bytes) -> str:
    source = context.work / source_name
    source.write_bytes(data)
    _convert(context, source, _EXPORTS[row.extension], target)
    return f"{tool_version('soffice', '--version')}, from {source_name.rsplit('.', 1)[1]}"


def office_text(row: Row, target: Path, context: Context) -> str:
    return _via_libreoffice(row, target, context, "source.docx", _docx(row))


def office_sheet(row: Row, target: Path, context: Context) -> str:
    return _via_libreoffice(row, target, context, "source.xlsx", _xlsx(row))


def ppt_binary(row: Row, target: Path, context: Context) -> str:
    # ~keep LibreOffice writes a preview of the first slide at the slide size; a small slide keeps the file small.
    return _via_libreoffice(row, target, context, "source.pptx", _pptx(row, size=(1219200, 914400)))


def xls_binary(row: Row, target: Path, context: Context) -> str:
    return _via_libreoffice(row, target, context, "source.xlsx", _xlsx(row))


_FODG = """<?xml version="1.0" encoding="UTF-8"?>
<office:document xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
 xmlns:draw="urn:oasis:names:tc:opendocument:xmlns:drawing:1.0"
 xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
 xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0"
 xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0"
 xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0"
 office:version="1.3" office:mimetype="application/vnd.oasis.opendocument.graphics">
<office:automatic-styles><style:page-layout style:name="pm1"/></office:automatic-styles>
<office:master-styles><style:master-page style:name="Default" style:page-layout-name="pm1"/></office:master-styles>
<office:body><office:drawing>
<draw:page draw:name="page1" draw:master-page-name="Default">
<draw:frame svg:x="1cm" svg:y="1cm" svg:width="18cm" svg:height="6cm"><draw:text-box>
<text:p>{title}</text:p>
<text:p>{lead}</text:p>
<text:list>{items}</text:list>
</draw:text-box></draw:frame>
<draw:frame svg:x="1cm" svg:y="9cm" svg:width="12cm" svg:height="6cm"><table:table>
<table:table-column table:number-columns-repeated="2"/>{rows}</table:table></draw:frame>
</draw:page>
</office:drawing></office:body>
</office:document>
"""


def drawing(row: Row, target: Path, context: Context) -> str:
    source = context.work / "source.fodg"
    source.write_text(
        _FODG.format(title=escape(row.title), lead=escape(row.lead), items=_list_items(row), rows=_table_rows(row)),
        encoding="utf-8",
    )
    _convert(context, source, "odg:draw8", target)
    return f"{tool_version('soffice', '--version')}, from a flat ODG written by hand"


WRITERS = {
    "docx_variant": docx_variant,
    "xlsx_variant": xlsx_variant,
    "pptx_variant": pptx_variant,
    "office_text": office_text,
    "office_sheet": office_sheet,
    "flat_text": flat_text,
    "ppt_binary": ppt_binary,
    "xls_binary": xls_binary,
    "drawing": drawing,
}
