import argparse
import hashlib
import json
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from docx_text import docx_not_read, docx_text, text_signs  # noqa: E402  constraint: isolated mode drops this folder

READABLE = {".docx", ".txt", ".md"}
UNITS = "business days|days|weeks|months|years"
FORMATS = {
    "text": (r"(?s).+", "a few words"),
    "yes_no": (r"Yes|No", "Yes or No"),
    "choice": (r"(?s).+", "one of the options"),
    "date": (r"\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])", "a date such as 2027-03-31"),
    "duration": (rf"\d+(\.\d+)? ({UNITS})", f"a number and one of {UNITS.replace('|', ', ')}"),
    "money": (r"[A-Z]{3} \d+(\.\d{1,2})?", "a currency code and a plain number, such as SGD 240000"),
    "percent": (r"\d+(\.\d+)?%", "a figure such as 5%"),
    "number": (r"-?\d+(\.\d+)?", "a plain number"),
}
FIGURES = {"date", "duration", "money", "percent", "number"}
WORDS = {word: number for number, word in enumerate((
    "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen",
    "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"), 1)} | {
    "thirty": 30, "forty-five": 45, "sixty": 60, "ninety": 90}
SAME = str.maketrans("\u2018\u2019\u201c\u201d\u2013\u2014", "''\"\"--")
NUMBERED = re.compile(r"(?:(?:Clause|Section|Article|CLAUSE|SECTION|ARTICLE) )?"
                      r"(\d{1,3}(?:\.\d{1,3}){1,4}(?=[.)]?\s)|\d{1,3}(?=[.)]\s|\s+[\"'\u201c\u2018(A-Z]))")
LETTERED = re.compile(r"(\([a-z0-9]{1,4}\))\s", re.I)
HEADED = re.compile(r"((?:schedule|annex|appendix|exhibit)\s+\w+)\b", re.I)
CELL_LIMIT = 32000


class Refused(Exception):
    pass


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(review):
    path = Path(review) / "review.json"
    if not path.is_file():
        raise Refused(f"{review} is not a review folder; run start first")
    return json.loads(path.read_text(encoding="utf-8"))


def save(review, data):
    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    (Path(review) / "review.json").write_text(text, encoding="utf-8", newline="\n")


def read_questions(path):
    questions = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(questions, list) or not questions:
        raise Refused("the questions file must be a JSON list")
    seen = set()
    for q in questions:
        name = str(q.get("id", ""))
        if not re.fullmatch(r"[a-z][a-z0-9_]*", name) or name in seen:
            raise Refused(f"question id {name!r} must be unique, in lower case, with underscores for spaces")
        seen.add(name)
        if not q.get("heading") or not q.get("question"):
            raise Refused(f"{name} needs a heading and a question")
        if q.setdefault("type", "text") not in FORMATS:
            raise Refused(f"{name}: type must be one of {', '.join(FORMATS)}")
        if (q["type"] == "choice") != bool(q.get("options")):
            raise Refused(f"{name}: a choice needs options, and only a choice has them")
    return questions


def inside_a_skill(path):
    parts = [p.lower() for p in path.resolve().parts]
    return any(a in (".claude", ".agents", ".codex") and b == "skills" for a, b in zip(parts, parts[1:], strict=False))


def find_files(names, review):
    files = []
    for name in map(Path, names):
        if not name.exists():
            raise Refused(f"no such file or folder: {name}")
        if name.is_dir():
            found = [p for p in name.rglob("*") if p.is_file() and not p.name.startswith(("~$", "."))]
            files += sorted(p for p in found if review.resolve() not in p.resolve().parents and not inside_a_skill(p))
        elif inside_a_skill(name):
            raise Refused(f"{name} is inside an installed skill, so it is an example and not the user's document")
        else:
            files.append(name)
    return list(dict.fromkeys(p.resolve() for p in files))


def store_text(review, document, text, notes):
    if not text.strip():
        raise Refused(f"{document['file']} has no readable text")
    folder = review / "text"
    folder.mkdir(exist_ok=True)
    (folder / f"{document['id']}.txt").write_text(text, encoding="utf-8", newline="\n")
    document.update(status="ready", notes=notes, text_sha256=digest(folder / f"{document['id']}.txt"),
                    opening=" / ".join([line.strip() for line in text.splitlines() if line.strip()][:3])[:240])


def describe(document):
    print(f"{document['id']} | {document['status']} | {document['file']}")
    if document["opening"]:
        print(f"     opens: {document['opening']}")
    for note in document["notes"]:
        print(f"     {note}")


def mark_duplicates(documents):
    first = {}
    for d in documents:
        if d["status"] != "ready":
            continue
        original = first.setdefault(d["text_sha256"], d["id"])
        note = f"Same text as {original}."
        if original != d["id"] and note not in d["notes"]:
            d["notes"].append(note)


def command_start(args):
    review = Path(args.review)
    if review.exists():
        raise Refused(f"{review} already exists; choose a new folder")
    questions, files = read_questions(args.questions), find_files(args.files, review)
    if not files:
        raise Refused("no documents were found")
    review.mkdir(parents=True)
    (review / "answers").mkdir()
    documents = []
    for number, path in enumerate(files, 1):
        document = {"id": f"D{number:02d}", "file": path.name, "path": str(path), "sha256": digest(path),
                    "status": "needs text", "notes": [], "opening": "", "text_sha256": ""}
        if path.suffix.lower() in READABLE:
            try:
                if path.suffix.lower() == ".docx":
                    store_text(review, document, docx_text(path), docx_not_read(path))
                else:
                    text = path.read_text(encoding="utf-8-sig")
                    store_text(review, document, text, text_signs(text))
            except (ValueError, Refused) as exc:
                document["notes"].append(f"Could not be read: {exc}")
        documents.append(document)
    mark_duplicates(documents)
    save(review, {"questions": questions, "documents": documents})
    for document in documents:
        describe(document)
    waiting = [d["id"] for d in documents if d["status"] != "ready"]
    print(f"\n{len(documents)} documents, {len(questions)} questions."
          + (f" Supply text for {', '.join(waiting)}, or say why each cannot be read." if waiting else ""))


def find_document(data, name):
    found = next((d for d in data["documents"] if d["id"] == name), None)
    if found is None:
        raise Refused(f"no document {name}")
    return found


def command_text(args):
    data = load(args.review)
    document = find_document(data, args.document)
    text = Path(args.file).read_text(encoding="utf-8-sig")
    note = (f"CHECK: Text supplied separately ({args.how}) can differ from what the page shows. "
            "Compare the parties, sums, dates and governing law with the page.")
    store_text(Path(args.review), document, text, [note, *text_signs(text)])
    mark_duplicates(data["documents"])
    save(args.review, data)
    describe(document)


def command_unread(args):
    data = load(args.review)
    document = find_document(data, args.document)
    document.update(status="not read", notes=[f"Not read: {args.why}"])
    save(args.review, data)
    describe(document)


def flatten(text):
    flat, places = [], []
    for place, char in enumerate(text.translate(SAME)):
        if not char.isspace():
            flat.append(char)
            places.append(place)
        elif flat and flat[-1] != " ":
            flat.append(" ")
            places.append(place)
    return "".join(flat), places


def label_at(text, place):
    before = text[:place]
    page = f"page {before.count(chr(12)) + 1}" if "\f" in text else ""
    lines = before.splitlines()[-400:]
    line_start = before.rfind("\n") + 1
    current = text[line_start:].split("\n", 1)[0].strip()
    if not before.endswith("\n") and lines:
        lines.pop()
    letters, clause = "", ""
    for line in [current, *map(str.strip, reversed(lines))]:
        if found := NUMBERED.match(line):
            clause = found[1] + letters
            break
        if (found := LETTERED.match(line)) and not letters:
            letters = found[1]
        if found := HEADED.match(line):
            clause = found[1] + (f" {letters}" if letters else "")
            break
    return ", ".join(part for part in (f"clause {clause}" if clause[:1].isdigit() else clause, page) if part)


def where_quoted(text, quote):
    flat, places = flatten(text)
    wanted = flatten(quote)[0].strip()
    found, start = [], flat.find(wanted) if wanted else -1
    while start != -1:
        found.append(label_at(text, places[start]) or "no clause number")
        start = flat.find(wanted, start + 1)
    return "; ".join(dict.fromkeys(found))


def figures_in(text):
    plain = re.sub(r"(?<=\d),(?=\d{3})", "", text.lower())
    numbers = {float(n) for n in re.findall(r"\d+(?:\.\d+)?", plain)}
    return numbers | {float(n) for word, n in WORDS.items() if re.search(rf"\b{word}\b", plain)}


def figure_missing(kind, answer, quotes):
    shown = figures_in(" ".join(quotes))
    wanted = [answer[:4], answer[8:]] if kind == "date" else re.findall(r"\d+(?:\.\d+)?", answer)
    return any(float(n) not in shown for n in wanted)


def as_list(value):
    return [value] if isinstance(value, str) else list(value or [])


def cell_problems(question, cell, text):
    if not isinstance(cell, dict) or sum(k in cell for k in ("answer", "silent", "unclear")) != 1:
        yield "needs exactly one of answer, silent or unclear"
        return
    quotes, note = as_list(cell.get("quote")), str(cell.get("note", "")).strip()
    for quote in quotes:
        if not where_quoted(text, quote):
            yield f"this quotation is not in the document: {quote[:120]!r}"
    if "silent" in cell:
        words = as_list(cell["silent"])
        if not words:
            yield "silent needs the words that were searched for"
        hits = {w: at for w in words if (at := where_quoted(text.lower(), w.lower()))}
        if hits and not note:
            listed = "; ".join(f"{w!r} at {at[:80]}" for w, at in hits.items())
            yield f"marked silent, but the document has {listed}. Read them, then answer or explain in a note"
        return
    if not quotes:
        yield "needs a quote"
    if "unclear" in cell:
        if not str(cell["unclear"]).strip():
            yield "unclear needs the reason"
        return
    answer, kind = str(cell["answer"]).strip(), question["type"]
    pattern, wanted = FORMATS[kind]
    if not re.fullmatch(pattern, answer):
        yield f"{answer!r} is not {wanted}"
    elif kind == "choice" and answer not in question["options"]:
        yield f"{answer!r} is not one of {question['options']}"
    elif kind in FIGURES and not note and figure_missing(kind, answer, quotes):
        yield f"the quotation does not show the figures in {answer!r}. Quote them, or explain in a note"


def read_answers(review, document):
    path = Path(review) / "answers" / f"{document['id']}.json"
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc:
        raise Refused(f"{path.name} is not valid JSON: {exc}") from exc


def text_of(review, document):
    path = Path(review) / "text" / f"{document['id']}.txt"
    if digest(path) != document["text_sha256"]:
        raise Refused(f"{path} was edited after it was read; start again")
    return path.read_text(encoding="utf-8")


def find_problems(review, data, only=None):
    names = [q["id"] for q in data["questions"]]
    for d in data["documents"]:
        if only and d["id"] != only:
            continue
        if not Path(d["path"]).is_file() or digest(d["path"]) != d["sha256"]:
            yield f"{d['id']}: {d['file']} has moved or changed since the review started"
        if d["status"] == "needs text":
            yield f"{d['id']}: {d['file']} has no text yet. Supply it, or record why it cannot be read"
        if d["status"] != "ready":
            continue
        answers = read_answers(review, d)
        if answers is None:
            yield f"{d['id']}: no answers file"
            continue
        text = text_of(review, d)
        for unknown in [k for k in answers if k not in names]:
            yield f"{d['id']}, {unknown}: no such question"
        for q in data["questions"]:
            if q["id"] not in answers:
                yield f"{d['id']}, {q['id']}: not answered"
                continue
            for problem in cell_problems(q, answers[q["id"]], text):
                yield f"{d['id']}, {q['id']}: {problem}"


def shown(cell):
    if "silent" in cell:
        return "Not addressed"
    return f"Unclear: {cell['unclear']}" if "unclear" in cell else str(cell["answer"]).strip()


def print_spread(review, data):
    ready = [(d["id"], read_answers(review, d)) for d in data["documents"] if d["status"] == "ready"]
    for q in data["questions"]:
        groups = defaultdict(list)
        for name, answers in ready:
            cell = answers[q["id"]]
            groups["Unclear" if "unclear" in cell else shown(cell)].append(name)
        print(f"\n{q['heading']}")
        for answer, names in sorted(groups.items(), key=lambda g: -len(g[1])):
            print(f"  {len(names)} x {answer[:90]}: {', '.join(names)}")


def command_check(args):
    data = load(args.review)
    if args.document:
        find_document(data, args.document)
    problems = list(find_problems(args.review, data, args.document))
    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} problems. No table can be built until they are fixed.")
        return 1
    print("Every question is answered, and every quotation is in its document.")
    if not args.document:
        print_spread(args.review, data)
    return 0


def column(number):
    name = ""
    while number:
        number, rest = divmod(number - 1, 26)
        name = chr(65 + rest) + name
    return name


def clean(value):
    text = re.sub(r"[^\t\n\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]", " ", str(value))
    if len(text) > CELL_LIMIT:
        raise Refused(f"a cell would hold {len(text)} characters, more than Excel allows; shorten: {text[:80]!r}")
    return text


def sheet(rows, widths, links=()):
    body = []
    for r, row in enumerate(rows, 1):
        cells = []
        for c, (value, style) in enumerate(row, 1):
            at = f"{column(c)}{r}"
            if isinstance(value, float):
                cells.append(f'<c r="{at}" s="{style}"><v>{value:g}</v></c>')
            else:
                cells.append(f'<c r="{at}" s="{style}" t="inlineStr"><is><t xml:space="preserve">'
                             f"{escape(clean(value))}</t></is></c>")
        body.append(f'<row r="{r}">{"".join(cells)}</row>')
    wide = "".join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, w in enumerate(widths, 1))
    linked = "".join(f'<hyperlink ref="{at}" location="{escape(to)}"/>' for at, to in links)
    return ('<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetPr>'
            '<pageSetUpPr fitToPage="1"/></sheetPr><sheetViews>'
            '<sheetView workbookViewId="0"><pane xSplit="1" ySplit="1" topLeftCell="B2" activePane="bottomRight" '
            f'state="frozen"/></sheetView></sheetViews><cols>{wide}</cols><sheetData>{"".join(body)}</sheetData>'
            f'<autoFilter ref="A1:{column(len(widths))}{len(rows)}"/>'
            + (f"<hyperlinks>{linked}</hyperlinks>" if linked else "")
            + '<pageSetup orientation="landscape" fitToHeight="0"/></worksheet>')


PLAIN, HEAD, ANSWER, SILENT, UNCLEAR, UNREAD = range(1, 7)
STYLES = (
    '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="3">'
    '<font><sz val="10"/><name val="Calibri"/></font>'
    '<font><b/><sz val="10"/><color rgb="FFF5ECD9"/><name val="Calibri"/></font>'
    '<font><u/><sz val="10"/><color rgb="FF1F3864"/><name val="Calibri"/></font></fonts><fills count="6">'
    '<fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
    + "".join(f'<fill><patternFill patternType="solid"><fgColor rgb="FF{c}"/></patternFill></fill>'
              for c in ("191919", "E7E6E6", "FFE699", "F4B6A6"))
    + '</fills><borders count="2"><border/><border><left/><right/><top/><bottom style="thin"><color rgb="FFD0C8B8"/>'
      '</bottom></border></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="7"><xf/>'
    + "".join(f'<xf fontId="{font}" fillId="{fill}" borderId="1" applyFont="1" applyFill="1" '
              'applyBorder="1" applyAlignment="1">'
              '<alignment vertical="top" wrapText="1"/></xf>'
              for font, fill in ((0, 0), (1, 2), (2, 0), (2, 3), (2, 4), (0, 5)))
    + "</cellXfs></styleSheet>")


def write_workbook(path, sheets):
    types = "".join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-'
                    'officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1, len(sheets) + 1))
    listed = "".join(f'<sheet name="{name}" sheetId="{i}" r:id="rId{i}"/>' for i, name in enumerate(sheets, 1))
    filters = "".join(f'<definedName name="_xlnm._FilterDatabase" localSheetId="{i}" hidden="1">{name}!'
                      + re.search(r'autoFilter ref="A1:([A-Z]+)(\d+)"', xml).expand(r"$A$1:$\1$\2") + "</definedName>"
                      for i, (name, xml) in enumerate(sheets.items()))
    office = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    package = "http://schemas.openxmlformats.org/package/2006"
    related = "".join(f'<Relationship Id="rId{i}" Type="{office}/worksheet" Target="worksheets/sheet{i}.xml"/>'
                      for i in range(1, len(sheets) + 1))
    parts = {
        "[Content_Types].xml":
            f'<Types xmlns="{package}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-'
            'package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override '
            'PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.'
            'main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.'
            f'spreadsheetml.styles+xml"/>{types}</Types>',
        "_rels/.rels": f'<Relationships xmlns="{package}/relationships"><Relationship Id="rId1" '
                       f'Type="{office}/officeDocument" Target="xl/workbook.xml"/></Relationships>',
        "xl/workbook.xml": '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                           f'xmlns:r="{office}"><sheets>{listed}</sheets><definedNames>{filters}</definedNames></workbook>',
        "xl/_rels/workbook.xml.rels": f'<Relationships xmlns="{package}/relationships">{related}<Relationship '
                                      f'Id="rIdS" Type="{office}/styles" Target="styles.xml"/></Relationships>',
        "xl/styles.xml": STYLES,
        **{f"xl/worksheets/sheet{i}.xml": xml for i, xml in enumerate(sheets.values(), 1)}}
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, content in parts.items():
            z.writestr(name, '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + content)


def head(*names):
    return [(name, HEAD) for name in names]


def command_build(args):
    output, data = Path(args.output), load(args.review)
    if output.suffix.lower() != ".xlsx" or output.exists():
        raise Refused(f"{output} must be a new .xlsx file")
    problems = list(find_problems(args.review, data))
    if problems:
        raise Refused("nothing was written.\n" + "\n".join(problems))
    questions = data["questions"]
    table = [head("Document (draft for a lawyer to check)", *(q["heading"] for q in questions))]
    evidence = [head("Document", "Question", "Answer", "Where", "Quotation", "Note", "Checked by", "Comment")]
    links, tally = [], defaultdict(int)
    for d in data["documents"]:
        title = f"{d['id']} {d['file']}"
        if d["status"] != "ready":
            tally["not read"] += len(questions)
            table.append([(title, PLAIN), *[("Not read", UNREAD)] * len(questions)])
            evidence.append([(v, UNREAD) for v in (title, "All", "Not read", "", "", d["notes"][0], "", "")])
            continue
        answers, text, row = read_answers(args.review, d), text_of(args.review, d), [(title, PLAIN)]
        for q in questions:
            cell = answers[q["id"]]
            state = next(k for k in ("answer", "silent", "unclear") if k in cell)
            tally[{"answer": "answered", "silent": "not addressed"}.get(state, state)] += 1
            style = {"answer": ANSWER, "silent": SILENT, "unclear": UNCLEAR}[state]
            quotes = as_list(cell.get("quote"))
            searched = f"Searched for: {', '.join(as_list(cell['silent']))}. " if state == "silent" else ""
            evidence.append([(v, PLAIN) for v in (
                title, q["heading"], shown(cell), "\n".join(where_quoted(text, x) for x in quotes),
                "\n\n".join(quotes), searched + str(cell.get("note", "")), "", "")])
            value = float(shown(cell)) if q["type"] == "number" and state == "answer" else shown(cell)
            row.append((value, style))
            links.append((f"{column(len(row))}{len(table) + 1}", f"Evidence!A{len(evidence)}"))
        table.append(row)
    documents = [head("Document", "File", "Status", "Notes", "SHA-256")] + [
        [(v, PLAIN) for v in (d["id"], d["file"], d["status"], "\n".join(d["notes"]), d["sha256"])]
        for d in data["documents"]]
    asked = [head("Heading", "Question", "Answer type", "Options")] + [
        [(v, PLAIN) for v in (q["heading"], q["question"], q["type"], ", ".join(q.get("options", [])))] for q in questions]
    write_workbook(output, {
        "Table": sheet(table, [38, *[26] * len(questions)], links),
        "Evidence": sheet(evidence, [38, 24, 26, 18, 70, 40, 16, 30]),
        "Documents": sheet(documents, [12, 44, 12, 70, 68]),
        "Questions": sheet(asked, [28, 80, 14, 50])})
    print(f"Wrote {output}: {len(data['documents'])} documents by {len(questions)} questions; "
          + ", ".join(f"{n} {state}" for state, n in tally.items()) + ".")
    for d in data["documents"]:
        for note in d["notes"]:
            print(f"{d['id']} {d['file']}: {note}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Ask the same questions of many documents, with checked quotations.")
    commands = parser.add_subparsers(required=True)

    def command(run, summary, *names):
        sub = commands.add_parser(run.__name__.removeprefix("command_"), help=summary)
        sub.add_argument("review", help="the review folder")
        for name in names:
            sub.add_argument(name)
        sub.set_defaults(run=run)
        return sub

    start = command(command_start, "list the documents and read them")
    start.add_argument("files", nargs="+", help="documents or folders")
    start.add_argument("--questions", required=True)
    command(command_text, "supply the text of a document", "document", "file").add_argument("--how", required=True)
    command(command_unread, "record that a document cannot be read", "document").add_argument("--why", required=True)
    command(command_check, "test the answers").add_argument("--document")
    command(command_build, "write the spreadsheet", "output")
    args = parser.parse_args()
    try:
        return args.run(args) or 0
    except (Refused, OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
