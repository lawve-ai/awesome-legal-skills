#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""style-audit.py — is this .docx built from the firm's named styles?

Reads a Word file and reports, paragraph by paragraph, which style each one
carries and what direct formatting has been layered on top. Then summarises
the things the house style forbids:

  * paragraphs with no style, or left on Normal;
  * paragraphs whose style is not in the firm's set;
  * fonts other than Montserrat (Poor Richard is allowed for the firm name);
  * type sizes other than 13 pt (12 pt footer, 10 pt footnotes, 15 pt firm name allowed);
  * direct paragraph formatting (font, size, spacing, indent, alignment set on
    the paragraph or its runs rather than coming from the style);
  * numbering typed by hand ("1." / "(a)" at the start of a body paragraph);
  * styles in the document whose definition drifts from the house definition
    (font, size, line spacing) — the sign that a document was started from an
    old template.

Standard library only. Usage:

    python3 style-audit.py <file.docx> [--all]

Without --all the paragraph listing shows only paragraphs with a finding;
with --all it shows every paragraph. Exit code 1 when any finding exists, so
the check can gate a build.
"""

import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}


def q(tag):
    return "{%s}%s" % (W, tag)


HOUSE_FONT = "Montserrat"
ALLOWED_FONTS = {"Montserrat", "Montserrat SemiBold", "Montserrat Black", "Poor Richard", "Symbol"}
ALLOWED_SIZES = {26, 24, 20, 30}  # 13 pt body · 12 pt footer · 10 pt footnote · 15 pt firm name

# Style IDs the firm's template defines, with the settings that must not drift.
# (font, size in half-points, line spacing in twips or None when not fixed)
HOUSE_STYLES = {
    "Normal": ("Montserrat", 26, None),
    "CourtHeading": ("Montserrat Black", 26, None),
    "CauseNo": (None, None, None),
    "CaseCaption": ("Montserrat SemiBold", 26, None),
    "CaseCaptionCourt": (None, None, None),
    "DocTitle": ("Montserrat Black", 26, None),
    "Salutation": (None, None, None),
    "BodyText": ("Montserrat", 26, None),  # 480 (filing) or 360 (correspondence) — checked separately
    "BodyNumbered": (None, None, None),
    "BodyLettered": (None, None, None),
    "BlockQuote": ("Montserrat", 26, 240),
    "BlockQuoteBullet": (None, None, None),
    "Heading1": ("Montserrat", 26, 240),
    "Heading2": ("Montserrat", 26, 240),
    "Heading3": ("Montserrat", 26, 240),
    "Closing": (None, None, 240),
    "SignatureBlock": (None, None, 240),
    "SignatureRole": (None, None, 240),
    "Certificate": (None, None, 240),
    "Footer": ("Montserrat", 24, None),
    "FootnoteText": (None, 20, None),
}
BODY_STYLES = {"BodyText", "BodyNumbered", "BodyLettered"}
HAND_NUMBER = re.compile(r"^\s*(\d{1,3}\.|\(?[a-z]\)|[ivx]+\.)\s")


def text_of(p):
    return "".join(t.text or "" for t in p.iter(q("t")))


def run_props(r):
    """Return the set of direct run properties that matter for the audit."""
    rpr = r.find("w:rPr", NS)
    found = set()
    fonts = set()
    sizes = set()
    if rpr is None:
        return found, fonts, sizes
    for child in rpr:
        tag = child.tag.split("}")[1]
        if tag == "rStyle":
            continue  # a character style is the approved way
        if tag == "rFonts":
            for attr in ("ascii", "hAnsi"):
                v = child.get(q(attr))
                if v:
                    fonts.add(v)
            found.add("font")
        elif tag == "sz":
            sizes.add(int(child.get(q("val"))))
            found.add("size")
        elif tag in ("b", "i", "u", "caps", "smallCaps", "color", "spacing", "position"):
            if tag in ("b", "i") and child.get(q("val")) in ("0", "false"):
                continue
            found.add(tag)
    return found, fonts, sizes


def para_props(p):
    ppr = p.find("w:pPr", NS)
    found = set()
    style = None
    numbered = False
    if ppr is None:
        return style, found, numbered
    for child in ppr:
        tag = child.tag.split("}")[1]
        if tag == "pStyle":
            style = child.get(q("val"))
        elif tag == "numPr":
            numbered = True
            found.add("numbering-on-paragraph")
        elif tag in ("jc", "ind", "spacing", "keepNext", "keepLines", "pageBreakBefore", "tabs"):
            found.add(tag)
        elif tag == "rPr":
            # paragraph-mark formatting — harmless, ignore
            pass
    return style, found, numbered


def style_table(styles_root):
    table = {}
    for s in styles_root.findall("w:style", NS):
        sid = s.get(q("styleId"))
        typ = s.get(q("type"))
        name_el = s.find("w:name", NS)
        based = s.find("w:basedOn", NS)
        rpr = s.find("w:rPr", NS)
        ppr = s.find("w:pPr", NS)
        font = size = line = None
        if rpr is not None:
            f = rpr.find("w:rFonts", NS)
            if f is not None:
                font = f.get(q("ascii")) or f.get(q("hAnsi"))
            sz = rpr.find("w:sz", NS)
            if sz is not None:
                size = int(sz.get(q("val")))
        if ppr is not None:
            sp = ppr.find("w:spacing", NS)
            if sp is not None and sp.get(q("line")):
                line = int(sp.get(q("line")))
        table[sid] = {
            "type": typ,
            "name": name_el.get(q("val")) if name_el is not None else sid,
            "basedOn": based.get(q("val")) if based is not None else None,
            "font": font, "size": size, "line": line,
        }
    return table


def resolve(table, sid, key):
    """Walk basedOn to find the effective value of font/size/line."""
    seen = set()
    while sid and sid not in seen:
        seen.add(sid)
        entry = table.get(sid)
        if entry is None:
            return None
        if entry[key] is not None:
            return entry[key]
        sid = entry["basedOn"]
    return None


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    if argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    path = argv[1]
    if not os.path.isfile(path):
        print(f"style-audit: no such file: {path}. Expected a .docx path; run with --help for usage.", file=sys.stderr)
        return 2
    show_all = "--all" in argv
    z = zipfile.ZipFile(path)
    doc = ET.fromstring(z.read("word/document.xml"))
    styles = ET.fromstring(z.read("word/styles.xml"))
    table = style_table(styles)

    findings = []
    listing = []
    fonts_used = {}
    sizes_used = {}
    unknown_styles = {}

    # docDefaults
    dd = styles.find("w:docDefaults/w:rPrDefault/w:rPr/w:rFonts", NS)
    dd_font = dd.get(q("ascii")) if dd is not None else None
    if dd_font and dd_font != HOUSE_FONT:
        findings.append("document default font is %s, not %s — the file was not started from the firm template" % (dd_font, HOUSE_FONT))

    # style drift
    for sid, (font, size, line) in HOUSE_STYLES.items():
        if sid not in table:
            continue
        eff_font = resolve(table, sid, "font")
        eff_size = resolve(table, sid, "size")
        eff_line = resolve(table, sid, "line")
        if font and eff_font != font:
            findings.append("style %s uses font %s; house definition is %s" % (table[sid]["name"], eff_font, font))
        if size and eff_size != size:
            findings.append("style %s is %s pt; house definition is %s pt" % (table[sid]["name"], (eff_size or 0) / 2, size / 2))
        if line and eff_line not in (line, None):
            findings.append("style %s line spacing is %s; house definition is %s" % (table[sid]["name"], eff_line, line))
    if "BodyText" in table:
        bt_line = resolve(table, "BodyText", "line")
        if bt_line not in (480, 360):
            findings.append("style Body Text line spacing is %s; filings are double (480), correspondence 1.5 (360)" % bt_line)

    body = doc.find("w:body", NS)
    i = 0
    for p in body.iter(q("p")):
        i += 1
        style, pfound, numbered = para_props(p)
        rfound = set()
        for r in p.findall("w:r", NS):
            f, fonts, sizes = run_props(r)
            rfound |= f
            for x in fonts:
                fonts_used[x] = fonts_used.get(x, 0) + 1
            for x in sizes:
                sizes_used[x] = sizes_used.get(x, 0) + 1
        txt = text_of(p)
        flags = []
        if not txt.strip() and not numbered:
            if style is None:
                flags.append("empty paragraph used for spacing")
        else:
            if style is None or style == "Normal":
                flags.append("no style (Normal)")
            elif style not in HOUSE_STYLES and style not in ("ListParagraph",):
                unknown_styles[style] = unknown_styles.get(style, 0) + 1
                flags.append("style not in house set: %s" % table.get(style, {}).get("name", style))
            if style in BODY_STYLES and HAND_NUMBER.match(txt):
                flags.append("hand-typed number")
        direct = sorted(pfound | rfound)
        if direct:
            flags.append("direct formatting: " + ", ".join(direct))
        if flags:
            findings.append("¶%d [%s] %s — %s" % (i, table.get(style, {}).get("name", style or "-"), ", ".join(flags), txt[:60].strip() or "(empty)"))
        if flags or show_all:
            listing.append("%4d  %-22s %-60s %s" % (i, table.get(style, {}).get("name", style or "-"), (txt[:58] + "…") if len(txt) > 58 else txt, "; ".join(flags)))

    print("== Paragraphs ==")
    print("\n".join(listing) if listing else "  (no findings)")
    print()
    print("== Fonts set directly on runs ==")
    for f, n in sorted(fonts_used.items(), key=lambda kv: -kv[1]):
        mark = "" if f in ALLOWED_FONTS else "   <-- not a house font"
        print("  %-24s %4d run(s)%s" % (f, n, mark))
        if f not in ALLOWED_FONTS:
            findings.append("font %s appears on %d run(s)" % (f, n))
    if not fonts_used:
        print("  (none — good)")
    print()
    print("== Sizes set directly on runs ==")
    for s, n in sorted(sizes_used.items(), key=lambda kv: -kv[1]):
        mark = "" if s in ALLOWED_SIZES else "   <-- not a house size"
        print("  %5.1f pt %4d run(s)%s" % (s / 2, n, mark))
        if s not in ALLOWED_SIZES:
            findings.append("size %.1f pt appears on %d run(s)" % (s / 2, n))
    if not sizes_used:
        print("  (none — good)")
    print()
    print("== Verdict ==")
    if not findings:
        print("  CLEAN — every paragraph carries a house style and nothing is directly formatted.")
        return 0
    print("  %d finding(s):" % len(findings))
    for f in findings:
        print("  - " + f)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
