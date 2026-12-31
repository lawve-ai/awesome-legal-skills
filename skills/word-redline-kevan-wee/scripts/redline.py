import argparse
import copy
import difflib
import json
import re
import sys
import zipfile
from collections import Counter, namedtuple
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from xml.dom import minidom
from xml.etree import ElementTree
from xml.parsers.expat import ExpatError

sys.path.insert(0, str(Path(__file__).resolve().parent))
from docx_text import W, _Numbering, docx_hidden  # noqa: E402  constraint: isolated mode leaves the script folder off the path

COMMENTS_TYPE = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments"
COMMENTS_CONTENT = "application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"
MAIN = "word/document.xml"
ADDED, REMOVED = ("ins", "moveTo"), ("del", "moveFrom")
FORMATTING = ("rPrChange", "pPrChange", "sectPrChange", "tblPrChange", "tblPrExChange", "trPrChange",
              "tcPrChange", "tblGridChange", "numberingChange")
TRACKED = (*ADDED, *REMOVED, *FORMATTING, "cellIns", "cellDel", "cellMerge")
WRAPPERS = (*ADDED, *REMOVED, "hyperlink", "smartTag", "sdt", "sdtContent", "customXml", "fldSimple", "dir", "bdo")
TEXT = ("t", "delText")
MARKERS = ("bookmarkStart", "bookmarkEnd", "commentRangeStart", "commentRangeEnd", "proofErr",
           "moveFromRangeStart", "moveFromRangeEnd", "moveToRangeStart", "moveToRangeEnd")
SILENT = ("rPr", "lastRenderedPageBreak", "commentReference", "annotationRef")
CHARACTERS = {"tab": " ", "ptab": " ", "br": "\n", "cr": "\n", "noBreakHyphen": "-"}
OBJECTS = {"footnoteReference": "a footnote", "endnoteReference": "an endnote"}
PLAIN = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u00a0": " ", "\u2011": "-"})

Atom = namedtuple("Atom", "char run node offset field")
Segment = namedtuple("Segment", "start end text")


class Refused(Exception):
    pass


def kids(el):
    return [c for c in el.childNodes if c.nodeType == c.ELEMENT_NODE]


def name(el):
    return el.localName if el is not None and el.namespaceURI == W else None


def child(el, tag):
    return next((c for c in kids(el) if name(c) == tag), None) if el is not None else None


def ancestor(el, *tags):
    while el is not None and el.nodeType == el.ELEMENT_NODE:
        if el.localName in tags:
            return el
        el = el.parentNode
    return None


def value(el, attribute="val"):
    return el.getAttributeNS(W, attribute) if el is not None else ""


def data(el):
    return "".join(c.data for c in el.childNodes if c.nodeType in (c.TEXT_NODE, c.CDATA_SECTION_NODE))


def all_text(el):
    return "".join(data(t) for t in el.getElementsByTagNameNS(W, "*") if t.localName in TEXT)


def live_runs(el, undo):
    for c in kids(el):
        tag = name(c)
        if tag == "r":
            yield c
        elif tag in WRAPPERS and not (tag in ADDED and undo(c) or tag in REMOVED and not undo(c)):
            yield from live_runs(c, undo)


def accept_all(_):
    return False


def run_text(run):
    return "".join(data(c) if name(c) in TEXT else CHARACTERS.get(name(c), "") for c in kids(run))


def paragraph_text(p, undo=accept_all):
    return "".join(run_text(r) for r in live_runs(p, undo))


def marked_text(el):
    out = ""
    for c in kids(el):
        tag = name(c)
        if tag == "r":
            out += run_text(c)
        elif tag in ADDED:
            out += "{+" + marked_text(c) + "+}"
        elif tag in REMOVED:
            out += "[-" + marked_text(c) + "-]"
        elif tag in WRAPPERS:
            out += marked_text(c)
    return out


def atoms(p):
    out, depth, current, count = [], 0, None, 0
    for run in live_runs(p, accept_all):
        simple = ancestor(run, "fldSimple")
        for c in kids(run):
            tag = name(c)
            if tag in SILENT:
                continue
            kind = value(c, "fldCharType") if tag == "fldChar" else ""
            if kind == "begin":
                depth += 1
                if depth == 1:
                    count += 1
                    current = count
            inside = -1 if simple else current
            if tag in TEXT:
                out += [Atom(ch, run, c, i, inside) for i, ch in enumerate(data(c))]
            else:
                out.append(Atom(CHARACTERS.get(tag, ""), run, c, 0, inside))
            if kind == "end" and depth:
                depth -= 1
                if not depth:
                    current = None
    return [a._replace(field=-1) if depth and a.field == count else a for a in out]


def visible(items):
    return [i for i, a in enumerate(items) if a.char]


@dataclass
class Paragraph:
    number: int
    node: object
    label: str
    heading: bool
    contents: bool
    boxed: bool

    @property
    def text(self):
        return paragraph_text(self.node)


@dataclass
class Change:
    kind: str
    author: str
    date: str
    where: str
    paragraph: object
    elements: list = field(default_factory=list)
    detail: list = field(default_factory=list)


def word_label(numbering, node, twin):
    mark = child(child(node, "pPr"), "rPr")
    if not any(name(c) in REMOVED for c in (kids(mark) if mark else [])):
        return numbering.label(twin)
    counters, seen = copy.deepcopy(numbering.counters), set(numbering.seen)
    label = numbering.label(twin)
    numbering.counters, numbering.seen = counters, seen
    return label


def parse(raw):
    dom = minidom.parseString(raw)
    if dom.doctype is not None:
        raise Refused("the file declares a document type, which Word files never do; it was not opened")
    return dom


class WordFile:
    def __init__(self, path):
        try:
            with zipfile.ZipFile(path) as z:
                self.infos = z.infolist()
                self.parts = {i.filename: z.read(i) for i in self.infos}
                self.dom = parse(self.parts[MAIN])
                root = ElementTree.fromstring(self.parts[MAIN])
                numbering = _Numbering(z)
        except (OSError, zipfile.BadZipFile, KeyError, ExpatError, ElementTree.ParseError) as exc:
            raise Refused(f"{path} is not a readable Word (.docx) file") from exc
        if self.dom.documentElement.namespaceURI != W:
            raise Refused(f"{path} is saved as Strict Open XML; save it in Word as an ordinary .docx first")
        styles = self.styles()
        self.paragraphs = []
        nodes = self.dom.getElementsByTagNameNS(W, "p")
        for node, twin in zip(nodes, root.iter(f"{{{W}}}p"), strict=True):
            if ancestor(node, "Fallback"):
                continue
            style = styles.get(value(child(child(node, "pPr"), "pStyle")), "")
            self.paragraphs.append(Paragraph(
                len(self.paragraphs) + 1, node, word_label(numbering, node, twin), bool(re.match("heading|title", style)),
                bool(re.match(r"toc \d", style)), ancestor(node, "txbxContent") is not None))

    def styles(self):
        if "word/styles.xml" not in self.parts:
            return {}
        return {value(s, "styleId"): value(child(s, "name")).lower()
                for s in parse(self.parts["word/styles.xml"]).getElementsByTagNameNS(W, "style")}

    def stories(self):
        for part in sorted(self.parts, key=lambda n: (n != MAIN, n)):
            if re.fullmatch(r"word/(?:[\w-]+/)*[\w-]+\.xml", part):
                yield part, self.dom if part == MAIN else parse(self.parts[part])

    def place(self, paragraph):
        typed = re.match(r"\(?\d+(?:\.\d+)*[.)]?(?=\s)", paragraph.text)
        if paragraph.label or typed:
            return paragraph.label or typed.group().strip("().")
        for earlier in reversed(self.paragraphs[:paragraph.number - 1]):
            if earlier.heading or earlier.label:
                return f"under {earlier.label} \u201c{earlier.text[:60]}\u201d".replace("  ", " ")
        return "opening"

    def view(self, undo):
        out, carried = [], ""
        for paragraph in self.paragraphs:
            row = child(ancestor(paragraph.node, "tr"), "trPr")
            mark = child(child(paragraph.node, "pPr"), "rPr")
            if any(undo(c) if name(c) == "ins" else not undo(c) for c in (kids(row) if row else [])
                   if name(c) in ("ins", "del")):
                continue
            carried += paragraph_text(paragraph.node, undo)
            gone = any(undo(c) if name(c) in ADDED else not undo(c) for c in (kids(mark) if mark else [])
                       if name(c) in ADDED + REMOVED)
            if not gone:
                out.append(carried)
                carried = ""
        return [*out, carried] if carried else out

    def changes(self):
        out = []
        for part, dom in self.stories():
            numbers = {id(p.node): p for p in self.paragraphs} if part == MAIN else {}
            marks = []
            for el in dom.getElementsByTagNameNS(W, "*"):
                if el.localName not in TRACKED or ancestor(el, "Fallback"):
                    continue
                self.record(el, part, numbers, out, marks)
            for change in marks:
                self.join_mark(change, out)
        order = {id(el): i for i, el in enumerate(e for _, d in [(MAIN, self.dom)] for e in d.getElementsByTagName("*"))}
        return sorted(out, key=lambda c: min(order.get(id(e), len(order)) for e in c.elements))

    def record(self, el, part, numbers, out, marks):
        node = ancestor(el, "p") or next(iter((ancestor(el, "tr", "tbl") or el).getElementsByTagNameNS(W, "p")), None)
        paragraph = numbers.get(id(node))
        where = self.place(paragraph) if paragraph else re.sub(r"word/|\.xml", "", part)
        change = Change(name(el), value(el, "author"), value(el, "date"), where, paragraph or node, [el])
        holder = name(el.parentNode)
        row = row_change(ancestor(el, "tr"), el, out)
        if row:
            row.elements.append(el)
        elif el.localName in FORMATTING:
            last = out[-1] if out else None
            if not (last and last.kind == "formatting" and last.paragraph is change.paragraph and last.author == change.author):
                change.kind = "formatting"
                out.append(change)
                last = change
            last.elements = [*last.elements, el] if last is not change else last.elements
            last.detail.append(formatting_detail(el))
        elif holder == "rPr":
            change.kind = "paragraph break added" if el.localName in ADDED else "paragraph break deleted"
            marks.append(change)
        elif holder == "trPr" or el.localName.startswith("cell"):
            change.kind = {"ins": "table row added", "del": "table row deleted"}.get(el.localName, "table cell change")
            change.detail = [all_text(ancestor(el, "tr"))]
            out.append(change)
        elif holder in ("numPr", "ctrlPr"):
            change.kind = "numbering change" if holder == "numPr" else "equation change"
            out.append(change)
        else:
            sign = "+" if el.localName in ADDED else "-"
            piece = f"{sign} {marked_text(el)}"
            last = next((c for c in reversed(out) if c.kind != "formatting"), None)
            if last and last.author == change.author and touches(last.elements[-1], el):
                last.elements.append(el)
                last.detail.append(piece)
                last.kind = "replacement" if {d[0] for d in last.detail} == {"+", "-"} else last.kind
            else:
                change.kind = {"ins": "insertion", "del": "deletion", "moveFrom": "moved from here",
                               "moveTo": "moved to here"}[el.localName]
                change.detail = [piece]
                out.append(change)

    def join_mark(self, mark, out):
        wanted = "insertion" if mark.kind.endswith("added") else "deletion"
        host = next((c for c in reversed(out) if c.paragraph is mark.paragraph and c.author == mark.author
                     and c.kind in (wanted, "moved from here", "moved to here")), None)
        if host:
            host.elements += mark.elements
            host.detail.append("(with its paragraph break)")
        else:
            out.append(mark)

    def comments(self):
        for _, dom in self.stories():
            for comment in dom.getElementsByTagNameNS(W, "comment"):
                yield comment, self.anchor(value(comment, "id"))

    def anchor(self, number):
        text, inside, where = "", False, None
        for el in self.dom.getElementsByTagNameNS(W, "*"):
            if el.localName == "commentRangeStart" and value(el, "id") == number:
                inside, node = True, ancestor(el, "p")
                where = next((p for p in self.paragraphs if p.node is node), None)
            elif el.localName == "commentRangeEnd" and value(el, "id") == number:
                break
            elif inside and el.localName in TEXT:
                text += data(el)
        return text, where

    def save(self, path):
        self.parts[MAIN] = self.dom.toxml(encoding="UTF-8", standalone=True)
        written = {i.filename for i in self.infos}
        with zipfile.ZipFile(path, "x", zipfile.ZIP_DEFLATED) as z:
            for info in self.infos:
                z.writestr(info, self.parts[info.filename], info.compress_type)
            for part in self.parts.keys() - written:
                z.writestr(part, self.parts[part])


def row_change(row, el, out):
    marks = [c for c in (kids(child(row, "trPr")) if child(row, "trPr") else []) if name(c) == name(el)]
    return next((c for c in out if c.elements[0] in marks and c.elements[0] is not el
                 and c.author == value(el, "author")), None)


def touches(before, after):
    previous = after.previousSibling
    while previous is not None and (previous.nodeType != previous.ELEMENT_NODE or name(previous) in MARKERS
                                    or name(previous) == "r" and child(previous, "commentReference")):
        previous = previous.previousSibling
    return previous is before


def formatting_detail(change):
    def properties(el):
        return {(c.localName, tuple(sorted((k, v) for k, v in c.attributes.items() if "rsid" not in k)))
                for c in (kids(el) if el else []) if c.localName not in FORMATTING + ("rPr", "ins", "del")}

    old, new = properties(next(iter(kids(change)), None)), properties(change.parentNode)
    names = ", ".join(sorted({n for n, _ in old ^ new})) or "no visible property"
    holder = change.parentNode.parentNode
    return f"{names} on \u201c{all_text(holder)[:80]}\u201d"


def tokens(text):
    return re.findall(r"\s+|\S+", text)


def smart(text):
    text = re.sub(r"(^|[\s(\[])\"", "\\1\u201c", text)
    text = re.sub(r"(^|[\s(\[])'", "\\1\u2018", text)
    return text.replace('"', "\u201d").replace("'", "\u2019")


def segments(old, new):
    before, after = tokens(old), tokens(new)

    def keys(items):
        return [re.sub(r"\s+", " ", t.translate(PLAIN)) for t in items]

    matcher = difflib.SequenceMatcher(None, keys(before), keys(after), autojunk=False)
    edits = []
    for tag, a, b, c, d in matcher.get_opcodes():
        if tag == "equal":
            continue
        if edits and not "".join(before[edits[-1][1]:a]).strip():
            edits[-1][1], edits[-1][3] = b, d
        else:
            edits.append([a, b, c, d])
    if len(edits) > 1 and matcher.ratio() < 0.5:
        edits = [[edits[0][0], edits[-1][1], edits[0][2], edits[-1][3]]]
    out = []
    for a, b, c, d in edits:
        start, gone, text = len("".join(before[:a])), "".join(before[a:b]), "".join(after[c:d])
        while gone and text and gone[-1] == text[-1] and gone[-1] in ".,;: \u00a0":
            gone, text = gone[:-1], text[:-1]
        while gone and text and gone[0] == text[0] and gone[0].isspace():
            start, gone, text = start + 1, gone[1:], text[1:]
        out.append(Segment(start, start + len(gone), text))
    return out


class Editor:
    def __init__(self, doc, author):
        self.doc, self.dom, self.author = doc, doc.dom, author
        self.date = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")
        used = [int(v) for el in self.dom.getElementsByTagName("*") if re.fullmatch(r"\d+", v := value(el, "id"))]
        self.next_id = max(used, default=0) + 1
        self.prefix = self.dom.documentElement.prefix
        text = "".join(p.text for p in doc.paragraphs)
        self.curly = "\u201c" in text or "\u2019" in text
        self.mine = []
        self.open_comments()

    def el(self, tag, *content, **attributes):
        node = self.dom.createElementNS(W, f"{self.prefix}:{tag}")
        for key, val in attributes.items():
            node.setAttributeNS(W, f"{self.prefix}:{key}", str(val))
        for c in content:
            node.appendChild(c)
        return node

    def stamp(self, tag, *content):
        self.next_id += 1
        node = self.el(tag, *content, id=self.next_id - 1, author=self.author, date=self.date)
        self.mine.append(node)
        return node

    def text_run(self, text, like):
        run = self.el("r")
        properties = child(like, "rPr")
        if properties is not None:
            properties = properties.cloneNode(True)
            for c in kids(properties):
                if name(c) in ("rPrChange", "ins", "del"):
                    properties.removeChild(c)
            run.appendChild(properties)
        for piece in re.findall(r"\t|[^\t]+", text):
            if piece == "\t":
                run.appendChild(self.el("tab"))
            else:
                node = self.el("t")
                set_text(node, piece)
                run.appendChild(node)
        return run

    def cut(self, p, index):
        items = atoms(p)
        if not 0 < index < len(items) or items[index].run is not items[index - 1].run:
            return
        at, run = items[index], items[index].run
        right = run.cloneNode(False)
        if child(run, "rPr") is not None:
            right.appendChild(child(run, "rPr").cloneNode(True))
        moving = at.node
        if at.offset:
            moving = at.node.cloneNode(False)
            whole = data(at.node)
            set_text(moving, whole[at.offset:])
            set_text(at.node, whole[:at.offset])
            run.insertBefore(moving, at.node.nextSibling)
        while moving is not None:
            following = moving.nextSibling
            right.appendChild(moving)
            moving = following
        run.parentNode.insertBefore(right, run.nextSibling)

    def lift(self, node, after):
        while name(node.parentNode) in ADDED and node.parentNode not in self.mine:
            wrapper = node.parentNode
            moving = node.nextSibling if after else node
            if after and moving is None:
                node = wrapper
                continue
            if not after and node.previousSibling is None:
                node = wrapper
                continue
            right = wrapper.cloneNode(False)
            right.setAttributeNS(W, f"{self.prefix}:id", str(self.next_id))
            self.next_id += 1
            while moving is not None:
                following = moving.nextSibling
                right.appendChild(moving)
                moving = following
            wrapper.parentNode.insertBefore(right, wrapper.nextSibling)
            node = wrapper if after else right
        return node

    def put(self, new, beside, after=True):
        node = self.lift(beside, after)
        node.parentNode.insertBefore(new, node.nextSibling if after else node)
        return new

    def bounds(self, p, start, end):
        items = atoms(p)
        shown = visible(items)
        first, last = shown[start], shown[end - 1]
        for number in {a.field for a in items[first:last + 1]} - {None}:
            members = [i for i, a in enumerate(items) if a.field == number]
            if number == -1 or any(items[i].char and not first <= i <= last for i in members):
                raise Refused("the words to delete include part of a cross-reference or other field; "
                              "quote the whole reference or edit around it")
            first, last = min(first, *members), max(last, *members)
        for a in items[first:last + 1]:
            if not a.char and name(a.node) not in ("t", "fldChar", "instrText", "softHyphen"):
                raise Refused(f"the words to delete contain {OBJECTS.get(name(a.node), 'an image or other object')}; "
                              "edit around it")
        return first, last

    def delete(self, p, start, end):
        first, last = self.bounds(p, start, end)
        self.cut(p, last + 1)
        self.cut(p, first)
        out = []
        for run in dict.fromkeys(a.run for a in atoms(p)[first:last + 1]):
            if out and out[-1] is run.previousSibling:
                out[-1].appendChild(run)
            else:
                wrapper = self.stamp("del")
                run.parentNode.replaceChild(wrapper, run)
                wrapper.appendChild(run)
                out.append(wrapper)
            for c in kids(run):
                if name(c) in ("t", "instrText"):
                    renamed = self.el("delText" if name(c) == "t" else "delInstrText")
                    set_text(renamed, data(c))
                    run.replaceChild(renamed, c)
        return out

    def insert(self, p, position, text):
        items = atoms(p)
        shown = visible(items)
        before = items[shown[position - 1]] if position else None
        after = items[shown[position]] if position < len(shown) else None
        if before and after and before.field and before.field == after.field:
            raise Refused("the new words fall inside a cross-reference or other field; edit around it")
        self.cut(p, shown[position] if after else len(items))
        items = atoms(p)
        neighbour = before or after
        run = items[shown[position - 1] if before else shown[position]].run
        if neighbour.field and neighbour.field != -1:
            members = [a.run for a in items if a.field == neighbour.field]
            run = members[-1] if before else members[0]
        like = neighbour.run
        if before and after and after.run is not before.run and not after.field and text[0].isspace():
            like = after.run
        link = ancestor(run, "hyperlink", "fldSimple")
        if link:
            run = link
            like = after.run if before and after and not ancestor(after.run, "hyperlink", "fldSimple") else like
        return self.put(self.stamp("ins", self.text_run(text, like)), run, after=before is not None)

    def edit(self, p, start, pieces):
        made = []
        for piece in reversed(pieces):
            a, b = start + piece.start, start + piece.end
            gone = self.delete(p, a, b) if b > a else []
            if piece.text and gone:
                like = kids(gone[0])[0]
                gone.append(self.put(self.stamp("ins", self.text_run(piece.text, like)), gone[-1]))
            elif piece.text:
                gone = [self.insert(p, a, piece.text)]
            made = gone + made
        return made[0], made[-1]

    def span(self, p, start, end):
        shown = visible(atoms(p))
        first, last = shown[start], shown[end - 1]
        self.cut(p, last + 1)
        self.cut(p, first)
        items = atoms(p)
        return items[first].run, items[last].run

    def mark(self, p, tag):
        properties = child(p, "pPr")
        if properties is None:
            properties = p.insertBefore(self.el("pPr"), p.firstChild)
        inner = child(properties, "rPr")
        if inner is None:
            later = next((c for c in kids(properties) if name(c) in ("sectPr", "pPrChange")), None)
            inner = properties.insertBefore(self.el("rPr"), later)
        inner.insertBefore(self.stamp(tag), inner.firstChild)

    def remove_paragraph(self, p):
        if not followed_by_paragraph(p) or child(child(p, "pPr"), "sectPr"):
            return "its words are deleted but Word needs the empty paragraph to stay"
        self.mark(p, "del")
        return None

    def add_paragraph(self, anchor, heading, text, like):
        runs = [r for r in live_runs(like, accept_all) if run_text(r)]
        weight = Counter()
        for r in runs:
            weight[child(r, "rPr").toxml() if child(r, "rPr") else ""] += len(run_text(r))
        common = max(runs, key=lambda r: weight[child(r, "rPr").toxml() if child(r, "rPr") else ""], default=None)
        new = self.el("p")
        added = self.stamp("ins", *([self.text_run(heading + " ", runs[0] if runs else None)] if heading else []),
                           self.text_run(text, common))
        layout = self.layout(like)
        if layout:
            new.appendChild(layout)
        new.appendChild(added)
        if followed_by_paragraph(anchor):
            self.mark(new, "ins")
        else:
            self.mark(anchor, "ins")
            old = self.layout(anchor)
            if like is not anchor and (layout.toxml() if layout else "") != (old.toxml() if old else ""):
                if layout is None:
                    layout = new.insertBefore(self.el("pPr"), new.firstChild)
                layout.appendChild(self.stamp("pPrChange", old or self.el("pPr")))
        anchor.parentNode.insertBefore(new, anchor.nextSibling)
        return added

    def layout(self, p):
        properties = child(p, "pPr")
        if properties is None:
            return None
        properties = properties.cloneNode(True)
        for c in kids(properties):
            if name(c) in ("sectPr", "pPrChange", "rPr"):
                properties.removeChild(c)
        return properties

    def open_comments(self):
        rels = parse(self.doc.parts["word/_rels/document.xml.rels"])
        found = [r.getAttribute("Target") for r in rels.getElementsByTagName("*") if r.getAttribute("Type") == COMMENTS_TYPE]
        self.comments_part = "word/comments.xml"
        if found:
            self.comments_part = found[0].lstrip("/") if found[0].startswith("/") else f"word/{found[0]}"
            self.comments = parse(self.doc.parts[self.comments_part])
        else:
            self.comments = minidom.parseString(f'<w:comments xmlns:w="{W}"/>')
        self.new_part = not found
        self.first_comment = self.next_comment = 1 + max(
            (int(value(c, "id")) for c in self.comments.getElementsByTagNameNS(W, "comment")), default=-1)

    def comment(self, first, last, text):
        number = self.next_comment
        self.next_comment += 1
        initials = "".join(word[0] for word in self.author.split()).upper()
        body = [self.el("p", self.text_run(line, None)) for line in text.split("\n")]
        node = self.el("comment", *body, id=number, author=self.author, date=self.date, initials=initials)
        self.comments.documentElement.appendChild(self.comments.importNode(node, True))
        self.put(self.el("commentRangeStart", id=number), first, after=False)
        end = self.put(self.el("commentRangeEnd", id=number), last)
        self.put(self.el("r", self.el("commentReference", id=number)), end)

    def finish(self, path):
        if self.next_comment > self.first_comment:
            self.doc.parts[self.comments_part] = self.comments.toxml(encoding="UTF-8", standalone=True)
            if self.new_part:
                self.register_comments()
        self.doc.save(path)

    def register_comments(self):
        for part, tag, attributes in (
                ("word/_rels/document.xml.rels", "Relationship",
                 {"Id": "rIdWordRedlineComments", "Type": COMMENTS_TYPE, "Target": "comments.xml"}),
                ("[Content_Types].xml", "Override",
                 {"PartName": "/word/comments.xml", "ContentType": COMMENTS_CONTENT})):
            dom = parse(self.doc.parts[part])
            root = dom.documentElement
            node = dom.createElementNS(root.namespaceURI, f"{root.prefix}:{tag}" if root.prefix else tag)
            for key, val in attributes.items():
                node.setAttribute(key, val)
            root.appendChild(node)
            self.doc.parts[part] = dom.toxml(encoding="UTF-8", standalone=True)


def set_text(node, text):
    while node.firstChild:
        node.removeChild(node.firstChild)
    node.appendChild(node.ownerDocument.createTextNode(text))
    node.setAttribute("xml:space", "preserve")


def followed_by_paragraph(p):
    following = p.nextSibling
    while following is not None and (following.nodeType != following.ELEMENT_NODE or name(following) in MARKERS):
        following = following.nextSibling
    return name(following) == "p"


def by_number(doc, number):
    if not isinstance(number, int) or not 1 <= number <= len(doc.paragraphs):
        raise Refused(f"there is no paragraph {number}; use a number from `read`, such as 14 for P14")
    return doc.paragraphs[number - 1]


def locate(doc, change):
    pattern = r"\s+".join(re.escape(w) for w in re.split(r"\s+", change["find"].translate(PLAIN)))
    if not pattern:
        raise Refused("`find` is empty")
    among = [by_number(doc, change["paragraph"])] if change.get("paragraph") else doc.paragraphs
    hits = [(p, m) for p in among if not p.contents for m in re.finditer(pattern, p.text.translate(PLAIN))]
    if not hits:
        elsewhere = [part for part, dom in doc.stories() if part != MAIN
                     and any(re.search(pattern, paragraph_text(p).translate(PLAIN)) for p in dom.getElementsByTagNameNS(W, "p"))]
        if elsewhere:
            raise Refused(f"the words are in {', '.join(elsewhere)}, which this tool reads but does not edit")
        raise Refused("the words were not found in one paragraph. Quote them exactly as `read` shows them, "
                      "without the clause number, and use one change for each paragraph")
    if len(hits) > 1:
        places = ", ".join(f"P{p.number}" for p, _ in hits)
        raise Refused(f"the text appears {len(hits)} times ({places}); quote more of it or add \"paragraph\"")
    paragraph, match = hits[0]
    if paragraph.boxed:
        raise Refused("the words are in a text box, which this tool does not edit")
    return paragraph, match.start(), match.end()


def plan(doc, changes, curly):
    placed, added, problems = [], [], []
    for number, change in enumerate(changes, 1):
        try:
            if change.get("insert_after"):
                added.append((number, change, by_number(doc, change["insert_after"]),
                              [(item.get("heading", ""), item["text"], by_number(doc, item.get("like", change["insert_after"])))
                               for item in change["paragraphs"]]))
                if any("\n" in heading + text or not text.strip() for heading, text, _ in added[-1][3]):
                    raise Refused("each new paragraph needs its own entry with some text")
                continue
            if not change.get("find"):
                raise Refused("there is no `find` text. For wording the document lacks, give `insert_after` "
                              "and `paragraphs`")
            paragraph, start, end = locate(doc, change)
            replace = change.get("replace")
            if replace is None:
                if not change.get("comment"):
                    raise Refused("there is neither `replace` nor `comment`, so nothing to do")
                placed.append((paragraph, start, end, number, change, None))
                continue
            if "\n" in replace:
                raise Refused("`replace` has a line break; add new paragraphs with `insert_after`")
            pieces = segments(paragraph.text[start:end], smart(replace) if curly else replace)
            if not pieces:
                raise Refused("`replace` is the same as `find`")
            placed.append((paragraph, start + pieces[0].start, start + pieces[-1].end, number, change,
                           [piece._replace(start=piece.start - pieces[0].start, end=piece.end - pieces[0].start)
                            for piece in pieces]))
        except Refused as exc:
            problems.append(f"change {number}: {exc}")
        except (KeyError, TypeError, AttributeError) as exc:
            problems.append(f"change {number}: badly formed ({type(exc).__name__}: {exc})")
    placed.sort(key=lambda item: (item[0].number, item[1], item[2]))
    for one, two in zip(placed, placed[1:]):
        if one[0] is two[0] and (two[1] < one[2] or two[1] == one[1]):
            problems.append(f"change {two[3]}: overlaps change {one[3]}; combine them")
    return placed, added, problems


def command_apply(args):
    loaded = json.loads(Path(args.changes).read_text(encoding="utf-8-sig"))
    changes = loaded["changes"] if isinstance(loaded, dict) else loaded
    if Path(args.output).exists():
        raise Refused(f"{args.output} already exists; choose a new name")
    if not args.author.strip():
        raise Refused("--author is empty")
    doc = WordFile(args.file)
    before = doc.view(accept_all)
    editor = Editor(doc, args.author)
    placed, added, problems = plan(doc, changes, editor.curly)
    touched, notes = {}, []
    if not problems:
        for paragraph, start, end, number, change, pieces in reversed(placed):
            whole = pieces and not start and end == len(paragraph.text) and pieces[0] == Segment(0, end, "")
            try:
                first, last = editor.edit(paragraph.node, start, pieces) if pieces else editor.span(paragraph.node, start, end)
            except Refused as exc:
                problems.append(f"change {number}: {exc}")
                continue
            if change.get("comment"):
                editor.comment(first, last, change["comment"])
            if whole and (note := editor.remove_paragraph(paragraph.node)):
                notes.append(f"P{paragraph.number}: {note}")
            touched[paragraph.number] = paragraph
        for _, change, anchor, items in reversed(added):
            made = [editor.add_paragraph(anchor.node, *(smart(t) if editor.curly else t for t in (heading, text)), like.node)
                    for heading, text, like in reversed(items)]
            if change.get("comment"):
                editor.comment(made[-1], made[-1], change["comment"])
    if problems:
        raise Refused("nothing was written.\n" + "\n".join(problems))
    editor.finish(args.output)
    result = WordFile(args.output)
    ours = {value(el, "id") for el in editor.mine}
    if result.view(lambda el: value(el, "id") in ours) != before:
        Path(args.output).unlink()
        raise Refused("nothing was written: rejecting the changes would not give back the original text")
    tracked = sum(any(value(el, "id") in ours for el in c.elements) for c in result.changes())
    print(f"Wrote {args.output} as {args.author}: {len(placed) + len(added)} edits, which make {tracked} tracked changes, "
          f"and {editor.next_comment - editor.first_comment} comments.")
    print("Rejecting them gives back the text of the original.\n")
    for number in sorted(touched):
        print(f"P{number} | {doc.place(touched[number])} | {marked_text(touched[number].node)}")
    for _, _, anchor, items in added:
        print(f"After P{anchor.number} \u201c{anchor.text[:60]}\u201d:")
        for heading, text, _ in items:
            print("  {+" + f"{heading} {text}".strip() + "+}")
    print("\n".join(notes))
    show_hidden(args.output)


def show_hidden(path):
    print("".join(f"{line}\n" for line in docx_hidden(path)), end="")


def command_read(args):
    doc = WordFile(args.file)
    show_hidden(args.file)
    for p in doc.paragraphs:
        if p.text.strip() and not p.contents:
            print(f"P{p.number} | {p.label or '-'} | {' '.join(p.text.split())}")
    other = [part for part, dom in doc.stories() if part != MAIN and re.search("header|footer|notes", part)
             and any(paragraph_text(p).strip() for p in dom.getElementsByTagNameNS(W, "p"))]
    if other:
        print(f"\nAlso has text in: {', '.join(other)} (not shown).")
    count = len(doc.changes())
    if count:
        print(f"\nThe file already has {count} tracked changes. The text above is as if all were accepted.")


def numbered(doc):
    return {f"C{i}": change for i, change in enumerate(doc.changes(), 1)}


def command_list(args):
    doc = WordFile(args.file)
    show_hidden(args.file)
    changes = numbered(doc)
    people = Counter(c.author or "no name" for c in changes.values())
    print(f"{len(changes)} changes, made up of {sum(len(c.elements) for c in changes.values())} tracked elements"
          + "".join(f"; {who}: {n}" for who, n in people.items()))
    shown = None
    for number, c in changes.items():
        node = getattr(c.paragraph, "node", c.paragraph)
        if node is not None and node is not shown:
            at = f"P{c.paragraph.number} | " if isinstance(c.paragraph, Paragraph) else ""
            print(f"\n{at}{c.where} | {marked_text(node)}")
            shown = node
        print(f"  {number} {c.kind} | {c.author} | {c.date}")
        for line in c.detail:
            print(f"      {line}")
    if b"doNotTrackFormatting" in doc.parts.get("word/settings.xml", b""):
        print("\nThis file is set not to track formatting, so formatting may have changed without a record.")
    notes = list(doc.comments())
    print(f"\n{len(notes)} comments")
    for i, (comment, (text, paragraph)) in enumerate(notes, 1):
        at = f"P{paragraph.number} | {doc.place(paragraph)}" if paragraph else "no place in the main text"
        print(f"  K{i} | {value(comment, 'author')} | {at} | on \u201c{text}\u201d\n      {all_text(comment)}")


def command_account(args):
    changes = numbered(WordFile(args.file))
    groups = json.loads(Path(args.groups).read_text(encoding="utf-8-sig"))
    positions, cosmetic = groups["positions"], groups["cosmetic"]
    used = [c for p in positions for c in p["changes"]]
    tally = Counter([*used, *cosmetic])
    missing = [c for c in changes if c not in tally]
    unknown = [c for c in tally if c not in changes]
    repeated = [c for c, n in tally.items() if n > 1]
    print(f"{len(changes)} changes: {len(used)} in {len(positions)} positions, {len(cosmetic)} cosmetic, "
          f"{len(missing)} unaccounted")
    for label, found in (("unaccounted", missing), ("counted more than once", repeated), ("no such change", unknown)):
        if found:
            print(f"{label}: {', '.join(found)}")
    doubtful = [c for c in cosmetic if c in changes and alters_words(changes[c])]
    if doubtful:
        print(f"Marked cosmetic but the words or numbers differ, so look again: {', '.join(doubtful)}")
    return 1 if missing or unknown or repeated else 0


def alters_words(change):
    if change.kind == "formatting":
        return False
    sides = {sign: "".join(re.findall(r"\w", "".join(d[1:] for d in change.detail if d.startswith(sign)))).lower()
             for sign in "+-"}
    return sides["+"] != sides["-"] or change.kind.startswith(("table", "numbering", "equation", "moved"))


def command_compare(args):
    sent, received = WordFile(args.sent), WordFile(args.received)
    show_hidden(args.received)
    known = {(c.author, c.date) for c in sent.changes()}
    undo = theirs_only(known)
    pairs = [("main text", sent.view(accept_all), received.view(undo))]
    pairs += [(kind, other_text(sent, kind, accept_all), other_text(received, kind, undo))
              for kind in ("header", "footer", "footnotes", "endnotes")]
    found = 0
    for where, *views in pairs:
        before, after = ([line for text in view if (line := " ".join(text.split()))] for view in views)
        for tag, a, b, c, d in difflib.SequenceMatcher(None, before, after, autojunk=False).get_opcodes():
            if tag == "equal":
                continue
            found += 1
            print(f"Untracked change {found}, {where}")
            if b - a == d - c:
                print("".join(f"  {inline(old, new)}\n" for old, new in zip(before[a:b], after[c:d], strict=True)))
            else:
                print("".join(f"  [-{line}-]\n" for line in before[a:b]) + "".join(f"  {{+{line}+}}\n" for line in after[c:d]))
    restyled = formatting_differences(sent, received, undo)
    if restyled:
        print("Untracked formatting changes, where the words are the same")
        print("".join(f"  {line}\n" for line in restyled))
    earlier = known & {(c.author, c.date) for c in received.changes()}
    if earlier:
        print(f"Tracked changes already in the file we sent, by {', '.join(sorted({who for who, _ in earlier}))}, "
              "were left in place.")
    if not found:
        print("No untracked changes to the words: with their tracked changes rejected, the file reads the same as the "
              "one we sent, including headers, footers and notes.")
    print("Images, page layout and paragraph styles were not compared.")
    return 1 if found or restyled else 0


def theirs_only(known):
    return lambda el: (value(el, "author"), value(el, "date")) not in known


def other_text(doc, kind, undo):
    return sorted({paragraph_text(p, undo) for part, dom in doc.stories() if re.match(rf"word/{kind}\d*\.xml", part)
                   for p in dom.getElementsByTagNameNS(W, "p")})


def inline(old, new):
    out, at = "", 0
    for piece in segments(old, new):
        out += old[at:piece.start]
        out += f"[-{old[piece.start:piece.end]}-]" if piece.end > piece.start else ""
        out += f"{{+{piece.text}+}}" if piece.text else ""
        at = piece.end
    return out + old[at:]


def emphasis(p, undo):
    out = []
    for run in live_runs(p, undo):
        shown = {f"{c.localName} {value(c)}".strip() for c in (kids(child(run, "rPr")) if child(run, "rPr") else [])
                 if c.localName in ("b", "i", "u", "strike", "dstrike", "caps", "smallCaps", "vanish", "highlight",
                                    "color", "sz", "vertAlign") and value(c) not in ("0", "false", "auto", "none")}
        out += [(char, frozenset(shown)) for char in run_text(run) if not char.isspace()]
    return out


def formatting_differences(sent, received, undo):
    ours, theirs = ([(p, marks) for p in doc.paragraphs if (marks := emphasis(p.node, view))]
                    for doc, view in ((sent, accept_all), (received, undo)))
    words = [["".join(char for char, _ in marks) for _, marks in side] for side in (ours, theirs)]
    out = []
    for a, b, size in difflib.SequenceMatcher(None, *words, autojunk=False).get_matching_blocks():
        for i in range(size):
            (paragraph, old), (_, new) = ours[a + i], theirs[b + i]
            changed = [k for k, (x, y) in enumerate(zip(old, new, strict=True)) if x != y]
            if changed:
                first, last = changed[0], changed[-1]
                names = ", ".join(sorted(old[first][1] ^ new[first][1]))
                text = "".join(char for char, _ in old[first:last + 1])
                out.append(f"P{paragraph.number} | {sent.place(paragraph)} | {names} differs on \u201c{text[:80]}\u201d")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Write and read tracked changes and comments in Word files.")
    commands = parser.add_subparsers(required=True)
    for run, arguments, summary in (
            (command_read, ["file"], "show each paragraph with its number"),
            (command_apply, ["file", "changes", "output"], "write a marked-up copy"),
            (command_list, ["file"], "list every tracked change and comment"),
            (command_account, ["file", "groups"], "check that every change is in one group"),
            (command_compare, ["sent", "received"], "find changes made without tracking")):
        sub = commands.add_parser(run.__name__.removeprefix("command_"), help=summary)
        for argument in arguments:
            sub.add_argument(argument)
        if run is command_apply:
            sub.add_argument("--author", required=True, help="the name shown on the changes and comments")
        sub.set_defaults(run=run)
    args = parser.parse_args()
    try:
        return args.run(args) or 0
    except (Refused, OSError, json.JSONDecodeError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
