"""Writers of the databases and of the map formats (GDAL's ogr2ogr writes the map formats from GeoJSON)."""

import json
import sqlite3
from pathlib import Path

from corpus_tools.format_samples.context import FIXED_ISO, Context, tool_version
from corpus_tools.format_samples.rows import Row

_DRIVERS = {
    "gml": ("GML", ()),
    "gpx": ("GPX", ()),
    "kml": ("KML", ()),
    "kmz": ("LIBKML", ()),
    "gpkg": ("GPKG", ("-dsco", "ADD_GPKG_OGR_CONTENTS=NO", "-lco", "SPATIAL_INDEX=NO")),
    "gpkx": ("GPKG", ("-dsco", "ADD_GPKG_OGR_CONTENTS=NO", "-lco", "SPATIAL_INDEX=NO")),
    "shp": ("ESRI Shapefile", ("-lco", "DBF_DATE_LAST_UPDATE=2026-01-01")),
    "shz": ("ESRI Shapefile", ("-lco", "DBF_DATE_LAST_UPDATE=2026-01-01")),
}


def _features(row: Row) -> list[dict[str, object]]:
    """One point for each line of text: `name` is a short label and `note` the line. GPX takes `name` and `desc`."""
    note_field = "desc" if row.extension == "gpx" else "note"
    return [
        {
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [0.001 * n, 0.002 * n]},
            "properties": {"name": f"point {n}", note_field: line},
        }
        for n, line in enumerate(row.lines, 1)
    ]


def geo(row: Row, target: Path, context: Context) -> str:
    collection = {"type": "FeatureCollection", "name": row.path.rsplit("/", 1)[-1], "features": _features(row)}
    text = json.dumps(collection, indent=1) + "\n"
    if row.extension == "geojson":
        target.write_text(text, encoding="utf-8")
        return "written by hand from RFC 7946 (Python standard library)"
    source = context.work / "source.geojson"
    source.write_text(text, encoding="utf-8")
    driver, options = _DRIVERS[row.extension]
    name = f"out.{row.extension}" if row.extension != "gpkx" else "out.gpkg"
    layer = "sample" if row.extension != "gpx" else "waypoints"
    context.run(
        "ogr2ogr",
        "-f",
        driver,
        "-nln",
        layer,
        *options,
        name,
        "source.geojson",
        OGR_CURRENT_DATE=FIXED_ISO,
        SHAPE_ENCODING="UTF-8",
    )
    target.write_bytes((context.work / name).read_bytes())
    if row.extension == "shp":
        for side in ("shx", "dbf"):
            target.with_suffix(f".{side}").write_bytes((context.work / f"out.{side}").read_bytes())
    return tool_version("ogr2ogr", "--version")


def database(row: Row, target: Path, _context: Context) -> str:
    """An SQLite database with a table of notes and a table of counts."""
    connection = sqlite3.connect(target)
    try:
        connection.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, line TEXT)")
        connection.executemany("INSERT INTO notes (line) VALUES (?)", [(line,) for line in row.lines[:5]])
        connection.execute("CREATE TABLE counts (Item TEXT, Count INTEGER)")
        connection.executemany("INSERT INTO counts VALUES (?, ?)", [(a, int(b)) for a, b in row.table[1:]])
        connection.commit()
    finally:
        connection.close()
    return f"Python sqlite3, SQLite {sqlite3.sqlite_version}"


WRITERS = {"geo": geo, "sqlite": database}
