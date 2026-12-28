import argparse
import difflib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from html import escape
from pathlib import Path
from typing import Any
from xml.etree import ElementTree

from flow import FlowError, draw_flow

STYLES = Path(__file__).resolve().parent.parent / "assets" / "brief.css"
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
WORD_PARTS = re.compile(r"word/(document|footnotes|endnotes|header\d*|footer\d*)\.xml")
RATINGS = {
    "high": "High risk",
    "medium": "Medium risk",
    "low": "Low risk",
    "ok": "Acceptable",
    "open": "Open question",
}
EFFECTS = {"better": "Better for us", "worse": "Worse for us", "same": "No change", "unclear": "Unclear"}
STEP_KINDS = {"start", "step", "decision", "stop", "end"}
NO_QUOTATION = '<p class="inference">No quotation. This is an inference.</p>'
PLAIN = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u00a0": " "})
QUOTATION = ("quote", "source", "place")
Fields = dict[str, Any]


class BriefError(Exception):
    pass


def checked(where: str, item: Fields, required: tuple[str, ...], optional: tuple[str, ...] = ()) -> Fields:
    missing = [name for name in required if name not in item]
    unknown = [name for name in item if name not in (*required, *optional)]
    if missing or unknown:
        raise BriefError(f"{where}: missing {missing or 'nothing'}, not recognised {unknown or 'nothing'}")
    return item


def choice(where: str, value: str, allowed: dict[str, str]) -> str:
    if value not in allowed:
        raise BriefError(f"{where}: '{value}' is not one of {', '.join(allowed)}")
    return allowed[value]


def word_text(path: Path) -> str:
    paragraphs = []
    with zipfile.ZipFile(path) as package:
        for name in filter(WORD_PARTS.fullmatch, package.namelist()):
            for paragraph in ElementTree.fromstring(package.read(name)).iter(f"{WORD}p"):
                paragraphs.append("".join(node.text or "" for node in paragraph.iter(f"{WORD}t")))
    return "\n".join(paragraphs)


def normal(text: str) -> str:
    return " ".join(text.translate(PLAIN).split())


def read_sources(folder: Path, names: dict[str, str]) -> dict[str, str | None]:
    texts: dict[str, str | None] = {}
    for key, name in names.items():
        path = folder / name
        if not path.is_file():
            raise BriefError(f"Source not found: {path}")
        if path.suffix.lower() == ".docx":
            texts[key] = normal(word_text(path))
        elif path.suffix.lower() in {".txt", ".md"}:
            texts[key] = normal(path.read_text(encoding="utf-8-sig"))
        else:
            texts[key] = None
    return texts


class Brief:
    def __init__(self, content: Fields, folder: Path) -> None:
        self.content = checked(
            "brief",
            content,
            ("title", "conclusion", "sources", "sections", "decisions", "not_checked"),
            ("prepared_for",),
        )
        self.sources = read_sources(folder, content["sources"])
        self.confirmed = 0
        self.unconfirmed = 0

    def quotation(self, where: str, item: Fields, shown: str | None = None) -> str:
        if "quote" not in item:
            if "source" in item or "place" in item:
                raise BriefError(f"{where}: has a source or place but no quotation")
            return ""
        checked(where, {name: item[name] for name in QUOTATION if name in item}, QUOTATION)
        if item["source"] not in self.sources:
            raise BriefError(f"{where}: source '{item['source']}' is not listed in 'sources'")
        text = self.sources[item["source"]]
        if text is not None and normal(item["quote"]) not in text:
            raise BriefError(f"{where}: this quotation is not in the source, word for word: {item['quote']}")
        if text is None:
            self.unconfirmed += 1
        else:
            self.confirmed += 1
        style, mark = (
            ("unconfirmed", "Quotation not confirmed by tool")
            if text is None
            else ("confirmed", "Quotation confirmed")
        )
        name = Path(self.content["sources"][item["source"]]).name
        return (
            f"<blockquote>{shown or escape(item['quote'])}<footer>{escape(item['place'])}, {escape(name)} "
            f'<span class="{style}">{mark}</span></footer></blockquote>'
        )

    def findings(self, where: str, section: Fields) -> str:
        checked(where, section, ("kind", "title", "items"), ("note",))
        counts = Counter(item.get("rating") for item in section["items"])
        cards = []
        for number, item in enumerate(section["items"], start=1):
            place = f"{where}, item {number}"
            checked(place, item, ("rating", "title", "explanation"), ("action", *QUOTATION))
            rating = choice(place, item["rating"], RATINGS)
            quotation = self.quotation(place, item) or NO_QUOTATION
            action = f"<p><b>Proposed step:</b> {escape(item['action'])}</p>" if "action" in item else ""
            cards.append(
                f'<li class="{item["rating"]}" style="--n:{number}"><span class="tag">{rating}</span>'
                f"<h3>{escape(item['title'])}</h3><p>{escape(item['explanation'])}</p>{quotation}{action}</li>"
            )
        bar = "".join(
            f'<span class="{name}" style="flex:{counts[name]}">{counts[name]} {label.lower()}</span>'
            for name, label in RATINGS.items()
            if counts[name]
        )
        return f'<div class="counts">{bar}</div><ol class="findings">{"".join(cards)}</ol>'

    def comparison(self, where: str, section: Fields) -> str:
        checked(where, section, ("kind", "title", "columns", "rows"), ("note",))
        columns = section["columns"]
        rows = []
        for number, row in enumerate(section["rows"], start=1):
            place = f"{where}, row {number}"
            checked(place, row, ("label", "cells", "effect"), ("comment",))
            if len(row["cells"]) != len(columns):
                raise BriefError(f"{place}: has {len(row['cells'])} cells for {len(columns)} columns")
            quotes = [cell.get("quote") for cell in row["cells"]]
            marked = marked_changes(quotes[0], quotes[1]) if len(quotes) == 2 and all(quotes) else None
            cells = []
            for index, (column, cell) in enumerate(zip(columns, row["cells"], strict=True)):
                checked(place, cell, ("text",), QUOTATION)
                quotation = self.quotation(place, cell, marked[index] if marked else None)
                cells.append(f'<td data-column="{escape(column)}">{escape(cell["text"])}{quotation}</td>')
            effect = choice(place, row["effect"], EFFECTS)
            comment = f"<p>{escape(row['comment'])}</p>" if "comment" in row else ""
            rows.append(
                f'<tr style="--n:{number}"><th scope="row">{escape(row["label"])}</th>{"".join(cells)}'
                f'<td data-column="Effect" class="{row["effect"]}"><span class="tag">{effect}</span>'
                f"{comment}</td></tr>"
            )
        heads = "".join(f'<th scope="col">{escape(name)}</th>' for name in ["Term", *columns, "Effect"])
        return f"<table><thead><tr>{heads}</tr></thead><tbody>{''.join(rows)}</tbody></table>"

    def flow(self, where: str, section: Fields) -> str:
        checked(where, section, ("kind", "title", "steps", "links"), ("note",))
        for step in section["steps"]:
            checked(where, step, ("id", "kind", "label"), ("detail",))
            choice(where, step["kind"], {kind: kind for kind in sorted(STEP_KINDS)})
        for link in section["links"]:
            checked(where, link, ("from", "to"), ("label",))
        return draw_flow(section["title"], section["steps"], section["links"])

    def timeline(self, where: str, section: Fields) -> str:
        checked(where, section, ("kind", "title", "events"), ("note",))
        events = []
        for number, event in enumerate(section["events"], start=1):
            place = f"{where}, event {number}"
            checked(place, event, ("date", "event"), ("disputed", *QUOTATION))
            disputed = '<span class="tag">Disputed</span>' if event.get("disputed") else ""
            quotation = self.quotation(place, event) or '<p class="inference">No quotation supplied.</p>'
            events.append(
                f'<li class="{"open" if disputed else "low"}" style="--n:{number}">'
                f"<time>{escape(event['date'])}</time>{disputed}<p>{escape(event['event'])}</p>{quotation}</li>"
            )
        return f'<ol class="timeline">{"".join(events)}</ol>'

    def page(self) -> str:
        draw = {
            "findings": self.findings,
            "comparison": self.comparison,
            "flow": self.flow,
            "timeline": self.timeline,
        }
        sections = []
        for number, section in enumerate(self.content["sections"], start=1):
            where = f"section {number}"
            kind = section.get("kind", "")
            choice(where, kind, {name: name for name in draw})
            body = draw[kind](where, section)
            note = f"<p>{escape(section['note'])}</p>" if "note" in section else ""
            sections.append(f"<section><h2>{escape(section['title'])}</h2>{note}{body}</section>")
        audience = self.content.get("prepared_for")
        total = self.confirmed + self.unconfirmed
        return (
            '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            '<meta http-equiv="Content-Security-Policy" '
            "content=\"default-src 'none'; style-src 'unsafe-inline'\">"
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{escape(self.content['title'])}</title>"
            f"<style>{STYLES.read_text(encoding='utf-8')}</style></head><body><header>"
            f"<p>Draft for a lawyer's review{f' · Prepared for {escape(audience)}' if audience else ''}</p>"
            f"<h1>{escape(self.content['title'])}</h1>"
            f'<p class="conclusion">{escape(self.content["conclusion"])}</p></header><main>'
            f"{listed('For you to decide', self.content['decisions'], 'No decision is needed.')}"
            f"{''.join(sections)}"
            f"{listed('Not checked', self.content['not_checked'], 'Nothing was reported as unchecked.')}"
            f"</main><footer>{self.confirmed} of {total} quotations were matched word for word with the "
            "source by a tool. That shows the words are there, not that the analysis is right.</footer>"
            "</body></html>\n"
        )


def marked_changes(before: str, after: str) -> tuple[str, str]:
    old, new = before.split(), after.split()
    left, right = [], []
    for change, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        removed, added = escape(" ".join(old[i1:i2])), escape(" ".join(new[j1:j2]))
        if change == "equal":
            left.append(removed)
            right.append(added)
            continue
        if removed:
            left.append(f"<del>{removed}</del>")
        if added:
            right.append(f"<ins>{added}</ins>")
    return " ".join(left), " ".join(right)


def listed(title: str, items: list[str], empty: str) -> str:
    body = "".join(f"<li>{escape(item)}</li>" for item in items) or f"<li>{empty}</li>"
    return f'<section class="listed"><h2>{title}</h2><ul>{body}</ul></section>'


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build a visual brief from checked content.")
    parser.add_argument("content", type=Path, help="JSON file. Source paths are relative to it.")
    parser.add_argument("--out", type=Path, required=True, help="HTML file to create")
    parsed = parser.parse_args(arguments)
    try:
        if parsed.out.exists():
            raise BriefError(f"{parsed.out} already exists. Choose a new name.")
        content = json.loads(parsed.content.read_text(encoding="utf-8-sig"))
        brief = Brief(content, parsed.content.parent)
        page = brief.page()
    except (BriefError, FlowError, json.JSONDecodeError) as error:
        print(f"ERROR     {error}")
        return 2
    parsed.out.write_text(page, encoding="utf-8")
    print(f"Created {parsed.out}. {brief.confirmed} quotations confirmed.")
    if brief.unconfirmed:
        print(f"DISCLOSE  {brief.unconfirmed} quotations come from files this tool cannot read. Check them.")
    return 0


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
