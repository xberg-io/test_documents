"""Build the synthetic section-sign regression pages for xberg-io/xberg #3692, #3693 and #3694.

Usage: python3 scripts/build_section_sign_pages.py <dir>

The files are byte-identical on every run. Each page is the reproducer of its issue.
"""
import sys, zlib
SEC, PIL = "\xa7", "\xb6"
BODY = ("The committee shall publish the summary tables each quarter and shall keep a copy of every report "
        "on file for the period set out in the schedule. A member may ask for a review of any entry.")
def tx(x, y, size, text, bold=False):
    return "BT /%s %s Tf %s %s Td (%s) Tj ET\n" % ("F2" if bold else "F1", size, x, y, text)
def body(y):
    words, lines, cur = BODY.split(), [], ""
    for w in words:
        if len(cur) + len(w) > 78: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur)
    return "".join(tx(72, y - 14 * i, 11, l) for i, l in enumerate(lines))
def page(extra):
    return tx(72, 740, 20, "Regulations Overview", True) + body(700) + tx(72, 630, 14, "Subpart A General Provisions", True) + body(600) + extra
def write(path, pages):
    objs = {3: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
            4: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"}
    kids, n = [], 10
    for c in pages:
        z = zlib.compress(c.encode("latin-1"))
        objs[n + 1] = b"<< /Filter /FlateDecode /Length %d >>\nstream\n" % len(z) + z + b"\nendstream"
        objs[n] = b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents %d 0 R /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> >>" % (n + 1)
        kids.append(n); n += 2
    objs[1] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objs[2] = b"<< /Type /Pages /Count %d /Kids [%s] >>" % (len(pages), b" ".join(b"%d 0 R" % k for k in kids))
    out, offs = bytearray(b"%PDF-1.7\n"), {}
    for k in sorted(objs):
        offs[k] = len(out); out += b"%d 0 obj\n" % k + objs[k] + b"\nendobj\n"
    x = len(out); m = max(objs) + 1
    out += b"xref\n0 %d\n0000000000 65535 f \n" % m + b"".join((b"%010d 00000 n \n" % offs[k]) if k in offs else b"0000000000 65535 f \n" for k in range(1, m))
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (m, x)
    open(path, "wb").write(out)
import os
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
head = lambda t, s=14: tx(72, 770, s, t, True)
foot = lambda t: tx(300, 30, 14, t, True)
def cells(rows):
    s = tx(72, 520, 11, "Item", True) + tx(200, 520, 11, "Reference", True) + tx(330, 520, 11, "Note", True)
    for i, (a, b, c) in enumerate(rows):
        y = 498 - 22 * i
        s += tx(72, y, 11, a) + tx(200, y, 14, b, True) + tx(330, y, 11, c)
    return s
P = "synthetic-section-sign-"
write(out + "/" + P + "3692-running-head.pdf", [page(head("\xa7 2.1")), page(head("\xa7 2.1")), page(head("\xa7 2.2"))])
write(out + "/" + P + "3692-page-number.pdf", [page(foot("\xb6 %d" % n)) for n in (3, 4, 5)])
write(out + "/" + P + "3693-table-cells.pdf", [page(cells([("A", SEC + " 12", "Filed"), ("B", SEC + " 13", "Open"), ("C", SEC + " 14", "Closed")]))])
write(out + "/" + P + "3693-values-row.pdf", [page(tx(72, 520, 14, SEC + " 12 14 16 18", True))])
for name, label in [("paren", SEC + " 12 (1)"), ("emdash", SEC + SEC + " 12\x97" + "14"), ("colon", SEC + " 2:1"), ("slash", SEC + " 12/14")]:
    write(out + "/" + P + "3694-" + name + ".pdf", [page(tx(72, 520, 14, label, True))])
