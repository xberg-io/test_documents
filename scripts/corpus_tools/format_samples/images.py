"""Writers of the raster formats. Pillow draws the text on a page, and the encoder of each format writes it.

The image sequences (.heics, .heifs, .avcs) need a heif-enc that writes them: libheif 1.23.7 does, 1.17 does not.
"""

import subprocess
import textwrap
from pathlib import Path
from typing import Any

from corpus_tools.format_samples.context import Context, load, tool_version, version
from corpus_tools.format_samples.rows import Row

_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_WIDTH, _HEIGHT = 1000, 760


def _page(row: Row, colour: bool = False) -> Any:
    """A page with a heading, a sentence, a list and a ruled table: grey-scale, or colour with a blue heading."""
    image_module = load("PIL.Image")
    draw_module = load("PIL.ImageDraw")
    font_module = load("PIL.ImageFont")
    image = image_module.new("RGB" if colour else "L", (_WIDTH, _HEIGHT), "white")
    draw = draw_module.Draw(image)
    heading = font_module.truetype(_BOLD, 44)
    body = font_module.truetype(_FONT, 32)
    draw.text((60, 40), row.title, font=heading, fill="navy" if colour else "black")
    y = 120
    for line in textwrap.wrap(row.lead, 52):
        draw.text((60, y), line, font=body, fill=0)
        y += 44
    y += 16
    for item in row.bullets:
        draw.ellipse((68, y + 14, 80, y + 26), fill=0)
        draw.text((100, y), item, font=body, fill=0)
        y += 48
    y += 24
    for name, count in row.table:
        draw.rectangle((60, y, 420, y + 52), outline=0, width=2)
        draw.rectangle((420, y, 620, y + 52), outline=0, width=2)
        draw.text((76, y + 8), name, font=body, fill=0)
        draw.text((436, y + 8), count, font=body, fill=0)
        y += 52
    return image


def _png(row: Row, context: Context, name: str = "page.png", colour: bool = False) -> Path:
    path = context.work / name
    _page(row, colour).save(path)
    return path


def avif(row: Row, target: Path, context: Context) -> str:
    context.run("avifenc", "-s", "6", "-q", "70", "-j", "1", str(_png(row, context)), "out.avif")
    target.write_bytes((context.work / "out.avif").read_bytes())
    return f"{tool_version('avifenc', '--version')}, page by {version('pillow')}"


def jpeg2000(row: Row, target: Path, context: Context) -> str:
    """`.jpc` and `.j2c` are a bare codestream; `.jpg2` is the JP2 file format."""
    codestream = row.extension in ("j2c", "jpc")
    name = "out.j2k" if codestream else "out.jp2"
    context.run("opj_compress", "-i", str(_png(row, context)), "-o", name, "-r", "20")
    target.write_bytes((context.work / name).read_bytes())
    banner = subprocess.run(["opj_compress", "-h"], capture_output=True, text=True, check=False).stdout
    library = next((line.strip() for line in banner.splitlines() if "openjp2 library" in line), "")
    return f"OpenJPEG opj_compress ({library}), page by {version('pillow')}"


def jbig2(row: Row, target: Path, context: Context) -> str:
    """A JBIG2 file (with its file header) of the page, thresholded to black and white."""
    page = _page(row).point(lambda value: 0 if value < 160 else 255).convert("1")
    source = context.work / "page.pbm"
    page.save(source)
    done = subprocess.run(["jbig2", "-s", "page.pbm"], cwd=context.work, capture_output=True, check=True)
    target.write_bytes(done.stdout)
    return f"{tool_version('jbig2', '--version')}, page by {version('pillow')}"


def heif(row: Row, target: Path, context: Context) -> str:
    context.run("heif-enc", "-q", "70", "-o", "out.heif", str(_png(row, context)))
    target.write_bytes((context.work / "out.heif").read_bytes())
    return f"{tool_version('heif-enc', '--version')}, page by {version('pillow')}"


def sequence(row: Row, target: Path, context: Context) -> str:
    """An image sequence of two frames of the same page: HEVC for .heics and .heifs, AVC for .avcs.

    The .heics page is in colour and the .heifs page is grey-scale, so that the set holds both HEVC layouts.
    """
    colour = row.extension == "heics"
    frames = [str(_png(row, context, f"frame{n}.png", colour)) for n in (1, 2)]
    codec, config = (["--avc"], b"avcC") if row.extension == "avcs" else ([], b"hvcC")
    context.run(context.heif_enc, "-S", *codec, "-q", "70", "-o", "out.heif", *frames)
    data = (context.work / "out.heif").read_bytes()
    # ~keep An older heif-enc reads -S as another option and writes two still images with exit code 0.
    if b"moov" not in data or config not in data:
        raise ValueError(f"{context.heif_enc} wrote no {config.decode()} image sequence; libheif 1.23.7 writes one")
    target.write_bytes(data)
    return f"libheif heif-enc {tool_version(context.heif_enc, '--version')}, page by {version('pillow')}"


WRITERS = {
    "avif": avif,
    "jpeg2000": jpeg2000,
    "jbig2": jbig2,
    "heif": heif,
    "sequence": sequence,
}
