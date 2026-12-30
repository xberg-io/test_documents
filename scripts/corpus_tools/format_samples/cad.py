"""Writers of the CAD formats: DXF by ezdxf, IFC by IfcOpenShell, STEP and IGES by Open CASCADE (cadquery-ocp)."""

import hashlib
from pathlib import Path

from corpus_tools.format_samples.context import AUTHOR, Context, load, version
from corpus_tools.format_samples.rows import Row

_STAMP = "2026-01-01T00:00:00"


def dxf(row: Row, target: Path, _context: Context) -> str:
    ezdxf = load("ezdxf")
    ezdxf.options.write_fixed_meta_data_for_testing = True
    document = ezdxf.new("R2018")
    space = document.modelspace()
    for n, line in enumerate((row.title, row.lead, *row.bullets)):
        space.add_text(line, height=2.5).set_placement((0, -5 * n))
    for r, (name, count) in enumerate(row.table):
        space.add_text(name, height=2.5).set_placement((0, -40 - 5 * r))
        space.add_text(count, height=2.5).set_placement((40, -40 - 5 * r))
    document.header["$LASTSAVEDBY"] = AUTHOR
    document.saveas(target)
    return version("ezdxf")


def ifc(row: Row, target: Path, _context: Context) -> str:
    """An IFC4 project: the title and lead name it, and each item is a proxy with its count as a property."""
    guid = load("ifcopenshell.guid")
    model = load("ifcopenshell").file(schema="IFC4")

    def new_id(seed: str) -> str:
        return guid.compress(hashlib.sha256(seed.encode()).hexdigest()[:32])

    model.create_entity("IfcProject", GlobalId=new_id(row.title), Name=row.title, Description=row.lead)
    for n, item in enumerate(row.bullets):
        model.create_entity("IfcBuildingElementProxy", GlobalId=new_id(f"proxy {n} {item}"), Name=item)
    values = [
        model.create_entity("IfcPropertySingleValue", Name=name, NominalValue=model.create_entity("IfcLabel", count))
        for name, count in row.table
    ]
    model.create_entity("IfcPropertySet", GlobalId=new_id(f"set {row.title}"), Name="Item Count", HasProperties=values)
    model.header.file_name.time_stamp = _STAMP
    model.write(str(target))
    return version("ifcopenshell")


def _named_points(row: Row) -> list[tuple[str, object]]:
    """One vertex for each line of text: the smallest shape that can carry a part name."""
    point = load("OCP.gp").gp_Pnt
    make_vertex = load("OCP.BRepBuilderAPI").BRepBuilderAPI_MakeVertex
    return [(line, make_vertex(point(float(n), 0.0, 0.0)).Vertex()) for n, line in enumerate(row.lines)]


def step(row: Row, target: Path, _context: Context) -> str:
    """A STEP AP214 assembly with one named part for each line of text."""
    document = load("OCP.TDocStd").TDocStd_Document(load("OCP.TCollection").TCollection_ExtendedString("sample"))
    tool = load("OCP.XCAFDoc").XCAFDoc_DocumentTool.ShapeTool_s(document.Main())
    set_name = load("OCP.TDataStd").TDataStd_Name.Set_s
    text = load("OCP.TCollection").TCollection_ExtendedString
    for name, shape in _named_points(row):
        set_name(tool.AddShape(shape, False), text(name))
    writer = load("OCP.STEPCAFControl").STEPCAFControl_Writer()
    writer.Transfer(document, load("OCP.STEPControl").STEPControl_StepModelType.STEPControl_AsIs)
    header = load("OCP.APIHeaderSection").APIHeaderSection_MakeHeader(writer.Writer().Model())
    header.SetTimeStamp(load("OCP.TCollection").TCollection_HAsciiString(_STAMP))
    header.SetName(load("OCP.TCollection").TCollection_HAsciiString(row.title))
    header.SetAuthorValue(1, load("OCP.TCollection").TCollection_HAsciiString(AUTHOR))
    header.SetOrganizationValue(1, load("OCP.TCollection").TCollection_HAsciiString(AUTHOR))
    done = writer.Write(str(target))
    if done != load("OCP.IFSelect").IFSelect_ReturnStatus.IFSelect_RetDone:
        raise RuntimeError(f"STEP write returned {done}")
    return version("cadquery-ocp")


def iges(row: Row, target: Path, _context: Context) -> str:
    """An IGES file: the text is in the Start section, which IGES 5.3 reserves for readable text."""
    writer = load("OCP.IGESControl").IGESControl_Writer("MM", 0)
    for _, shape in _named_points(row)[:1]:
        writer.AddShape(shape)
    writer.ComputeModel()
    model = writer.Model()
    text = load("OCP.TCollection").TCollection_HAsciiString
    for n, line in enumerate(row.lines):
        model.AddStartLine(line, n + 1)
    header = model.GlobalSection()
    header.SetDate(text("20260101.000000"))
    header.SetLastChangeDate(text("20260101.000000"))
    # ~keep Without these two values Open CASCADE writes the login name of the machine into the file.
    header.SetAuthorName(text(AUTHOR))
    header.SetCompanyName(text(AUTHOR))
    model.SetGlobalSection(header)
    if not writer.Write(str(target)):
        raise RuntimeError("IGES write failed")
    return version("cadquery-ocp")


WRITERS = {"dxf": dxf, "ifc": ifc, "step": step, "iges": iges}
