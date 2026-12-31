"""Read a Word file as text with the clause numbers Word displays. Standard library only.

Contracts usually number clauses through paragraph styles, so the numbers are not in the text.
playbook-as-code, legal-extraction-skill and word-redline carry the same file; keep them in step.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _roman(n):
    out = ""
    for v, sym in (
        (1000, "m"),
        (900, "cm"),
        (500, "d"),
        (400, "cd"),
        (100, "c"),
        (90, "xc"),
        (50, "l"),
        (40, "xl"),
        (10, "x"),
        (9, "ix"),
        (5, "v"),
        (4, "iv"),
        (1, "i"),
    ):
        while n >= v:
            out, n = out + sym, n - v
    return out


def _count_label(n, fmt):
    if fmt in ("lowerLetter", "upperLetter"):  # z is followed by aa, bb, ...
        s = chr(97 + (n - 1) % 26) * ((n - 1) // 26 + 1) if n > 0 else ""
    elif fmt in ("lowerRoman", "upperRoman"):
        s = _roman(n)
    else:
        return f"{n:02d}" if fmt == "decimalZero" else str(n)
    return s.upper() if fmt.startswith("upper") else s


class _Numbering:
    """Works out the number Word shows beside each paragraph, from styles.xml and numbering.xml.

    Contract templates usually attach numbering to the clause styles, not to each paragraph, so
    both have to be read. Without numbering.xml the levels are assumed to be 1, 1.1, 1.1.1.
    """

    def __init__(self, z):
        names = set(z.namelist())

        def part(n):
            return ET.fromstring(z.read(n)) if n in names else ET.Element("none")

        q, val = self._q, self._val
        self.styles, self.abstract, self.nums = {}, {}, {}
        for st in part("word/styles.xml").iter(q("style")):
            num_pr = st.find(f"{q('pPr')}/{q('numPr')}")
            self.styles[st.get(q("styleId"))] = (
                val(st, "basedOn"),
                val(num_pr, "numId"),
                val(num_pr, "ilvl"),
            )
            if st.get(q("default")) == "1" and st.get(q("type")) == "paragraph":
                self.default_style = st.get(q("styleId"))
        root, style_links = part("word/numbering.xml"), {}
        for ab in root.iter(q("abstractNum")):
            aid = ab.get(q("abstractNumId"))
            self.abstract[aid] = {
                "link": val(ab, "numStyleLink"),
                "levels": {int(lv.get(q("ilvl"))): self._level(lv) for lv in ab.findall(q("lvl"))},
            }
            if val(ab, "styleLink"):
                style_links[val(ab, "styleLink")] = aid
        for num in root.iter(q("num")):
            aid, starts, levels = val(num, "abstractNumId"), {}, {}
            aid = style_links.get(self.abstract.get(aid, {}).get("link"), aid)
            for ov in num.findall(q("lvlOverride")):
                i = int(ov.get(q("ilvl")))
                if val(ov, "startOverride"):
                    starts[i] = int(val(ov, "startOverride"))
                if ov.find(q("lvl")) is not None:
                    levels[i] = self._level(ov.find(q("lvl")))
            self.nums[num.get(q("numId"))] = (aid, starts, levels)
        self.counters, self.seen = {}, set()

    default_style = None

    @staticmethod
    def _q(tag):
        return f"{{{W}}}{tag}"

    @classmethod
    def _val(cls, el, tag):
        child = el.find(cls._q(tag)) if el is not None else None
        return child.get(cls._q("val")) if child is not None else None

    def _level(self, lv):
        q, val = self._q, self._val
        return {
            "start": int(val(lv, "start") or 0),
            "fmt": val(lv, "numFmt") or "decimal",
            "text": val(lv, "lvlText") or "",
            "style": val(lv, "pStyle"),
            "legal": lv.find(q("isLgl")) is not None,
            "restart": val(lv, "lvlRestart"),
        }

    def _style_numbering(self, style):
        """(numId, ilvl, style that sets it), following basedOn."""
        num_id = ilvl = owner = None
        seen = set()
        while style in self.styles and style not in seen:
            seen.add(style)
            parent, n, i = self.styles[style]
            if ilvl is None:
                ilvl = i
            if n is not None:
                num_id, owner = n, style
                break
            style = parent
        return num_id, ilvl, owner

    def label(self, p):
        """The number for paragraph p, without surrounding full stops: "3", "3.1", "(a)", or ""."""
        ppr = p.find(self._q("pPr"))
        num_pr = ppr.find(self._q("numPr")) if ppr is not None else None
        style = self._val(ppr, "pStyle") or self.default_style
        num_id, ilvl = self._val(num_pr, "numId"), self._val(num_pr, "ilvl")
        s_num, s_lvl, owner = self._style_numbering(style)
        if num_id is None:
            num_id = s_num
        if ilvl is None:
            ilvl = s_lvl
        if num_id in (None, "0"):
            return ""
        aid, starts, overrides = self.nums.get(num_id, (f"num{num_id}", {}, {}))
        levels = {**self.abstract.get(aid, {}).get("levels", {}), **overrides}
        if ilvl is None:  # a style can leave its level to numbering.xml, which names the style
            ilvl = next((i for i, lv in levels.items() if owner and lv["style"] == owner), 0)
        lvl = int(ilvl)

        def start(i):
            return levels.get(i, {"start": 1})["start"]

        c = self.counters.setdefault(aid, {})
        if num_id not in self.seen:
            self.seen.add(num_id)
            for i, n in starts.items():
                c[i] = n - 1
        for i in range(lvl):
            c.setdefault(i, start(i))
        c[lvl] = c.get(lvl, start(lvl) - 1) + 1
        for deeper in [i for i in c if i > lvl and levels.get(i, {}).get("restart") != "0"]:
            del c[deeper]
        lv = levels.get(lvl)
        if lv is None:
            return ".".join(str(c[i]) for i in range(lvl + 1))
        if lv["fmt"] in ("bullet", "none"):
            return ""

        def shown(m):
            i = int(m.group(1)) - 1
            fmt = "decimal" if lv["legal"] else levels.get(i, lv)["fmt"]
            return _count_label(c.get(i, 1), fmt)

        return re.sub(r"%(\d)", shown, lv["text"]).strip().strip(".").strip()


_NOT_READ = {
    "footnotes": "footnotes", "endnotes": "endnotes", "header": "headers", "footer": "footers",
    "comments": "comments",
}


def _open(path):
    try:
        z = zipfile.ZipFile(Path(path))
        return z, ET.fromstring(z.read("word/document.xml"))
    except (zipfile.BadZipFile, KeyError, ET.ParseError) as exc:
        raise ValueError(f"{path} is not a readable Word (.docx) file") from exc


def _inside(el, stop=None):
    """Descendants in order, skipping duplicate fallback content, moved-away text and `stop`."""
    for child in el:
        tag = child.tag.rsplit("}", 1)[-1]
        if tag in ("Fallback", "moveFrom"):
            continue
        yield child, tag
        if tag != stop:
            yield from _inside(child, stop)


def _mark_removed(p):
    mark = p.find(f"{{{W}}}pPr/{{{W}}}rPr")
    return mark is not None and any(
        mark.find(f"{{{W}}}{tag}") is not None for tag in ("del", "moveFrom"))


def docx_text(path) -> str:
    """One line per paragraph, "7.2 The Supplier's liability ...", tables included.

    Tracked insertions are kept and tracked deletions left out. A paragraph whose end is deleted
    joins the next one and takes no number, as in Word. The table of contents is left
    out because its lines repeat the clause numbers and headings.
    """
    z, root = _open(path)
    numbering, lines, joined = _Numbering(z), [], ""
    for p, kind in _inside(root):
        if kind != "p" or not p.tag.startswith(f"{{{W}}}"):
            continue
        style = p.find(f"{{{W}}}pPr/{{{W}}}pStyle")
        if style is not None and re.match(r"TOC\d", style.get(f"{{{W}}}val", ""), re.I):
            continue
        text, joined = joined, ""
        for el, tag in _inside(p, stop="p"):
            if tag == "t" and el.tag.startswith(f"{{{W}}}"):
                text += el.text or ""
            elif tag in ("tab", "br", "cr"):
                text += " "
            elif tag == "noBreakHyphen":
                text += "-"
        if _mark_removed(p):
            joined = text
            continue
        lines.append(f"{numbering.label(p)} {text.strip()}".strip())
    if joined.strip():
        lines.append(joined.strip())
    return "\n".join(lines) + "\n"


def docx_not_read(path) -> list[str]:
    """What `docx_text` leaves out or decides for the reader, so that it can be reported."""
    z, root = _open(path)
    found = set()
    for name in z.namelist():
        m = re.fullmatch(r"word/([a-z]+)\d*\.xml", name)
        if m and m.group(1) in _NOT_READ:
            text = "".join(t.text or "" for t in ET.fromstring(z.read(name)).iter(f"{{{W}}}t"))
            if text.strip():
                found.add(_NOT_READ[m.group(1)])
    if any(n.startswith("word/media/") for n in z.namelist()):
        found.add("images")
    out = ["Not read: " + ", ".join(sorted(found)) + "."] if found else []
    if any(tag in ("ins", "del", "moveFrom") for _, tag in _inside(root)) or any(
            True for _ in root.iter(f"{{{W}}}moveFrom")):
        out.append("The file has tracked changes; it was read as if they were all accepted.")
    return out + docx_hidden(path)


_BLANK = "\u00ad\u200b-\u200d\u2060-\u2064\ufeff"
_LOOKALIKE = (
    "\u0430\u0435\u043e\u0440\u0441\u0443\u0445\u0456\u0458\u0455\u0410\u0412\u0415\u041a\u041c\u041d"
    "\u041e\u0420\u0421\u0422\u0425\u0406\u0408\u0405\u03bf\u03bd\u0391\u0392\u0395\u0396\u0397\u0399"
    "\u039a\u039c\u039d\u039f\u03a1\u03a4\u03a5\u03a7"
)
_TEXT_SIGNS = (
    (
        rf"\w*[A-Za-z][{_BLANK}]+[A-Za-z]\w*",
        "Invisible characters inside words, which can defeat a search",
    ),
    (
        "[\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]+",
        "Control characters that can reorder or hide text",
    ),
    (
        rf"\w*(?:[A-Za-z][{_LOOKALIKE}]|[{_LOOKALIKE}][A-Za-z])\w*",
        "Words that mix look-alike letters from another alphabet",
    ),
    (
        "[\ue000-\uf8ff\U000f0000-\U0010fffd]{3,}",
        "Text stored as private characters, which looks normal on the page but cannot be read "
        "from the file",
    ),
)
_HIGHLIGHTS = {
    "black": "000000",
    "blue": "0000FF",
    "cyan": "00FFFF",
    "green": "00FF00",
    "magenta": "FF00FF",
    "red": "FF0000",
    "yellow": "FFFF00",
    "white": "FFFFFF",
    "darkBlue": "00008B",
    "darkCyan": "008B8B",
    "darkGreen": "006400",
    "darkMagenta": "800080",
    "darkRed": "8B0000",
    "darkYellow": "808000",
    "darkGray": "A9A9A9",
    "lightGray": "D3D3D3",
}
_SMALLEST_READABLE = 6
_LOWEST_CONTRAST = 1.3
_MOST_LISTED = 20


def text_signs(text) -> list[str]:
    out = []
    for pattern, meaning in _TEXT_SIGNS:
        found = re.findall(pattern, text)
        if found:
            shown = ", ".join(dict.fromkeys(ascii(f[:40]) for f in found[:3]))
            out.append(f"WARNING: {meaning}: {len(found)} found, such as {shown}.")
    return out


def _w(tag):
    return f"{{{W}}}{tag}"


def _setting(props, tag):
    el = props.find(_w(tag)) if props is not None else None
    return None if el is None else el.get(_w("val"), "1")


def _fill(props):
    shade = props.find(_w("shd")) if props is not None else None
    if shade is None:
        return None
    colour = shade.get(_w("color" if shade.get(_w("val")) == "solid" else "fill"), "auto")
    return colour if re.fullmatch("[0-9A-Fa-f]{6}", colour) else None


def _luminance(colour):
    parts = [int(colour[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = (c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in parts)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contrast(one, two):
    low, high = sorted((_luminance(one), _luminance(two)))
    return (high + 0.05) / (low + 0.05)


class _Looks:
    def __init__(self, z):
        root = (
            ET.fromstring(z.read("word/styles.xml"))
            if "word/styles.xml" in z.namelist()
            else ET.Element("none")
        )
        self.styles = {s.get(_w("styleId")): s for s in root.iter(_w("style"))}
        self.defaults = root.find(f"{_w('docDefaults')}/{_w('rPrDefault')}/{_w('rPr')}")
        self.default_style = next(
            (
                i
                for i, s in self.styles.items()
                if s.get(_w("default")) == "1" and s.get(_w("type")) == "paragraph"
            ),
            None,
        )

    def chain(self, style):
        found = []
        while style in self.styles and self.styles[style] not in found:
            found.append(self.styles[style])
            style = _setting(found[-1], "basedOn")
        return found

    def table_fills(self, table):
        props = table.find(_w("tblPr"))
        styles = self.chain(_setting(props, "tblStyle"))
        shades = [
            _fill(holder)
            for s in styles
            for holder in s.iter()
            if holder.find(_w("shd")) is not None
        ]
        return [f for f in [_fill(props), *shades] if f]

    def why_hidden(self, p, run, grounds):
        ppr, rpr = p.find(_w("pPr")), run.find(_w("rPr"))
        paragraph = self.chain(_setting(ppr, "pStyle") or self.default_style)
        layers = [
            rpr,
            *(s.find(_w("rPr")) for s in [*self.chain(_setting(rpr, "rStyle")), *paragraph]),
            self.defaults,
        ]

        def first(tag):
            return next((v for layer in layers if (v := _setting(layer, tag)) is not None), None)

        if first("vanish") not in (None, "0", "false", "off"):
            return "formatted as hidden"
        size = first("sz")
        if size and float(size) <= _SMALLEST_READABLE:
            return f"{float(size) / 2:g} point type"
        colour = first("color")
        if not colour or not re.fullmatch("[0-9A-Fa-f]{6}", colour):
            return ""
        near = [
            _HIGHLIGHTS.get(first("highlight")),
            *map(_fill, layers),
            _fill(ppr),
            *(_fill(s.find(_w("pPr"))) for s in paragraph),
        ]
        behind = next(([f] for f in near if f), grounds)
        if behind and all(_contrast(colour, f) < _LOWEST_CONTRAST for f in behind):
            return "the same colour as its background"
        return ""


def _runs(el, looks, grounds=("FFFFFF",), p=None):
    for child in el:
        tag = child.tag.rsplit("}", 1)[-1]
        if tag in ("Fallback", "moveFrom", "del"):
            continue
        behind, paragraph = grounds, p
        if tag == "p" and child.tag == _w("p"):
            paragraph = child
        elif tag == "tbl":
            behind = [*grounds, *looks.table_fills(child)]
        elif tag == "tc" and _fill(child.find(_w("tcPr"))):
            behind = [_fill(child.find(_w("tcPr")))]
        elif tag == "txbxContent":
            behind = []
        if tag == "r" and child.tag == _w("r") and paragraph is not None:
            words = "".join(t.text or "" for t in child.findall(_w("t")))
            if words:
                yield (
                    paragraph,
                    words,
                    looks.why_hidden(paragraph, child, behind) if words.strip() else None,
                )
        yield from _runs(child, looks, behind, paragraph)


def _hidden_passages(z, root):
    out, passage, words, last_p, last_why = [], "", "", None, ""

    def close():
        if last_why and re.search(r"\w", words):
            out.append((last_why, words.strip(), passage))

    for p, text, why in _runs(root, _Looks(z)):
        if p is not last_p:
            close()
            passage, words, last_why = "", "", ""
        if why is None:
            why = last_why
        if why != last_why:
            close()
            words = ""
        words = words + text if why else ""
        passage, last_p, last_why = passage + text, p, why
    close()
    return out


def _own_fonts(z):
    if "word/fontTable.xml" not in z.namelist():
        return []
    return [
        f.get(_w("name"))
        for f in ET.fromstring(z.read("word/fontTable.xml")).iter(_w("font"))
        if any(c.tag.startswith(_w("embed")) for c in f)
    ]


def docx_hidden(path) -> list[str]:
    z, root = _open(path)
    parts = [
        ET.fromstring(z.read(n))
        for n in z.namelist()
        if re.fullmatch(r"word/(header|footer|footnotes|endnotes)\d*\.xml", n)
    ]
    found = [passage for part in [root, *parts] for passage in _hidden_passages(z, part)]
    out = []
    for why, words, passage in found[:_MOST_LISTED]:
        before = passage[: passage.rfind(words)].strip()[-60:]
        after = f', after "{before}"' if before else ""
        out.append(
            f'WARNING: Text a reader cannot see on the page ({why}): "{words[:300]}"{after}.'
        )
    if len(found) > _MOST_LISTED:
        out.append(f"WARNING: {len(found) - _MOST_LISTED} more hidden passages are not listed.")
    fonts = _own_fonts(z)
    if fonts:
        out.append(
            f"CHECK: The file carries its own copy of {len(fonts)} font(s): "
            f"{', '.join(fonts[:5])}. A changed font can make the page show different words from "
            "the ones in the file. Compare the parties, sums, dates and governing law with the "
            "page as Word displays it."
        )
    return out + text_signs(docx_text(path))
