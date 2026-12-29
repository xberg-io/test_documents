#!/usr/bin/env python3
r"""Build the synthetic regression pages for xberg-io/xberg #3665, #3668, #3682, #3685, #3686, #3688 and #3705.

Each page is the reproducer of its issue, with invented text in standard fonts. The issue number
ends every file name:

- #3665: a prose page and two table pages whose digits are filled glyph outlines, each with a
  running header and footer in /Artifact /Pagination marked content painted through a Form XObject.
- #3668: a rotated page whose words are placed one by one, with no space characters.
- #3705: a display formula set in CMMI10 with a subscript underscore, whose TeX must keep `\_`.
- #3682: an unruled table: a stacked header band that reads as one header row over one numeric
  row, the two-row table that the heuristic gate used to refuse.
- #3685: a subset Symbol font whose ToUnicode maps to the private-use bracket pieces
  U+F8EB..U+F8ED.
- #3686: a sentence whose inline math ends before an opening bracket it does not close.
- #3688: a 12-page packet whose `Attachment B` line sits on pages 2, 5 and 9 only.

    python3 scripts/build_regression_pages_3710.py <dir>

The output depends on nothing but the script and the deflate implementation behind `zlib.compress`.
Two runs on the same zlib write the same bytes; the pinned hashes in `corpus.lock.json` come from
the same zlib 1.2.12 as the other synthetic pages.
"""

import argparse
import random
import sys
import zlib
from pathlib import Path

GLYPHS = {
    "0": (
        1303,
        "M651 1360 C547 1360 468 1308 416 1206 C364 1104 338 950 338 745 C338 540 364 386 416 284 C468 182 547 131 651 131 C755 131 834 182 886 284 C938 386 965 540 965 745 C965 950 938 1104 886 1206 C834 1308 755 1360 651 1360 Z M651 1520 C818 1520 946 1453 1034 1321 C1122 1189 1167 997 1167 745 C1167 493 1122 301 1034 169 C946 37 818 -29 651 -29 C483 -29 355 37 267 169 C179 301 135 493 135 745 C135 997 179 1189 267 1321 C355 1453 483 1520 651 1520 Z",
    ),
    "1": (
        1303,
        "M254 170 L584 170 L584 1309 L225 1237 L225 1421 L582 1493 L784 1493 L784 170 L1114 170 L1114 0 L254 0 Z",
    ),
    "2": (
        1303,
        "M393 170 L1098 170 L1098 0 L150 0 L150 170 C226 249 331 355 463 489 C595 623 679 709 713 748 C777 820 822 882 848 932 C874 982 887 1032 887 1081 C887 1160 859 1225 803 1275 C747 1325 675 1350 586 1350 C522 1350 455 1339 385 1317 C315 1295 240 1261 160 1217 L160 1421 C241 1453 317 1478 388 1495 C458 1511 523 1520 582 1520 C736 1520 860 1481 952 1404 C1044 1326 1090 1223 1090 1094 C1090 1032 1078 974 1055 919 C1032 864 990 799 930 725 C913 705 860 649 771 557 C681 465 555 336 393 170 Z",
    ),
    "3": (
        1303,
        "M831 805 C927 784 1003 741 1057 676 C1111 610 1139 530 1139 434 C1139 286 1088 172 987 92 C885 11 741 -29 555 -29 C492 -29 427 -22 361 -10 C295 1 226 20 156 45 L156 240 C212 207 273 182 340 166 C406 149 476 141 549 141 C675 141 772 166 838 216 C904 266 938 338 938 434 C938 522 907 590 845 640 C783 690 698 715 588 715 L414 715 L414 881 L596 881 C695 881 771 900 824 940 C876 980 903 1037 903 1112 C903 1188 875 1247 821 1288 C767 1329 689 1350 588 1350 C532 1350 473 1344 410 1332 C346 1320 277 1301 201 1276 L201 1456 C277 1477 349 1493 416 1504 C483 1514 546 1520 606 1520 C759 1520 880 1485 970 1415 C1059 1345 1104 1251 1104 1133 C1104 1050 1080 980 1033 923 C985 866 918 827 831 805 Z",
    ),
    "4": (
        1303,
        "M774 1317 L264 520 L774 520 Z M721 1493 L975 1493 L975 520 L1188 520 L1188 352 L975 352 L975 0 L774 0 L774 352 L100 352 L100 547 Z",
    ),
    "5": (
        1303,
        "M221 1493 L1014 1493 L1014 1323 L406 1323 L406 957 C435 967 464 974 494 979 C523 984 552 987 582 987 C748 987 880 941 978 850 C1075 758 1124 635 1124 479 C1124 318 1074 193 974 104 C874 15 733 -29 551 -29 C488 -29 424 -23 359 -13 C294 -2 227 13 158 35 L158 238 C218 205 280 181 344 165 C408 149 475 141 547 141 C662 141 753 171 821 232 C888 292 922 375 922 479 C922 583 888 665 821 726 C753 786 662 817 547 817 C493 817 439 811 385 799 C331 787 277 768 221 743 Z",
    ),
    "6": (
        1303,
        "M676 827 C585 827 513 796 460 734 C407 672 381 587 381 479 C381 371 407 286 460 224 C513 162 585 131 676 131 C766 131 838 162 891 224 C944 286 971 371 971 479 C971 587 944 672 891 734 C838 796 766 827 676 827 Z M1077 1460 L1077 1276 C1026 1300 975 1318 923 1331 C871 1343 820 1350 770 1350 C636 1350 534 1305 464 1215 C394 1125 354 989 344 807 C383 865 432 909 492 940 C551 971 616 987 688 987 C838 987 956 941 1043 850 C1130 759 1174 635 1174 479 C1174 325 1128 202 1038 110 C947 17 826 -29 676 -29 C503 -29 371 37 280 169 C188 301 143 493 143 745 C143 981 199 1169 311 1309 C423 1449 573 1520 762 1520 C812 1520 863 1515 915 1505 C967 1495 1021 1480 1077 1460 Z",
    ),
    "7": (1303, "M168 1493 L1128 1493 L1128 1407 L586 0 L375 0 L885 1323 L168 1323 Z"),
    "8": (
        1303,
        "M651 709 C555 709 479 683 424 632 C369 580 342 510 342 420 C342 330 369 259 424 208 C479 156 555 131 651 131 C747 131 822 156 878 208 C933 260 961 330 961 420 C961 510 933 580 878 632 C823 683 747 709 651 709 Z M449 795 C362 816 294 856 246 916 C198 975 174 1047 174 1133 C174 1252 216 1346 301 1416 C386 1485 503 1520 651 1520 C799 1520 916 1485 1001 1416 C1085 1346 1128 1252 1128 1133 C1128 1047 1103 975 1055 916 C1007 856 940 816 854 795 C951 772 1027 728 1081 662 C1135 596 1163 515 1163 420 C1163 275 1118 164 1030 87 C942 9 815 -29 651 -29 C486 -29 359 9 271 87 C183 164 139 275 139 420 C139 515 166 596 221 662 C275 728 351 772 449 795 Z M375 1114 C375 1036 399 976 447 933 C495 889 563 868 651 868 C737 868 805 889 854 933 C903 976 928 1036 928 1114 C928 1191 903 1251 854 1295 C805 1338 737 1360 651 1360 C563 1360 495 1338 447 1295 C399 1251 375 1191 375 1114 Z",
    ),
    "9": (
        1303,
        "M225 31 L225 215 C275 191 327 172 379 160 C431 147 482 141 532 141 C665 141 767 185 837 275 C907 365 948 501 958 684 C919 626 870 582 811 552 C751 521 686 506 614 506 C464 506 346 551 259 641 C172 731 129 855 129 1012 C129 1165 174 1288 265 1381 C355 1473 476 1520 627 1520 C799 1520 931 1453 1022 1321 C1113 1189 1159 997 1159 745 C1159 509 1103 321 991 181 C879 41 729 -29 541 -29 C490 -29 439 -24 387 -14 C335 -4 281 11 225 31 Z M627 664 C717 664 789 695 842 757 C895 819 922 904 922 1012 C922 1119 895 1204 842 1266 C789 1328 717 1360 627 1360 C536 1360 464 1328 411 1266 C358 1204 332 1119 332 1012 C332 904 358 819 411 757 C464 695 536 664 627 664 Z",
    ),
    ".": (651, "M219 254 L430 254 L430 0 L219 0 Z"),
    ",": (651, "M240 254 L451 254 L451 82 L287 -238 L158 -238 L240 82 Z"),
    "$": (
        1303,
        "M692 -301 L592 -301 L591 0 C521 1 451 9 381 24 C311 39 240 62 170 92 L170 272 C238 229 306 197 376 175 C446 153 518 142 592 142 L592 598 C444 622 337 662 270 720 C203 777 170 856 170 956 C170 1064 206 1150 279 1213 C351 1275 456 1311 592 1321 L592 1556 L692 1556 L692 1324 C754 1321 814 1314 872 1304 C930 1294 986 1280 1042 1262 L1042 1087 C986 1115 929 1136 871 1152 C813 1167 753 1176 692 1179 L692 752 C843 728 954 687 1026 627 C1097 567 1133 485 1133 381 C1133 268 1095 179 1019 114 C943 49 834 12 692 2 Z M592 770 L592 1180 C514 1171 455 1149 415 1114 C374 1078 354 1031 354 973 C354 915 372 871 410 839 C448 807 508 784 592 770 Z M692 578 L692 145 C776 156 840 180 883 217 C926 253 948 302 948 362 C948 420 927 467 886 502 C845 536 780 562 692 578 Z",
    ),
    "-": (739, "M100 643 L639 643 L639 479 L100 479 Z"),
    "%": (
        1946,
        "M1489 657 C1431 657 1385 632 1352 583 C1319 533 1303 465 1303 377 C1303 290 1319 222 1352 172 C1385 122 1431 98 1489 98 C1545 98 1590 122 1623 172 C1656 222 1673 290 1673 377 C1673 464 1656 532 1623 582 C1590 632 1545 657 1489 657 Z M1489 784 C1594 784 1678 747 1740 674 C1802 600 1833 501 1833 377 C1833 252 1801 153 1739 80 C1677 7 1593 -29 1489 -29 C1382 -29 1298 7 1236 80 C1174 153 1143 252 1143 377 C1143 502 1174 601 1236 674 C1298 747 1383 784 1489 784 Z M457 1393 C399 1393 354 1368 321 1318 C288 1268 272 1200 272 1114 C272 1026 288 957 321 908 C353 858 399 834 457 834 C515 834 560 858 593 908 C626 957 643 1026 643 1114 C643 1200 626 1268 593 1318 C559 1368 514 1393 457 1393 Z M1360 1520 L1520 1520 L586 -29 L426 -29 Z M457 1520 C562 1520 646 1483 709 1410 C771 1337 803 1238 803 1114 C803 988 771 888 709 816 C647 743 563 707 457 707 C351 707 267 743 205 816 C143 889 113 988 113 1114 C113 1238 144 1336 206 1410 C268 1483 351 1520 457 1520 Z",
    ),
    "(": (
        799,
        "M635 1554 C545 1400 479 1249 436 1099 C392 949 371 797 371 643 C371 489 392 336 436 185 C480 34 546 -117 635 -270 L475 -270 C375 -113 300 40 250 192 C200 343 176 493 176 643 C176 791 200 941 250 1092 C299 1242 374 1396 475 1554 Z",
    ),
    ")": (
        799,
        "M164 1554 L324 1554 C424 1396 498 1242 548 1092 C598 941 623 791 623 643 C623 493 598 343 548 192 C498 40 424 -113 324 -270 L164 -270 C252 -117 318 34 362 185 C406 336 428 489 428 643 C428 797 406 949 362 1099 C318 1249 252 1400 164 1554 Z",
    ),
}

UPM = 2048


Point = tuple[float, float]


def parse(d: str) -> list[tuple[str, list[float]]]:
    t = d.split()
    i, out = 0, []
    while i < len(t):
        c = t[i][0]
        nums = [t[i][1:]] if len(t[i]) > 1 else []
        i += 1
        need = {"M": 2, "L": 2, "C": 6, "Z": 0}[c]
        while len(nums) < need:
            nums.append(t[i])
            i += 1
        out.append((c, [float(n) for n in nums]))
    return out


def split_cubic(p0: Point, p1: Point, p2: Point, p3: Point, n: int) -> list[tuple[Point, Point, Point]]:
    """De Casteljau: cut one cubic into n cubics."""
    segs, cur = [], (p0, p1, p2, p3)
    for k in range(n, 1, -1):
        t = 1.0 / k
        a, b, c, d = cur
        ab = lerp(a, b, t)
        bc = lerp(b, c, t)
        cd = lerp(c, d, t)
        abc = lerp(ab, bc, t)
        bcd = lerp(bc, cd, t)
        m = lerp(abc, bcd, t)
        segs.append((ab, abc, m))
        cur = (m, bcd, cd, d)
    segs.append(cur[1:])
    return segs


def lerp(a: Point, b: Point, t: float) -> Point:
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def glyph_ops(ch: str, split: int) -> str:
    ops, cur = [], (0.0, 0.0)
    for c, n in parse(GLYPHS[ch][1]):
        if c == "M":
            cur = (n[0], n[1])
            ops.append(f"{int(cur[0])} {int(cur[1])} m")
        elif c == "L":
            cur = (n[0], n[1])
            ops.append(f"{int(cur[0])} {int(cur[1])} l")
        elif c == "C":
            for a, b, e in split_cubic(cur, (n[0], n[1]), (n[2], n[3]), (n[4], n[5]), split):
                ops.append(f"{a[0]:.1f} {a[1]:.1f} {b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} c")
            cur = (n[4], n[5])
        else:
            ops.append("h")
    return " ".join(ops)


def table_row(rng: random.Random) -> list[str]:
    return [
        str(rng.randint(1000, 99999)),
        f"{rng.randint(0, 999)}.{rng.randint(0, 99):02d}",
        f"${format(rng.randint(1000, 9999999), ',')}",
        f"{rng.randint(0, 100)}%",
        f"({format(rng.randint(100, 999999), ',')})",
        str(rng.randint(10, 9999)),
        f"{rng.randint(0, 99)}.{rng.randint(0, 9)}",
    ]


def table_page(rng: random.Random, rows: int, split: int, cache: dict[str, str]) -> str:
    size, _left, top, pitch = 7.0, 36.0, 750.0, 9.6
    s = size / UPM
    cols = [36, 110, 175, 270, 325, 420, 500]
    out = []
    for r in range(rows):
        y = top - r * pitch
        for x0, cell in zip(cols, table_row(rng), strict=True):
            x = float(x0)
            for ch in cell:
                if ch not in cache:
                    cache[ch] = glyph_ops(ch, split)
                out.append(f"q 0.13 0.13 0.13 rg {s:.5f} 0 0 {s:.5f} {x:.2f} {y:.2f} cm {cache[ch]} f Q")
                x += GLYPHS[ch][0] * s
    return "\n".join(out)


PROSE = (
    "The committee reviewed the quarterly figures and agreed to publish the summary tables "
    "in the appendix. Each table lists the account, the period and the amount reported. "
)


def prose_page() -> str:
    lines = ["BT /F1 11 Tf 14 TL 72 720 Td"]
    words = (PROSE * 12).split()
    line = []
    for w in words:
        line.append(w)
        if len(" ".join(line)) > 80:
            lines.append(f"({' '.join(line)}) Tj T*")
            line = []
    lines.append("ET")
    return "\n".join(lines)


def build_3665(directory: Path) -> None:
    """Write the three-page outlined-table page of #3665."""
    rng = random.Random(7)  # noqa: S311 - seeded fixture bytes are pinned by hash
    objs = {}
    prose_pages, table_pages, rows, split, rule = 1, 2, 72, 3, 50
    total = prose_pages + table_pages
    objs[3] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"
    kids, nxt, cache = [], 4, {}
    for i in range(total):
        pno = i + 1
        page_id, cont_id, form_id, foot_id = nxt, nxt + 1, nxt + 2, nxt + 3
        nxt += 4
        kids.append(page_id)
        body = prose_page() if i < prose_pages else table_page(rng, rows, split, cache)
        stars = "*" * rule
        header = f"{stars} Running header of a sample page {stars}".strip()
        stamp = (
            f"\n/Artifact << /Type /Pagination /Subtype /Header /Contents ({header}) >> BDC q 1 0 0 1 72 786 cm /Fm0 Do Q EMC"
            f"\n/Artifact << /Type /Pagination /Subtype /Footer /Contents ({pno}) >> BDC q 1 0 0 1 300 35 cm /Fm1 Do Q EMC"
        )
        content = (body + stamp).encode()
        form = f"BT /F1 8 Tf 0 -6 Td ({header}) Tj ET".encode()
        foot = f"BT /F1 10 Tf 0 -7.5 Td ({pno}) Tj ET".encode()
        fz = zlib.compress(form)
        objs[form_id] = (
            (
                b"<< /Type /XObject /Subtype /Form /BBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> "
                b"/Filter /FlateDecode /Length %d >>\nstream\n" % len(fz)
            )
            + fz
            + b"\nendstream"
        )
        objs[foot_id] = (
            (
                b"<< /Type /XObject /Subtype /Form /BBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> "
                b"/Length %d >>\nstream\n" % len(foot)
            )
            + foot
            + b"\nendstream"
        )
        cz = zlib.compress(content, 9)
        objs[cont_id] = b"<< /Filter /FlateDecode /Length %d >>\nstream\n" % len(cz) + cz + b"\nendstream"
        objs[page_id] = (
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents %d 0 R "
            b"/Resources << /Font << /F1 3 0 R >> /XObject << /Fm0 %d 0 R /Fm1 %d 0 R >> >> >>"
            % (cont_id, form_id, foot_id)
        )
    objs[1] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objs[2] = b"<< /Type /Pages /Count %d /Kids [%s] >>" % (total, b" ".join(b"%d 0 R" % k for k in kids))
    buf = bytearray(b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n")
    offsets = {}
    for k in sorted(objs):
        offsets[k] = len(buf)
        buf += b"%d 0 obj\n" % k + objs[k] + b"\nendobj\n"
    xref = len(buf)
    n = max(objs) + 1
    buf += b"xref\n0 %d\n0000000000 65535 f \n" % n
    for k in range(1, n):
        buf += b"%010d 00000 n \n" % offsets[k]
    buf += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (n, xref)
    (directory / "synthetic-outlined-table-form-header-3665.pdf").write_bytes(buf)


def build_3668(directory: Path) -> None:
    """Write the one-page rotated-word page of #3668."""
    words_pool = [
        "the",
        "quick",
        "brown",
        "fox",
        "jumps",
        "over",
        "the",
        "lazy",
        "dog",
        "while",
        "seven",
        "bright",
        "yellow",
        "birds",
        "sing",
        "above",
        "a",
        "quiet",
        "river",
        "that",
        "flows",
        "past",
        "green",
        "fields",
        "and",
        "old",
        "stone",
        "walls",
        "toward",
        "the",
        "distant",
        "hills",
    ]
    widths: dict[str, int] = dict(
        zip(
            "abcdefghijklmnopqrstuvwxyz",
            [
                556,
                556,
                500,
                556,
                556,
                278,
                556,
                556,
                222,
                222,
                500,
                222,
                833,
                556,
                556,
                556,
                556,
                333,
                500,
                278,
                556,
                500,
                722,
                500,
                500,
                500,
            ],
            strict=True,
        )
    )
    rng = random.Random(3)  # noqa: S311 - seeded fixture bytes are pinned by hash
    out = ["BT", "/F1 1 Tf", "0 Tc", "0 Tw", "100 Tz", "3 Tr"]
    for line in range(30):
        pos = 40.0
        for _ in range(10):
            w = rng.choice(words_pool)
            em = sum(widths[c] for c in w) / 1000.0
            s = rng.uniform(8.0, 11.0)
            out.append(f"0 {-s:.2f} 12 0 {720 - line * 22:.2f} {572 - pos:.2f} Tm ({w}) Tj")
            pos += s * em + rng.uniform(3.0, 5.0)
            if pos > 520:
                break
    out.append("ET")
    data = "\n".join(out).encode()
    objects = {
        1: b"<< /Type /Catalog /Pages 2 0 R >>",
        2: b"<< /Type /Pages /Kids [5 0 R] /Count 1 >>",
        3: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        4: b"<< /Length %d >>\nstream\n" % len(data) + data + b"\nendstream",
        5: b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 792 612] /Rotate 270 /Resources << /Font << /F1 3 0 R >> >> /Contents 4 0 R >>",
    }
    buf = bytearray(b"%PDF-1.6\n")
    offsets = {}
    for k in sorted(objects):
        offsets[k] = len(buf)
        buf += b"%d 0 obj\n" % k + objects[k] + b"\nendobj\n"
    xref = len(buf)
    buf += b"xref\n0 6\n0000000000 65535 f \n"
    for k in range(1, 6):
        buf += b"%010d 00000 n \n" % offsets[k]
    buf += b"trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % xref
    (directory / "synthetic-rotated-words-3668.pdf").write_bytes(buf)


def _write_objects(path: Path, objects: dict[int, bytes]) -> None:
    buf = bytearray(b"%PDF-1.4\n")
    offsets = {}
    for key in sorted(objects):
        offsets[key] = len(buf)
        buf += b"%d 0 obj\n" % key + objects[key] + b"\nendobj\n"
    xref = len(buf)
    size = max(objects) + 1
    buf += b"xref\n0 %d\n0000000000 65535 f \n" % size
    for key in range(1, size):
        buf += b"%010d 00000 n \n" % offsets[key] if key in offsets else b"0000000000 65535 f \n"
    buf += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (size, xref)
    path.write_bytes(buf)


def _stream(data: bytes) -> bytes:
    return b"<< /Length %d >>\nstream\n" % len(data) + data + b"\nendstream"


def _simple_page(path: Path, content: bytes, fonts: dict[str, bytes] | None = None) -> None:
    fonts = fonts or {"F1": b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"}
    font_refs = b" ".join(b"/%s %d 0 R" % (name.encode(), 10 + index) for index, name in enumerate(fonts))
    objects = {
        1: b"<< /Type /Catalog /Pages 2 0 R >>",
        2: b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        3: (
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << "
            + font_refs
            + b" >> >> >>"
        ),
        4: _stream(content),
    }
    for index, font in enumerate(fonts.values()):
        objects[10 + index] = font
    _write_objects(path, objects)


def _cmap(chars: dict[int, str]) -> bytes:
    body = "".join(f"<{code:02X}> <{ord(ch):04X}>\n" for code, ch in chars.items())
    return (
        "/CIDInit /ProcSet findresource begin 12 dict begin begincmap\n"
        "/CMapName /Custom def /CMapType 2 def\n"
        "1 begincodespacerange <00> <FF> endcodespacerange\n"
        f"{len(chars)} beginbfchar\n{body}endbfchar\n"
        "endcmap CMapName currentdict /CMap defineresource pop end end"
    ).encode()


def _font_type1(name: str, widths: str, extra: bytes = b"") -> bytes:
    return (
        b"<< /Type /Font /Subtype /Type1 /BaseFont /"
        + name.encode()
        + b" /FirstChar 0 /LastChar 255 /Widths ["
        + widths.encode()
        + b"] /Encoding /WinAnsiEncoding "
        + extra
        + b">>"
    )


def build_3682(directory: Path) -> None:
    """Write the unruled stacked-header over one numeric row page of #3682."""
    rows = [
        (700, [("Term", 40), ("Unit", 240)]),
        (692, [("Meaning", 140), ("Code", 340)]),
        (684, [("Key", 40), ("Note", 240)]),
        (666, [("12", 40), ("34.5", 140), ("6", 240), ("7", 340)]),
    ]
    lines = []
    for y, cells in rows:
        for text, x in cells:
            lines.append(f"BT /F1 12 Tf {x} {y} Td ({text}) Tj ET")
    _simple_page(directory / "synthetic-unruled-two-row-table-3682.pdf", "\n".join(lines).encode())


def build_3685(directory: Path) -> None:
    """Write the Symbol private-use bracket page of #3685."""
    content = (
        "BT /F1 24 Tf 72 700 Td (keep these words) Tj ET\n"
        "BT /F2 24 Tf 72 650 Td <41204220 43> Tj ET\n"
        "BT /F1 24 Tf 72 600 Td (after words) Tj ET"
    )
    cm = _cmap({0x41: "\uf8eb", 0x42: "\uf8ec", 0x43: "\uf8ed"})
    objects = {
        1: b"<< /Type /Catalog /Pages 2 0 R >>",
        2: b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        3: (
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R "
            b"/Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> >>"
        ),
        4: _stream(content.encode()),
        5: b"<< /Type /Font /Subtype /Type1 /BaseFont /Times-Roman >>",
        6: (
            b"<< /Type /Font /Subtype /Type1 /BaseFont /FDXEPR+Symbol "
            b"/Encoding << /Type /Encoding /Differences [65 /parenlefttp /parenleftex /parenleftbt] >> "
            b"/ToUnicode 7 0 R >>"
        ),
        7: _stream(cm),
    }
    _write_objects(directory / "synthetic-symbol-bracket-pieces-3685.pdf", objects)


def build_3686(directory: Path) -> None:
    """Write the inline-math unbalanced-bracket page of #3686."""
    text = "when (M \u2212 m + 1)2 \u2192 \u03bb > 0 (t is a real variable)."
    replacements = {"\u2212": 0x80, "\u2192": 0x81, "\u03bb": 0x82}
    raw = bytes(replacements.get(ch, ord(ch)) for ch in text)
    hexline = "".join(f"{byte:02X}" for byte in raw).encode()
    content = b"BT /F1 12 Tf 72 720 Td <" + hexline + b"> Tj ET"
    cm = _cmap({0x80: "\u2212", 0x81: "\u2192", 0x82: "\u03bb"})
    widths = " ".join(["500"] * 256)
    objects = {
        1: b"<< /Type /Catalog /Pages 2 0 R >>",
        2: b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        3: (
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R "
            b"/Resources << /Font << /F1 5 0 R >> >> >>"
        ),
        4: _stream(content),
        5: _font_type1("Times-Roman", widths, b"/ToUnicode 6 0 R "),
        6: _stream(cm),
    }
    _write_objects(directory / "synthetic-math-bracket-boundary-3686.pdf", objects)


def build_3688(directory: Path) -> None:
    """Write the 12-page packet of #3688."""
    words_pool = [
        "soil",
        "moisture",
        "sensor",
        "field",
        "yield",
        "water",
        "plant",
        "weather",
        "harvest",
        "seed",
        "nitrogen",
        "irrigation",
        "drone",
        "map",
        "zone",
        "rain",
        "barn",
        "crop",
        "grain",
        "tractor",
    ]

    def body_line(page: int, line: int) -> str:
        rng = random.Random(page * 1000 + line)  # noqa: S311 - seeded fixture bytes are pinned by hash
        return " ".join(rng.choice(words_pool) for _ in range(12)) + "."

    def esc(text: str) -> str:
        return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

    pages = []
    for page in range(1, 13):
        texts = []
        if page in (2, 5, 9):
            texts.append((71.0, 752.0, "Attachment B"))
            y = 712.0
            line = 0
            while y > 120:
                texts.append((71.0, y, body_line(page, line)))
                line += 1
                y -= 14.0
        else:
            y = 672.0
            for row in range(4):
                texts.append((71.0, y, f"Field {row + 1}: ____"))
                y -= 30
        pages.append(texts)
    objects = [b"", b"", b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    kids = []
    for texts in pages:
        stream = "\n".join(f"BT /F1 11 Tf {x:.2f} {y:.2f} Td ({esc(t)}) Tj ET" for x, y, t in texts).encode("latin-1")
        objects.append(b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream")
        content = len(objects)
        objects.append(
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> /Contents {content} 0 R >>".encode()
        )
        kids.append(len(objects))
    objects[0] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objects[1] = (f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)} >>").encode()
    out = bytearray(b"%PDF-1.4\n")
    offsets = []
    for index, obj in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % index + obj + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    for offset in offsets:
        out += b"%010d 00000 n \n" % offset
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, xref)
    (directory / "synthetic-quarter-page-line-3688.pdf").write_bytes(bytes(out))


def build_3705(directory: Path) -> None:
    """Write the display-math backslash-escape page of #3705."""
    widths = " ".join(["500"] * 256)
    content = b"BT /F1 12 Tf 72 720 Td (x = a_b + c) Tj ET"
    _simple_page(
        directory / "synthetic-display-math-escapes-3705.pdf",
        content,
        {"F1": _font_type1("CMMI10", widths)},
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("directory", type=Path, help="directory that receives the seven PDF files; created if missing")
    args = parser.parse_args(argv)
    args.directory.mkdir(parents=True, exist_ok=True)
    for build in (build_3665, build_3668, build_3682, build_3685, build_3686, build_3688, build_3705):
        build(args.directory)
    return 0


if __name__ == "__main__":
    sys.exit(main())
