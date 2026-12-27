import argparse
import csv
import io
import sys
from datetime import date, datetime
from pathlib import Path

REGISTER = Path.home() / ".somnoire" / "intake" / "register.tsv"
OWN_RULES = Path.home() / ".somnoire" / "intake-rules.md"
STARTER_RULES = Path(__file__).resolve().parent.parent / "references" / "intake-rules.md"
RECORDED = "recorded"
ROUTES = ["answer", "prepare", "escalate"]
STATUSES = ["to-do", "waiting", "in-progress", "ready-for-review", "done", "cancelled"]
CLOSED = {"done", "cancelled"}
EDITABLE = ["type", "route", "owner", "due", "due_words", "status", "missing", "approved_by", "note"]
COLUMNS = ["id", RECORDED, "requester", "request", *EDITABLE]


class IntakeError(Exception):
    pass


def one_line(text: str) -> str:
    return " ".join(text.split())


def iso_date(text: str) -> str:
    return date.fromisoformat(text).isoformat() if text else ""


def readable(due: str) -> str:
    return f"{date.fromisoformat(due):%a} {due}" if due else "not set"


def latest_entries() -> dict[str, dict[str, str]]:
    if not REGISTER.is_file():
        return {}
    with REGISTER.open(encoding="utf-8", newline="") as stream:
        return {row["id"]: row for row in csv.DictReader(stream, delimiter="\t")}


def verify(entry: dict[str, str]) -> None:
    if entry["status"] not in STATUSES:
        raise IntakeError(f"{entry['id']} has the unknown status '{entry['status']}' in {REGISTER}.")
    if entry["status"] == "waiting" and not entry["missing"]:
        raise IntakeError("A waiting request needs --missing to say what the requester must supply.")
    if entry["route"] == "escalate" and not entry["note"]:
        raise IntakeError("An escalated request needs --note quoting the words that triggered it.")
    if entry["status"] == "done" and not entry["approved_by"]:
        raise IntakeError("Closing a request as done needs --approved-by naming the lawyer who approved it.")


def append(entry: dict[str, str]) -> None:
    verify(entry)
    entry[RECORDED] = datetime.now().astimezone().isoformat(timespec="seconds")
    is_new = not REGISTER.exists()
    REGISTER.parent.mkdir(parents=True, exist_ok=True)
    with REGISTER.open("a", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, COLUMNS, delimiter="\t")
        if is_new:
            writer.writeheader()
        writer.writerow(entry)


def edits(arguments: argparse.Namespace) -> dict[str, str]:
    given = {name: getattr(arguments, name) for name in EDITABLE}
    changes = {name: one_line(value) for name, value in given.items() if value is not None}
    if changes.get("due") and not changes.get("due_words"):
        raise IntakeError("A due date needs --due-words quoting the words that set it.")
    return changes


def add_request(arguments: argparse.Namespace) -> int:
    entry = dict.fromkeys(COLUMNS, "") | edits(arguments)
    entry["id"] = f"R{len(latest_entries()) + 1}"
    entry["requester"] = one_line(arguments.requester)
    entry["request"] = one_line(arguments.request)
    append(entry)
    due = readable(entry["due"])
    print(f"Recorded {entry['id']}: {entry['type']}, {entry['route']}, owner {entry['owner']}, due {due}")
    return 0


def update_request(arguments: argparse.Namespace) -> int:
    entries = latest_entries()
    if arguments.id not in entries:
        raise IntakeError(f"No request called '{arguments.id}'. Run 'list --all' to see them.")
    changes = edits(arguments)
    if not changes:
        raise IntakeError("Nothing to change.")
    append(entries[arguments.id] | changes)
    print(f"Updated {arguments.id}: {', '.join(f'{name} {value}' for name, value in changes.items())}")
    return 0


def show_rules(arguments: argparse.Namespace) -> int:
    is_own = OWN_RULES.is_file()
    path = OWN_RULES if is_own else STARTER_RULES
    print(f"{'YOUR OWN RULES' if is_own else 'STARTER RULES'}  {path}\n")
    print(path.read_text(encoding="utf-8"))
    return 0


def list_requests(arguments: argparse.Namespace) -> int:
    entries = latest_entries().values()
    for entry in entries:
        verify(entry)
    shown = [entry for entry in entries if arguments.all or entry["status"] not in CLOSED]
    today = date.today().isoformat()
    for entry in sorted(shown, key=lambda entry: entry["due"] or "9999"):
        overdue = entry["due"] and entry["due"] < today and entry["status"] not in CLOSED
        label = "OVERDUE" if overdue else entry["status"].upper()
        print(f"{label:<17} {entry['id']}  due {readable(entry['due'])}  {entry['type']}, {entry['route']}")
        print(f"{'':<17} {entry['requester']} to {entry['owner']}: {entry['request']}")
        if overdue:
            print(f"{'':<17} status: {entry['status']}")
        if entry["status"] == "waiting":
            print(f"{'':<17} missing: {entry['missing']}")
    if not shown:
        print("No requests." if arguments.all else "No open requests.")
    return 0


def parse_arguments(arguments: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="intake.py", description="Keep the register of incoming requests.")
    commands = parser.add_subparsers(required=True)
    adding = commands.add_parser("add", help="record a new request")
    adding.set_defaults(handler=add_request)
    adding.add_argument("--requester", required=True)
    adding.add_argument("--request", required=True, help="the requester's own words")
    updating = commands.add_parser("update", help="change a request; earlier entries are kept")
    updating.set_defaults(handler=update_request)
    updating.add_argument("id")
    for subparser, is_new in ((adding, True), (updating, False)):
        subparser.add_argument("--type", required=is_new, help="a request type from the rules")
        subparser.add_argument("--route", required=is_new, choices=ROUTES)
        subparser.add_argument("--owner", required=is_new)
        subparser.add_argument("--status", choices=STATUSES, default="to-do" if is_new else None)
        subparser.add_argument("--due", type=iso_date, metavar="YYYY-MM-DD")
        subparser.add_argument("--due-words", help="the words that set the due date")
        subparser.add_argument("--missing", help="what the requester must supply")
        subparser.add_argument("--approved-by", help="the lawyer who approved the reply")
        subparser.add_argument("--note")
    rules = commands.add_parser("rules", help="print the intake rules in force")
    rules.set_defaults(handler=show_rules)
    listing = commands.add_parser("list", help="show open requests, earliest due date first")
    listing.set_defaults(handler=list_requests)
    listing.add_argument("--all", action="store_true", help="include done and cancelled requests")
    return parser.parse_args(arguments)


def main(arguments: list[str]) -> int:
    parsed = parse_arguments(arguments)
    try:
        return int(parsed.handler(parsed))
    except IntakeError as error:
        print(f"ERROR     {error}")
        return 2


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
