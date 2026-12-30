"""Set the time stamps and session ids that a tool writes into its file to fixed values.

LibreOffice and GDAL put the time of the run into ZIP entries and into the metadata of OpenDocument files, and
LibreOffice puts a random revision id into the settings.
"""

import re
import zipfile
from pathlib import Path

from corpus_tools.format_samples.context import FIXED_ISO, FIXED_TIME

_DATE = re.compile(rb"(<(?:meta:creation-date|dc:date)>)[^<]*<")
_REVISION = re.compile(rb'(config:name="Rsid(?:Root)?" config:type="int">)\d+<')
_REVISION_ATTRIBUTE = re.compile(rb'((?:officeooo):(?:rsid|paragraph-rsid)=")[0-9a-f]+"')


def _fix_xml(data: bytes) -> bytes:
    data = _DATE.sub(rb"\g<1>%s<" % FIXED_ISO.encode(), data)
    data = _REVISION.sub(rb"\g<1>1<", data)
    return _REVISION_ATTRIBUTE.sub(rb'\g<1>00000001"', data)


def fix_stamps(path: Path) -> None:
    """Rewrite `path` in place; a file that is neither a ZIP package nor a flat OpenDocument file stays as it is."""
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as source:
            entries = [(info, source.read(info)) for info in source.infolist()]
        with zipfile.ZipFile(path, "w") as out:
            for old, body in entries:
                info = zipfile.ZipInfo(old.filename, date_time=FIXED_TIME)
                info.compress_type = old.compress_type
                out.writestr(info, _fix_xml(body) if old.filename.endswith(".xml") else body)
    elif path.suffix == ".fods":
        path.write_bytes(_fix_xml(path.read_bytes()))
