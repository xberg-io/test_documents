"""Run the writer of each row, then write the ground truth beside it."""

import tempfile
from pathlib import Path

from corpus_tools.format_samples import cad, geo, images, markup, office, wordperfect
from corpus_tools.format_samples.context import Context
from corpus_tools.format_samples.rows import ROWS, Row
from corpus_tools.format_samples.stamps import fix_stamps

WRITERS = {**markup.WRITERS, **office.WRITERS, **geo.WRITERS, **cad.WRITERS, **images.WRITERS, **wordperfect.WRITERS}

# ~keep No option makes these two runs equal: the .xls family holds its save time, and ezdxf orders objects anew.
NOT_BYTE_STABLE = ("xls/sample_xlt.xlt", "data_formats/sample_dxf.dxf")


def ground_truth_path(root: Path, row: Row) -> Path:
    stem = Path(row.path).stem
    return root / "ground_truth" / row.extension / f"{stem}.txt"


def build_row(root: Path, row: Row, heif_enc: str) -> str:
    target = root / row.path
    target.parent.mkdir(parents=True, exist_ok=True)
    truth = ground_truth_path(root, row)
    # ~keep A writer that fails must not leave the file of an earlier run in the publish set.
    target.unlink(missing_ok=True)
    if row.extension == "shp":
        for side in (".shx", ".dbf"):
            target.with_suffix(side).unlink(missing_ok=True)
    truth.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory() as work:
        tool = WRITERS[row.writer](row, target, Context(Path(work), heif_enc))
    fix_stamps(target)
    truth.parent.mkdir(parents=True, exist_ok=True)
    truth.write_text("".join(f"{line}\n" for line in row.lines), encoding="utf-8")
    return tool


def build(root: Path, only: list[str], heif_enc: str) -> int:
    if unknown := sorted(set(only) - {row.path for row in ROWS}):
        print(f"no row for {', '.join(unknown)}")
        return 2
    rows = [row for row in ROWS if not only or row.path in only]
    failed = 0
    for row in rows:
        try:
            tool = build_row(root, row, heif_enc)
        except Exception as error:  # noqa: BLE001 - one broken writer must not hide the state of the other rows
            failed += 1
            print(f"FAIL\t{row.path}\t{type(error).__name__}: {error}")
            continue
        repeat = "bytes differ on each run" if row.path in NOT_BYTE_STABLE else "same bytes on each run"
        print(f"OK\t{row.path}\t{tool}\t{(root / row.path).stat().st_size}\t{repeat}")
    print(f"built {len(rows) - failed} of {len(rows)}")
    return 1 if failed else 0
