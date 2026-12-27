import argparse
import io
import json
import re
import sys
from pathlib import Path

TERMS: dict[str, dict[str, str]] = json.loads(
    (Path(__file__).resolve().parent.parent / "references" / "foreign-terms.json").read_text(encoding="utf-8")
)
LEAD = "lead to verify:"
AUTHORITY = re.compile(
    r"\[\d{4}\]\s*(?:\d+\s+)?[A-Z][A-Za-z()]*\s*\d+"
    r"|\b[A-Z][\w&.'-]*(?:\s+[A-Z][\w&.'-]*)*\s+v\.?\s+[A-Z][\w&.'-]*"
    r"|\b(?:Order|O|Rule|r|Part|Section|section|s|ss|Article|art)\.?\s*\d+[A-Z]*(?:\(\w+\))*"
    r"|\b(?:[A-Z][a-z]+\s+)+Act(?:\s+\d{4})?"
    r"|\bCap\.?\s*\d+\w*"
)


def unsupported_authorities(line: str, request: str) -> list[str]:
    if line.strip(" -*>").lower().startswith(LEAD):
        return []
    return [match for match in AUTHORITY.findall(line) if match.lower() not in request.lower()]


def foreign_terms(line: str, jurisdiction: str) -> list[tuple[str, str]]:
    return [
        (term, local)
        for term, local in TERMS.get(jurisdiction, {}).items()
        if re.search(rf"\b{re.escape(term)}s?\b", line, 0 if term.isupper() else re.IGNORECASE)
    ]


def problems_in(instruction: str, request: str, jurisdiction: str) -> list[str]:
    problems = []
    for number, line in enumerate(instruction.splitlines(), 1):
        problems += [
            f"line {number}: '{authority}' is not in the user's request. Describe the issue, "
            f"or move it to a line beginning 'Lead to verify:'"
            for authority in unsupported_authorities(line, request)
        ]
        problems += [
            f"line {number}: '{term}' is not the {jurisdiction} term. Use '{local}'"
            for term, local in foreign_terms(line, jurisdiction)
        ]
    return problems


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Find foreign terms and unsupported authorities.")
    parser.add_argument("instruction", type=Path)
    parser.add_argument("--request", type=Path, required=True, help="the user's original words")
    parser.add_argument("--jurisdiction", required=True, choices=[*TERMS, "other"])
    parsed = parser.parse_args(arguments)
    problems = problems_in(
        parsed.instruction.read_text(encoding="utf-8"),
        parsed.request.read_text(encoding="utf-8"),
        parsed.jurisdiction,
    )
    for problem in problems:
        print(f"FIX       {problem}")
    if parsed.jurisdiction == "other":
        print("NOTE      No term list for this jurisdiction. Only authorities were checked.")
    print("Needs correction." if problems else "No listed foreign terms or unsupported authorities found.")
    return int(bool(problems))


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
